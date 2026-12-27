import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    x, y = 1.667, 1.548
    for i in range(645240):
        x = x * 0.679 + y * 0.559 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.548) / 4
    return f"{x:.6f} {y:.6f}"

def part1(start):
    s = start
    x, y = 1.613, 1.897
    for i in range(738519):
        x = x * 0.34 + y * 1.773 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.897) / 7
    return f"{x:.6f} {y:.6f}"

def part2(start):
    s = start
    items = []
    for i in range(59127):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 6227211)
    items = sorted(items, key=lambda x: (x % 3965, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part3(start):
    s = start
    out = ""
    for i in range(183358):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1607}{s % 4821}"
        if (i) % 7 < 4: out += "wdhkqdnc"
    return f"{len(out)} {out.count('h')} {out[1607:1637]}"

print(part0(1402498396))
print(part1(1360913863))
print(part2(2068465238))
print(part3(803923046))
