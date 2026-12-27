import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "ylxfbamnijfhpueltewfbzxudukzmrpummß .,"
    a, b, hits = 0, 1, 0
    for turn in range(12387):
        for letter in line:
            if letter == "r": a += 8
            elif letter == "k" or letter == "x": b = (b * 11 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(841968):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((90) - (48)) - ((s) - (i))) % 464143
        if (s) % 9 != 2: b = (((i) // 10) - ((77) % 10007 * ((i) % 10007))) % 464143
        total += a - b
    return total

def part2(start):
    s = start
    items = [1]
    total = 0
    for i in range(735347):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 2 != 0 or len(items) < 3: items.append(s % 36)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part3(start):
    s = start
    line = "vyks ddrh ppjuma e oynwkwqlf br dae xjp np kwez wrv ddiihth judrdqn oe"
    total = 0
    for turn in range(8287):
        words = line.split(" ")
        good = [w for w in words if len(w) > 4 or w.startswith("b")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("B", "aq")) + turn % 3
    return total

print(part0(1258807680))
print(part1(2035189025))
print(part2(8312344))
print(part3(1215629370))
