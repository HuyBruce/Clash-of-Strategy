import Soldier
from pathfinding import find_path, neighbors


def ListNeighbor(node):
    return neighbors(node)


class PathfindingArmy(Soldier.Army):
    def FindWay(self, startx, starty, listGoal, banWay):
        return find_path((startx, starty), listGoal, banWay)


class Infantry(PathfindingArmy):
    def __init__(self):
        super().__init__(price=150, hp=600, armor=10, damage=70, speed=4)
        self.type_name = "wizard"


class Commander(PathfindingArmy):
    def __init__(self):
        super().__init__(price=300, hp=2500, armor=60, damage=30, speed=2)
        self.type_name = "golem"


class Scout(PathfindingArmy):
    def __init__(self):
        super().__init__(price=200, hp=1500, armor=80, damage=50, speed=3)
        self.type_name = "scout"


class Crazy(PathfindingArmy):
    def __init__(self):
        super().__init__(price=120, hp=400, armor=5, damage=40, speed=7)
        self.type_name = "crazy"
