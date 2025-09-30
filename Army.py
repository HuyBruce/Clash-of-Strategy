import heapq
def ListNeighbor(node):
    tup1 = (node[0] + 1, node[1])
    tup2 = (node[0], node[1] + 1)
    tup3 = (node[0], node[1] - 1)
    tup4 = (node[0] - 1, node[1])
    return [tup1, tup2, tup3, tup4]

class Army:
    def __init__(self, img, price, hp, armor, damage, speed):
        self.img = img
        self.price = price
        self.hp = hp
        self.armor = armor
        self.damage = damage
        self.speed = speed
        self.path = []           
        self.target_index = 0
        self.pixel_pos = None    

    def FindWay(self, start_row, start_col, goal_row, goal_col, banWay):
        return None

    def Move(self, display, offset_x, offset_y, cell_w, cell_h):
        if not self.path:
            return

        if self.target_index >= len(self.path):
            last_cell = self.path[-1]
            last_px = (
            last_cell[1] * cell_w + offset_x,
            last_cell[0] * cell_h + offset_y
            )
            display.blit(self.img, last_px)
            return

        target_cell = self.path[self.target_index]
        target_px = (
            target_cell[1] * cell_w + offset_x,
            target_cell[0] * cell_h + offset_y
        )

        if self.pixel_pos is None:
            start_cell = self.path[0]
            self.pixel_pos = (
                start_cell[1] * cell_w + offset_x,
                start_cell[0] * cell_h + offset_y
            )

        dx = target_px[0] - self.pixel_pos[0]
        dy = target_px[1] - self.pixel_pos[1]

        dist = (dx**2 + dy**2) ** 0.5
        if dist <= self.speed: 
            self.pixel_pos = target_px
            self.target_index += 1
        else:
            self.pixel_pos = (
                self.pixel_pos[0] + self.speed * dx / dist,
                self.pixel_pos[1] + self.speed * dy / dist
            )

        display.blit(self.img, self.pixel_pos)

    def SetPath(self, path, offset_x, offset_y, cell_w, cell_h):
        if path:
            self.path = path
            self.target_index = 1
            start_cell = path[0]
            self.pixel_pos = (
                start_cell[1] * cell_w + offset_x,
                start_cell[0] * cell_h + offset_y
            )

class Infantry(Army):
    def __init__(self, img):
        super().__init__(img, price=120, hp=800, armor=10, damage=1, speed=4)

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


class Commander(Army):
    def __init__(self, img):
        super().__init__(img, price = 170, hp = 900, armor = 15, damage = 2, speed = 4)
    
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

class Scout(Army):
    def __init__(self, img):
        super().__init__(img, price = 90, hp = 600, armor = 5, damage = 1, speed = 4)
    
    def FindWay(self, startx, starty, goalx, goaly, banWay):
        visited = set()
        tup0 = (startx, starty)
        tupn = (goalx, goaly)
        n = ((goalx - startx)**2 + (goaly - starty)**2)**0.5
        priority = [(n, tup0, [tup0])]
        while priority:
            heapq.heapify(priority)
            (dis, node, path) = heapq.heappop(priority)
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
                priority.append(((dx**2 + dy**2)**0.5, i, path + [i]))
        return None

class Crazy(Army):
    def __init__(self, img):
        super().__init__(img, price = 60, hp = 700, armor = 5, damage = 1, speed = 4)
    
    def FindWay(self, startx, starty, goalx, goaly, banWay):
        limit = 0
        while True:
            visited = set()
            tup0 = (startx, starty)
            tupn = (goalx, goaly)
            stake = [(tup0, [tup0], 0)]
            while stake:
                (node, path, depth) = stake.pop(0)
                if node[0] < 0 or node[1] < 0:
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


        




