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

nodes = deque([])
visited_nodes = set()
last_visited = 0

# start with corners
for connection, connecting_to in connections.items():
    if len(connecting_to) == 2:
        nodes.append(connection)
        visited_nodes.add(connection)

while nodes:
    node = nodes.popleft()
    for connection in connections[node]:
        if connection in visited_nodes:
            continue
        last_visited = connection
        nodes.append(connection)
        visited_nodes.add(connection)
print(last_visited)
print(max(visited_nodes))