import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(165715):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 2556256)
    items = sorted(items, key=lambda x: (x % 2016, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part1(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1397987):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((62) - (63)) - ((i) + (i))) % 183504
        if ((s) - (91)) % 4 != 0: b = (((29) % 10007 * ((b) % 10007)) - ((8) % 435)) % 183504
        total += a - b
    return total

def part2(start):
    s = start
    out = ""
    for i in range(116447):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1738}-{s % 5214}"
        if ((i) - (4)) % 4 > 4: out += "mwfavyigk"
    return f"{len(out)} {out.count('m')} {out[1738:1768]}"

def part3(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(513925):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 27430] += ((i) % 10007 * ((s) % 10007)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

print(part0(349910776))
print(part1(189257376))
print(part2(2038568114))
print(part3(967648271))
