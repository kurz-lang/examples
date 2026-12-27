import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "njmywe cpr nped zcr lnjc pej tmfqrumvr camc ai"
    total = 0
    for turn in range(7946):
        words = line.split(" ")
        good = [w for w in words if len(w) > 3 or w.startswith("i")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("I", "ag")) + turn % 3
    return total

def part1(start):
    s = start
    items = []
    for i in range(56254):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 3983646)
    items = sorted(items, key=lambda x: (x % 3193, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part2(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(291828):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"grb{s // 1000 % 25572}wgfab"
        counts[key] += ((i) + (i)) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

print(part0(390904287))
print(part1(1142644221))
print(part2(894261814))
