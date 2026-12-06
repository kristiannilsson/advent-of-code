from collections import deque

def calculator(n: int , operation: str) -> int:
    match operation[1]:
        case "*":
            return n * int(operation[2:-1])
        case "/":
            return n // int(operation[2:-1])
        case "b":
            n_string = str(n)
            if len(n_string) == 1:
                return 0
            return int(n_string[:-1])
        case "o":
            return int(oct(n)[2:])
        case _:
            n_string = str(n)
            if operation[2] == "]":
                return int(n_string + operation[1])
            return int(n_string.replace(operation[1], operation[4]))
with open("5.txt") as f:
    operations = f.readline().split()

possible_values = set()
stack = deque([(0, 0)])

while stack:
    n, iteration = stack.popleft()

    for operation in operations:
        new_n = calculator(n, operation)
        if new_n in possible_values:
            continue
        if iteration >= 3:
            continue
        stack.append((new_n, iteration + 1))
        possible_values.add(new_n)

result = 0
for number in possible_values:
    result += number

print(result)
