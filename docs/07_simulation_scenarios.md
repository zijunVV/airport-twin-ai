# 07 Simulation Scenarios

The MVP now stores each scenario as a standalone YAML file under:

```text
src/config/scenarios/
  autonomous_staff_shuttle.yaml
  cargo_congestion.yaml
  heavy_rain_emergency_route.yaml
```

These files are intended to be readable both by human reviewers and by future simulation tooling.

## Scenario A: Autonomous Airport Staff Shuttle During Weekday Morning Peak

| Field | Value |
|---|---|
| Traffic density | medium-high |
| Vehicle types | autonomous shuttle, taxi, private car, airport service vehicle |
| Pedestrian density | medium |
| Weather | clear |
| Visibility | 10,000 m |
| Priority routes | staff shuttle loop, terminal service loop |
| Metrics | travel time, route adherence, stop dwell time, conflict count, passenger wait time |

Purpose: demonstrate airport employee mobility and autonomous shuttle route planning around controlled access roads.

## Scenario B: Cargo Vehicle Congestion Near Logistics Access Roads

| Field | Value |
|---|---|
| Traffic density | high |
| Vehicle types | cargo truck, light goods vehicle, private car, airport service vehicle |
| Pedestrian density | low |
| Weather | clear |
| Visibility | 10,000 m |
| Priority routes | cargo access corridor, logistics gate queue |
| Metrics | queue length, average delay, bottleneck duration, throughput, emissions proxy |

Purpose: show how a digital twin can evaluate freight access bottlenecks and logistics gate pressure.

## Scenario C: Heavy Rain + Reduced Visibility + Emergency Vehicle Priority Route

| Field | Value |
|---|---|
| Traffic density | medium |
| Vehicle types | emergency vehicle, taxi, private car, shuttle bus, cargo truck |
| Pedestrian density | low |
| Weather | heavy rain |
| Visibility | 800 m |
| Priority routes | emergency access route, perimeter clearance route |
| Metrics | emergency response time, signal preemption delay, safe gap compliance, incident clearance time |

Purpose: demonstrate smart mobility resilience under adverse weather and emergency response requirements.
