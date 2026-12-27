import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(677236):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((i) % 10007 * ((a) % 10007)) - ((29) % 149)) % 38802
        if ((59) - (s)) % 9 < 0: b = (((10) + (b)) % 231) % 38802
        total += a - b
    return total

def part1(start):
    s = start
    items = []
    for i in range(25744):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "rbgz"))
    for turn in range(4):
        for p in items:
            p.x = ((turn) + (p.x)) % 5003
            if p.x > p.y: p.y = ((p.x) + (9)) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part2(start):
    s = start
    items = []
    for i in range(61900):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 1806765)
    items = sorted(items, key=lambda x: (x % 1736, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part3(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(328766):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 54064] += ((94) + (i)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

print(part0(1804701755))
print(part1(1017829867))
print(part2(1793536914))
print(part3(1989305492))
