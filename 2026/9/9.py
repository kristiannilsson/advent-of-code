with open("./9.txt") as f:
    grid = f.read().splitlines()

for i in range(len(grid)):
    grid[i] = list(grid[i])


DOWN, RIGHT, UP, LEFT = [(1, 0), (0, 1), (-1, 0), (0, -1)]
MICROSECONDS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

PIECES = {
    "|": [UP, DOWN],
    "-": [LEFT, RIGHT],
    "F": [DOWN, RIGHT],
    "7": [DOWN, LEFT],
    "L": [UP, RIGHT],
    "J": [UP, LEFT]
}

def follow_circuit(i, j, dy, dx):
    i, j = i + dy, j + dx
    length = 0
    while grid[i][j] != ".":
        for y, x in PIECES[grid[i][j]]:
            is_backwards = (-y, -x) == (dy, dx)
            if not is_backwards:
                break
        dy, dx = y, x
        i, j = i + dy, j + dx
        length += 1
    return (i, j), length

def closes_loop_early(i, j, candidate, free_cells):
    first, second = PIECES[candidate]
    for (y1, x1), (y2, x2) in [(first, second), (second, first)]:
        end, length = follow_circuit(i, j, y1, x1)
        if end == (i + y2, j + x2) and length + 2 < free_cells:
            return True
    return False

def get_initial_candidates(i, j, grid, free_cells):
    if grid[i][j] != ".":
        return set()
    
    connect_to_above = set(["L", "J", ".", "|"])
    connect_to_below = set(["F", "7", ".", "|"])
    connect_to_left = set(["F", "L", ".", "-"])
    connect_to_right = set(["J", "7", ".", "-"])

    candidates = set(PIECES.keys())

    if i == 0 or grid[i - 1][j] not in connect_to_below:
        candidates -= connect_to_above

    if i == len(grid) - 1 or grid[i + 1][j] not in connect_to_above:
        candidates -= connect_to_below

    if j == 0 or grid[i][j - 1] not in connect_to_left:
        candidates -= connect_to_right

    if j == len(grid[i]) - 1 or grid[i][j + 1] not in connect_to_right:
        candidates -= connect_to_left

    if i > 0 and grid[i - 1][j] in {"F", "7", "|"}:
        candidates -= {"F", "7", "-"}

    if i < len(grid) - 1 and grid[i + 1][j] in {"L", "J", "|"}:
        candidates -= {"L", "J", "-"}

    if j > 0 and grid[i][j - 1] in {"F", "L", "-"}:
        candidates -= {"F", "L", "|"}
    if j < len(grid[i]) - 1 and grid[i][j + 1] in {"J", "7", "-"}:
        candidates -= {"J", "7", "|"}

    if len(candidates) == 1:
        return candidates
    if free_cells is not None:
        for candidate in list(candidates):
            if closes_loop_early(i, j, candidate, free_cells):
                candidates.remove(candidate)
    return candidates
    return candidates

def place_traces(grid, free_cells=None):
    placed_traces = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):

            candidates = get_initial_candidates(i, j, grid, free_cells)
            if len(candidates) == 1:
                grid[i][j] = candidates.pop()
                placed_traces += 1
    return placed_traces

def grid_to_microseconds(grid):
    microseconds = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in {".", "#"}:
                continue
            microseconds += (i + 1 + j*1000) * MICROSECONDS[grid[i][j]]
    return microseconds
                

        
def get_obstructions(grid):
    count = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "#":
                count += 1

    return count

while True:
    placed_traces = place_traces(grid)
    if placed_traces == 0:
        break
print("part 1", grid_to_microseconds(grid))

free_cells = len(grid) * len(grid[0]) - get_obstructions(grid)
while place_traces(grid, free_cells) > 0:
    pass
print("part 2", grid_to_microseconds(grid))