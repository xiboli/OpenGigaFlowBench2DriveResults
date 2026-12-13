"""Keep terminal interrupts and the map-load deadline independent of CARLA RPCs."""
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

ABORT_WINDOW_SECONDS = 1.5
CHECK_INTERVAL_SECONDS = 0.2
DEFAULT_LOAD_TIMEOUT_SECONDS = 90
STOP_TIMEOUT_SECONDS = 2


def main():
    loading = Path(os.environ["CARLA_WORLD_LOADING_FILE"])
    timeout_seconds = float(os.environ.get("B2D_LOAD_TIMEOUT_S", DEFAULT_LOAD_TIMEOUT_SECONDS))
    if not math.isfinite(timeout_seconds) or timeout_seconds <= 0:
        raise SystemExit("B2D_LOAD_TIMEOUT_S must be finite and positive")

    last_interrupt = -math.inf
    load_started = None

    def interrupt(signum, frame):
        nonlocal last_interrupt
        now = time.monotonic()
        if signum == signal.SIGTERM or loading.exists() or now - last_interrupt < ABORT_WINDOW_SECONDS:
            raise SystemExit(128 + signum)
        last_interrupt = now
        os.kill(evaluator.pid, signal.SIGINT)

    def check_loading(signum, frame):
        nonlocal load_started
        if not loading.exists():
            load_started = None
        elif load_started is None:
            load_started = time.monotonic()
        elif time.monotonic() - load_started >= timeout_seconds:
            raise SystemExit(124)

    # A blocked native load_world() may not run Python signal handlers until RPC timeout.
    evaluator = subprocess.Popen(sys.argv[1:], start_new_session=True)
    try:
        signal.signal(signal.SIGINT, interrupt)
        signal.signal(signal.SIGTERM, interrupt)
        signal.signal(signal.SIGALRM, check_loading)
        signal.setitimer(signal.ITIMER_REAL, CHECK_INTERVAL_SECONDS, CHECK_INTERVAL_SECONDS)
        return evaluator.wait()
    except SystemExit as exc:
        reason = "world load timed out" if exc.code == 124 else "interrupted"
        print(f"[b2d] {reason}, stopping evaluator. Checkpoint: {os.environ['B2D_CHECKPOINT']}", flush=True)
        raise
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        if evaluator.poll() is None:
            evaluator.terminate()
            try:
                evaluator.wait(timeout=STOP_TIMEOUT_SECONDS)
            except subprocess.TimeoutExpired:
                evaluator.kill()
                evaluator.wait()


if __name__ == "__main__":
    sys.exit(main())
