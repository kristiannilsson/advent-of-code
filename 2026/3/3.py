from collections import defaultdict

with open("3.txt") as f:
    lines = f.readlines()


squares = defaultdict(set)
for i, line in enumerate(lines):
    for j, char in enumerate(line):
        if char == "#":
            squares[i].add(j)

result = 0
print(squares)
for first_row in squares:
    top_corners = list(squares[first_row])
    for i, top_left_corner in enumerate(top_corners[:-1]):
        for top_right_corner in top_corners[i+1:]:

            side_length = top_right_corner - top_left_corner
            second_row = first_row + side_length
            if second_row not in squares:
                continue
            if top_left_corner not in squares[second_row] or top_right_corner not in squares[second_row]:
                continue
            result += 1

print(result)