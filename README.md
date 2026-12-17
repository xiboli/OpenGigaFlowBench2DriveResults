# OpenGigaFlow on Bench2Drive

*Co-created with Cursor and ChatGPT 6.3 Astra.*

## 220-route evaluation

OpenGigaFlow completed **183 of 220 routes** across 12 towns in CARLA 0.9.15 on the MAP track. The mean driving score was **84.09/100** and mean route completion was **91.19%**. These figures include 30 manual interruptions and seven other failed routes.

[Results by town and route](results/bench2drive220/README.md) · [Sanitized results JSON](results/bench2drive220/result.json)

## Earlier evaluation on 11 selected routes

The bundled launcher, source snapshots and root-level `result.json` cover this earlier run.

**13 December 2026 · CARLA 0.9.15 · MAP track · Local evaluation**

[OpenGigaFlow](https://github.com/OpenGigaflow/OpenGigaflow) completed **10 of 11 routes** across six towns. The mean driving score was **92.91/100**, including the interrupted route. The evaluator recorded all 11 results and marked the global outcome `Failed`.

This exploratory run covers 11 of the 38 routes in `bench2driveSelected.xml`. The launcher selected routes with locally available town maps and excluded 27 others. The sample is too small and selective for comparisons with full Bench2Drive leaderboard runs.

## Driving demo

[![CARLA aerial view and chase camera in Town05](docs/bench2drive-preview.jpg)](https://xiboli.github.io/OpenGigaFlowBench2DriveResults/)

[**Watch the demo** · 5 min 43 s · MP4](https://xiboli.github.io/OpenGigaFlowBench2DriveResults/)

The left panel shows the route from above. The right panel follows the agent through traffic. This recording comes from a separate evaluation session. The scores below come from [result.json](result.json).

## Run the 11-route evaluation

The [launcher](run.sh) uses the bundled [OpenGigaFlow agent](OpenGigaFlow/opengigaflow/ocean/cosim/carla/bench2drive_agent.py), [Bench2Drive evaluator](Bench2Drive/leaderboard/leaderboard/leaderboard_evaluator.py) and [11 routes](routes11.xml). The route definitions match the selected XML after whitespace normalization and follow the order in [result.json](result.json). A new run drives all 11 routes unless you interrupt it. The published score includes a manual interruption on route 24795.

### 1. Set up the environment

Use Linux with a CARLA-compatible GPU, a graphical session for the default visual mode, Python 3.10 with development headers and venv, GCC/G++, Git and curl. Extract the [CARLA 0.9.15 Linux distribution](https://github.com/carla-simulator/carla/releases/tag/0.9.15) and set `CARLA_ROOT` to the absolute directory containing `CarlaUE4.sh` and `PythonAPI`. Run the following commands in Bash.

```bash
git clone https://github.com/xiboli/OpenGigaFlowBench2DriveResults.git
cd OpenGigaFlowBench2DriveResults
export CARLA_ROOT=/absolute/path/to/CARLA_0.9.15
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install 'torch>=2.5,<2.12'
python -m pip install -r requirements-eval.txt
(cd OpenGigaFlow && NO_TRAIN=1 python setup.py build_ext --inplace --force)
```

Choose a PyTorch wheel compatible with your GPU driver. The recorded run used a CUDA 12.9 nightly build of PyTorch 2.11. The inference build compiles the C simulator and skips the training extension.

### 2. Fetch the external inputs

CaRL supplies the telemetry criteria. The commands below fetch the seed-1000 policy and check its SHA-256 before use. Run them from the repository root.

```bash
git clone https://github.com/autonomousvision/CaRL.git CaRL
git -C CaRL checkout --detach 2677d1477193ecb5eb41ad8d7e4eda78057fd8a9
model=weights/opengigaflow_v_1_0_0_seed_1000/final_model.pt
curl -fL "https://raw.githubusercontent.com/OpenGigaflow/OpenGigaflow/17ce7c294e0a365999bafd0539b96c1116693b57/$model" -o "OpenGigaFlow/$model"
echo "b2357b1aa1b35d3e6ffdc35f9ebfc42e92240eba750a07f096083c2c4ccdacd5  OpenGigaFlow/$model" | sha256sum -c -
```

Continue only if the check prints `OK`. If you already have the inputs, export `CARL_WORK_DIR` pointing to the absolute path of `CaRL/CARLA` and `CKPT` pointing to the trusted checkpoint with its matching `config.yaml` alongside it.

### 3. Start CARLA and the agent

The launcher starts its own server. Leave ports 22000–22002 and 28000 free or override `PORT` and `TM_PORT`. In each new shell, activate the virtual environment and set `CARLA_ROOT` again.

```bash
# Check one route in Town05
ROUTES_SUBSET=25955 bash run.sh

# Evaluate all 11 routes in order
OUT_DIR="$PWD/runs/$(date +%Y%m%d_%H%M%S)" bash run.sh
```

The terminal prints the output directory. Inspect `result.json` for scores, `evaluator.log` for route progress and `manual_control.log` for camera readiness. The root report and result file remain unchanged.

- **Controls** — Press Ctrl+C once while driving to skip the current route. Press twice within 1.5 seconds or once during map loading to stop the evaluation. The map-load timeout defaults to 90 seconds (`B2D_LOAD_TIMEOUT_S`).
- **Resume** — Use the same XML, route selection and absolute output directory, for example `RESUME=True OUT_DIR="$PWD/runs/20261213_170000" bash run.sh`. Back up that directory first because the launcher rewrites its logs. A route marked as user-interrupted counts as processed.
- **Offscreen** — Run `VISUAL=0 MANUAL_CONTROL=0 bash run.sh` to disable both windows. CARLA still needs rendering support. Camera startup timing differs from the original visual run.
- **Regression check** — From the root, run `python OpenGigaFlow/scripts/test_b2d_ctrl_c_skip.py` with ports 22150–22152 and 28150 free. It interrupts 24795 and checks camera readiness on 25955.

### Source snapshots

[OpenGigaFlow](https://github.com/OpenGigaflow/OpenGigaflow/tree/17ce7c294e0a365999bafd0539b96c1116693b57) includes the local MAP adapter, shadow dynamics changes, launch scripts and eight original CARLA maps. [Bench2Drive](https://github.com/Thinklab-SJTU/Bench2Drive/tree/21d85eebcc219e058eaed02c95ce9d694b4a9175) includes local evaluator, scenario management and parser changes. The portable launcher resolves paths relative to this checkout and avoids killing other CARLA sessions. The snapshot omits training map packs, large example assets, logs and model binaries.

See the [OpenGigaFlow license](OpenGigaFlow/LICENSE), [Bench2Drive license](Bench2Drive/LICENSE), [leaderboard license](Bench2Drive/leaderboard/LICENSE) and [scenario runner license](Bench2Drive/scenario_runner/LICENSE).

## What happened on route 24795

The vehicle hit a traffic warning prop in Town04. The operator then interrupted the route at 33.88% completion. Its penalty factor of 0.65 reduced the driving score to 22.022. The next map load stalled. After a fix to isolate CARLA from terminal interrupts and detach camera and sensor streams before changing maps, the evaluation resumed at route 25955. All four earlier records were preserved. The remaining seven routes completed.

## Results for the 11 selected routes

| Route | Town | Scenario | Outcome | Completion (%) | Penalty factor | Driving score | Min. speed events |
|---|---|---|---|---:|---:|---:|---:|
| 24240 | Town10HD | Accident | Completed | 100.00 | 1.00 | 100.000 | 19 |
| 25857 | Town05 | AccidentTwoWays | Completed | 100.00 | 1.00 | 100.000 | 18 |
| 27494 | Town04 | BlockedIntersection | Completed | 100.00 | 1.00 | 100.000 | 17 |
| 24795 | Town04 | ConstructionObstacle | Interrupted | 33.88 | 0.65 | 22.022 | 6 |
| 25955 | Town05 | HazardAtSideLaneTwoWays | Completed | 100.00 | 1.00 | 100.000 | 20 |
| 28087 | Town04 | NonSignalizedJunctionLeftTurnEnterFlow | Completed | 100.00 | 1.00 | 100.000 | 21 |
| 24757 | Town06 | ParkedObstacle | Completed | 100.00 | 1.00 | 100.000 | 20 |
| 27515 | Town03 | PedestrianCrossing | Completed | 100.00 | 1.00 | 100.000 | 18 |
| 26956 | Town05 | SignalizedJunctionRightTurn | Completed | 100.00 | 1.00 | 100.000 | 20 |
| 26396 | Town05 | StaticCutIn | Completed | 100.00 | 1.00 | 100.000 | 20 |
| 28035 | Town01 | T_Junction | Completed | 100.00 | 1.00 | 100.000 | 19 |

**How to read the scores.** Each driving score equals route completion multiplied by the penalty factor. The evaluator averaged the 11 route scores with equal weight. Mean route completion was **93.99%** and the mean penalty factor was **0.9682**.

All 11 routes recorded minimum-speed infractions, totaling 198 entries in the route records. The ten completed routes retained penalty factors of 1.00 despite these events. A score of 100 therefore does not imply that every driving criterion passed. The evaluator recorded one collision with a static object and no collisions with vehicles or pedestrians.

## Details of the 11-route run

- One repetition per route, 20 Hz simulation, checkpoint `opengigaflow_v_1_0_0_seed_1000/final_model.pt`.
- The local MAP agent used a launch assist. Its default settings apply 0.35 throttle below 3 m/s during the first eight seconds of driving while retaining policy steering.
- Both the OpenGigaFlow integration and Bench2Drive evaluator included local changes. Their base commits were `17ce7c2` and `21d85ee`, respectively. Both sets of changes are included here.
- The accompanying [`result.json`](result.json) contains the evaluator output. See `_checkpoint.records` for individual events and `_checkpoint.global_record` for the aggregate scores and exception.

<details>
<summary>Input fingerprints (SHA-256)</summary>

| Input | SHA-256 |
|---|---|
| Route XML | `a119ab93fb0349f46d9fa7bcd67aa8c5ce4d611457de22ad2f414e3799c6956c` |
| Model checkpoint | `b2357b1aa1b35d3e6ffdc35f9ebfc42e92240eba750a07f096083c2c4ccdacd5` |

</details>
