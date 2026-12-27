import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "nv idktnnu srnbnbb smoq fxqeyfha whuhgmvta aw uuqwazip"
    total = 0
    for turn in range(1820):
        words = line.split(" ")
        good = [w for w in words if len(w) > 6 or w.startswith("h")]
        joined = " | ".join([w.upper() for w in good])
        total += len(joined.replace("H", "")) + turn % 3
    return total

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(291504):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"u{s // 1000 % 9105}fg"
        counts[key] += ((s) % 507) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

def part2(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(227145):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 46, i % 81)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

print(part0(1805429995))
print(part1(1535017920))
print(part2(180019995))
