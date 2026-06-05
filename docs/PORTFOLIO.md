# Portfolio Summary

## Clash of Strategy

Real-time grid strategy game built with Python and Pygame. Players choose from multiple troop classes, deploy them from valid map edges, and attack a defended base with dynamic pathfinding, tower combat, and an optional AI deployment agent.

## Engineering Highlights

- Implemented reusable A\* pathfinding over a 20x20 grid with unit tests.
- Built a heuristic AI troop-deployment agent that ranks unit/spawn actions against active tower targets and varies troop composition by target role.
- Added a reproducible headless evaluator comparing the heuristic policy against a seeded random baseline.
- Exposed benchmark parameters and JSON output for experiment tracking.
- Built a responsive Pygame layout that scales to laptop screens.
- Added tower targeting, projectile animation, troop HP bars, spawn cooldowns, resource management, and win conditions.
- Added visual feedback systems: spawn-zone highlighting, tower-range overlays, active path previews, and particle effects.
- Cleaned the repository for portfolio use with a professional README, architecture notes, dependency file, Windows run script, and CI workflow.

## AI Evaluation Snapshot

Headless planning benchmark with a 1000-gold budget:

| Agent                      | Deployments | Unique Targets | Captured Value | Avg Path | Remaining Gold |   Score |
| -------------------------- | ----------: | -------------: | -------------: | -------: | -------------: | ------: |
| Heuristic deployment agent |           4 |              4 |          10000 |     16.5 |             50 | 15836.0 |
| Random baseline            |           6 |              6 |           9000 |    16.83 |             80 | 15476.0 |

Captured tower value lift: 11.11%. Score lift vs random baseline: 2.33%.

## Suggested CV Bullet

Built a Python/Pygame real-time strategy simulation with A\* pathfinding, a role-aware troop-deployment AI agent, seeded random-baseline evaluation, 11.11% higher captured tower value, responsive UI, animated combat, unit tests, and CI-backed project hygiene.
