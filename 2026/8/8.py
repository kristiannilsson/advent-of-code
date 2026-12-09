import math


with open("8.txt") as f:
    lines = f.read().splitlines()

seed = lines[0].split(":")[1].strip()
password_start = int(lines[1].split(":")[1].strip()) + 100000000000000
password_length = int(lines[2].split(":")[1].strip())

index = 0

def calculate_required_iterations(x):
    lowest_answer = -1/2 + math.sqrt(2*x -9.95)
    return math.ceil(lowest_answer)

def get_password_length(n):
    return int(n**2 / 2 + n / 2 + 5)

iterations = calculate_required_iterations(password_start + password_length)
print(iterations)
for i in range(iterations):
    seed += seed[i:2*i+1][::-1]


start_index = get_password_length(iterations - 1)
offset = password_start - start_index - 1
print(seed[start_index+offset:start_index+offset+password_length])