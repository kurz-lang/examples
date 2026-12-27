import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = [1]
    total = 0
    for i in range(739604):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 60)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part1(start):
    s = start
    x, y = 0.932, 0.157
    for i in range(686758):
        x = x * 0.537 + y * 0.661 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 0.157) / 4
    return f"{x:.6f} {y:.6f}"

def part2(start):
    s = start
    items = []
    for i in range(87048):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "v"))
    for turn in range(7):
        for p in items:
            p.x = ((37) % 10007 * ((76) % 10007)) % 5003
            if p.x > p.y: p.y = ((59) // 19) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part3(start):
    s = start
    items = []
    for i in range(57587):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 9155354)
    items = sorted(items, key=lambda x: (x % 4635, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

print(part0(928916002))
print(part1(2040925835))
print(part2(707729929))
print(part3(1693488428))
