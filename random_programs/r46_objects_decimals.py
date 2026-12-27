import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(108246):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "oitfe"))
    for turn in range(8):
        for p in items:
            p.x = ((28) - (p.x)) % 5003
            if p.x > p.y: p.y = (p.y) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part1(start):
    s = start
    x, y = 0.865, 1.57
    for i in range(589692):
        x = x * 0.816 + y * 0.197 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.57) / 2
    return f"{x:.6f} {y:.6f}"

print(part0(482517217))
print(part1(1248075190))
