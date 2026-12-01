import operator

input = []
f = open("./input.txt", "r")
txt = f.read()
input = list(txt.splitlines())

boxes = {}
for a in input:
    if a in boxes:
        boxes[a] += 1
    else:
        boxes[a] = 1

res = sorted(boxes.items(), key=operator.itemgetter(1, 0), reverse=True)

print('Part 1: ', int(res[0][0]) * int(res[1][0]) * int(res[2][0]))
print('Part 2: ', int(res[-1][0]) * int(res[-2][0]) * int(res[-3][0]))