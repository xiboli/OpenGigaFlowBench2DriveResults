#!/usr/bin/env bash
# Run one Bench2Drive Dev10 route with the OpenGigaFlow MAP agent.
# Default route 25381 (Town05): shadow town bins ship for Town01-07/10HD only.
#
# Defaults: CARLA UE4 window + official manual_control (chase view; P = agent/keyboard).
# VISUAL=1 also sets DEBUG=1 (route waypoints + scenario trigger markers in UE4).
#   bash scripts/run_bench2drive_dev10_one.sh
#   ROUTES=/path/bench2driveSelected.xml ROUTES_SUBSET=auto bash scripts/run_bench2drive_dev10_one.sh
#   DEBUG=0 bash scripts/run_bench2drive_dev10_one.sh   # no debug overlays
#   VISUAL=0 MANUAL_CONTROL=0 bash scripts/run_bench2drive_dev10_one.sh  # headless
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck disable=SC1091
source "${ROOT}/scripts/env_bench2drive.sh"

ROUTES_SUBSET="${ROUTES_SUBSET:-25381}"
PORT="${PORT:-22000}"
TM_PORT="${TM_PORT:-28000}"
GPU_RANK="${GPU_RANK:-0}"
CKPT="${CKPT:-${ROOT}/weights/opengigaflow_v_1_0_0_seed_1000/final_model.pt}"
ROUTES="${ROUTES:-${B2D_ROOT}/leaderboard/data/drivetransformer_bench2drive_dev10.xml}"
AGENT="${AGENT:-${ROOT}/opengigaflow/ocean/cosim/carla/bench2drive_agent.py}"
TOWN_BIN_DIR="${COSIM_TOWN_BIN_DIR:-${ROOT}/opengigaflow/resources/carla}"

# ROUTES_SUBSET=auto → keep only routes whose town has opendrive__<Town>.bin (ShadowEgo).
if [ "${ROUTES_SUBSET}" = "auto" ]; then
  ROUTES_SUBSET="$("${PY}" - "${ROUTES}" "${TOWN_BIN_DIR}" <<'PY'
import sys, xml.etree.ElementTree as ET
from pathlib import Path
routes_xml, bin_dir = sys.argv[1], Path(sys.argv[2])
have = {p.stem.replace("opendrive__", "") for p in bin_dir.glob("opendrive__*.bin")}
keep, skip = [], []
for route in ET.parse(routes_xml).getroot().iter("route"):
    rid, town = route.get("id"), route.get("town")
    if not rid or not town:
        continue
    (keep if town in have else skip).append((rid, town))
print(f"shadow bins: {sorted(have)}", file=sys.stderr)
print(f"keep {len(keep)} / skip {len(skip)}", file=sys.stderr)
for rid, town in skip[:12]:
    print(f"  skip {rid} {town}", file=sys.stderr)
if len(skip) > 12:
    print(f"  ... +{len(skip)-12} more", file=sys.stderr)
if not keep:
    raise SystemExit("no routes left after shadow-town filter")
print(",".join(rid for rid, _ in keep))
PY
)"
fi

STAMP="$(date +%Y%m%d_%H%M%S)"
ROUTES_TAG="$(basename "${ROUTES}" .xml)"
SUBSET_TAG="${ROUTES_SUBSET}"
if [ "${#SUBSET_TAG}" -gt 48 ]; then SUBSET_TAG="auto${STAMP: -6}"; fi
OUT_DIR="${OUT_DIR:-${ROOT}/weights/opengigaflow_v_1_0_0_seed_1000/eval/b2d_${ROUTES_TAG}_${SUBSET_TAG}_${STAMP}}"
mkdir -p "${OUT_DIR}"
CHECKPOINT_ENDPOINT="${OUT_DIR}/result.json"
export SAVE_PATH="${OUT_DIR}/dumps"
export B2D_CHECKPOINT="${CHECKPOINT_ENDPOINT}"
export CARLA_WORLD_LOADING_FILE="${OUT_DIR}/world_loading.flag"
mkdir -p "${SAVE_PATH}"
rm -f "${CARLA_WORLD_LOADING_FILE}" "${CARLA_WORLD_LOADING_FILE}.paused"

VISUAL="${VISUAL:-1}"
MANUAL_CONTROL="${MANUAL_CONTROL:-1}"
# debug>=1: draw full route + scenario trigger markers in the CarlaUE4 window (world.debug).
# Not visible in the pygame manual_control camera — watch the UE4 / spectator view.
DEBUG="${DEBUG:-}"
if [ -z "${DEBUG}" ]; then
  if [ "${VISUAL}" = "1" ]; then DEBUG=1; else DEBUG=0; fi
fi
[ "${VISUAL}" = "1" ] && export CARLA_VISUAL=1 || export CARLA_VISUAL=0

# Session X11 (gdm) — required for a visible CarlaUE4 window.
export DISPLAY="${DISPLAY:-:1}"
if [ -z "${XAUTHORITY:-}" ]; then
  if [ -f /run/user/"$(id -u)"/gdm/Xauthority ]; then
    export XAUTHORITY=/run/user/"$(id -u)"/gdm/Xauthority
  elif [ -f "${HOME}/.Xauthority" ]; then
    export XAUTHORITY="${HOME}/.Xauthority"
  fi
fi

if [[ -z "${COSIM_DEVICE:-}" ]]; then
  if "${PY}" -c 'import torch; raise SystemExit(0 if torch.cuda.is_available() else 1)' 2>/dev/null; then
    export COSIM_DEVICE=cuda
  else
    export COSIM_DEVICE=cpu
  fi
fi

export B2D_MAX_TICKS="${B2D_MAX_TICKS:-20000}"
export B2D_BOOTSTRAP_S="${B2D_BOOTSTRAP_S:-8}"

if [ "${VISUAL}" = "1" ] && [ -z "${DISPLAY:-}" ]; then
  echo "WARNING: VISUAL=1 but DISPLAY is empty; UE4 window may not appear." >&2
fi

echo "ROUTES=${ROUTES}"
echo "ROUTES_SUBSET=${ROUTES_SUBSET}"
echo "PORT=${PORT} TM_PORT=${TM_PORT} GPU_RANK=${GPU_RANK}"
echo "CKPT=${CKPT}"
echo "OUT_DIR=${OUT_DIR}"
echo "COSIM_DEVICE=${COSIM_DEVICE} CARLA_VISUAL=${CARLA_VISUAL} MANUAL_CONTROL=${MANUAL_CONTROL} DEBUG=${DEBUG}"
echo "DISPLAY=${DISPLAY:-<unset>} XAUTHORITY=${XAUTHORITY:-<unset>}"

EVAL_LOG="${OUT_DIR}/evaluator.log"
MC_LOG="${OUT_DIR}/manual_control.log"
CARLA_LOG="${OUT_DIR}/carla_server.log"
MC_PID=""
CARLA_PID=""

cleanup() {
  if [ -n "${MC_PID}" ]; then
    kill -KILL "${MC_PID}" 2>/dev/null || true
    wait "${MC_PID}" 2>/dev/null || true
    rm -f "${MANUAL_CONTROL_READY_FILE}"
  fi
  if [ -n "${CARLA_PID}" ]; then
    kill -KILL -- "-${CARLA_PID}" 2>/dev/null || true
    wait "${CARLA_PID}" 2>/dev/null || true
  fi
  rm -f "${CARLA_WORLD_LOADING_FILE}" "${CARLA_WORLD_LOADING_FILE}.paused"
}
trap cleanup EXIT
trap 'exit 130' INT

# UE4 installs its own SIGINT handler. A terminal Ctrl+C must never reach its process group.
start_carla() {
  export CARLA_EXTERNAL=1
  local render_flags=()
  if [ "${VISUAL}" != "1" ]; then render_flags+=(-RenderOffScreen); fi
  setsid "${CARLA_ROOT}/CarlaUE4.sh" "${render_flags[@]}" -nosound -carla-rpc-port="${PORT}" -graphicsadapter="${GPU_RANK}" \
    >"${CARLA_LOG}" 2>&1 &
  CARLA_PID=$!
  echo "carla server pid ${CARLA_PID} (log ${CARLA_LOG})"
  CARLA_UP=0
  for _ in $(seq 1 90); do
    # Prefer RPC readiness over PID liveness (UE4 re-execs / forks).
    if "${PY}" -c "
import carla, sys
try:
    c = carla.Client('127.0.0.1', int('${PORT}')); c.set_timeout(2.0); c.get_world()
except Exception:
    sys.exit(1)
" 2>/dev/null; then
      echo "CARLA RPC up on ${PORT}"
      CARLA_UP=1
      break
    fi
    # Only abort early if neither the launcher nor a Shipping binary remains.
    if ! kill -0 "${CARLA_PID}" 2>/dev/null \
       && ! pgrep -f "CarlaUE4-Linux-Shipping.*carla-rpc-port=${PORT}" >/dev/null 2>&1; then
      echo "CARLA died while starting; see ${CARLA_LOG}" >&2
      tail -n 80 "${CARLA_LOG}" >&2 || true
      exit 1
    fi
    sleep 2
  done
  if [ "${CARLA_UP}" != "1" ]; then
    echo "timed out waiting for CARLA on ${PORT}; see ${CARLA_LOG}" >&2
    tail -n 80 "${CARLA_LOG}" >&2 || true
    exit 1
  fi
}
start_carla

if [ "${MANUAL_CONTROL}" = "1" ]; then
  export MANUAL_CONTROL_READY_FILE="${OUT_DIR}/manual_control.ready"
  rm -f "${MANUAL_CONTROL_READY_FILE}"
  set +e
  setsid "${PY}" -u "${ROOT}/scripts/carla_manual_control_hero.py" \
    --port "${PORT}" --timeout 600 \
    >"${MC_LOG}" 2>&1 &
  MC_PID=$!
  set -e
  echo "manual_control_hero pid ${MC_PID} (log ${MC_LOG}) — chase view; P=agent/keyboard"
  echo "MANUAL_CONTROL_READY_FILE=${MANUAL_CONTROL_READY_FILE}"
else
  unset MANUAL_CONTROL_READY_FILE || true
fi

cd "${B2D_ROOT}"
echo "evaluator log -> ${EVAL_LOG} (also mirrored here)"
echo "Ctrl+C while driving = skip route. During map load or twice within 1.5s = abort."
set +e
# Only the supervisor handles terminal SIGINT. Keep tee alive while results are written.
trap '' INT
"${PY}" -u "${ROOT}/scripts/b2d_supervisor.py" "${PY}" -u "${LEADERBOARD_ROOT}/leaderboard/leaderboard_evaluator.py" \
  --routes="${ROUTES}" \
  --routes-subset="${ROUTES_SUBSET}" \
  --repetitions=1 \
  --track=MAP \
  --checkpoint="${CHECKPOINT_ENDPOINT}" \
  --agent="${AGENT}" \
  --agent-config="${CKPT}" \
  --debug="${DEBUG}" \
  --resume="${RESUME:-False}" \
  --port="${PORT}" \
  --traffic-manager-port="${TM_PORT}" \
  --gpu-rank="${GPU_RANK}" \
  --timeout=600.0 \
  2>&1 | (trap '' INT; tee "${EVAL_LOG}")
EVAL_RC=${PIPESTATUS[0]}
set -e
echo "evaluator exit ${EVAL_RC}"
exit "${EVAL_RC}"
