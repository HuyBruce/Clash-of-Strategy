# Architecture

## Runtime Flow

`main.py` starts the project and loads `game.py`. The game initializes Pygame, shows the main menu, builds the map, spawns towers, and then enters a 60 FPS update loop.

Each frame performs four main steps:

1. Render the map, spawn zones, tower ranges, active paths, units, towers, projectiles, and HUD.
2. Update each active soldier through movement, combat, death handling, and target re-planning.
3. Update tower detection and projectile behavior.
4. Process input for unit selection, spawning, and exiting.

## Pathfinding

`pathfinding.py` contains a reusable A\* implementation over a 20x20 grid. It is intentionally separated from Pygame so it can be unit tested without opening a window.

The algorithm:

- Selects the nearest active tower target by Manhattan distance.
- Avoids blocked wall cells.
- Returns the full grid path from spawn cell to target cell.
- Returns an empty path when no valid target exists.

`Army.py` keeps troop stats and delegates movement planning to the shared pathfinding module.

## AI Deployment Agent

`ai_agent.py` implements a heuristic troop-deployment agent. The agent ranks candidate actions by combining:

- troop affordability and combat efficiency,
- path length from spawn cell to target tower,
- target tower value,
- edge exposure from the spawn location.

The action space is:

- unit type: Wizard, Golem, Scout, or Crazy,
- spawn cell: any valid border cell,
- target: nearest reachable active tower.

`ai_evaluator.py` runs a headless planning evaluation that compares the heuristic agent against a seeded random baseline. The evaluator reports deployment count, captured tower value, unique target pressure, average path length, remaining gold, aggregate score, and score lift. It supports both human-readable table output and JSON output for experiment tracking.

In the playable game, press `A` to toggle AI deployment or start with:

```powershell
python main.py --ai-demo
```

## Combat

Towers are represented by `Defender.py` and specialized through `DefendType.py`. Each tower has HP, damage, attack interval, bullet animation, and a precomputed attack area.

Troops are represented by `Soldier.py` and subclasses in `Army.py`. Each troop type has independent price, HP, armor, damage, and movement speed.

## Rendering

Rendering is asset-driven through Pygame surfaces:

- `ValueSetting.py` loads tiles and map constants.
- `Spawn.py` renders terrain, walls, stones, towers, and troop animation frames.
- `game_menu.py` renders a responsive menu.
- `game.py` owns HUD, effects, selected-cell feedback, tower range overlays, and particle effects.

## Testing

The `tests/` folder covers pathfinding and AI deployment behavior with Python's standard `unittest` runner. This keeps core algorithmic behavior testable without graphics or asset loading.

Run tests:

```powershell
python -m unittest discover -s tests
```

## Extension Points

- Move map layout into JSON for custom levels.
- Add deterministic simulation tests for combat damage and re-planning.
- Add replay recording for pathfinding and spawn decisions.
- Evaluate across multiple map layouts instead of only the default base.
- Add Monte Carlo rollout or beam search for multi-step deployment planning.
