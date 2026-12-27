import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    cells = [[(x * 2 + y * 7) % 348 for x in range(140)] for y in range(44)]
    for turn in range(27):
        for y in range(1, 43):
            for x in range(1, 139):
                cells[y][x] = (cells[y - 1][x] * 2 + cells[y][x + 1] * 7 + cells[y + 1][x - 1] + 8) % 348
    return sum(map(sum, cells))

def part1(start):
    s = start
    items = []
    for i in range(171054):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 4519016)
    items = sorted(items, key=lambda x: (x % 2743, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part2(start):
    s = start
    x, y = 1.703, 1.547
    for i in range(858898):
        x = x * 0.835 + y * 1.752 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.547) / 6
    return f"{x:.6f} {y:.6f}"

def part3(start):
    s = start
    cells = [[(x * 8 + y * 4) % 524 for x in range(136)] for y in range(112)]
    for turn in range(30):
        for y in range(1, 111):
            for x in range(1, 135):
                cells[y][x] = (cells[y - 1][x] * 8 + cells[y][x + 1] * 4 + cells[y + 1][x - 1] + 8) % 524
    return sum(map(sum, cells))

print(part0(61458982))
print(part1(185973247))
print(part2(149802612))
print(part3(1991810897))
