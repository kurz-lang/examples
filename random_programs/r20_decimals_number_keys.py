import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    x, y = 0.812, 0.515
    for i in range(571802):
        x = x * 0.774 + y * 0.499 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 0.515) / 2
    return f"{x:.6f} {y:.6f}"

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(452428):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 5759] += ((s) % 10007 * ((i) % 10007)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

print(part0(1171326775))
print(part1(420639575))
