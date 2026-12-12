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

def get_initial_candidates(i, j, grid):
    if grid[i][j] != ".":
        return {}
    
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
    return candidates

def exists_singular_candidate(i, j, grid, candidates):
    if len(candidates) == 1:
        return {"singular_candidate": True, "candidate": candidates.pop()}

    for candidate in candidates:
        directions = PIECES[candidate]
        y1, x1 = directions[0]
        y2, x2 = directions[1]
        if grid[i + y1][j + x1] in PIECES and grid[i + y2][j + x2] in PIECES:
            return {"singular_candidate": True, "candidate": candidate}

    return {"singular_candidate": False}

def place_traces(grid):
    placed_traces = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):

            candidates = get_initial_candidates(i, j, grid)
            final_candidate = exists_singular_candidate(i, j, grid, candidates)

            if final_candidate["singular_candidate"]:
                placed_traces += 1
                grid[i][j] = final_candidate["candidate"]
    return placed_traces

def grid_to_microseconds(grid):
    microseconds = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in {".", "#"}:
                continue
            microseconds += (i + 1 + j*1000) * MICROSECONDS[grid[i][j]]
    return microseconds
                

def find_closed_loop(i, j, obstructions):
    if len(visited) == len(grid) * len(grid[0]) - obstructions:
        return True
    if (i, j) in visited:
        return False
    candidates = []
    if grid[i][j] != ".":
        candidates = [grid[i][j]]
    else:
        candidates = sorted(get_initial_candidates(i, j, grid))        
        final_candidates = exists_singular_candidate(i, j, grid, candidates)

        if final_candidates["singular_candidate"]:
            candidates = [final_candidates["candidate"]]

    for candidate in candidates:

        temp = grid[i][j]
        grid[i][j] = candidate
        visited.add((i, j))
        #print(i, j, candidate, candidates, grid[i], len(visited))

        directions = PIECES[candidate]

        for y, x in directions:
            if find_closed_loop(i + y, j + x, obstructions):
                return True        
        grid[i][j] = temp
        visited.remove((i, j))
    return False
        
def get_obstructions(grid):
    count = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "#":
                count += 1

    return count

while True:
    break
    placed_traces = place_traces(grid)
    if placed_traces == 0:
        break
print("part 1", grid_to_microseconds(grid))

visited = set()
obstructions = get_obstructions(grid)
#result = find_closed_loop(0, 0, obstructions)
#print(grid)
#print("part 2", grid_to_microseconds(grid))
print(get_initial_candidates(1, 1, [[".", "|", "."], ["-", ".", "."], [".", ".", "."]]))