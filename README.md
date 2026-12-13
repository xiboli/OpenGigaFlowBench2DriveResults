# OpenGigaFlow on 11 selected Bench2Drive routes

**13 December 2026 · CARLA 0.9.15 · MAP track · Local evaluation**

[OpenGigaFlow](https://github.com/OpenGigaflow/OpenGigaflow) completed **10 of 11 routes** across six towns. The mean driving score was **92.91/100**, including the interrupted route. The evaluator recorded all 11 results and marked the global outcome `Failed`.

This exploratory run covers 11 of the 38 routes in `bench2driveSelected.xml`. The launcher selected routes with locally available town maps and excluded 27 others. The sample is too small and selective for comparisons with full Bench2Drive leaderboard runs.

## What happened on route 24795

The vehicle hit a traffic warning prop in Town04. The operator then interrupted the route at 33.88% completion. Its penalty factor of 0.65 reduced the driving score to 22.022. The next map load stalled. After a fix to isolate CARLA from terminal interrupts and detach camera and sensor streams before changing maps, the evaluation resumed at route 25955. All four earlier records were preserved. The remaining seven routes completed.

## Results in run order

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

## Run details

- One repetition per route, 20 Hz simulation, checkpoint `opengigaflow_v_1_0_0_seed_1000/final_model.pt`.
- The local MAP agent used a launch assist. Its default settings apply 0.35 throttle below 3 m/s during the first eight seconds of driving while retaining policy steering.
- Both the OpenGigaFlow integration and Bench2Drive evaluator included local changes. Their base commits were `17ce7c2` and `21d85ee`, respectively. Reproducing the run requires those modifications and the same route selection.
- The accompanying [`result.json`](result.json) contains the evaluator output. See `_checkpoint.records` for individual events and `_checkpoint.global_record` for the aggregate scores and exception.

<details>
<summary>Input fingerprints (SHA-256)</summary>

| Input | SHA-256 |
|---|---|
| Route XML | `a119ab93fb0349f46d9fa7bcd67aa8c5ce4d611457de22ad2f414e3799c6956c` |
| Model checkpoint | `b2357b1aa1b35d3e6ffdc35f9ebfc42e92240eba750a07f096083c2c4ccdacd5` |

</details>
