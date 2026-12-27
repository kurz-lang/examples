import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    cells = [[(x * 7 + y * 9) % 614 for x in range(158)] for y in range(43)]
    for turn in range(36):
        for y in range(1, 42):
            for x in range(1, 157):
                cells[y][x] = (cells[y - 1][x] * 7 + cells[y][x + 1] * 9 + cells[y + 1][x - 1] + 4) % 614
    return sum(map(sum, cells))

def part1(start):
    s = start
    cells = [[(x * 1 + y * 6) % 347 for x in range(85)] for y in range(149)]
    for turn in range(24):
        for y in range(1, 148):
            for x in range(1, 84):
                cells[y][x] = (cells[y - 1][x] * 1 + cells[y][x + 1] * 6 + cells[y + 1][x - 1] + 7) % 347
    return sum(map(sum, cells))

print(part0(41467609))
print(part1(1728933237))
