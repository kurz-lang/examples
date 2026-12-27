import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "yilqwlezzguyaé .,"
    a, b, hits = 0, 1, 0
    for turn in range(24149):
        for letter in line:
            if letter == "q": a += 9
            elif letter == "a" or letter == "w": b = (b * 30 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    items = []
    for i in range(66313):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 7378785)
    items = sorted(items, key=lambda x: (x % 2740, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

print(part0(1591125152))
print(part1(876328049))
