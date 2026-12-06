from collections import defaultdict, deque


with open("6.txt") as f:
    lines = f.read().splitlines()

connections = defaultdict(list)

for line in lines:
    first_connection, second_part = line.split("-")
    second_connections = second_part.split(",")
    for connection in second_connections:
        connections[first_connection].append(connection)
        connections[connection].append(first_connection)


nodes = deque([("1", 47, 30, 0)])
coordinates = {"1": (47, 30, 0), "2": (29, 59, 0), "3": (56, 35, 0)}
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

while nodes:
    node, y, x, iterations = nodes.pop()
    print(coordinates)
    for connection in connections[node]:
        for dy, dx in directions:
            new_y, new_x = dy + y, dx + x
            if coordinates[node] and coordinates[node][2] < iterations:
                continue
            coordinates[connection] = (new_y, new_x, iterations + 1)
            nodes.append((connection, new_y, new_x, iterations + 1))

print(coordinates)
