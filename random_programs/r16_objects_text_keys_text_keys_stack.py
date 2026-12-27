import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(106489):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "do"))
    for turn in range(9):
        for p in items:
            p.x = ((p.y) - (32)) % 5003
            if p.x > p.y: p.y = (p.y) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(85799):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"tsvj{s // 1000 % 15576}n"
        counts[key] += (49) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

def part2(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(398292):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"shckz{s // 1000 % 17372}gd"
        counts[key] += ((63) % 10007 * ((i) % 10007)) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

def part3(start):
    s = start
    items = [1]
    total = 0
    for i in range(850719):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 3 != 0 or len(items) < 3: items.append(s % 61)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

print(part0(8679357))
print(part1(195557367))
print(part2(825134071))
print(part3(1477804518))
