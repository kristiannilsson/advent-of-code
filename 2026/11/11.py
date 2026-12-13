with open("11.txt") as f:
    lines = f.read().splitlines()

acc = 2026

def handle_line(acc, numbers, operator, conditional):
    if conditional:
        if conditional[1] == "<" and acc >= int(conditional[2]):
            return acc
        elif conditional[1] == ">" and acc <= int(conditional[2]):
            return acc

    if operator == "+":
        acc += int(numbers[1])
    if operator == "-":
        acc = int(numbers[0]) - acc
    return acc

for line in lines:
    sections = line.split()
    operator = sections[3]
    numbers = (sections[2], sections[4])
    conditional = None
    if len(sections) > 4:
        conditional = tuple(sections[6:9])
    acc = handle_line(acc, numbers, operator, conditional)

print(acc)