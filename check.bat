@echo off
cd /d "%~dp0"

python -m py_compile ai_agent.py ai_evaluator.py Army.py Bullet.py Defender.py DefendType.py game.py game_menu.py LogicInLoop.py main.py pathfinding.py Soldier.py Spawn.py ValueSetting.py tests\test_ai_agent.py tests\test_ai_evaluator.py tests\test_pathfinding.py
if errorlevel 1 (
    echo Compile check failed.
    exit /b 1
)

python -m unittest discover -s tests
if errorlevel 1 (
    echo Tests failed.
    exit /b 1
)

echo All checks passed.
