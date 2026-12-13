#!/usr/bin/env python3
"""Launch CARLA's official manual_control.py UI attached to the leaderboard hero.

Uses the real HUD / help / sensor panel from:
  $CARLA_ROOT/PythonAPI/examples/manual_control.py

Keys (OpenGigaFlow overlay):
  P     toggle agent-drive <-> keyboard takeover (WASD)
  TAB   cycle camera mounts (starts on chase / normal view; BEV last)
  F1    HUD, H help, ESC quit

Never calls set_autopilot — that fights the leaderboard Traffic Manager.
"""
from __future__ import annotations

import argparse
import importlib.util
import logging
import os
import sys
import time


def _load_manual_control(carla_root: str):
    path = os.path.join(carla_root, "PythonAPI", "examples", "manual_control.py")
    if not os.path.isfile(path):
        raise FileNotFoundError(f"official manual_control not found: {path}")
    examples_dir = os.path.dirname(path)
    if examples_dir not in sys.path:
        sys.path.insert(0, examples_dir)
    spec = importlib.util.spec_from_file_location("carla_manual_control_official", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _find_hero(world, rolename: str):
    for actor in world.get_actors().filter("vehicle.*"):
        if actor.attributes.get("role_name") == rolename:
            return actor
    return None


def _wait_for_hero(client, rolename: str, timeout: float):
    deadline = time.time() + timeout
    last_err = None
    while time.time() < deadline:
        try:
            world = client.get_world()
            hero = _find_hero(world, rolename)
            if hero is not None:
                return world, hero
        except Exception as exc:  # noqa: BLE001
            last_err = exc
        time.sleep(0.5)
    raise TimeoutError(
        f"timed out after {timeout:.0f}s waiting for role_name={rolename!r}"
        + (f" ({last_err})" if last_err else "")
    )


def _ready_file_path():
    return os.environ.get("MANUAL_CONTROL_READY_FILE", "").strip() or None


def _clear_ready():
    path = _ready_file_path()
    if not path:
        return
    try:
        os.unlink(path)
    except FileNotFoundError:
        pass
    except OSError as exc:
        print(f"[manual_control_hero] clear ready failed: {exc}", flush=True)


def _mark_ready(hero_id: int, frames: int):
    path = _ready_file_path()
    if not path:
        return
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(f"{int(hero_id)} {int(frames)}\n")
    os.replace(tmp, path)
    print(f"[manual_control_hero] READY hero_id={hero_id} frames={frames}", flush=True)


def _bev_transform(carla, height: float = 60.0):
    return (
        carla.Transform(
            carla.Location(x=0.0, y=0.0, z=height),
            carla.Rotation(pitch=-90.0, yaw=0.0, roll=0.0),
        ),
        carla.AttachmentType.Rigid,
    )


def _patch(mc, *, passive: bool, wait_timeout: float, rolename: str, bev_height: float):
    state = {"passive": passive, "bev_height": bev_height, "bev_index": -1}
    orig_cam_init = mc.CameraManager.__init__

    def camera_manager_init(self, parent_actor, hud, gamma_correction):
        orig_cam_init(self, parent_actor, hud, gamma_correction)
        # Keep official chase/hood mounts first; append BEV for TAB.
        bev = _bev_transform(mc.carla, height=state["bev_height"])
        self._camera_transforms = list(self._camera_transforms) + [bev]
        state["bev_index"] = len(self._camera_transforms) - 1
        self.transform_index = 0  # spring-arm chase (normal third-person)

    def _drop_sensors(self, *, destroy_actors=True):
        # Only the client that called listen() can unsubscribe its streams.
        for name in (
            "camera_manager",
            "collision_sensor",
            "lane_invasion_sensor",
            "gnss_sensor",
            "imu_sensor",
            "radar_sensor",
        ):
            owner = getattr(self, name, None)
            setattr(self, name, None)
            sensor = getattr(owner, "sensor", None)
            if sensor is None:
                continue
            try:
                if sensor.is_listening:
                    sensor.stop()
                if destroy_actors and sensor.is_alive:
                    sensor.destroy()
            except RuntimeError as exc:
                print(f"[manual_control_hero] {name} cleanup: {exc}", flush=True)

    def rebind(self, sim_world):
        """Point this UI at a freshly loaded CARLA world after a route/map switch."""
        self._drop_sensors()
        self.player = None
        self.world = sim_world
        try:
            self.map = sim_world.get_map()
        except Exception:  # noqa: BLE001
            pass
        try:
            sim_world.on_tick(self.hud.on_world_tick)
        except Exception:  # noqa: BLE001
            pass

    def restart(self):
        cam_index = 0
        if self.camera_manager is not None:
            try:
                cam_index = self.camera_manager.index
            except Exception:  # noqa: BLE001
                cam_index = 0
        self._drop_sensors()

        hero = _find_hero(self.world, self.actor_role_name)
        if hero is None or not hero.is_alive:
            raise RuntimeError(f"no vehicle with role_name={self.actor_role_name!r}")

        self.player = hero
        self._attached_hero = True
        self.show_vehicle_telemetry = False

        self.collision_sensor = mc.CollisionSensor(self.player, self.hud)
        self.lane_invasion_sensor = mc.LaneInvasionSensor(self.player, self.hud)
        self.gnss_sensor = mc.GnssSensor(self.player)
        self.imu_sensor = mc.IMUSensor(self.player)
        self.camera_manager = mc.CameraManager(self.player, self.hud, self._gamma)
        self.camera_manager.transform_index = 0
        self.camera_manager.set_sensor(cam_index, notify=False, force_respawn=True)
        self.hud.notification(mc.get_actor_display_name(self.player))
        mode = "AGENT" if state["passive"] else "KEYBOARD"
        self.hud.notification(
            f"Chase view | drive mode: {mode}  (P=toggle, TAB=camera)",
            seconds=5.0,
        )

    def destroy(self):
        # The evaluator owns the hero.
        self._drop_sensors()

    def keyboard_init(self, world, start_in_autopilot):
        del start_in_autopilot
        self._autopilot_enabled = False
        self._ackermann_enabled = False
        self._ackermann_reverse = 1
        if isinstance(world.player, mc.carla.Vehicle):
            self._control = mc.carla.VehicleControl()
            self._ackermann_control = mc.carla.VehicleAckermannControl()
            self._lights = mc.carla.VehicleLightState.NONE
        elif isinstance(world.player, mc.carla.Walker):
            self._control = mc.carla.WalkerControl()
            self._rotation = world.player.get_transform().rotation
        else:
            raise NotImplementedError("Actor type not supported")
        self._steer_cache = 0.0
        world.hud.notification("P: agent/keyboard | TAB: cameras | H: help", seconds=5.0)

    def parse_events(self, client, world, clock, sync_mode):
        del client, sync_mode
        import pygame
        from pygame.locals import KMOD_CTRL, KMOD_SHIFT, K_0, K_9
        from pygame.locals import K_BACKQUOTE, K_BACKSPACE, K_ESCAPE, K_F1
        from pygame.locals import K_SLASH, K_TAB
        from pygame.locals import K_b, K_c, K_g, K_h, K_n, K_p, K_r, K_t, K_v

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
            if event.type != pygame.KEYUP:
                continue
            if self._is_quit_shortcut(event.key) or event.key == K_ESCAPE:
                return True
            if event.key == K_BACKSPACE:
                world.hud.notification("Respawn disabled while attached to hero")
            elif event.key == K_p and not (pygame.key.get_mods() & KMOD_CTRL):
                state["passive"] = not state["passive"]
                mode = "AGENT (OpenGigaFlow drives)" if state["passive"] else "KEYBOARD (WASD)"
                world.hud.notification(f"Drive mode: {mode}", seconds=3.0)
                print(f"[manual_control_hero] drive mode -> {mode}", flush=True)
            elif event.key == K_F1:
                world.hud.toggle_info()
            elif event.key == K_v and pygame.key.get_mods() & KMOD_SHIFT:
                world.next_map_layer(reverse=True)
            elif event.key == K_v:
                world.next_map_layer()
            elif event.key == K_b and pygame.key.get_mods() & KMOD_SHIFT:
                world.load_map_layer(unload=True)
            elif event.key == K_b:
                world.load_map_layer()
            elif event.key == K_h or (
                event.key == K_SLASH and pygame.key.get_mods() & KMOD_SHIFT
            ):
                world.hud.help.toggle()
            elif event.key == K_TAB:
                world.camera_manager.toggle_camera()
                idx = world.camera_manager.transform_index
                if idx == state["bev_index"]:
                    label = "BEV"
                elif idx == 0:
                    label = "chase"
                elif idx == 1:
                    label = "hood"
                else:
                    label = f"cam#{idx}"
                world.hud.notification(f"Camera: {label}")
            elif event.key == K_c and pygame.key.get_mods() & KMOD_SHIFT:
                world.next_weather(reverse=True)
            elif event.key == K_c:
                world.next_weather()
            elif event.key == K_g:
                world.toggle_radar()
            elif event.key in (K_BACKQUOTE, K_n):
                world.camera_manager.next_sensor()
            elif event.key == K_t:
                if world.show_vehicle_telemetry:
                    world.player.show_debug_telemetry(False)
                    world.show_vehicle_telemetry = False
                    world.hud.notification("Disabled Vehicle Telemetry")
                else:
                    try:
                        world.player.show_debug_telemetry(True)
                        world.show_vehicle_telemetry = True
                        world.hud.notification("Enabled Vehicle Telemetry")
                    except Exception:  # noqa: BLE001
                        pass
            elif K_0 < event.key <= K_9:
                index_ctrl = 9 if pygame.key.get_mods() & KMOD_CTRL else 0
                world.camera_manager.set_sensor(event.key - 1 - K_0 + index_ctrl)
            elif event.key == K_r and not (pygame.key.get_mods() & KMOD_CTRL):
                world.camera_manager.toggle_recording()

        if not state["passive"] and isinstance(self._control, mc.carla.VehicleControl):
            self._parse_vehicle_keys(pygame.key.get_pressed(), clock.get_time())
            self._control.reverse = self._control.gear < 0
            try:
                world.player.apply_control(self._control)
            except Exception as exc:  # noqa: BLE001
                world.hud.notification(f"apply_control failed: {exc}")
        return False

    def game_loop(args):
        import pygame

        if not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
            raise RuntimeError("DISPLAY is unset; cannot open the manual_control window")

        ready_frames_needed = int(os.environ.get("MANUAL_CONTROL_READY_FRAMES", "30"))
        pygame.init()
        pygame.font.init()
        world = None
        controller = None
        frames_ok = 0
        attach_frames = 0
        ready_marked = False
        try:
            client = mc.carla.Client(args.host, args.port)
            client.set_timeout(10.0)
            _clear_ready()
            print(
                f"[manual_control_hero] waiting for role_name={rolename!r} on {args.host}:{args.port}",
                flush=True,
            )
            sim_world, hero = _wait_for_hero(client, rolename, wait_timeout)
            print(f"[manual_control_hero] found {hero.type_id} id={hero.id}", flush=True)

            display = pygame.display.set_mode(
                (args.width, args.height),
                pygame.HWSURFACE | pygame.DOUBLEBUF,
            )
            display.fill((0, 0, 0))
            pygame.display.flip()
            pygame.display.set_caption("CARLA Manual Control — chase / P=agent|keyboard")

            hud = mc.HUD(args.width, args.height)
            world = mc.World(sim_world, hud, args)
            controller = mc.KeyboardControl(world, False)
            print("[manual_control_hero] official panel up (default chase view)", flush=True)

            clock = pygame.time.Clock()
            # client.get_world() returns a new proxy each call — never compare with id().
            needs_rebind = False
            loading_file = os.environ.get("CARLA_WORLD_LOADING_FILE", "").strip()
            paused = False
            print(
                f"[manual_control_hero] CARLA_WORLD_LOADING_FILE="
                f"{loading_file or '<unset>'}",
                flush=True,
            )
            while True:
                clock.tick_busy_loop(60)
                # Evaluator sets this while client.load_world() runs. Do not wait_for_tick
                # or we deadlock the sync server.
                if loading_file and os.path.isfile(loading_file):
                    if not paused:
                        _clear_ready()
                        # The evaluator destroys the actors after this acknowledgement.
                        world._drop_sensors(destroy_actors=False)
                        ready_marked = False
                        attach_frames = 0
                        world.player = None
                        controller = None
                        needs_rebind = True
                        paused = True
                        with open(loading_file + ".paused", "w", encoding="utf-8"):
                            pass
                        print("[manual_control_hero] streams paused", flush=True)
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT or (
                            event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE
                        ):
                            print("[manual_control_hero] quit by user", flush=True)
                            return
                    time.sleep(0.2)
                    continue
                paused = False

                try:
                    sim_world = client.get_world()
                except Exception as exc:  # noqa: BLE001
                    _clear_ready()
                    ready_marked = False
                    attach_frames = 0
                    needs_rebind = True
                    print(f"[manual_control_hero] world unavailable ({exc}); waiting…", flush=True)
                    time.sleep(0.5)
                    continue

                # Keep the UI pointer on the latest proxy; full sensor rebuild only after map reload.
                world.world = sim_world
                if needs_rebind:
                    print("[manual_control_hero] rebinding UI after world reload", flush=True)
                    _clear_ready()
                    ready_marked = False
                    attach_frames = 0
                    world.rebind(sim_world)
                    controller = None
                    needs_rebind = False

                live = _find_hero(sim_world, rolename)
                if live is None:
                    if ready_marked or attach_frames:
                        print("[manual_control_hero] hero gone; clearing READY, waiting…", flush=True)
                    _clear_ready()
                    ready_marked = False
                    attach_frames = 0
                    if world.hud is not None:
                        world.hud.notification("Waiting for hero…")
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT or (
                            event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE
                        ):
                            print("[manual_control_hero] quit by user", flush=True)
                            return
                    time.sleep(0.2)
                    continue

                need_attach = (
                    world.player is None
                    or controller is None
                    or (not world.player.is_alive)
                    or live.id != world.player.id
                )
                if need_attach:
                    _clear_ready()
                    ready_marked = False
                    attach_frames = 0
                    print(f"[manual_control_hero] attaching to hero id={live.id}", flush=True)
                    try:
                        world.world = sim_world
                        try:
                            world.map = sim_world.get_map()
                        except Exception:  # noqa: BLE001
                            pass
                        world.restart()
                    except Exception as exc:  # noqa: BLE001
                        print(f"[manual_control_hero] attach failed: {exc}", flush=True)
                        world.player = None
                        controller = None
                        needs_rebind = True
                        time.sleep(0.3)
                        continue
                    controller = mc.KeyboardControl(world, False)

                if controller.parse_events(client, world, clock, False):
                    print("[manual_control_hero] quit by user", flush=True)
                    return
                if (
                    world.player is not None
                    and world.player.is_alive
                    and os.environ.get("CARLA_SPECTATOR_BEV", "0") != "1"
                ):
                    # When BEV=1, Bench2Drive owns the UE4 spectator; do not fight it with chase.
                    _sync_spectator_chase(sim_world, world.player)
                world.tick(clock)
                world.render(display)
                pygame.display.flip()

                surface = getattr(world.camera_manager, "surface", None) if world.camera_manager else None
                if surface is not None:
                    frames_ok += 1
                    attach_frames += 1
                    if attach_frames == 1:
                        print(
                            f"[manual_control_hero] first camera frame for hero id={live.id}",
                            flush=True,
                        )
                    if not ready_marked and attach_frames >= ready_frames_needed:
                        _mark_ready(live.id, attach_frames)
                        ready_marked = True

                try:
                    # Short timeout so we can notice CARLA_WORLD_LOADING_FILE quickly.
                    sim_world.wait_for_tick(seconds=0.2)
                except RuntimeError:
                    # A synchronous server can pause during policy setup or cleanup.
                    # Check the loading flag and hero identity on the next iteration.
                    continue
        finally:
            _clear_ready()
            print(f"[manual_control_hero] exit after {frames_ok} frames", flush=True)
            if world is not None:
                world.destroy()
            pygame.quit()

    mc.CameraManager.__init__ = camera_manager_init
    mc.World._drop_sensors = _drop_sensors
    mc.World.rebind = rebind
    mc.World.restart = restart
    mc.World.destroy = destroy
    mc.KeyboardControl.__init__ = keyboard_init
    mc.KeyboardControl.parse_events = parse_events
    mc.game_loop = game_loop


def _sync_spectator_chase(world, hero):
    """Keep the CarlaUE4 window on a third-person chase view over the hero."""
    import carla
    import math

    tf = hero.get_transform()
    yaw_rad = math.radians(tf.rotation.yaw)
    back_meters = 8.0
    up_meters = 3.5
    world.get_spectator().set_transform(
        carla.Transform(
            carla.Location(
                x=tf.location.x - back_meters * math.cos(yaw_rad),
                y=tf.location.y - back_meters * math.sin(yaw_rad),
                z=tf.location.z + up_meters,
            ),
            carla.Rotation(pitch=-12.0, yaw=tf.rotation.yaw, roll=0.0),
        )
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("-p", "--port", type=int, default=2000)
    parser.add_argument("--res", default="1280x720")
    parser.add_argument("--rolename", default="hero")
    parser.add_argument("--gamma", type=float, default=2.2)
    parser.add_argument("--filter", default="vehicle.*")
    parser.add_argument("--generation", default="2")
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument("--takeover", action="store_true", help="start in keyboard mode")
    parser.add_argument("--bev-height", type=float, default=60.0)
    parser.add_argument(
        "--carla-root",
        default=os.environ.get("CARLA_ROOT", os.path.expanduser("~/carla/CARLA_0.9.15")),
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)
    args.width, args.height = (int(x) for x in args.res.split("x"))
    args.sync = False
    args.autopilot = False
    args.debug = args.verbose

    logging.basicConfig(
        format="%(levelname)s: %(message)s",
        level=logging.DEBUG if args.verbose else logging.INFO,
    )

    mc = _load_manual_control(args.carla_root)
    _patch(
        mc,
        passive=not args.takeover,
        wait_timeout=args.timeout,
        rolename=args.rolename,
        bev_height=args.bev_height,
    )

    print(mc.__doc__)
    print(
        "\n[OpenGigaFlow] Default chase view.  P = agent <-> keyboard.  TAB = cycle cameras (BEV last).\n"
    )

    try:
        mc.game_loop(args)
    except KeyboardInterrupt:
        print("\nCancelled by user. Bye!")
    except TimeoutError as exc:
        print(f"[manual_control_hero] {exc}", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
