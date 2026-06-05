import os
import runpy


if __name__ == "__main__":
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    runpy.run_path(os.path.join(project_dir, "game.py"), run_name="__main__")
