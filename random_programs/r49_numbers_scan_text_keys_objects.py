import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1100547):
        s = (s * 1103515245 + 12345) % 2147483648
        a = ((70) % 703) % 957886
        if ((b) % 547) % 5 > 3: b = (((a) % 2) - ((i) + (61))) % 957886
        total += a - b
    return total

def part1(start):
    s = start
    line = "cynhnjwtarzhgrvxkepvnublzyephzru .,"
    a, b, hits = 0, 1, 0
    for turn in range(8558):
        for letter in line:
            if letter == "z": a += 3
            elif letter == "a" or letter == ",": b = (b * 23 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part2(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(220079):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"s{s // 1000 % 29052}wqb"
        counts[key] += ((i) % 121) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

def part3(start):
    s = start
    items = []
    for i in range(44506):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "ktj"))
    for turn in range(5):
        for p in items:
            p.x = ((turn) + (p.y)) % 5003
            if p.x > p.y: p.y = (p.y) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

print(part0(916692227))
print(part1(1711068809))
print(part2(2119026481))
print(part3(749853018))
