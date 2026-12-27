import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(247672):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 36, i % 134)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part1(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(813739):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 44864] += ((i) - (i)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

def part2(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(280596):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 146, i % 97)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part3(start):
    s = start
    line = "boohr ii ypbkrez e ukvw v zhrrkc kqhxnjl zpy wensszke loly y ba"
    total = 0
    for turn in range(4894):
        words = line.split(" ")
        good = [w for w in words if len(w) > 2 or w.startswith("h")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("H", "j")) + turn % 3
    return total

print(part0(66006222))
print(part1(700431932))
print(part2(84380882))
print(part3(2066441383))
