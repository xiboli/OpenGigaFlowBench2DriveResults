# OpenGigaFlow on Bench2Drive

**220 routes · 12 towns · CARLA 0.9.15 · MAP track**

The evaluator recorded all 220 routes in `bench2drive220.xml` with one repetition per route. The agent completed **183 routes**. The averages below include **30 manual interruptions** and seven other failures. This local run used simulator state and should be interpreted separately from camera-only leaderboard entries.

| Metric | Mean across 220 routes |
| --- | ---: |
| Driving score | 84.085892 / 100 |
| Route completion | 91.189318% |
| Infraction penalty factor | 0.908819 |

[Download the sanitized evaluator results](result.json)

## Route outcomes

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
