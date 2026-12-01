from collections import defaultdict
import heapq

with open("1.txt") as f:
    lines = f.readlines()

counts = defaultdict(int)
for line in lines:
    num = int(line)
    counts[num] += 1

h = []

for key, value in counts.items():
    if len(h) < 3:
        heapq.heappush(h, (value, key))
        continue
    if value > h[0][0]:
        heapq.heappushpop(h, (value, key))

print(h[0][1]*h[1][1]*h[2][1])
#######
counts = defaultdict(int)
for line in lines:
    num = int(line)
    counts[num] += 1

h = []
for key, value in counts.items():
    if len(h) < 3:
        heapq.heappush_max(h, (value, key))
        continue
    if value < h[0][0]:
        heapq.heappushpop_max(h, (value, key))

print(h[0][1]*h[1][1]*h[2][1])