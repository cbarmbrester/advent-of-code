from collections import Counter

input = []
f = open("./input.txt", "r")
txt = f.read()
input = list(txt.splitlines())

key = ['r', 'o', 'y', 'g', 'b', 'v']
part1 = 0
part2 = 0
pos = 0

for a in input[0]:
    if key.index(a) > pos:
        part1 += abs(key.index(a) - pos)
    else:
        part1 += key.index(a) - pos + 6
    pos = key.index(a)

print('Part 1: ', part1)

counts = Counter(input[0])
key = ['r', 'v', 'b', 'g', 'y', 'o']

for a in key:
    if counts[a] > 0:
        part2 += (counts[a] * 6)
    part2 -= 1
part2 += 1
for a in key[::-1]:
    if counts[a] == 0:
        part2 += 1
    else:
        break
print('Part 2: ', part2)