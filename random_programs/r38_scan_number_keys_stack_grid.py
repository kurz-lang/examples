import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "zbzzypugxjpcdfxclefsagjusijcxww .,"
    a, b, hits = 0, 1, 0
    for turn in range(28332):
        for letter in line:
            if letter == "w": a += 8
            elif letter == "f" or letter == "b": b = (b * 38 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(848772):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 11500] += ((i) // 12) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

def part2(start):
    s = start
    items = [1]
    total = 0
    for i in range(430336):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 2 != 0 or len(items) < 3: items.append(s % 95)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part3(start):
    s = start
    cells = [[(x * 7 + y * 2) % 828 for x in range(157)] for y in range(103)]
    for turn in range(29):
        for y in range(1, 102):
            for x in range(1, 156):
                cells[y][x] = (cells[y - 1][x] * 7 + cells[y][x + 1] * 2 + cells[y + 1][x - 1] + 9) % 828
    return sum(map(sum, cells))

print(part0(1230642390))
print(part1(971475337))
print(part2(1990724659))
print(part3(1399410689))
