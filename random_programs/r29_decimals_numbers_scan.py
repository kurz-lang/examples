import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    x, y = 0.677, 1.305
    for i in range(493195):
        x = x * 0.754 + y * 0.891 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.305) / 8
    return f"{x:.6f} {y:.6f}"

def part1(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1098229):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (b) % 712955
        if (b) % 9 != 1: b = (((27) + (a)) % 792) % 712955
        total += a - b
    return total

def part2(start):
    s = start
    line = "wkzieznxhvvpbmacemxemjß .,"
    a, b, hits = 0, 1, 0
    for turn in range(25086):
        for letter in line:
            if letter == ".": a += 5
            elif letter == "j" or letter == "n": b = (b * 34 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

print(part0(1843761538))
print(part1(877328787))
print(part2(893698225))
