# OpenGigaFlow on Bench2Drive

**220 routes · 44 scenario types · 12 towns · CARLA 0.9.15 · MAP track**

> [!IMPORTANT]
> **⭐ OpenGigaFlow · Local evaluation**<br>
> **84.09 driving score** · **61.36% success rate** · **91.19% mean route completion**<br>
> This agent uses simulator ground truth. See the [comparison with other privileged methods](#privileged-methods).

[Five abilities](#five-abilities) · [Leaderboard](#leaderboard) · [Towns](#results-by-town) · [All routes](#individual-routes) · [Results JSON](result.json)

The evaluator saved one result per route in `bench2drive220.xml`. Of the 183 completed routes, **135 met the success criterion**. The other 48 completed with at least one counted infraction. The overall scores include all 30 manual interruptions and seven other failures.

## Five abilities

Each score is a percentage. The mean gives each of the five abilities equal weight. Both rows use the **same 220 route records**. The scorer version changes how Traffic Sign is counted.

| Model | Scorer | Merging | Overtaking | Emergency Brake | Give Way | Traffic Sign | Mean ↑ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **OpenGigaFlow** | v0.0.3 | 45.00 | 46.67 | 88.33 | 50.00 | 80.53 | **62.11** |
| **OpenGigaFlow** | v0.0.4 | 45.00 | 46.67 | 88.33 | 50.00 | 91.58 | **64.32** |

Emergency Brake was the strongest of the four abilities scored purely by route success, with **53/60** successes. Merging had the lowest rate at **36/80**, including 20 manual interruptions. Give Way covered only 10 routes.

| Ability | What the scenarios test | Routes | Interrupted | Scoring detail |
| --- | --- | ---: | ---: | --- |
| Merging | Entering traffic, lane changes, turns and highway exits | 80 | 20 | 36/80 successes |
| Overtaking | Passing parked vehicles, roadworks and other obstacles | 45 | 8 | 21/45 successes |
| Emergency Brake | Responding to sudden hazards, crossings and blocked intersections | 60 | 2 | 53/60 successes |
| Give Way | Yielding to emergency vehicles and traffic crossing into the lane | 10 | 0 | 5/10 successes |
| Traffic Sign | Observing traffic lights and stop signs at junctions | 95 | 10 | 66 route successes and 87 junction passes |

**Scoring rules.** The [Bench2Drive success criterion](https://github.com/Thinklab-SJTU/Bench2Drive/blob/2645714eb1f3a100217928dd113093cae0779f36/tools/merge_route_json.py) requires a `Completed` or `Perfect` status and no infractions except minimum-speed events. Some scenarios belong to multiple abilities, so their route counts overlap.

**Traffic Sign.** A junction pass requires progress beyond the first junction waypoint plus eight samples on the 1 m route trace, with neither a red-light nor a stop-sign infraction. We reconstructed the traces from the [route definitions](../../Bench2Drive/leaderboard/data/bench2drive220.xml) and CARLA 0.9.15 OpenDRIVE maps.

- [v0.0.3](https://github.com/Thinklab-SJTU/Bench2Drive/blob/2645714eb1f3a100217928dd113093cae0779f36/tools/ability_benchmark.py) counts route success and junction passage separately. Together they yield **153/190 checks**.
- [v0.0.4](https://github.com/Thinklab-SJTU/Bench2Drive/blob/55831bf43c8097404157753afb21990a192c7a6d/tools/ability_benchmark.py) credits each route at most once. The 66 successful routes and 21 additional junction passes yield **87/95 routes**.

### Scenario breakdown

Expand any ability for its individual scenario types. Each scenario type appears on five routes.

<details>
<summary><strong>Merging</strong> · 16 scenario types</summary>

| Scenario | Successes | Interrupted | Ability (%) ↑ |
| --- | ---: | ---: | ---: |
| `CrossingBicycleFlow` | 5/5 | 0 | 100.00 |
| `EnterActorFlow` | 2/5 | 2 | 40.00 |
| `HighwayCutIn` | 5/5 | 0 | 100.00 |
| `HighwayExit` | 2/5 | 2 | 40.00 |
| `InterurbanActorFlow` | 0/5 | 2 | 0.00 |
| `InterurbanAdvancedActorFlow` | 2/5 | 0 | 40.00 |
| `MergerIntoSlowTraffic` | 1/5 | 1 | 20.00 |
| `MergerIntoSlowTrafficV2` | 3/5 | 2 | 60.00 |
| `NonSignalizedJunctionLeftTurn` | 4/5 | 1 | 80.00 |
| `NonSignalizedJunctionLeftTurnEnterFlow` | 1/5 | 0 | 20.00 |
| `NonSignalizedJunctionRightTurn` | 1/5 | 3 | 20.00 |
| `ParkingExit` | 0/5 | 5 | 0.00 |
| `SequentialLaneChange` | 5/5 | 0 | 100.00 |
| `SignalizedJunctionLeftTurn` | 2/5 | 0 | 40.00 |
| `SignalizedJunctionLeftTurnEnterFlow` | 2/5 | 0 | 40.00 |
| `SignalizedJunctionRightTurn` | 1/5 | 2 | 20.00 |

</details>

<details>
<summary><strong>Overtaking</strong> · 9 scenario types</summary>

| Scenario | Successes | Interrupted | Ability (%) ↑ |
| --- | ---: | ---: | ---: |
| `Accident` | 5/5 | 0 | 100.00 |
| `AccidentTwoWays` | 0/5 | 0 | 0.00 |
| `ConstructionObstacle` | 0/5 | 3 | 0.00 |
| `ConstructionObstacleTwoWays` | 0/5 | 5 | 0.00 |
| `HazardAtSideLane` | 4/5 | 0 | 80.00 |
| `HazardAtSideLaneTwoWays` | 3/5 | 0 | 60.00 |
| `ParkedObstacle` | 3/5 | 0 | 60.00 |
| `ParkedObstacleTwoWays` | 3/5 | 0 | 60.00 |
| `VehicleOpensDoorTwoWays` | 3/5 | 0 | 60.00 |

</details>

<details>
<summary><strong>Emergency Brake</strong> · 12 scenario types</summary>

| Scenario | Successes | Interrupted | Ability (%) ↑ |
| --- | ---: | ---: | ---: |
| `BlockedIntersection` | 5/5 | 0 | 100.00 |
| `ControlLoss` | 5/5 | 0 | 100.00 |
| `DynamicObjectCrossing` | 5/5 | 0 | 100.00 |
| `HardBreakRoute` | 4/5 | 0 | 80.00 |
| `OppositeVehicleRunningRedLight` | 3/5 | 2 | 60.00 |
| `OppositeVehicleTakingPriority` | 5/5 | 0 | 100.00 |
| `ParkingCrossingPedestrian` | 2/5 | 0 | 40.00 |
| `ParkingCutIn` | 5/5 | 0 | 100.00 |
| `PedestrianCrossing` | 5/5 | 0 | 100.00 |
| `StaticCutIn` | 4/5 | 0 | 80.00 |
| `VehicleTurningRoute` | 5/5 | 0 | 100.00 |
| `VehicleTurningRoutePedestrian` | 5/5 | 0 | 100.00 |

</details>

<details>
<summary><strong>Give Way</strong> · 2 scenario types</summary>

| Scenario | Successes | Interrupted | Ability (%) ↑ |
| --- | ---: | ---: | ---: |
| `InvadingTurn` | 5/5 | 0 | 100.00 |
| `YieldToEmergencyVehicle` | 0/5 | 0 | 0.00 |

</details>

<details>
<summary><strong>Traffic Sign</strong> · 19 scenario types</summary>

| Scenario | Route successes | Junction passes | v0.0.3 checks | v0.0.4 routes |
| --- | ---: | ---: | ---: | ---: |
| `BlockedIntersection` | 5/5 | 5/5 | 10/10 | 5/5 |
| `CrossingBicycleFlow` | 5/5 | 5/5 | 10/10 | 5/5 |
| `EnterActorFlow` | 2/5 | 4/5 | 6/10 | 4/5 |
| `NonSignalizedJunctionLeftTurn` | 4/5 | 4/5 | 8/10 | 4/5 |
| `NonSignalizedJunctionLeftTurnEnterFlow` | 1/5 | 5/5 | 6/10 | 5/5 |
| `NonSignalizedJunctionRightTurn` | 1/5 | 4/5 | 5/10 | 4/5 |
| `OppositeVehicleRunningRedLight` | 3/5 | 4/5 | 7/10 | 4/5 |
| `OppositeVehicleTakingPriority` | 5/5 | 5/5 | 10/10 | 5/5 |
| `PedestrianCrossing` | 5/5 | 5/5 | 10/10 | 5/5 |
| `SignalizedJunctionLeftTurn` | 2/5 | 5/5 | 7/10 | 5/5 |
| `SignalizedJunctionLeftTurnEnterFlow` | 2/5 | 5/5 | 7/10 | 5/5 |
| `SignalizedJunctionRightTurn` | 1/5 | 5/5 | 6/10 | 5/5 |
| `T_Junction` | 4/5 | 5/5 | 9/10 | 5/5 |
| `VanillaNonSignalizedTurn` | 5/5 | 5/5 | 10/10 | 5/5 |
| `VanillaNonSignalizedTurnEncounterStopsign` | 2/5 | 2/5 | 4/10 | 2/5 |
| `VanillaSignalizedTurnEncounterGreenLight` | 5/5 | 5/5 | 10/10 | 5/5 |
| `VanillaSignalizedTurnEncounterRedLight` | 4/5 | 4/5 | 8/10 | 4/5 |
| `VehicleTurningRoute` | 5/5 | 5/5 | 10/10 | 5/5 |
| `VehicleTurningRoutePedestrian` | 5/5 | 5/5 | 10/10 | 5/5 |

</details>

## Leaderboard

[autonomousvision/Bench2Drive-Leaderboard](https://github.com/autonomousvision/Bench2Drive-Leaderboard) · [11 December 2026 snapshot](https://github.com/autonomousvision/Bench2Drive-Leaderboard/blob/7a41bfb4a31a780e32555943d80366e2ca6f3e72/README.md)

The snapshot lists **114 methods** with self-reported Bench2Drive v0.0.3 results. We show them in descending driving score within the source's two groups. Each method links to its paper. Training data, expert policies and compute vary across methods. The source supplies overall scores only, so the five-ability breakdown above covers OpenGigaFlow alone.

**DS** is mean driving score. **SR** is the percentage of successful routes. Higher is better for both. A dash indicates missing information.

### Privileged methods

These methods receive ground-truth perception. The starred row adds our local MAP evaluation for comparison. It has no official leaderboard rank.

| Method | DS ↑ | SR (%) ↑ | Year | Venue |
| --- | ---: | ---: | ---: | --- |
| [PDM-Lite](https://arxiv.org/abs/2312.14150) | 97.02 | 92.27 | 2024 | ECCV |
| [LEAD](https://arxiv.org/abs/2512.20563) | 96.78 | 96.59 | 2026 | CVPR |
| [Think2Drive](https://arxiv.org/abs/2402.16720) | 91.85 | 85.41 | 2024 | ECCV |
| **⭐ OpenGigaFlow** | **84.09** | **61.36** | **2026** | **Local MAP run** |

### Other methods

| Method | DS ↑ | SR (%) ↑ | Year | Venue |
| --- | ---: | ---: | ---: | --- |
| [ActionTTT](https://arxiv.org/abs/2612.11112) | 97.07 | 89.60 | 2026 | — |
| [DRIFT](https://arxiv.org/abs/2611.24719) | 97.03 | 89.39 | 2026 | — |
| [TFv6+ScaleDrive](https://arxiv.org/abs/2611.02853) | 96.65 | 90.45 | 2026 | — |
| [BridgeDrive (LEAD)](https://arxiv.org/abs/2509.23589v4) | 96.34 | 89.25 | 2026 | ICLR |
| [TFv6](https://arxiv.org/abs/2512.20563) | 95.28 | 86.81 | 2026 | CVPR |
| [LinkVLA](https://arxiv.org/abs/2603.01441) | 91.01 | 74.55 | 2026 | — |
| [SteerVLA](https://arxiv.org/abs/2602.08440) | 91.00 | — | 2026 | — |
| [FIVE-VLA](https://arxiv.org/abs/2609.18623) | 90.95 | 77.27 | 2026 | — |
| [BLUE](https://arxiv.org/abs/2606.08684) | 90.58 | 76.18 | 2026 | EMNLP |
| [RoG-DAgger](https://arxiv.org/abs/2608.24525) | 90.34 | 73.51 | 2026 | — |
| [TakeVLA](https://arxiv.org/abs/2603.14972) | 89.72 | 73.73 | 2026 | — |
| [AutoMoT](https://arxiv.org/abs/2603.14851) | 89.42 | 74.09 | 2026 | ICML |
| [SparseDriveV2](https://arxiv.org/abs/2603.29163) | 89.15 | 70.00 | 2026 | — |
| [VLADriver-RAG](https://arxiv.org/abs/2605.08133) | 89.12 | 70.42 | 2026 | — |
| [AlignDrive](https://arxiv.org/abs/2601.01762) | 89.07 | 73.18 | 2026 | — |
| [PersonaDrive](https://arxiv.org/abs/2606.12616) | 88.95 | 72.29 | 2026 | — |
| [VECTOR-DRIVE](https://arxiv.org/abs/2605.08830) | 88.91 | 71.82 | 2026 | — |
| [GraphPilot](https://arxiv.org/abs/2511.11266) | 88.89 | 72.73 | 2025 | — |
| [DRiF](https://arxiv.org/abs/2609.10377) | 88.78 | 75.91 | 2026 | — |
| [KnowVal](https://arxiv.org/abs/2512.20299) | 88.42 | 69.03 | 2025 | — |
| [DynVLA](https://arxiv.org/abs/2603.11041) | 88.34 | 72.73 | 2026 | — |
| [RaWMPC](https://arxiv.org/abs/2602.23259) | 88.31 | 70.48 | 2026 | — |
| [MAPLE](https://arxiv.org/abs/2605.14201) | 88.30 | 70.50 | 2026 | — |
| [BevAD](https://arxiv.org/abs/2603.15185) | 88.11 | 72.73 | 2026 | CVPRF |
| [CriticVLA](https://arxiv.org/abs/2604.27366) | 88.02 | 73.33 | 2026 | — |
| [CaAD](https://arxiv.org/abs/2605.13646) | 87.53 | 71.81 | 2026 | — |
| [UniTeD](https://arxiv.org/abs/2606.25736) | 87.30 | 70.00 | 2026 | — |
| [LCS](https://arxiv.org/abs/2608.00237) | 87.18 | 71.16 | 2026 | — |
| [DiffRefiner](https://arxiv.org/abs/2511.17150) | 87.10 | 71.40 | 2025 | — |
| [BridgeDrive](https://arxiv.org/abs/2509.23589) | 86.87 | 72.27 | 2026 | ICLR |
| [HiP-AD](https://arxiv.org/abs/2503.08612) | 86.77 | 69.09 | 2025 | ICCV |
| [DeLL](https://arxiv.org/abs/2603.14354) | 86.66 | 68.63 | 2026 | — |
| [R2SE](https://arxiv.org/abs/2506.09800) | 86.28 | 69.54 | 2026 | PAMI |
| [SimLingo](https://arxiv.org/abs/2503.09594) | 85.07 | 67.27 | 2025 | CVPR |
| [TF++](https://arxiv.org/abs/2412.09602) | 84.21 | 67.27 | 2024 | — |
| [Crisp-Drive](https://arxiv.org/abs/2609.03225) | 84.12 | 63.21 | 2026 | — |
| [TFM+void](https://doi.org/10.5324/zpjv0r03) | 83.69 | 64.85 | 2025 | NIK |
| [DMW](https://arxiv.org/abs/2603.25740https://arxiv.org/abs/2603.25740) | 82.72 | 71.56 | 2026 | CVPR |
| [GeRo](https://arxiv.org/abs/2601.11475) | 81.90 | 60.10 | 2026 | — |
| [Cot4AD-CoT](https://arxiv.org/abs/2511.22532) | 81.22 | 55.78 | 2025 | — |
| [Orion-Lite](https://arxiv.org/abs/2604.08266) | 80.57 | 55.45 | 2026 | CVPRW |
| [DriveStack-VLA](https://arxiv.org/abs/2606.24051) | 79.49 | 56.36 | 2026 | — |
| [UniDrive-WM](https://arxiv.org/abs/2601.04453) | 79.22 | 56.36 | 2026 | — |
| [GaussianFusion](https://arxiv.org/abs/2506.00034) | 79.10 | 54.40 | 2025 | NeurIPS |
| [VLGA](https://arxiv.org/abs/2606.12396) | 79.08 | 52.73 | 2026 | — |
| [AutoVLA](https://arxiv.org/abs/2506.13757) | 78.84 | 57.73 | 2025 | NeurIPS |
| [MomADv2](https://arxiv.org/abs/2608.23405) | 78.82 | 46.50 | 2026 | — |
| [UniDriveVLA](https://arxiv.org/abs/2604.02190) | 78.73 | 51.82 | 2026 | — |
| [PerlAD](https://arxiv.org/abs/2603.14908) | 78.70 | 57.27 | 2026 | RA-L |
| [Expert-VADv2](https://arxiv.org/abs/2511.11740) | 78.18 | 58.34 | 2026 | AAAI |
| [PGS](https://openreview.net/forum?id=PZqII8EoFG&referrer=%5Bthe%20profile%20of%20Yi%20Huang%5D(%2Fprofile%3Fid%3D~Yi_Huang20)) | 78.08 | 48.64 | 2025 | NeurIPS |
| [MindDrive](https://arxiv.org/abs/2512.13636) | 78.04 | 55.09 | 2025 | CVPR |
| [SpaceDrive+](https://arxiv.org/abs/2512.10719) | 78.02 | 55.11 | 2025 | CVPR |
| [ORION](https://arxiv.org/abs/2503.19755) | 77.74 | 54.62 | 2025 | ICCV |
| [DiffusionDrive-temp](https://arxiv.org/abs/2411.15139) | 77.68 | 52.72 | 2025 | CVPR |
| [GuideFlow](https://arxiv.org/abs/2511.18729) | 75.21 | 51.36 | 2025 | — |
| [ETA](https://arxiv.org/abs/2506.07725) | 74.33 | 48.33 | 2025 | ICCV |
| [DriveMoE](https://arxiv.org/abs/2505.16278) | 74.22 | 48.64 | 2025 | — |
| [Hydra-NeXt](https://arxiv.org/abs/2503.12030) | 73.86 | 50.00 | 2025 | ICCV |
| [VL](https://arxiv.org/abs/2406.01544) | 73.29 | 65.44 | 2025 | ICRA |
| [TakeAD](https://arxiv.org/abs/2512.17370) | 71.39 | 40.83 | 2025 | RA-L |
| [ReCogDrive](https://arxiv.org/abs/2506.08052) | 71.36 | 45.45 | 2025 | — |
| [Raw2Drive](https://arxiv.org/abs/2505.16394) | 71.36 | 50.24 | 2025 | NeurIPS |
| [CRAFT](https://arxiv.org/abs/2605.04470) | 71.10 | 50.45 | 2026 | — |
| [SoAD](https://ieeexplore.ieee.org/abstract/document/11516327) | 70.47 | 41.36 | 2026 | SMC |
| [DIVER](https://arxiv.org/abs/2507.04049) | 68.90 | 36.75 | 2025 | — |
| [OAIAD](https://www.mdpi.com/2075-1702/13/10/965) | 68.73 | 48.86 | 2025 | Machines |
| [DiffAD](https://arxiv.org/abs/2503.12170) | 67.92 | 38.64 | 2025 | — |
| [Diffusion-Phy](https://www.sciencedirect.com/science/article/pii/S0031320326000245) | 67.49 | 36.51 | 2026 | PR |
| [SNG](https://zhihua-hua.github.io/NavigationDrive-web/static/NavigationDrive.pdf) | 67.17 | 35.90 | 2025 | — |
| [DriveMamba](https://arxiv.org/abs/2602.13301) | 66.82 | 37.73 | 2026 | ICLR |
| [SafeDrive](https://spa-junghokim.github.io/SafeDrive-Page/) | 66.77 | 42.40 | 2026 | CVPR |
| [CAPS](https://arxiv.org/abs/2503.01650) | 66.76 | 52.87 | 2025 | — |
| [RAP-ResNet](https://arxiv.org/abs/2510.04333) | 66.42 | 37.27 | 2026 | ICLR |
| [VDRive](https://arxiv.org/abs/2510.15446) | 66.25 | 50.51 | 2025 | — |
| [HiPro-AD](https://www.mdpi.com/1424-8220/26/1/185) | 65.48 | 37.31 | 2025 | Sensors |
| [MindDriver](https://arxiv.org/abs/2602.21952) | 65.48 | 39.55 | 2026 | — |
| [GEMINUS](https://arxiv.org/abs/2507.14456) | 65.39 | 37.73 | 2025 | — |
| [StuckSolver](https://arxiv.org/abs/2510.26023) | 65.23 | 36.32 | 2025 | — |
| [iPad](https://arxiv.org/abs/2505.15111) | 65.02 | 35.91 | 2025 | — |
| [Drive-JEPA](https://arxiv.org/abs/2601.22032) | 64.52 | 36.82 | 2026 | — |
| [DriveAdapter](https://arxiv.org/abs/2308.00398) | 64.22 | 33.08 | 2023 | ICCV |
| [VeteranAD](https://arxiv.org/abs/2508.11488) | 64.22 | 33.85 | 2025 | — |
| [ReasonPlan](https://arxiv.org/abs/2503.07656) | 64.01 | 34.55 | 2025 | CoRL |
| [DriveTransformer-L.](https://arxiv.org/abs/2503.07656) | 63.46 | 35.01 | 2025 | ICLR |
| [ThinkTwice](https://arxiv.org/abs/2305.06242) | 62.44 | 31.23 | 2022 | CVPR |
| [DriveDPO](https://arxiv.org/abs/2509.17940) | 62.02 | 30.62 | 2025 | NeurIPS |
| [WoTE](https://arxiv.org/abs/2504.01941) | 61.71 | 31.36 | 2025 | ICCV |
| [DrivoR](https://arxiv.org/abs/2601.05083) | 61.00 | 30.50 | 2026 | CVPR |
| [SeerDrive](https://arxiv.org/abs/2510.11092) | 58.32 | 30.17 | 2025 | NeurIPS |
| [SpaRC-AD](https://arxiv.org/abs/2508.10567) | 55.60 | 30.00 | 2025 | Workshop |
| [IRL-VLA-RL](https://openaccess.thecvf.com/content/CVPR2026F/papers/Jiang_IRL-VLA_Vision-Language-Action_Training_via_Reward_World_Model_CVPRF_2026_paper.pdf) | 55.36 | 28.24 | 2026 | CVPRF |
| [DiFSD](https://arxiv.org/abs/2409.09777) | 52.02 | 21.00 | 2024 | — |
| [X-Driver](https://arxiv.org/abs/2505.05098) | 51.70 | 18.10 | 2025 | — |
| [E³AD](https://arxiv.org/abs/2511.01334) | 50.07 | 20.12 | 2025 | NeurIPS |
| [BridgeAD](https://arxiv.org/abs/2503.14182) | 50.06 | 22.73 | 2025 | CVPR |
| [CausalVAD](https://arxiv.org/abs/2603.18561) | 49.83 | 19.42 | 2026 | CVPR |
| [AdaptiveAD](https://arxiv.org/abs/2511.13079) | 49.47 | 19.23 | 2025 | — |
| [CogAD](https://arxiv.org/abs/2505.21581) | 48.30 | 24.00 | 2025 | — |
| [MomAD](https://arxiv.org/abs/2503.03125) | 47.91 | 18.11 | 2025 | CVPR |
| [UniAD](https://arxiv.org/abs/2212.10156) | 45.81 | 16.36 | 2023 | CVPR |
| [FocalAD](https://arxiv.org/abs/2506.11419) | 45.77 | 17.30 | 2025 | — |
| [FUMP](https://arxiv.org/abs/2504.12667) | 45.67 | 16.36 | 2025 | — |
| [Dual-AEB](https://arxiv.org/abs/2410.08616) | 45.23 | 10.00 | 2025 | ICRA |
| [GenAD](https://arxiv.org/abs/2403.09630) | 44.81 | 15.90 | 2024 | ECCV |
| [SparseDrive](https://arxiv.org/abs/2405.19620) | 44.54 | 16.71 | 2025 | ICRA |
| [VAD](https://arxiv.org/abs/2303.12077) | 42.35 | 15.00 | 2023 | ICCV |
| [ReAL-AD](https://arxiv.org/abs/2507.12499) | 41.17 | 11.36 | 2025 | ICCV |
| [TCP](https://arxiv.org/abs/2206.08129) | 40.70 | 15.00 | 2022 | NeurIPS |
| [MemoryDrivoR](https://arxiv.org/abs/2608.31029) | 37.40 | 9.50 | 2026 | — |
| [AD-MLP](https://arxiv.org/abs/2305.10430) | 18.05 | 0.00 | 2023 | — |

## Route outcomes

| Metric | Mean across 220 routes |
| --- | ---: |
| Driving score | 84.085892 / 100 |
| Route completion | 91.189318% |
| Infraction penalty factor | 0.908819 |

| Outcome | Routes |
| --- | ---: |
| Completed | 183 |
| Manually interrupted | 30 |
| Agent blocked | 3 |
| Route deviation | 2 |
| Agent timed out | 2 |

The evaluator recorded `entry_status` as `Finished` and the global outcome as `Failed`. The first describes evaluation progress. The second reflects failed routes. A completed route can still incur penalties.

## Results by town

| Town | Routes | Completed | Interrupted | Other failures | Mean driving score | Mean completion |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Town01 | 4 | 4 | 0 | 0 | 100.00 | 100.00% |
| Town02 | 4 | 4 | 0 | 0 | 95.59 | 100.00% |
| Town03 | 11 | 8 | 3 | 0 | 86.61 | 89.86% |
| Town04 | 12 | 11 | 1 | 0 | 82.38 | 94.62% |
| Town05 | 9 | 6 | 2 | 1 | 72.13 | 77.78% |
| Town06 | 6 | 3 | 3 | 0 | 65.20 | 67.23% |
| Town07 | 5 | 5 | 0 | 0 | 94.00 | 100.00% |
| Town10HD | 4 | 3 | 0 | 1 | 95.35 | 99.06% |
| Town11 | 7 | 6 | 1 | 0 | 84.39 | 92.47% |
| Town12 | 104 | 87 | 14 | 3 | 84.70 | 92.33% |
| Town13 | 47 | 40 | 5 | 2 | 81.55 | 89.16% |
| Town15 | 7 | 6 | 1 | 0 | 93.05 | 99.63% |

Each route has equal weight in the overall mean. Towns have different numbers of routes.

## Reading the data

In [result.json](result.json), `_checkpoint.records` contains the route outcomes, scores and simulated events. Coordinates and actor IDs refer to the CARLA world. The evaluator's aggregate metrics and exceptions are in `_checkpoint.global_record`. This export retains simulated driving time and omits local save names and wall-clock durations.

## Individual routes

| Route | Town | Scenario | Outcome | Completion | Penalty factor | Driving score |
| ---: | --- | --- | --- | ---: | ---: | ---: |
| 1711 | Town12 | ParkingCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 1773 | Town12 | ParkedObstacle | Completed | 100.00% | 0.9849 | 98.49 |
| 1790 | Town12 | HazardAtSideLane | Completed | 100.00% | 1.0000 | 100.00 |
| 1792 | Town12 | HazardAtSideLane | Completed | 100.00% | 1.0000 | 100.00 |
| 1825 | Town12 | ConstructionObstacleTwoWays | User interrupted | 33.37% | 0.6500 | 21.69 |
| 1833 | Town12 | ConstructionObstacleTwoWays | User interrupted | 37.65% | 0.6500 | 24.47 |
| 1852 | Town12 | AccidentTwoWays | Completed | 100.00% | 0.7000 | 70.00 |
| 1956 | Town12 | ParkingExit | User interrupted | 3.09% | 0.6000 | 1.85 |
| 2050 | Town12 | SignalizedJunctionRightTurn | Completed | 100.00% | 0.6000 | 60.00 |
| 2082 | Town12 | OppositeVehicleRunningRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 2084 | Town12 | NonSignalizedJunctionLeftTurn | User interrupted | 42.61% | 1.0000 | 42.61 |
| 2086 | Town12 | NonSignalizedJunctionLeftTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2091 | Town12 | NonSignalizedJunctionLeftTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2115 | Town12 | NonSignalizedJunctionRightTurn | User interrupted | 47.02% | 0.6000 | 28.21 |
| 2127 | Town12 | OppositeVehicleTakingPriority | Completed | 100.00% | 1.0000 | 100.00 |
| 2129 | Town12 | OppositeVehicleTakingPriority | Completed | 100.00% | 1.0000 | 100.00 |
| 2143 | Town12 | OppositeVehicleTakingPriority | Completed | 100.00% | 1.0000 | 100.00 |
| 2144 | Town12 | VehicleTurningRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 2164 | Town12 | VehicleTurningRoutePedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 2201 | Town12 | EnterActorFlow | User interrupted | 61.30% | 0.6000 | 36.78 |
| 2204 | Town12 | BlockedIntersection | Completed | 100.00% | 1.0000 | 100.00 |
| 2215 | Town12 | BlockedIntersection | Completed | 100.00% | 1.0000 | 100.00 |
| 2273 | Town12 | MergerIntoSlowTraffic | Completed | 100.00% | 1.0000 | 100.00 |
| 2283 | Town12 | MergerIntoSlowTraffic | Completed | 100.00% | 1.0000 | 100.00 |
| 2286 | Town12 | HighwayCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 2373 | Town12 | VanillaSignalizedTurnEncounterRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 2390 | Town12 | VanillaNonSignalizedTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2397 | Town12 | VanillaNonSignalizedTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2403 | Town12 | VanillaNonSignalizedTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2416 | Town12 | VanillaNonSignalizedTurnEncounterStopsign | Completed | 100.00% | 0.8000 | 80.00 |
| 2509 | Town12 | ConstructionObstacle | Completed | 100.00% | 0.1071 | 10.71 |
| 2513 | Town12 | ConstructionObstacle | User interrupted | 37.91% | 0.6500 | 24.64 |
| 2534 | Town12 | Accident | Completed | 100.00% | 1.0000 | 100.00 |
| 2539 | Town12 | Accident | Completed | 100.00% | 1.0000 | 100.00 |
| 2554 | Town12 | ParkedObstacle | Completed | 100.00% | 1.0000 | 100.00 |
| 2606 | Town12 | ConstructionObstacleTwoWays | User interrupted | 37.91% | 0.6500 | 24.64 |
| 2643 | Town12 | AccidentTwoWays | Completed | 100.00% | 0.7000 | 70.00 |
| 2664 | Town12 | ParkedObstacleTwoWays | Completed | 100.00% | 0.7000 | 70.00 |
| 2668 | Town12 | ParkedObstacleTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 2709 | Town12 | StaticCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 2715 | Town12 | StaticCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 2790 | Town12 | InvadingTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2802 | Town12 | InvadingTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2844 | Town12 | OppositeVehicleRunningRedLight | User interrupted | 43.95% | 1.0000 | 43.95 |
| 2847 | Town12 | OppositeVehicleRunningRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 2881 | Town12 | NonSignalizedJunctionLeftTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 2903 | Town12 | NonSignalizedJunctionRightTurn | Agent deviated from the route | 55.20% | 0.7000 | 38.64 |
| 2913 | Town12 | OppositeVehicleTakingPriority | Completed | 100.00% | 1.0000 | 100.00 |
| 2943 | Town12 | VehicleTurningRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 2989 | Town12 | BlockedIntersection | Completed | 100.00% | 1.0000 | 100.00 |
| 3048 | Town12 | MergerIntoSlowTraffic | Completed | 100.00% | 1.0000 | 100.00 |
| 3072 | Town12 | HighwayCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 3074 | Town12 | HighwayCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 3080 | Town12 | HighwayCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 3086 | Town12 | CrossingBicycleFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 3090 | Town12 | CrossingBicycleFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 3093 | Town12 | CrossingBicycleFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 3099 | Town12 | CrossingBicycleFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 3100 | Town12 | CrossingBicycleFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 3144 | Town12 | VanillaSignalizedTurnEncounterRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 3178 | Town12 | VanillaNonSignalizedTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 3184 | Town12 | VanillaNonSignalizedTurnEncounterStopsign | Completed | 100.00% | 1.0000 | 100.00 |
| 3189 | Town12 | VanillaNonSignalizedTurnEncounterStopsign | Completed | 100.00% | 1.0000 | 100.00 |
| 3248 | Town13 | ParkingCrossingPedestrian | Completed | 100.00% | 0.9319 | 93.19 |
| 3255 | Town13 | ParkingCrossingPedestrian | Completed | 100.00% | 0.9139 | 91.39 |
| 3307 | Town13 | Accident | Completed | 100.00% | 1.0000 | 100.00 |
| 3364 | Town13 | YieldToEmergencyVehicle | Completed | 100.00% | 0.7000 | 70.00 |
| 3373 | Town13 | YieldToEmergencyVehicle | Completed | 100.00% | 0.7000 | 70.00 |
| 3378 | Town13 | YieldToEmergencyVehicle | Completed | 100.00% | 0.6863 | 68.63 |
| 3380 | Town13 | YieldToEmergencyVehicle | Completed | 100.00% | 0.7000 | 70.00 |
| 3410 | Town13 | AccidentTwoWays | Completed | 100.00% | 0.7000 | 70.00 |
| 3436 | Town13 | HazardAtSideLaneTwoWays | Agent got blocked | 0.00% | 1.0000 | 0.00 |
| 3457 | Town13 | ParkedObstacleTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 3464 | Town13 | VehicleOpensDoorTwoWays | Agent got blocked | 0.00% | 1.0000 | 0.00 |
| 3472 | Town13 | VehicleOpensDoorTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 3476 | Town13 | VehicleOpensDoorTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 3482 | Town13 | VehicleOpensDoorTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 3514 | Town13 | ParkingExit | User interrupted | 3.10% | 0.6000 | 1.86 |
| 3520 | Town13 | ParkingExit | User interrupted | 1.55% | 0.6000 | 0.93 |
| 3540 | Town13 | HardBreakRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 3561 | Town13 | ControlLoss | Completed | 100.00% | 1.0000 | 100.00 |
| 3564 | Town13 | InvadingTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 3572 | Town13 | InvadingTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 3575 | Town13 | InvadingTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 3666 | Town13 | NonSignalizedJunctionRightTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 3670 | Town13 | NonSignalizedJunctionRightTurn | User interrupted | 43.64% | 0.6000 | 26.18 |
| 3676 | Town13 | NonSignalizedJunctionRightTurn | User interrupted | 53.99% | 0.6000 | 32.39 |
| 3697 | Town13 | OppositeVehicleTakingPriority | Completed | 100.00% | 1.0000 | 100.00 |
| 3708 | Town13 | VehicleTurningRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 3712 | Town13 | VehicleTurningRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 3717 | Town13 | VehicleTurningRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 3731 | Town13 | VehicleTurningRoutePedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 3737 | Town13 | VehicleTurningRoutePedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 3749 | Town13 | EnterActorFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 3785 | Town13 | MergerIntoSlowTraffic | User interrupted | 88.43% | 1.0000 | 88.43 |
| 3800 | Town13 | MergerIntoSlowTraffic | Completed | 100.00% | 1.0000 | 100.00 |
| 3813 | Town13 | HighwayCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 3865 | Town13 | VanillaSignalizedTurnEncounterRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 3869 | Town13 | VanillaSignalizedTurnEncounterRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 3876 | Town13 | VanillaSignalizedTurnEncounterRedLight | Completed | 100.00% | 0.7000 | 70.00 |
| 3890 | Town13 | VanillaNonSignalizedTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 3904 | Town13 | VanillaNonSignalizedTurnEncounterStopsign | Completed | 100.00% | 0.8000 | 80.00 |
| 3905 | Town13 | VanillaNonSignalizedTurnEncounterStopsign | Completed | 100.00% | 0.8000 | 80.00 |
| 3936 | Town12 | SignalizedJunctionLeftTurn | Agent got blocked | 97.56% | 0.6000 | 58.54 |
| 4183 | Town12 | SignalizedJunctionLeftTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 4468 | Town12 | SignalizedJunctionLeftTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 4669 | Town12 | SignalizedJunctionLeftTurn | Completed | 100.00% | 0.7000 | 70.00 |
| 4683 | Town12 | SignalizedJunctionLeftTurn | Completed | 100.00% | 0.6000 | 60.00 |
| 4937 | Town12 | SignalizedJunctionRightTurn | Completed | 100.00% | 0.6000 | 60.00 |
| 10857 | Town12 | VehicleTurningRoutePedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 11381 | Town12 | VehicleTurningRoutePedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 11715 | Town12 | EnterActorFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 11755 | Town12 | EnterActorFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 14194 | Town12 | PedestrianCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 14842 | Town12 | VanillaSignalizedTurnEncounterGreenLight | Completed | 100.00% | 1.0000 | 100.00 |
| 14862 | Town12 | VanillaSignalizedTurnEncounterGreenLight | Completed | 100.00% | 1.0000 | 100.00 |
| 14909 | Town12 | VanillaSignalizedTurnEncounterGreenLight | Completed | 100.00% | 1.0000 | 100.00 |
| 17563 | Town12 | SequentialLaneChange | Completed | 100.00% | 1.0000 | 100.00 |
| 17569 | Town12 | SequentialLaneChange | Completed | 100.00% | 1.0000 | 100.00 |
| 17598 | Town12 | SequentialLaneChange | Completed | 100.00% | 1.0000 | 100.00 |
| 17635 | Town12 | SequentialLaneChange | Completed | 100.00% | 1.0000 | 100.00 |
| 17655 | Town12 | SequentialLaneChange | Completed | 100.00% | 1.0000 | 100.00 |
| 17752 | Town12 | DynamicObjectCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 18252 | Town12 | ParkingCrossingPedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 18305 | Town12 | ParkingCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 18311 | Town12 | ParkingCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 18356 | Town12 | ParkingCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 20920 | Town12 | ConstructionObstacleTwoWays | User interrupted | 34.12% | 0.6500 | 22.18 |
| 23658 | Town12 | HighwayExit | User interrupted | 71.60% | 1.0000 | 71.60 |
| 23659 | Town12 | HighwayExit | Completed | 100.00% | 1.0000 | 100.00 |
| 23670 | Town13 | HighwayExit | Completed | 100.00% | 1.0000 | 100.00 |
| 23687 | Town12 | HighwayExit | User interrupted | 84.57% | 1.0000 | 84.57 |
| 23695 | Town13 | InterurbanAdvancedActorFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 23700 | Town12 | InterurbanAdvancedActorFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 23708 | Town12 | InterurbanAdvancedActorFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 23771 | Town12 | MergerIntoSlowTrafficV2 | Completed | 100.00% | 1.0000 | 100.00 |
| 23901 | Town13 | InterurbanActorFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 23910 | Town12 | InterurbanActorFlow | Agent timed out | 70.74% | 1.0000 | 70.74 |
| 23918 | Town13 | InterurbanActorFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 23930 | Town12 | InterurbanActorFlow | User interrupted | 75.27% | 1.0000 | 75.27 |
| 24041 | Town13 | HighwayExit | Completed | 100.00% | 1.0000 | 100.00 |
| 24071 | Town13 | InterurbanAdvancedActorFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 24078 | Town12 | InterurbanAdvancedActorFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 24092 | Town13 | MergerIntoSlowTrafficV2 | Completed | 100.00% | 1.0000 | 100.00 |
| 24098 | Town12 | InterurbanActorFlow | User interrupted | 68.80% | 1.0000 | 68.80 |
| 24206 | Town03 | ParkingCrossingPedestrian | Completed | 100.00% | 1.0000 | 100.00 |
| 24211 | Town01 | DynamicObjectCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 24224 | Town02 | DynamicObjectCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 24240 | Town10HD | Accident | Completed | 100.00% | 1.0000 | 100.00 |
| 24252 | Town11 | DynamicObjectCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 24258 | Town07 | HazardAtSideLaneTwoWays | Completed | 100.00% | 0.7000 | 70.00 |
| 24294 | Town02 | ParkingCrossingPedestrian | Completed | 100.00% | 0.8237 | 82.37 |
| 24330 | Town10HD | HardBreakRoute | Completed | 100.00% | 0.8516 | 85.16 |
| 24333 | Town15 | DynamicObjectCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 24340 | Town10HD | ControlLoss | Completed | 100.00% | 1.0000 | 100.00 |
| 24367 | Town06 | ConstructionObstacle | User interrupted | 34.88% | 0.6500 | 22.67 |
| 24757 | Town06 | ParkedObstacle | Completed | 100.00% | 1.0000 | 100.00 |
| 24759 | Town05 | ParkingCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 24781 | Town01 | HardBreakRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 24784 | Town02 | ControlLoss | Completed | 100.00% | 1.0000 | 100.00 |
| 24785 | Town04 | ConstructionObstacle | User interrupted | 35.39% | 0.6500 | 23.00 |
| 24795 | Town04 | ConstructionObstacle | Completed | 100.00% | 0.4550 | 45.50 |
| 24816 | Town03 | Accident | Completed | 100.00% | 1.0000 | 100.00 |
| 24841 | Town01 | ControlLoss | Completed | 100.00% | 1.0000 | 100.00 |
| 25300 | Town04 | HazardAtSideLane | Completed | 100.00% | 1.0000 | 100.00 |
| 25318 | Town05 | ParkedObstacle | Completed | 100.00% | 1.0000 | 100.00 |
| 25358 | Town06 | StaticCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 25378 | Town03 | YieldToEmergencyVehicle | Completed | 100.00% | 0.7000 | 70.00 |
| 25381 | Town05 | HazardAtSideLane | Agent timed out | 0.80% | 1.0000 | 0.80 |
| 25383 | Town15 | ParkedObstacle | Completed | 100.00% | 0.9696 | 96.96 |
| 25424 | Town11 | ConstructionObstacleTwoWays | User interrupted | 47.26% | 0.6500 | 30.72 |
| 25439 | Town15 | HazardAtSideLane | Completed | 100.00% | 1.0000 | 100.00 |
| 25845 | Town15 | AccidentTwoWays | Completed | 100.00% | 0.6000 | 60.00 |
| 25854 | Town03 | HazardAtSideLaneTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 25857 | Town05 | AccidentTwoWays | Completed | 100.00% | 0.7000 | 70.00 |
| 25863 | Town07 | PedestrianCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 25865 | Town11 | ParkedObstacleTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 25896 | Town03 | ParkedObstacleTwoWays | Completed | 100.00% | 0.9770 | 97.70 |
| 25928 | Town11 | VehicleOpensDoorTwoWays | Completed | 100.00% | 0.6000 | 60.00 |
| 25951 | Town04 | HazardAtSideLaneTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 25955 | Town05 | HazardAtSideLaneTwoWays | Completed | 100.00% | 1.0000 | 100.00 |
| 25968 | Town07 | VanillaSignalizedTurnEncounterGreenLight | Completed | 100.00% | 1.0000 | 100.00 |
| 25975 | Town07 | VanillaSignalizedTurnEncounterGreenLight | Completed | 100.00% | 1.0000 | 100.00 |
| 26393 | Town03 | ParkingExit | User interrupted | 96.14% | 0.9839 | 94.60 |
| 26394 | Town06 | MergerIntoSlowTrafficV2 | User interrupted | 34.50% | 1.0000 | 34.50 |
| 26396 | Town05 | StaticCutIn | Completed | 100.00% | 1.0000 | 100.00 |
| 26401 | Town06 | MergerIntoSlowTrafficV2 | Completed | 100.00% | 1.0000 | 100.00 |
| 26405 | Town15 | StaticCutIn | Completed | 100.00% | 0.9697 | 96.97 |
| 26406 | Town04 | HardBreakRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 26408 | Town06 | MergerIntoSlowTrafficV2 | User interrupted | 34.03% | 1.0000 | 34.03 |
| 26418 | Town11 | ControlLoss | Completed | 100.00% | 1.0000 | 100.00 |
| 26435 | Town03 | ParkingExit | User interrupted | 1.50% | 0.6000 | 0.90 |
| 26456 | Town03 | HardBreakRoute | Completed | 100.00% | 1.0000 | 100.00 |
| 26458 | Town07 | T_Junction | Completed | 100.00% | 1.0000 | 100.00 |
| 26944 | Town04 | OppositeVehicleRunningRedLight | Completed | 100.00% | 1.0000 | 100.00 |
| 26950 | Town03 | OppositeVehicleRunningRedLight | User interrupted | 90.86% | 0.9856 | 89.55 |
| 26956 | Town05 | SignalizedJunctionRightTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 26966 | Town05 | SignalizedJunctionRightTurn | User interrupted | 52.10% | 0.6000 | 31.26 |
| 26990 | Town03 | NonSignalizedJunctionLeftTurn | Completed | 100.00% | 1.0000 | 100.00 |
| 27018 | Town15 | SignalizedJunctionRightTurn | User interrupted | 97.43% | 1.0000 | 97.43 |
| 27494 | Town04 | BlockedIntersection | Completed | 100.00% | 1.0000 | 100.00 |
| 27506 | Town05 | EnterActorFlow | User interrupted | 47.13% | 1.0000 | 47.13 |
| 27515 | Town03 | PedestrianCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 27529 | Town04 | PedestrianCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 27532 | Town11 | BlockedIntersection | Completed | 100.00% | 1.0000 | 100.00 |
| 27582 | Town11 | PedestrianCrossing | Completed | 100.00% | 1.0000 | 100.00 |
| 28035 | Town01 | T_Junction | Completed | 100.00% | 1.0000 | 100.00 |
| 28048 | Town02 | T_Junction | Completed | 100.00% | 1.0000 | 100.00 |
| 28087 | Town04 | NonSignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 28093 | Town04 | NonSignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 28099 | Town04 | SignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 28111 | Town04 | T_Junction | Completed | 100.00% | 1.0000 | 100.00 |
| 28154 | Town10HD | T_Junction | Agent deviated from the route | 96.25% | 1.0000 | 96.25 |
| 28198 | Town15 | SignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 28210 | Town12 | NonSignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 28219 | Town12 | NonSignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 28229 | Town12 | NonSignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 28241 | Town12 | SignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 1.0000 | 100.00 |
| 28243 | Town12 | SignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
| 28330 | Town12 | SignalizedJunctionLeftTurnEnterFlow | Completed | 100.00% | 0.6000 | 60.00 |
