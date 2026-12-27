import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = [1]
    total = 0
    for i in range(646000):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 4 != 0 or len(items) < 3: items.append(s % 56)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part1(start):
    s = start
    cells = [[(x * 3 + y * 7) % 866 for x in range(31)] for y in range(105)]
    for turn in range(36):
        for y in range(1, 104):
            for x in range(1, 30):
                cells[y][x] = (cells[y - 1][x] * 3 + cells[y][x + 1] * 7 + cells[y + 1][x - 1] + 0) % 866
    return sum(map(sum, cells))

def part2(start):
    s = start
    cells = [[(x * 9 + y * 9) % 261 for x in range(77)] for y in range(75)]
    for turn in range(11):
        for y in range(1, 74):
            for x in range(1, 76):
                cells[y][x] = (cells[y - 1][x] * 9 + cells[y][x + 1] * 9 + cells[y + 1][x - 1] + 9) % 261
    return sum(map(sum, cells))

print(part0(608218020))
print(part1(1013025551))
print(part2(1135179524))
