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
        super().__init__( price=120, hp=800, armor=10, damage=1, speed=2)

    def FindWay(self, startx, starty, goalx, goaly, banWay):
        visited = set()
        tup0 = (startx, starty)
        tupn = (goalx, goaly)
        queue = [(tup0, [tup0])]
        while queue:
            node, path = queue.pop(0)
            if node[0] < 0 or node[1] < 0:
                continue
            if node in banWay:
                continue
            if node in visited:
                continue
            visited.add(node)
            if node == tupn:
                return path
            for neighbor in ListNeighbor(node):
                if neighbor not in visited and neighbor not in banWay:
                    queue.append((neighbor, path + [neighbor]))
        return None


class Commander(Soldier.Army):
    def __init__(self):
        super().__init__( price = 170, hp = 900, armor = 15, damage = 2, speed = 5)
    
    def FindWay(self, startx, starty, goalx, goaly, banWay):
        visited = set()
        tup0 = (startx, starty)
        tupn = (goalx, goaly)
        dx = goalx - startx
        dy = goaly - starty
        priority = [((dx**2 + dy**2)**0.5, 0, tup0, [tup0])]
        while priority:
            heapq.heapify(priority)
            (lenghth, step, node, path) = heapq.heappop(priority)
            if node[0] < 0 or node[1] < 0:
                continue
            if node in banWay:
                continue
            if node in visited:
                continue
            if node == tupn:
                return path
            visited.add(node)
            for i in ListNeighbor(node):
                dx = goalx - i[0]
                dy = goaly - i[1] 
                priority.append((step + 1 + (dx**2 + dy**2)**0.5,step + 1, i, path + [i]))
        return None

class Scout(Soldier.Army):
    def __init__(self):
        super().__init__( price = 90, hp = 600, armor = 5, damage = 1, speed = 3)
    
    def FindWay(self, startx, starty, goalx, goaly, banWay):
        visited = set()
        tup0 = (startx, starty)
        tupn = (goalx, goaly)
        n = ((goalx - startx)**2 + (goaly - starty)**2)**0.5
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
            if node == tupn:
                return path
            visited.add(node)
            for i in ListNeighbor(node):
                dx = goalx - i[0]
                dy = goaly - i[1]
                priority.append(((dx**2 + dy**2)**0.5, i, path + [i]))
        return None

class Crazy(Soldier.Army):
    def __init__(self):
        super().__init__( price = 60, hp = 700, armor = 5, damage = 1, speed = 4)
        
    
    def FindWay(self, startx, starty, goalx, goaly, banWay):
        limit = 0
        while True:
            visited = set()
            tup0 = (startx, starty)
            tupn = (goalx, goaly)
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


        




