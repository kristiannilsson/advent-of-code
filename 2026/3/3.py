from collections import defaultdict

with open("3.txt") as f:
    lines = f.readlines()


squares = []
square_lookup = defaultdict(set)
for i, line in enumerate(lines):
    for j, char in enumerate(line):
        if char == "#":
            squares.append((i, j))
            square_lookup[i].add(j)

result = 0
while squares:
    y, x = squares.pop()
    square_lookup[y].remove(x)
    for other_y, other_x in squares:
        dy = other_x - x
        if y + dy not in square_lookup or x not in square_lookup[y + dy]:
            continue
        if other_y + dy not in square_lookup or other_x not in square_lookup[other_y + dy]:
            continue
        result += 1


print(result)

########
squares = []
square_lookup = defaultdict(set)
for i, line in enumerate(lines):
    for j, char in enumerate(line):
        if char == "#":
            squares.append((i, j))
            square_lookup[i].add(j)


result = 0
while squares:
    y, x = squares.pop()
    square_lookup[y].remove(x)
    for other_y, other_x in squares:
        dx, dy = other_y - y, x - other_x, 
        if y + dy not in square_lookup or x + dx not in square_lookup[y + dy]:
            continue
        if other_y + dy not in square_lookup or other_x + dx not in square_lookup[other_y + dy]:
            continue
        result += 1
print(result)