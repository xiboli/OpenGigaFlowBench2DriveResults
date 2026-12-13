"""OpenGigaFlow as a Bench2Drive team agent (Leaderboard 2.0 / CARLA 0.9.15 MAP track).

Bench2Drive differences vs CaRL's original_leaderboard that this wrapper absorbs:
  - ``setup(agent_config)`` receives ``<ckpt>+<save_name>``; we strip the suffix.
  - Base ``set_global_plan`` downsamples to 50 m and drops the dense plan; we keep it.
  - Base ``AutonomousAgent.__init__`` calls ``get_hero()`` (hero already exists then).
  - Dense background traffic at spawn + the parent's init full-brake can latch ShadowEgo's
    standstill hold while the policy still outputs ~0 accel; we soften that launch.
  - Between routes, wait for ``manual_control_hero`` READY before autonomous driving.

Run via ``scripts/run_bench2drive_dev10_one.sh`` (``--track MAP``, carl py3.10).
"""

from __future__ import annotations

import os
import time
from pathlib import Path

import carla
from srunner.scenariomanager.timer import GameTime

from leaderboard.utils.route_manipulation import downsample_route

from opengigaflow.ocean.cosim.carla.leaderboard_agent import OpenGigaFlowAgent

MC_PAUSE_POLL_SECONDS = 0.05
MC_PAUSE_TIMEOUT_SECONDS = 3.0


def _strip_b2d_save_suffix(path_to_conf_file: str) -> tuple[str, str | None]:
    """Bench2Drive appends ``+{save_name}`` for dump dirs; ckpt path is the prefix before ``+``."""
    raw = str(path_to_conf_file)
    if "+" not in raw:
        return raw, None
    for i in range(raw.count("+"), 0, -1):
        parts = raw.split("+", i)
        candidate = parts[0]
        if Path(candidate).is_file() or Path(candidate).is_dir():
            save_name = "+".join(parts[1:]) if len(parts) > 1 else None
            return candidate, save_name
    ckpt, save_name = raw.split("+", 1)
    return ckpt, save_name


def _print_route_record(record, progress=None):
    scores = record.get("scores") or {}
    meta = record.get("meta") or {}
    print(
        "[route_result] "
        f"{record.get('route_id')} | status={record.get('status')} | "
        f"score_composed={scores.get('score_composed')} | "
        f"score_route={scores.get('score_route')} | "
        f"score_penalty={scores.get('score_penalty')} | "
        f"game_s={meta.get('duration_game')} | progress={progress}",
        flush=True,
    )
    infractions = record.get("infractions") or {}
    for name, events in infractions.items():
        if events:
            print(f"[route_result]   {name}: {len(events)}", flush=True)


def _install_route_result_printer():
    """Print each route once StatisticsManager flushes the checkpoint (after destroy)."""
    if getattr(_install_route_result_printer, "_installed", False):
        return
    try:
        from leaderboard.utils.statistics_manager import StatisticsManager
    except ImportError:
        return

    original = StatisticsManager.write_statistics
    last_printed_index = {"value": None}

    def write_statistics(self):
        original(self)
        records = [
            record
            for record in self._results.checkpoint.records
            if getattr(record, "index", -1) != -1
        ]
        if not records:
            return
        record = records[-1]
        if record.index == last_printed_index["value"]:
            return
        last_printed_index["value"] = record.index
        payload = record.to_json() if hasattr(record, "to_json") else record
        progress = self._results.checkpoint.progress
        _print_route_record(payload, progress=progress)

    StatisticsManager.write_statistics = write_statistics
    _install_route_result_printer._installed = True


_install_route_result_printer()


def _pause_manual_control():
    # Bench2Drive sweeps all sensor actors immediately after agent.destroy().
    # The evaluator clears the loading flag after the next world's first tick.
    loading_file = os.environ.get("CARLA_WORLD_LOADING_FILE")
    if not loading_file or not os.environ.get("MANUAL_CONTROL_READY_FILE"):
        return
    paused = Path(loading_file + ".paused")
    paused.unlink(missing_ok=True)
    Path(loading_file).touch()
    for _ in range(int(MC_PAUSE_TIMEOUT_SECONDS / MC_PAUSE_POLL_SECONDS)):
        if paused.exists():
            return
        time.sleep(MC_PAUSE_POLL_SECONDS)
    print("[opengigaflow_agent] manual_control pause timed out", flush=True)


class OpenGigaFlowBench2DriveAgent(OpenGigaFlowAgent):
    def destroy(self, results=None):
        try:
            _pause_manual_control()
        finally:
            super().destroy(results)

    def setup(self, path_to_conf_file, route_index=None):
        ckpt, save_name = _strip_b2d_save_suffix(path_to_conf_file)
        # Bench2Drive concatenates prior route save_names with '+'; only the last segment is this route.
        dump_name = save_name.rsplit("+", 1)[-1] if save_name else None
        if route_index is None and dump_name:
            route_index = dump_name
        save_path = os.environ.get("SAVE_PATH")
        if save_path and dump_name:
            route_dir = Path(save_path) / dump_name
            route_dir.mkdir(parents=True, exist_ok=True)
            os.environ["COSIM_TELEMETRY"] = str(route_dir / "telemetry")
        super().setup(ckpt, route_index=route_index)
        # B2D spawn dumps dense background traffic in front of the ego; the MAP policy often
        # latches a standstill. Optional bootstrap (seconds of game time) forces a launch so the
        # rest of the route can be scored under the learned controller.
        self._b2d_bootstrap_s = float(os.environ.get("B2D_BOOTSTRAP_S", "8"))
        self._b2d_bootstrap_throttle = float(os.environ.get("B2D_BOOTSTRAP_THROTTLE", "0.35"))
        self._b2d_bootstrap_speed_mps = float(os.environ.get("B2D_BOOTSTRAP_SPEED_MPS", "3.0"))
        self._b2d_route_t0 = None
        self._b2d_bootstrapping = self._b2d_bootstrap_s > 0.0
        self._b2d_mc_ready = False
        self._b2d_mc_wait_t0 = None
        self.wallclock_t0 = None

    def sensors(self):
        # Empty sensor suites make Bench2Drive mark entry_status Invalid ("Missing sensors").
        # A speedometer is legal on MAP and unused by the policy.
        return [{"type": "sensor.speedometer", "id": "Speed"}]

    def __call__(self):
        """Mute Bench2Drive's per-tick wallclock print."""
        input_data = self.sensor_interface.get_data(GameTime.get_frame())
        timestamp = GameTime.get_time()
        if not self.wallclock_t0:
            self.wallclock_t0 = GameTime.get_wallclocktime()
        control = self.run_step(input_data, timestamp)
        control.manual_gear_shift = False
        return control

    def set_global_plan(self, global_plan_gps, global_plan_world_coord):
        """Keep the dense plan; use 25 m sparse targets so short Dev10 routes fill num_goals=3."""
        self.dense_global_plan_world_coord = global_plan_world_coord
        ds_ids = downsample_route(global_plan_world_coord, 25)
        self._global_plan_world_coord = [
            (global_plan_world_coord[x][0], global_plan_world_coord[x][1]) for x in ds_ids
        ]
        self._global_plan = [global_plan_gps[x] for x in ds_ids]
        self._plan_gps_HACK = global_plan_gps

    def _poll_manual_control_ready(self):
        """Non-blocking: world must keep ticking so manual_control can stream frames."""
        ready_path = os.environ.get("MANUAL_CONTROL_READY_FILE", "").strip()
        if not ready_path:
            return True
        hero_id = int(self.vehicle.id)
        if self._b2d_mc_wait_t0 is None:
            self._b2d_mc_wait_t0 = time.time()
            print(
                f"[opengigaflow_agent] waiting for manual_control READY (hero_id={hero_id}, file={ready_path})",
                flush=True,
            )
        try:
            text = Path(ready_path).read_text(encoding="utf-8").strip()
        except OSError:
            text = ""
        if text and text.split()[0] == str(hero_id):
            print(f"[opengigaflow_agent] manual_control READY for hero_id={hero_id}", flush=True)
            return True
        timeout_s = float(os.environ.get("MANUAL_CONTROL_READY_TIMEOUT", "180"))
        if time.time() - self._b2d_mc_wait_t0 >= timeout_s:
            print(
                f"[opengigaflow_agent] WARNING: manual_control READY timeout for hero_id={hero_id}; "
                "starting autonomous driving anyway",
                flush=True,
            )
            return True
        return False

    def run_step(self, input_data, timestamp, sensors=None):
        # Avoid the parent's init full-brake: it latches ShadowEgo._held before the policy asks to move.
        if not getattr(self, "initialized", False):
            self._init_on_first_step()
            self._b2d_bootstrapping = self._b2d_bootstrap_s > 0.0
            self._b2d_mc_ready = False
            self._b2d_mc_wait_t0 = None
            self._b2d_route_t0 = None
            if getattr(self, "shadow", None) is not None:
                self.shadow.reset_dynamics()
            return carla.VehicleControl(throttle=0.0, brake=0.0, steer=0.0)

        if not self._b2d_mc_ready:
            if not self._poll_manual_control_ready():
                return carla.VehicleControl(throttle=0.0, brake=0.0, steer=0.0)
            self._b2d_mc_ready = True
            self._b2d_route_t0 = float(timestamp)
            self._b2d_bootstrapping = self._b2d_bootstrap_s > 0.0
            if getattr(self, "shadow", None) is not None:
                self.shadow.reset_dynamics()

        control = super().run_step(input_data, timestamp, sensors=sensors)
        if getattr(self, "shadow", None) is None:
            return control

        elapsed_s = float(timestamp) - float(self._b2d_route_t0)
        if self._b2d_bootstrapping and elapsed_s < self._b2d_bootstrap_s:
            # Open-loop nudge only while nearly stopped; drop shadow launch intent every tick so it
            # cannot accumulate and explode when bootstrap ends.
            self.shadow._held = False
            self.shadow._intent_accel_mps2 = 0.0
            self.shadow.target_speed_mps = 0.0
            speed_mps = float(self.shadow._ego_speed_carla)
            if speed_mps < self._b2d_bootstrap_speed_mps:
                control = carla.VehicleControl(
                    throttle=self._b2d_bootstrap_throttle,
                    brake=0.0,
                    steer=control.steer,
                    hand_brake=False,
                )
            return control

        if self._b2d_bootstrapping:
            self._b2d_bootstrapping = False
            self.shadow.reset_dynamics()
        return control

def get_entry_point():
    return "OpenGigaFlowBench2DriveAgent"
