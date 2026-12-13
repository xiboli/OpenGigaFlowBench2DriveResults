#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export ROUTES="${ROUTES:-$ROOT/routes11.xml}"
export ROUTES_SUBSET="${ROUTES_SUBSET:-auto}"
export CARLA_SPECTATOR_BEV="${CARLA_SPECTATOR_BEV:-1}"
export CKPT="${CKPT:-$ROOT/OpenGigaFlow/weights/opengigaflow_v_1_0_0_seed_1000/final_model.pt}"
export CARL_WORK_DIR="${CARL_WORK_DIR:-$ROOT/CaRL/CARLA}"
: "${CARLA_ROOT:?Set CARLA_ROOT to your CARLA 0.9.15 installation}"
for item in "$CARLA_ROOT/CarlaUE4.sh" "$CARL_WORK_DIR/team_code/reward/criteria/collision.py" "$CKPT" "$ROUTES"; do
  if [[ ! -f "$item" ]]; then echo "Missing $item. See README.md for setup." >&2; exit 1; fi
done
exec bash "$ROOT/OpenGigaFlow/scripts/run_bench2drive_dev10_one.sh"
