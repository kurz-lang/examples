import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    out = ""
    for i in range(116772):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1844} {s % 5532}"
        if ((99) % 10007 * ((i) % 10007)) % 4 < 4: out += "lnb"
    return f"{len(out)} {out.count('n')} {out[1844:1874]}"

def part1(start):
    s = start
    out = ""
    for i in range(268009):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1452};{s % 4356}"
        if ((s) + (i)) % 6 != 1: out += "dbpdzl"
    return f"{len(out)} {out.count('l')} {out[1452:1482]}"

print(part0(453837581))
print(part1(2059530729))
