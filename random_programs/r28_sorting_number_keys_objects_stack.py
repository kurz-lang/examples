import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(159630):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 8407694)
    items = sorted(items, key=lambda x: (x % 3585, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(546170):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 4000] += ((s) - (i)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

def part2(start):
    s = start
    items = []
    for i in range(42440):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "vke"))
    for turn in range(2):
        for p in items:
            p.x = (p.x) % 5003
            if p.x > p.y: p.y = ((30) % 10007 * ((80) % 10007)) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part3(start):
    s = start
    items = [1]
    total = 0
    for i in range(299770):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 3 != 0 or len(items) < 3: items.append(s % 39)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

print(part0(585497930))
print(part1(616443751))
print(part2(561081827))
print(part3(975216168))
