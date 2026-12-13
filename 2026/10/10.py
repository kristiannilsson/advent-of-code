from collections import deque


regions = [[]]

with open("10.txt") as f:
    lines = f.read().splitlines()

for line in lines:
    if len(line.strip()) == 0:
        regions.append([])
        continue
    regions[-1].append(list(line))


def find_robots(grid):
    res = []

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "@":
                res.append((i, j))

    return res


def find_shelter(i, j, grid):
    queue = deque([(i, j, 0)])
    visited = {(i, j)}

    directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    while queue:
        i, j, steps = queue.popleft()
        if grid[i][j] == "S":
            return steps
        for dy, dx in directions:
            new_y, new_x = i + dy, j + dx
            if not 0 <= new_y < len(grid):
                continue
            if not 0 <= new_x < len(grid[i]):
                continue
            if grid[new_y][new_x] == "#":
                continue
            if (new_y, new_x) in visited:
                continue
            queue.append((new_y, new_x, steps + 1))
            visited.add((i, j))
    return -1

res = 1
for grid in regions:
    grid_sum = 0
    robots = find_robots(grid)
    for robot in robots:
        i, j = robot
        grid_sum += find_shelter(i, j, grid)
    res *= grid_sum
print(res)