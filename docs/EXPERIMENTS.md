# AI Experiments

## Goal

Measure whether the heuristic troop-deployment agent makes better planning decisions than a seeded random baseline under the same gold budget and map constraints.

## Benchmark Command

```powershell
python ai_evaluator.py --budget 1000 --max-steps 12
```

Machine-readable output:

```powershell
python ai_evaluator.py --budget 1000 --max-steps 12 --json
```

## Current Snapshot

Budget: 1000 gold
Max deployment decisions: 12
Map: default 20x20 base layout from `ValueSetting.py`
Random seed: 7

| Agent                      | Deployments | Unique Targets | Captured Value | Avg Path | Remaining Gold |   Score |
| -------------------------- | ----------: | -------------: | -------------: | -------: | -------------: | ------: |
| Heuristic deployment agent |           4 |              4 |          10000 |     16.5 |             50 | 15836.0 |
| Random baseline            |           6 |              6 |           9000 |    16.83 |             80 | 15476.0 |

Captured tower value lift: 11.11%
Score lift vs random baseline: 2.33%

## Metrics

- Deployments: number of troop decisions made within budget.
- Unique targets: number of distinct towers selected by the plan.
- Captured value: total strategic value of selected towers, with king towers weighted above evil and normal towers.
- Avg path length: average A\* path length from spawn cell to target tower.
- Remaining gold: unused budget after planning.
- Score: aggregate planning score combining captured tower value, damage-speed power, target pressure, path cost, and remaining gold.

## Interpretation

The heuristic agent performs better because it searches over affordable units and valid spawn cells, then scores candidate plans by combat efficiency, target value, path length, spawn exposure, unit role fit, and recent unit composition. The random baseline uses the same map and budget but samples unit/spawn actions without ranking.

This is a planning benchmark. It does not claim to be a learned policy or a full combat simulator benchmark.
