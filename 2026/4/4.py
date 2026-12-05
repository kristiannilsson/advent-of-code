from collections import defaultdict

def solver(line):
    index_by_char = defaultdict(list)

    for i, char in enumerate(line):
        if char == "?":
            continue
        index_by_char[char].append(i)
    
    if not index_by_char:
        return 1
    for i in range(len(index_by_char), len(line) + 1):
        solution = [""] * i
        has_solution = True
        for char, placements in index_by_char.items():
            if not has_solution:
                break
            for placement in placements:
                placed_char = solution[placement % i]
                if placed_char == char:
                    continue
                if placed_char == "":
                    solution[placement % i] = char
                    continue
                has_solution = False
                break
        if has_solution:
            return i
with open("4.txt") as f:
    lines = f.read().splitlines()
result = 0

for line in lines:
    result += solver(line)
print(result)
line = "".join(lines)

print(solver(line))