import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "ctzlbhsvezrvggythvcxywllpyprxrssqemgkbvfayfmwrjzyivjnqkhxd"
    total = 0
    for i in range(199249):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 54
        part = line[a:a + 4]
        if "e" in part: total += len(part)
        elif part < "v": total -= a
        if part[0] == line[i % 58]: total += 5
    return total

def part1(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(152729):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 164, i % 186)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part2(start):
    s = start
    x, y = 1.852, 0.179
    for i in range(754593):
        x = x * 0.705 + y * 1.411 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 0.179) / 2
    return f"{x:.6f} {y:.6f}"

def part3(start):
    s = start
    line = "hqd xrrjxb wbz m pc fultj vszffqhl bpjvuhs vip moewfhjfr hgitpsa g tig zcbji"
    total = 0
    for turn in range(6924):
        words = line.split(" ")
        good = [w for w in words if len(w) > 5 or w.startswith("g")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("G", "")) + turn % 3
    return total

print(part0(1828801929))
print(part1(1298660045))
print(part2(175629188))
print(part3(626137326))
