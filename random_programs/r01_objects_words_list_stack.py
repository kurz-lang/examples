import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(33413):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "jxmpk"))
    for turn in range(9):
        for p in items:
            p.x = (p.y) % 5003
            if p.x > p.y: p.y = ((p.x) % 10007 * ((p.x) % 10007)) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part1(start):
    s = start
    line = "miqll qt ljhd ase wmw spufhadug muxr fxnguu ijdlol"
    total = 0
    for turn in range(5599):
        words = line.split(" ")
        good = [w for w in words if len(w) > 2 or w.startswith("b")]
        joined = " | ".join([w.upper() for w in good])
        total += len(joined.replace("B", "kx")) + turn % 3
    return total

def part2(start):
    s = start
    items = [1]
    total = 0
    for i in range(601766):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 38)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

print(part0(535668791))
print(part1(604337402))
print(part2(2118260978))
