import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "dgunozofdtkié .,"
    a, b, hits = 0, 1, 0
    for turn in range(25955):
        for letter in line:
            if letter == "t": a += 3
            elif letter == "d" or letter == " ": b = (b * 79 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    items = [1]
    total = 0
    for i in range(580349):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 28)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part2(start):
    s = start
    items = []
    for i in range(95189):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 8299527)
    items = sorted(items, key=lambda x: (x % 2596, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part3(start):
    s = start
    line = "yg yokajx fsf zuktuvyx aeqjw npf ekxc dvsx eskimhqt guhg uwrf kletxm zzo slvqggvp"
    total = 0
    for turn in range(1034):
        words = line.split(" ")
        good = [w for w in words if len(w) > 4 or w.startswith("g")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("G", "")) + turn % 3
    return total

print(part0(840151861))
print(part1(1260313740))
print(part2(87215874))
print(part3(1567862405))
