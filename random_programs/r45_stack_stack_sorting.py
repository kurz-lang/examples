import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = [1]
    total = 0
    for i in range(430562):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 4 != 0 or len(items) < 3: items.append(s % 54)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part1(start):
    s = start
    items = [1]
    total = 0
    for i in range(707393):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 61)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part2(start):
    s = start
    items = []
    for i in range(123361):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 2229858)
    items = sorted(items, key=lambda x: (x % 3603, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

print(part0(257244073))
print(part1(1736131162))
print(part2(321649220))
