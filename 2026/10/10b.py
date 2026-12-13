from collections import deque
import heapq


regions = [[]]

with open("10.txt") as f:
    lines = f.read().splitlines()

for line in lines:
    if len(line.strip()) == 0:
        regions.append([])
        continue
    regions[-1].append(list(line))


def find_robots_and_shelters(grid):
    robots = []
    shelters = []

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "@":
                robots.append((i, j))
            if grid[i][j] == "S":
                shelters.append((i, j))
    return tuple(robots), tuple(shelters)

def robots_in_shelter(robots, grid):
    for y, x in robots:
        if grid[y][x] != "S":
            return False
    return True

def distances_to_shelter(shelters, grid):
    distances = {shelter: 0 for shelter in shelters}
    queue = deque(shelters)
    while queue:
        y, x = queue.popleft()
        for dy, dx in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
            cell = (y + dy, x + dx)
            if grid[cell[0]][cell[1]] == "#" or cell in distances:
                continue
            distances[cell] = distances[(y, x)] + 1
            queue.append(cell)
    return distances

def find_shelter(robots, shelters, grid):
    distances = distances_to_shelter(shelters, grid)
    queue = [(float("inf"), 0, robots)]
    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    best = {robots: 0}
    while queue:
        _heuristic, distance, robots = heapq.heappop(queue)
        if robots_in_shelter(robots, grid):
            return distance
        for dy, dx in directions:
            new_robots = []
            for y, x in robots:
                new_y, new_x = y + dy, x + dx
                if grid[new_y][new_x] == "#":
                    new_robots.append((y, x))
                else:
                    new_robots.append((new_y, new_x))
            new_robots = tuple(new_robots)
            if distance + 1 >= best.get(new_robots, float("inf")):
                continue
            heuristic = max(distances[robot] for robot in new_robots)
            heapq.heappush(queue, (heuristic + distance + 1, distance + 1, new_robots))
            best[new_robots] = distance + 1
    return -1


res = 1
for grid in regions:
    robots, shelters = find_robots_and_shelters(grid)
    steps = find_shelter(robots, shelters, grid)
    print(steps)
    res *= steps
print(res)