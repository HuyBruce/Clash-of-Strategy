import heapq
import Soldier
def ListNeighbor(node):
    tup1 = (node[0] + 1, node[1])
    tup2 = (node[0], node[1] + 1)
    tup3 = (node[0], node[1] - 1)
    tup4 = (node[0] - 1, node[1])
    return [tup1, tup2, tup3, tup4]
class Infantry(Soldier.Army):
    def __init__(self):
        super().__init__( price=150, hp=600, armor=10, damage=70, speed=4)
        self.type_name = "wizard"

    def FindWay(self, startx, starty, listGoal, banWay):
        if not listGoal:
            return None

        start = (startx, starty)
        nearest_goal = min(listGoal, key=lambda g: (startx - g[0])**2 + (starty - g[1])**2)

        visited = set()
        queue = [(start, [start])]

        while queue:
            node, path = queue.pop(0)
            if node[0] < 0 or node[1] < 0 or node[0] > 19 or node[1] > 19:
                continue
            if node in banWay:
                continue
            if node in visited:
                continue

            visited.add(node)

            if node == nearest_goal:
                return path

            for neighbor in ListNeighbor(node):  
                if neighbor not in visited and neighbor not in banWay:
                    queue.append((neighbor, path + [neighbor]))

        return None



class Commander(Soldier.Army):
    def __init__(self):
        super().__init__( price = 300, hp = 2500, armor = 60, damage = 300, speed = 8)
        self.type_name = "golem"

    
    def FindWay(self, startx, starty, listGoal, banWay):
        if not listGoal:
            return None
        start = (startx, starty)
        nearest_goal = min(listGoal, key=lambda g: (startx - g[0])**2 + (starty - g[1])**2)

        visited = set()
        dx = nearest_goal[0] - startx
        dy = nearest_goal[1] - starty
        priority = [(((dx**2 + dy**2)**0.5), 0, start, [start])]

        while priority:
            heapq.heapify(priority)
            (length, step, node, path) = heapq.heappop(priority)

            if node[0] < 0 or node[1] < 0 or node[0] > 19 or node[1] > 19:
                continue
            if node in banWay:
                continue
            if node in visited:
                continue
            if node == nearest_goal:
                return path

            visited.add(node)

            for i in ListNeighbor(node):  
                dx = nearest_goal[0] - i[0]
                dy = nearest_goal[1] - i[1]
                heapq.heappush(priority, (step + 1 + (dx**2 + dy**2)**0.5, step + 1, i, path + [i]))

        return None

class Scout(Soldier.Army):
    def __init__(self):
        super().__init__( price = 200, hp = 1500, armor = 80, damage = 50, speed = 3)
        self.type_name = "scout"

    def FindWay(self, startx, starty, listGoal, banWay):
        if not listGoal:
            return None
        tup0 = (startx, starty)
        nearest_goal = min(listGoal, key=lambda g: (startx - g[0])**2 + (starty - g[1])**2)

        visited = set()
        dx = nearest_goal[0] - startx
        dy = nearest_goal[1] - starty
        n = (dx**2 + dy**2) ** 0.5
        priority = [(n, tup0, [tup0])]

        while priority:
            heapq.heapify(priority)
            (dis, node, path) = heapq.heappop(priority)
            if node[0] < 0 or node[1] < 0 or node[0] > 19 or node[1] > 19:
                continue
            if node in banWay:
                continue
            if node in visited:
                continue
            if node == nearest_goal:
                return path

            visited.add(node)
            for i in ListNeighbor(node):
                dx = nearest_goal[0] - i[0]
                dy = nearest_goal[1] - i[1]
                heapq.heappush(priority, ((dx**2 + dy**2)**0.5, i, path + [i]))

        return None

class Crazy(Soldier.Army):
    def __init__(self):
        super().__init__( price = 120, hp = 400, armor = 5, damage = 40, speed = 7)
        self.type_name = "crazy"

    
    def FindWay(self, startx, starty, listGoal, banWay):
        if not listGoal:
            return []
        start = (startx, starty)
        nearest_goal = min(listGoal, key=lambda g: (startx - g[0])**2 + (starty - g[1])**2)
        limit = 0
        while True:
            visited = set()
            tup0 = start
            tupn = nearest_goal
            stake = [(tup0, [tup0], 0)]
            while stake:
                (node, path, depth) = stake.pop(0)
                if node[0] < 0 or node[1] < 0 or node[0] > 19 or node[1] > 19:
                    continue
                if node in banWay:
                    continue
                if node in visited:
                    continue
                if node == tupn:
                    return path
                visited.add(node)
                if depth < int(limit):
                    for i in ListNeighbor(node):
                        stake.append((i, path + [i], depth + 1))
            limit += 1



        




