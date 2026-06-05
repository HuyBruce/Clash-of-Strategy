import heapq


GRID_ROWS = 20
GRID_COLS = 20


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def neighbors(cell, rows=GRID_ROWS, cols=GRID_COLS):
    row, col = cell
    candidates = (
        (row + 1, col),
        (row, col + 1),
        (row, col - 1),
        (row - 1, col),
    )
    return [
        candidate
        for candidate in candidates
        if 0 <= candidate[0] < rows and 0 <= candidate[1] < cols
    ]


def nearest_goal(start, goals):
    return min(goals, key=lambda goal: manhattan(start, goal))


def find_path(start, goals, blocked, rows=GRID_ROWS, cols=GRID_COLS):
    if not goals:
        return []

    blocked_set = set(blocked)
    goal = nearest_goal(start, goals)
    if start in blocked_set or goal in blocked_set:
        return []

    frontier = [(manhattan(start, goal), 0, start, [start])]
    best_cost = {start: 0}

    while frontier:
        _, cost, cell, path = heapq.heappop(frontier)
        if cell == goal:
            return path

        for candidate in neighbors(cell, rows, cols):
            if candidate in blocked_set:
                continue

            new_cost = cost + 1
            if new_cost >= best_cost.get(candidate, float("inf")):
                continue

            best_cost[candidate] = new_cost
            priority = new_cost + manhattan(candidate, goal)
            heapq.heappush(frontier, (priority, new_cost, candidate, path + [candidate]))

    return []
