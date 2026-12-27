import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(106280):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "kbvuh"))
    for turn in range(4):
        for p in items:
            p.x = ((89) // 8) % 5003
            if p.x > p.y: p.y = ((67) + (p.x)) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part1(start):
    s = start
    out = ""
    for i in range(271935):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1059};{s % 3177}"
        if ((s) - (s)) % 2 > 1: out += "feazxspe"
    return f"{len(out)} {out.count('e')} {out[1059:1089]}"

print(part0(1288522871))
print(part1(1030831083))
