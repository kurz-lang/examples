import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(39454):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "rkjek"))
    for turn in range(4):
        for p in items:
            p.x = ((p.y) - (turn)) % 5003
            if p.x > p.y: p.y = ((p.x) % 380) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part1(start):
    s = start
    items = [1]
    total = 0
    for i in range(516417):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 2 != 0 or len(items) < 3: items.append(s % 84)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

print(part0(1751870845))
print(part1(564244135))
