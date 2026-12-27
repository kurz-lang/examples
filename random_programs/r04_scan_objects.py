import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "mmdveatiqvgdfudcerxh .,"
    a, b, hits = 0, 1, 0
    for turn in range(30427):
        for letter in line:
            if letter == "q": a += 2
            elif letter == "a" or letter == ",": b = (b * 21 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    items = []
    for i in range(103862):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "wh"))
    for turn in range(5):
        for p in items:
            p.x = (16) % 5003
            if p.x > p.y: p.y = ((p.x) % 10007 * ((p.x) % 10007)) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

print(part0(327245521))
print(part1(2078972325))
