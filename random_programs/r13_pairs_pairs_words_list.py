import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(82315):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 14, i % 42)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part1(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(88718):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 135, i % 32)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part2(start):
    s = start
    line = "kymbshzi mvmi gbwdld n ywd njcpqwlxf fzfev qi wuaqut woozqk vkwgfs prpuo jemgmhces nbklwtvus hdntduq tkgau zi jpfdkxyh bbe z iwrxdukwu"
    total = 0
    for turn in range(5900):
        words = line.split(" ")
        good = [w for w in words if len(w) > 3 or w.startswith("d")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("D", "")) + turn % 3
    return total

print(part0(1823696335))
print(part1(743533634))
print(part2(1553783465))
