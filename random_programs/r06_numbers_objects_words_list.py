import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(663994):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((i) % 10007 * ((i) % 10007)) - ((b) % 10007 * ((i) % 10007))) % 957947
        if (a) % 8 > 1: b = (((88) % 10007 * ((b) % 10007)) % 111) % 957947
        total += a - b
    return total

def part1(start):
    s = start
    items = []
    for i in range(117166):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "awl"))
    for turn in range(4):
        for p in items:
            p.x = ((p.y) + (turn)) % 5003
            if p.x > p.y: p.y = (p.x) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part2(start):
    s = start
    line = "eqs cympdp mykerblpr aevqp um xqmqzhpv rpetzujne zwyidr ntwhhgzhj vfplynexw xjdpsdan ltrdljcwd meizon"
    total = 0
    for turn in range(1027):
        words = line.split(" ")
        good = [w for w in words if len(w) > 3 or w.startswith("h")]
        joined = " | ".join([w.upper() for w in good])
        total += len(joined.replace("H", "p")) + turn % 3
    return total

print(part0(1270982007))
print(part1(541315161))
print(part2(1945545324))
