from dataclasses import dataclass
from random import Random

from pathfinding import find_path, manhattan


UNIT_SPECS = {
    "wizard": {"cost": 150, "hp": 600, "damage": 70, "speed": 4},
    "golem": {"cost": 300, "hp": 2500, "damage": 30, "speed": 2},
    "scout": {"cost": 200, "hp": 1500, "damage": 50, "speed": 3},
    "crazy": {"cost": 120, "hp": 400, "damage": 40, "speed": 7},
}

TOWER_VALUES = {
    "normal": 1000,
    "evil": 2000,
    "king": 3000,
}

UNUSED_UNIT_BONUS = 110
FIRST_TANK_BONUS = 120

UNIT_ROLE_BONUS = {
    "normal": {"wizard": 150, "scout": 80, "crazy": -15, "golem": 0},
    "evil": {"scout": 165, "golem": 120, "wizard": 70, "crazy": 0},
    "king": {"golem": 320, "scout": 190, "wizard": 85, "crazy": -45},
}


@dataclass(frozen=True)
class TowerState:
    position: tuple[int, int]
    tower_type: str
    hp: int


@dataclass(frozen=True)
class DeploymentAction:
    unit_type: str
    spawn_cell: tuple[int, int]
    target_cell: tuple[int, int]
    path_length: int
    score: float


def generate_spawn_cells(rows=20, cols=20, border_width=2):
    cells = []
    for row in range(rows):
        for col in range(cols):
            if row < border_width or row >= rows - border_width or col < border_width or col >= cols - border_width:
                cells.append((row, col))
    return cells


class TroopDeploymentAgent:
    def __init__(self, blocked_cells, spawn_cells=None):
        self.blocked_cells = set(blocked_cells)
        self.spawn_cells = spawn_cells or generate_spawn_cells()
        self.deployment_counts = {unit_type: 0 for unit_type in UNIT_SPECS}
        self.target_unit_counts = {}

    def choose_action(self, gold, towers):
        candidates = self.rank_actions(gold, towers)
        return candidates[0] if candidates else None

    def record_deployment(self, action):
        if action and action.unit_type in self.deployment_counts:
            self.deployment_counts[action.unit_type] += 1
            target_counts = self.target_unit_counts.setdefault(
                action.target_cell,
                {unit_type: 0 for unit_type in UNIT_SPECS},
            )
            target_counts[action.unit_type] += 1

    def rank_actions(self, gold, towers, limit=10):
        affordable_units = [
            unit_type
            for unit_type, spec in UNIT_SPECS.items()
            if spec["cost"] <= gold
        ]
        if not affordable_units or not towers:
            return []

        goals = [tower.position for tower in towers]
        actions = []
        for unit_type in affordable_units:
            for spawn_cell in self.spawn_cells:
                path = find_path(spawn_cell, goals, self.blocked_cells)
                if not path:
                    continue

                target = path[-1]
                tower = self._tower_at(target, towers)
                if tower is None:
                    continue

                score = self._score(unit_type, spawn_cell, path, tower)
                actions.append(DeploymentAction(unit_type, spawn_cell, target, len(path), score))

        actions.sort(key=lambda action: action.score, reverse=True)
        return actions[:limit]

    def _score(self, unit_type, spawn_cell, path, tower):
        spec = UNIT_SPECS[unit_type]
        tower_value = TOWER_VALUES.get(tower.tower_type, tower.hp)
        distance_penalty = len(path) * 6
        exposure_penalty = self._edge_exposure(spawn_cell) * 8
        efficiency = (spec["damage"] * spec["speed"] + spec["hp"] * 0.08) / spec["cost"]
        target_pressure = tower_value / max(1, manhattan(spawn_cell, tower.position))
        strategic_value_bonus = tower_value * 0.14
        role_bonus = UNIT_ROLE_BONUS.get(tower.tower_type, {}).get(unit_type, 0)
        target_counts = self.target_unit_counts.get(
            tower.position,
            {unit_type: 0 for unit_type in UNIT_SPECS},
        )
        target_deployments = sum(target_counts.values())
        repeat_penalty = target_counts.get(unit_type, 0) * 155
        global_repeat_penalty = self.deployment_counts.get(unit_type, 0) * 95
        unused_bonus = UNUSED_UNIT_BONUS if target_deployments and target_counts.get(unit_type, 0) == 0 else 0
        tank_bonus = (
            FIRST_TANK_BONUS
            if target_deployments and unit_type == "golem" and target_counts.get(unit_type, 0) == 0
            else 0
        )
        return (
            efficiency * 90
            + target_pressure
            + strategic_value_bonus
            + role_bonus
            + unused_bonus
            + tank_bonus
            - distance_penalty
            - exposure_penalty
            - repeat_penalty
            - global_repeat_penalty
        )

    @staticmethod
    def _tower_at(position, towers):
        for tower in towers:
            if tower.position == position:
                return tower
        return None

    @staticmethod
    def _edge_exposure(spawn_cell):
        row, col = spawn_cell
        return min(row, col, 19 - row, 19 - col)


class RandomDeploymentAgent:
    def __init__(self, blocked_cells, seed=7, spawn_cells=None):
        self.blocked_cells = set(blocked_cells)
        self.random = Random(seed)
        self.spawn_cells = spawn_cells or generate_spawn_cells()

    def choose_action(self, gold, towers):
        affordable = [unit for unit, spec in UNIT_SPECS.items() if spec["cost"] <= gold]
        if not affordable or not towers:
            return None

        goals = [tower.position for tower in towers]
        for _ in range(400):
            unit_type = self.random.choice(affordable)
            spawn_cell = self.random.choice(self.spawn_cells)
            path = find_path(spawn_cell, goals, self.blocked_cells)
            if path:
                return DeploymentAction(unit_type, spawn_cell, path[-1], len(path), 0.0)

        return None
