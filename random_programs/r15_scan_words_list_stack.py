import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "tzwwcfxlgzfmffwkahgtxcmsxkiciryomciv .,"
    a, b, hits = 0, 1, 0
    for turn in range(32208):
        for letter in line:
            if letter == "m": a += 9
            elif letter == "v" or letter == "w": b = (b * 38 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part1(start):
    s = start
    line = "ztq inuwlski jyw ynfbm jhnanpeh kctaje oaz f ioi tkwpwa zajycsv ck"
    total = 0
    for turn in range(5776):
        words = line.split(" ")
        good = [w for w in words if len(w) > 6 or w.startswith("i")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("I", "mybm")) + turn % 3
    return total

def part2(start):
    s = start
    items = [1]
    total = 0
    for i in range(823956):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 4)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

print(part0(988283293))
print(part1(946352986))
print(part2(206545219))
