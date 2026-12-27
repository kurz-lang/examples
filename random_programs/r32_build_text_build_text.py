import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    out = ""
    for i in range(268393):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1391}{s % 4173}"
        if ((31) + (s)) % 4 < 4: out += "a"
    return f"{len(out)} {out.count('a')} {out[1391:1421]}"

def part1(start):
    s = start
    out = ""
    for i in range(100122):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 632}, {s % 1896}"
        if ((i) - (s)) % 8 != 1: out += "fwjneeld"
    return f"{len(out)} {out.count('w')} {out[632:662]}"

print(part0(1831210760))
print(part1(886324924))
