import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "xt qmrkshtpl dmatawp q im h jndin krqgc yrhypl dmocvifqm w zr"
    total = 0
    for turn in range(7455):
        words = line.split(" ")
        good = [w for w in words if len(w) > 6 or w.startswith("b")]
        joined = " | ".join([w.upper() for w in good])
        total += len(joined.replace("B", "cl")) + turn % 3
    return total

def part1(start):
    s = start
    line = "qswnrhuohwcsusimblhaequvß .,"
    a, b, hits = 0, 1, 0
    for turn in range(19946):
        for letter in line:
            if letter == "w": a += 4
            elif letter == "s" or letter == "a": b = (b * 14 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part2(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1177321):
        s = (s * 1103515245 + 12345) % 2147483648
        a = ((29) + ((i) + (a))) % 765279
        if ((6) - (a)) % 3 != 1: b = (((i) + (b)) // 15) % 765279
        total += a - b
    return total

print(part0(54747308))
print(part1(1705154409))
print(part2(272320537))
