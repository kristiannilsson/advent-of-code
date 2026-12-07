from collections import deque


with open("7.txt") as f:
    lines = f.read().splitlines()


map = {}

relative_positions = deque([])
between_positions = deque([])
for line in lines:
    parts = line.split()
    if parts[2] == "at":
        y, x = parts[3].split(",")
        map[parts[0]] = tuple((int(y), int(x)))
    elif parts[3] == "from":
        dy, dx = parts[2].split(",")
        relative_positions.append((parts[0], parts[4], int(dy), int(dx), 0))
    else:
        between_positions.append((parts[0], parts[3], parts[5], 0))

def exhaust_relative_positions():
    while relative_positions:
        coordinate, coordinate_from, dy, dx, prev_map_size = relative_positions.pop()
        if len(map) <= prev_map_size:
            relative_positions.appendleft((coordinate, coordinate_from, dy, dx, len(map)))
            break
        if coordinate_from not in map:
            relative_positions.appendleft((coordinate, coordinate_from, dy, dx, len(map)))
            continue
        y, x = map[coordinate_from]
        map[coordinate] = (dy + y, dx + x)

def exhaust_between_positions():
    while between_positions:
        coordinate, between_1, between_2, prev_map_size = between_positions.pop()
        if len(map) <= prev_map_size:
            between_positions.appendleft((coordinate, between_1, between_2, len(map)))         
            break
        if between_1 not in map or between_2 not in map:
            between_positions.appendleft((coordinate, between_1, between_2, len(map)))
            continue
        y1, x1 = map[between_1]
        y2, x2 = map[between_2]
        map[coordinate] = ((y1 + y2) // 2, (x1 + x2) // 2)
prev_map_size = len(map)
while True:
    exhaust_relative_positions()
    exhaust_between_positions()
    if len(map) <= prev_map_size:
        break
    prev_map_size = len(map)
print(map["SHOVEL"])
