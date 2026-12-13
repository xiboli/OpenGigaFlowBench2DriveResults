#!/usr/bin/env python3
"""Exercise terminal Ctrl+C across the Town04 → Town05 transition with a real UI."""
from __future__ import annotations

import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SELECTED = ROOT.parent / "Bench2Drive/leaderboard/data/bench2drive220.xml"
POLL_SECONDS = 0.25
TEST_TIMEOUT_SECONDS = 180
DRIVE_SECONDS = 6
SHUTDOWN_SECONDS = 10


def main() -> int:
    output = Path(tempfile.mkdtemp(prefix="b2d_ctrlc_"))
    env = dict(
        os.environ, ROUTES=str(SELECTED), ROUTES_SUBSET="24795,25955",
        OUT_DIR=str(output), PORT="22150", TM_PORT="28150", CLEAN_STALE="0",
        VISUAL="1", MANUAL_CONTROL="1", CARLA_SPECTATOR_BEV="1", DEBUG="1",
    )
    log = output / "run.log"
    print(f"[test] log {log}", flush=True)
    with log.open("w") as stream:
        runner = subprocess.Popen(
            ["bash", "scripts/run_bench2drive_dev10_one.sh"], cwd=ROOT, env=env,
            stdout=stream, stderr=subprocess.STDOUT, start_new_session=True,
        )
    interrupted = False
    try:
        for _ in range(int(TEST_TIMEOUT_SECONDS / POLL_SECONDS)):
            text = log.read_text(errors="replace")
            if runner.poll() is not None:
                break
            if not interrupted and "manual_control READY for hero_id=" in text:
                time.sleep(DRIVE_SECONDS)
                os.killpg(runner.pid, signal.SIGINT)
                interrupted = True
                print("[test] sent terminal SIGINT on 24795", flush=True)
            second = text.partition("Preparing RouteScenario_25955")[2]
            if interrupted and "manual_control READY for hero_id=" in second:
                assert "Failed - User interrupted" in text
                assert "client.load_world(Town05) done" in second
                print("[test] 25955 running with manual_control READY", flush=True)
                os.killpg(runner.pid, signal.SIGINT)
                runner.wait(timeout=SHUTDOWN_SECONDS)
                if runner.returncode == 0:
                    print("[test] PASS: both maps loaded and evaluator exited cleanly", flush=True)
                return runner.returncode
            time.sleep(POLL_SECONDS)
        print(log.read_text(errors="replace")[-2500:], flush=True)
        return 1
    finally:
        if runner.poll() is None:
            os.killpg(runner.pid, signal.SIGTERM)
            try:
                runner.wait(timeout=SHUTDOWN_SECONDS)
            except subprocess.TimeoutExpired:
                os.killpg(runner.pid, signal.SIGKILL)
                runner.wait()


if __name__ == "__main__":
    sys.exit(main())
