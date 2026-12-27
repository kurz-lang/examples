import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = [1]
    total = 0
    for i in range(291826):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 70)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part1(start):
    s = start
    line = "b zq waludddq kseam bvckl oqrhrbtb nkmcciix xjhxweefi fyjcorbm nykaomj yungcwew oqmy jneaaj s kezwrzzpi vvblzwhh bhbxgdt xgpjn xvyudr edvfwfpcq hegde itwwsy c to"
    total = 0
    for turn in range(2862):
        words = line.split(" ")
        good = [w for w in words if len(w) > 5 or w.startswith("i")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("I", "mdp")) + turn % 3
    return total

print(part0(77224935))
print(part1(266533401))
