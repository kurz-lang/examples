import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "wfcbpszdnzlioabvcitlbzwludpigntpzae"
    total = 0
    for i in range(104268):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 32
        part = line[a:a + 3]
        if "i" in part: total += len(part)
        elif part < "i": total -= a
        if part[0] == line[i % 35]: total += 5
    return total

def part1(start):
    s = start
    items = []
    for i in range(98911):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "evt"))
    for turn in range(7):
        for p in items:
            p.x = ((p.x) - (p.y)) % 5003
            if p.x > p.y: p.y = ((p.x) % 10007 * ((56) % 10007)) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part2(start):
    s = start
    out = ""
    for i in range(284613):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1747}, {s % 5241}"
        if ((i) % 872) % 4 < 4: out += "fpbwahz"
    return f"{len(out)} {out.count('b')} {out[1747:1777]}"

def part3(start):
    s = start
    items = []
    for i in range(112911):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 4072180)
    items = sorted(items, key=lambda x: (x % 3965, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

print(part0(1603566246))
print(part1(647231285))
print(part2(154536493))
print(part3(547305314))
