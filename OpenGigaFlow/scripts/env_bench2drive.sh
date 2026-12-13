#!/usr/bin/env bash
OGF_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export OGF_ROOT
export B2D_ROOT="${B2D_ROOT:-$OGF_ROOT/../Bench2Drive}"
export CARLA_ROOT="${CARLA_ROOT:?Set CARLA_ROOT to your CARLA 0.9.15 installation}"
export CARL_WORK_DIR="${CARL_WORK_DIR:-$OGF_ROOT/../CaRL/CARLA}"
export PY="${PY:-$(command -v python)}"

export SCENARIO_RUNNER_ROOT="${B2D_ROOT}/scenario_runner"
export LEADERBOARD_ROOT="${B2D_ROOT}/leaderboard"
# CarlaUE4 spectator owner (mutually exclusive):
#   0 = chase cam from manual_control_hero (default)
#   1 = Bench2Drive stock BEV each tick (manual_control will not touch spectator)
export CARLA_SPECTATOR_BEV="${CARLA_SPECTATOR_BEV:-0}"

# Prefer Bench2Drive leaderboard/scenario_runner; keep OGF + CARLA client + CaRL team_code (reward.criteria).
unset PYTHONPATH
export PYTHONNOUSERSITE=1
export PYTHONPATH="${OGF_ROOT}:${LEADERBOARD_ROOT}:${SCENARIO_RUNNER_ROOT}:${CARL_WORK_DIR}/team_code:${CARLA_ROOT}/PythonAPI/carla"
export PATH="$(dirname "$PY"):$PATH"

echo "OGF_ROOT=$OGF_ROOT"
echo "B2D_ROOT=$B2D_ROOT"
echo "CARLA_ROOT=$CARLA_ROOT"
echo "PY=$PY ($($PY -V 2>&1))"
