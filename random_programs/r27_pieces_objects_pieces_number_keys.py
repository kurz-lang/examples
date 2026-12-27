import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "vxjxuwlrwnmyflxqtslijskuawtjcxursjylylkgdlwcgcnalyz"
    total = 0
    for i in range(268020):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 50
        part = line[a:a + 1]
        if "u" in part: total += len(part)
        elif part < "l": total -= a
        if part[0] == line[i % 51]: total += 5
    return total

def part1(start):
    s = start
    items = []
    for i in range(24032):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "wl"))
    for turn in range(9):
        for p in items:
            p.x = ((32) % 10007 * ((p.x) % 10007)) % 5003
            if p.x > p.y: p.y = ((p.x) % 144) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part2(start):
    s = start
    line = "njppgtesymdgcyfmnzbfdf"
    total = 0
    for i in range(242816):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 20
        part = line[a:a + 2]
        if "j" in part: total += len(part)
        elif part < "z": total -= a
        if part[0] == line[i % 22]: total += 5
    return total

def part3(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(380122):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 46446] += ((i) + (s)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

print(part0(867009611))
print(part1(332507570))
print(part2(149314603))
print(part3(412167378))
