#!/usr/bin/env python

# Copyright (c) 2018-2020 Intel Corporation
#
# This work is licensed under the terms of the MIT license.
# For a copy, see <https://opensource.org/licenses/MIT>.

"""
This module provides the ScenarioManager implementations.
It must not be modified and is for reference only!
"""

from __future__ import print_function
import os
import signal
import sys
import time

import py_trees
import carla
import threading

from srunner.scenariomanager.carla_data_provider import CarlaDataProvider
from srunner.scenariomanager.timer import GameTime
from srunner.scenariomanager.watchdog import Watchdog

from leaderboard.autoagents.agent_wrapper import AgentWrapperFactory, AgentError, TickRuntimeError
from leaderboard.envs.sensor_interface import SensorReceivedNoData
from leaderboard.utils.result_writer import ResultOutputProvider

# Ctrl+C once: stop current route. Twice within this window: abort leaderboard.
CTRL_C_ABORT_WINDOW_S = 1.5
_last_ctrl_c_time_s = 0.0


class ScenarioManager(object):

    """
    Basic scenario manager class. This class holds all functionality
    required to start, run and stop a scenario.

    The user must not modify this class.

    To use the ScenarioManager:
    1. Create an object via manager = ScenarioManager()
    2. Load a scenario via manager.load_scenario()
    3. Trigger the execution of the scenario manager.run_scenario()
       This function is designed to explicitly control start and end of
       the scenario execution
    4. If needed, cleanup with manager.stop_scenario()
    """

    def __init__(self, timeout, statistics_manager, debug_mode=0):
        """
        Setups up the parameters, which will be filled at load_scenario()
        """
        self.route_index = None
        self.scenario = None
        self.scenario_tree = None
        self.ego_vehicles = None
        self.other_actors = None

        self._debug_mode = debug_mode
        self._agent_wrapper = None
        self._running = False
        self._timestamp_last_run = 0.0
        self._timeout = float(timeout)

        self.scenario_duration_system = 0.0
        self.scenario_duration_game = 0.0
        self.start_system_time = 0.0
        self.start_game_time = 0.0
        self.end_system_time = 0.0
        self.end_game_time = 0.0

        self._watchdog = None
        self._agent_watchdog = None
        self._scenario_thread = None

        self._statistics_manager = statistics_manager

        self.tick_count = 0
        self._user_interrupted = False

        # Use the callback_id inside the signal handler to allow external interrupts
        signal.signal(signal.SIGINT, self.signal_handler)

    def signal_handler(self, signum, frame):
        """
        Terminate scenario ticking when receiving a signal interrupt.
        First Ctrl+C stops this route (leaderboard continues); second quick Ctrl+C aborts.
        Outside an active tick loop, Ctrl+C raises KeyboardInterrupt so load/cleanup cannot hang.
        """
        global _last_ctrl_c_time_s
        now_s = time.time()
        if now_s - _last_ctrl_c_time_s < CTRL_C_ABORT_WINDOW_S:
            print("\n\033[91mCtrl+C again: aborting the leaderboard\033[0m", flush=True)
            _last_ctrl_c_time_s = now_s
            self._running = False
            self._user_interrupted = True
            raise KeyboardInterrupt

        _last_ctrl_c_time_s = now_s
        self._user_interrupted = True
        if self._running:
            print(
                "\n\033[93mCtrl+C: stopping this route "
                f"(again within {CTRL_C_ABORT_WINDOW_S:.1f}s = abort all)\033[0m",
                flush=True,
            )
            self._running = False
            return

        # Between routes / during world load / shutdown — do not swallow Ctrl+C.
        print(
            "\n\033[93mCtrl+C: interrupting leaderboard "
            f"(again within {CTRL_C_ABORT_WINDOW_S:.1f}s = hard abort)\033[0m",
            flush=True,
        )
        raise KeyboardInterrupt

    def cleanup(self):
        """
        Reset all parameters
        """
        self._timestamp_last_run = 0.0
        self.scenario_duration_system = 0.0
        self.scenario_duration_game = 0.0
        self.start_system_time = 0.0
        self.start_game_time = 0.0
        self.end_system_time = 0.0
        self.end_game_time = 0.0

        self._spectator = None
        self._watchdog = None
        self._agent_watchdog = None

    def load_scenario(self, scenario, agent, route_index, rep_number):
        """
        Load a new scenario
        """

        GameTime.restart()
        self._agent_wrapper = AgentWrapperFactory.get_wrapper(agent)
        self.route_index = route_index
        self.scenario = scenario
        self.scenario_tree = scenario.scenario_tree
        self.ego_vehicles = scenario.ego_vehicles
        self.other_actors = scenario.other_actors
        self.repetition_number = rep_number

        self._spectator = CarlaDataProvider.get_world().get_spectator()

        # To print the scenario tree uncomment the next line
        # py_trees.display.render_dot_tree(self.scenario_tree)

        self._agent_wrapper.setup_sensors(self.ego_vehicles[0])

    def build_scenarios_loop(self, debug):
        """
        Keep periodically trying to start the scenarios that are close to the ego vehicle
        Additionally, do the same for the spawned vehicles
        """
        while self._running:
            try:
                self.scenario.build_scenarios(self.ego_vehicles[0], debug=debug)
                self.scenario.spawn_parked_vehicles(self.ego_vehicles[0])
            except Exception as exc:  # noqa: BLE001
                if not self._running:
                    break
                print(f"[scenario_manager] build_scenarios_loop error: {exc}", flush=True)
            # Short sleeps so Ctrl+C can end the thread quickly.
            for _ in range(10):
                if not self._running:
                    break
                time.sleep(0.1)

    def run_scenario(self):
        """
        Trigger the start of the scenario and wait for it to finish/fail
        """
        self.start_system_time = time.time()
        self.start_game_time = GameTime.get_time()

        # Detects if the simulation is down
        self._watchdog = Watchdog(self._timeout)
        self._watchdog.start()

        # Stop the agent from freezing the simulation
        self._agent_watchdog = Watchdog(self._timeout)
        self._agent_watchdog.start()

        self._running = True
        self._user_interrupted = False

        # Thread for build_scenarios (daemon: never block leaderboard exit / Ctrl+C skip)
        self._scenario_thread = threading.Thread(
            target=self.build_scenarios_loop, args=(self._debug_mode > 0,), daemon=True
        )
        self._scenario_thread.start()

        while self._running:
            self._tick_scenario()

    def _tick_scenario(self):
        """
        Run next tick of scenario and the agent and tick the world.
        """
        if not self._running:
            return
        if self._running and self.get_running_status():
            # Cap tick wait so a pending Ctrl+C can be handled sooner than client timeout (often 600s).
            tick_timeout_s = min(float(self._timeout), 10.0)
            CarlaDataProvider.get_world().tick(tick_timeout_s)
        if not self._running:
            return

        timestamp = CarlaDataProvider.get_world().get_snapshot().timestamp

        if self._timestamp_last_run < timestamp.elapsed_seconds and self._running:
            self._timestamp_last_run = timestamp.elapsed_seconds

            self._watchdog.update()
            # Update game time and actor information
            GameTime.on_carla_tick(timestamp)
            CarlaDataProvider.on_carla_tick()
            self.tick_count += 1
            self._watchdog.pause()

            # Bench2Drive ships a 4000-tick guard (~200 s @ 20 Hz). Short routes with
            # cautious MAP agents need more; override via B2D_MAX_TICKS.
            max_ticks = int(os.environ.get("B2D_MAX_TICKS", "4000"))
            if self.tick_count > max_ticks:
                raise TickRuntimeError(f"RuntimeError, tick_count > {max_ticks}")

            try:
                self._agent_watchdog.resume()
                self._agent_watchdog.update()
                ego_action = self._agent_wrapper()
                self._agent_watchdog.pause()

            # Special exception inside the agent that isn't caused by the agent
            except SensorReceivedNoData as e:
                raise RuntimeError(e)

            except Exception as e:
                raise AgentError(e)

            self._watchdog.resume()
            self.ego_vehicles[0].apply_control(ego_action)

            # Tick scenario. Add the ego control to the blackboard in case some behaviors want to change it
            py_trees.blackboard.Blackboard().set("AV_control", ego_action, overwrite=True)
            self.scenario_tree.tick_once()

            if self._debug_mode > 1:
                self.compute_duration_time()

                # Update live statistics
                self._statistics_manager.compute_route_statistics(
                    self.route_index,
                    self.scenario_duration_system,
                    self.scenario_duration_game,
                    failure_message=""
                )
                self._statistics_manager.write_live_results(
                    self.route_index,
                    self.ego_vehicles[0].get_velocity().length(),
                    ego_action,
                    self.ego_vehicles[0].get_location()
                )

            if self._debug_mode > 2:
                print("\n")
                py_trees.display.print_ascii_tree(self.scenario_tree, show_status=True)
                sys.stdout.flush()

            if self.scenario_tree.status != py_trees.common.Status.RUNNING:
                self._running = False

            # Default: leave the UE4 spectator alone so an external chase cam
            # (e.g. carla_manual_control_hero) is not fought by this BEV override.
            # Set CARLA_SPECTATOR_BEV=1 to restore the stock top-down spectator.
            if os.environ.get("CARLA_SPECTATOR_BEV", "0") == "1":
                ego_trans = self.ego_vehicles[0].get_transform()
                self._spectator.set_transform(carla.Transform(ego_trans.location + carla.Location(z=70),
                                                              carla.Rotation(pitch=-90)))

    def get_running_status(self):
        """
        returns:
           bool: False if watchdog exception occured, True otherwise
        """
        if self._watchdog:
            return self._watchdog.get_status()
        return True

    def stop_scenario(self):
        """
        This function triggers a proper termination of a scenario
        """
        self._running = False
        user_interrupted = bool(getattr(self, "_user_interrupted", False))

        if self._watchdog:
            try:
                self._watchdog.stop()
            except Exception as exc:  # noqa: BLE001
                print(f"[scenario_manager] watchdog stop failed: {exc}", flush=True)

        if self._agent_watchdog:
            try:
                self._agent_watchdog.stop()
            except Exception as exc:  # noqa: BLE001
                print(f"[scenario_manager] agent watchdog stop failed: {exc}", flush=True)

        self.compute_duration_time()

        if self.get_running_status():
            if self.scenario is not None:
                try:
                    self.scenario.terminate()
                except Exception as exc:  # noqa: BLE001
                    print(f"[scenario_manager] scenario.terminate failed: {exc}", flush=True)

            if self._agent_wrapper is not None:
                try:
                    # cleanup() ticks the world; after Ctrl+C that tick can hang — skip it.
                    if user_interrupted:
                        for sensor in list(getattr(self._agent_wrapper, "_sensors_list", []) or []):
                            if sensor is None:
                                continue
                            try:
                                sensor.stop()
                            except Exception:  # noqa: BLE001
                                pass
                            try:
                                sensor.destroy()
                            except Exception:  # noqa: BLE001
                                pass
                        self._agent_wrapper._sensors_list = []
                    else:
                        self._agent_wrapper.cleanup()
                except Exception as exc:  # noqa: BLE001
                    print(f"[scenario_manager] agent cleanup failed: {exc}", flush=True)
                self._agent_wrapper = None

            if not user_interrupted:
                try:
                    self.analyze_scenario()
                except Exception as exc:  # noqa: BLE001
                    print(f"[scenario_manager] analyze_scenario failed: {exc}", flush=True)

        if self._scenario_thread is not None:
            self._scenario_thread.join(timeout=2.0)
            if self._scenario_thread.is_alive():
                print(
                    "[scenario_manager] scenario thread still alive after join timeout; continuing",
                    flush=True,
                )
            self._scenario_thread = None
        self._user_interrupted = False

    def compute_duration_time(self):
        """
        Computes system and game duration times
        """
        self.end_system_time = time.time()
        self.end_game_time = GameTime.get_time()

        self.scenario_duration_system = self.end_system_time - self.start_system_time
        self.scenario_duration_game = self.end_game_time - self.start_game_time

    def analyze_scenario(self):
        """
        Analyzes and prints the results of the route
        """
        ResultOutputProvider(self)
