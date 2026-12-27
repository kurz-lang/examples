import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(86370):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 132, i % 182)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(94638):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"df{s // 1000 % 26980}jgozw"
        counts[key] += ((50) + (s)) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

print(part0(755507434))
print(part1(1172906078))
