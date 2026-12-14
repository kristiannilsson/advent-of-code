import copy


with open("11.txt") as f:
    lines = f.read().splitlines()

acc = 2026
possibilities = [{acc}]

def handle_line(acc, candidates, numbers, operator, conditional):
    new_candidates = set()
    for candidate in candidates:
        positive_candidate = candidate - int(numbers[1]) if operator == "+" else None
        negative_candidate = int(numbers[0]) - candidate if operator == "-" else None
        if not conditional:
            if operator == "+":
                new_candidates.add(positive_candidate)
            if operator == "-":
                new_candidates.add(negative_candidate)
        else:
            if conditional[1] == "<":
                if candidate >= int(conditional[2]):
                    new_candidates.add(candidate)
                if operator == "-" and negative_candidate < int(conditional[2]):
                    new_candidates.add(negative_candidate)
                if operator == "+" and positive_candidate < int(conditional[2]):
                    new_candidates.add(positive_candidate)
            elif conditional[1] == ">":
                if candidate <= int(conditional[2]):
                    new_candidates.add(candidate)
                if operator == "-" and negative_candidate > int(conditional[2]):
                    new_candidates.add(negative_candidate)
                if operator == "+" and positive_candidate > int(conditional[2]):
                    new_candidates.add(positive_candidate)
    return new_candidates

for i, line in enumerate(lines[::-1]):
    sections = line.split()
    operator = sections[3]
    numbers = (sections[2], sections[4])
    conditional = None
    if len(sections) > 4:
        conditional = tuple(sections[6:9])
    new_candidates = handle_line(acc, possibilities[-1], numbers, operator, conditional)
    print(i, len(new_candidates))
    possibilities.append(new_candidates)

print(len(possibilities[-1]), possibilities[-1])