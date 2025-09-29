def ListNeighbor(node):
    tup1 = (node[0] + 10, node[1])
    tup2 = (node[0] + 10, node[1] - 10)
    tup3 = (node[0] + 10, node[1] + 10)
    tup4 = (node[0], node[1] + 10)
    tup5 = (node[0], node[1] - 10)
    tup6 = (node[0] - 10, node[1])
    tup7 = (node[0] - 10, node[1] - 10)
    tup8 = (node[0] - 10, node[1] + 10)
    return [tup1, tup2, tup3, tup4, tup5, tup6, tup7, tup8]


class Army:
    def __init__(self, img, price, hp, armor, damage, speed):
        self.img = img
        self.price = price
        self.hp = hp
        self.armor = armor
        self.damage = damage
        self.speed = 1

class Infantry(Army):
    def __init__(self, img):
        super().__init__(img, price = 120, hp = 800, armor = 10, damage = 1, speed = 1)
    
    def FindWay(self, startx, starty, goalx, goaly):
        visited = set()
        tup0 = (startx, starty)
        tupn = (goalx, goaly)
        queue = [(tup0, [tup0])]
        while queue: 
            (node, path) = queue.pop(0)
            if node[0] < 0 or node[1] < 0:
                continue
            if node not in visited:
                print(node)
                if node == tupn:
                    return path
                visited.add(node)
                for i in ListNeighbor(node):
                    queue.append((i, path + [i]))
        return None

class Commander(Army):
    def __init__(self, img):
        super().__init__(img, price = 170, hp = 900, armor = 15, damage = 2, speed = 1)
    
    def FindWay(self, startx, starty, goalx, goaly):
        
                


