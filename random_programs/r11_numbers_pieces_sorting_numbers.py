import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(761007):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((b) % 10007 * ((a) % 10007)) // 11) % 539085
        if ((a) - (a)) % 4 > 3: b = (((i) + (63)) - ((i) % 61)) % 539085
        total += a - b
    return total

def part1(start):
    s = start
    line = "lpflascxfurhkwtccgklunzfzmfjtauusghojiuuayobnsxgrpanirqzz"
    total = 0
    for i in range(254541):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 53
        part = line[a:a + 4]
        if "g" in part: total += len(part)
        elif part < "k": total -= a
        if part[0] == line[i % 57]: total += 5
    return total

def part2(start):
    s = start
    items = []
    for i in range(31990):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 8725283)
    items = sorted(items, key=lambda x: (x % 1097, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part3(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1065731):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((a) % 10007 * ((s) % 10007)) % 10007 * (((s) // 5) % 10007)) % 370685
        if ((a) + (b)) % 5 < 0: b = (a) % 370685
        total += a - b
    return total

print(part0(954809865))
print(part1(1381260311))
print(part2(919732995))
print(part3(1133610996))
