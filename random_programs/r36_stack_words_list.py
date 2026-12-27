import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = [1]
    total = 0
    for i in range(335765):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 2 != 0 or len(items) < 3: items.append(s % 46)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part1(start):
    s = start
    line = "a wyil jk gqhfrs pz o zarlwwewt tffjvcy jt qckcjt vtaakc uodwkar m pajblc"
    total = 0
    for turn in range(2494):
        words = line.split(" ")
        good = [w for w in words if len(w) > 5 or w.startswith("b")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("B", "mn")) + turn % 3
    return total

print(part0(1395487600))
print(part1(1132126758))
