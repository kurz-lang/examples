import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "qmuhmtboppanrpqupxezfdgslryccosxqdvsrazhad"
    total = 0
    for i in range(235830):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 35
        part = line[a:a + 7]
        if "h" in part: total += len(part)
        elif part < "t": total -= a
        if part[0] == line[i % 42]: total += 5
    return total

def part1(start):
    s = start
    items = []
    for i in range(107796):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "us"))
    for turn in range(10):
        for p in items:
            p.x = (turn) % 5003
            if p.x > p.y: p.y = (p.x) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part2(start):
    s = start
    items = []
    for i in range(109584):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 272670)
    items = sorted(items, key=lambda x: (x % 4649, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part3(start):
    s = start
    line = "ebmhiippklxwswhxlclmyxdiqixwmtarqoglsrbsvjzfw"
    total = 0
    for i in range(205991):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 44
        part = line[a:a + 1]
        if "s" in part: total += len(part)
        elif part < "i": total -= a
        if part[0] == line[i % 45]: total += 5
    return total

print(part0(501559317))
print(part1(1746700741))
print(part2(55101983))
print(part3(1049762734))
