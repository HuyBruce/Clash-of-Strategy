# Clash of Strategy

Portfolio-ready AI/search strategy simulation built with Python and Pygame.

A Python/Pygame strategy game inspired by base-attack mechanics: choose troops, deploy them from the map edge, pathfind through a defended base, and destroy all towers before running out of resources.

## Highlights

- Grid-based battlefield with walls, obstacles, defensive towers, and spawn zones.
- Multiple troop types with different cost, health, speed, and damage.
- Pathfinding-driven unit movement toward active tower targets.
- Heuristic AI troop-deployment agent with seeded random baseline evaluation.
- Reproducible headless benchmark with table and JSON output.
- Real-time tower targeting, projectile attacks, health bars, and combat stats.
- Responsive game window that scales to laptop screens.
- Menu, in-game HUD, exit controls, unit selection bar, spawn effects, tower range indicators, and destruction particles.

## Tech Stack

- Python 3.11+
- Pygame 2.6+

## Run

```powershell
python -m pip install -r requirements.txt
python main.py
```

Run AI demo mode:

```powershell
python main.py --ai-demo
```

On Windows, you can also double-click:

```powershell
run_game.bat
```

## Test

```powershell
python -m unittest discover -s tests
```

On Windows, run compile checks and tests together:

```powershell
check.bat
```

## AI Evaluation

Run the headless AI planning benchmark:

```powershell
python ai_evaluator.py
```

Optional benchmark parameters:

```powershell
python ai_evaluator.py --budget 1000 --max-steps 12
python ai_evaluator.py --budget 1000 --max-steps 12 --json
```

Current benchmark snapshot with a 1000-gold budget:

| Agent                      | Deployments | Unique Targets | Captured Value | Avg Path |   Score |
| -------------------------- | ----------: | -------------: | -------------: | -------: | ------: |
| Heuristic deployment agent |           4 |              4 |          10000 |     16.5 | 15836.0 |
| Random baseline            |           6 |              6 |           9000 |    16.83 | 15476.0 |

Captured tower value lift: **11.11%**. Score lift vs random baseline: **2.33%**.

## Controls

- `1`: select Wizard
- `2`: select Golem
- `3`: select Scout
- `4`: select Crazy
- Left click: deploy the selected troop on a valid glowing border cell
- `Esc` or `Exit`: quit the game
- `A`: toggle the AI deployment agent

## Project Structure

- `main.py`: project entrypoint
- `game.py`: main game loop, HUD, input handling, and visual effects
- `ValueSetting.py`: window, map, tile, and gameplay constants
- `Spawn.py`: map rendering and troop/tower spawning
- `Soldier.py`: troop animation, movement, combat, and HP UI
- `Defender.py`, `DefendType.py`: tower behavior and tower types
- `Army.py`: pathfinding army classes
- `Bullet.py`: projectile animation
- `game_menu.py`: responsive menu and information screens
- `pathfinding.py`: testable A\* pathfinding implementation
- `ai_agent.py`: heuristic troop-deployment agent and random baseline
- `ai_evaluator.py`: headless planning evaluator for AI metrics
- `tests/`: unit tests for pathfinding, AI action selection, and evaluator behavior

## Portfolio Notes

This project is strongest when positioned as an AI/search and simulation engineering project. It is not a deep-learning or model-training project.

See:

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): technical design notes
- [docs/EXPERIMENTS.md](docs/EXPERIMENTS.md): AI benchmark details
- [docs/CV_REVIEW.md](docs/CV_REVIEW.md): CV positioning and interview pitch
- [docs/PORTFOLIO.md](docs/PORTFOLIO.md): concise portfolio summary
