import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "lltlkosagfmlxtbgdshyunksgyhirkxiß .,"
    a, b, hits = 0, 1, 0
    for turn in range(7362):
        for letter in line:
            if letter == "a": a += 3
            elif letter == "l" or letter == "r": b = (b * 53 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    line = "petywmeiyahlwé .,"
    a, b, hits = 0, 1, 0
    for turn in range(12665):
        for letter in line:
            if letter == "t": a += 8
            elif letter == "a" or letter == "h": b = (b * 45 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part2(start):
    s = start
    line = "wbvwkfsvsdkgfpappxjrojhhhzvkufqasfsrß .,"
    a, b, hits = 0, 1, 0
    for turn in range(24885):
        for letter in line:
            if letter == "h": a += 6
            elif letter == "r" or letter == "z": b = (b * 45 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part3(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(162074):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 152, i % 62)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

print(part0(1397525512))
print(part1(1907725019))
print(part2(1767648983))
print(part3(988079472))
