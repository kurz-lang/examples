import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    cells = [[(x * 6 + y * 1) % 944 for x in range(45)] for y in range(47)]
    for turn in range(33):
        for y in range(1, 46):
            for x in range(1, 44):
                cells[y][x] = (cells[y - 1][x] * 6 + cells[y][x + 1] * 1 + cells[y + 1][x - 1] + 5) % 944
    return sum(map(sum, cells))

def part1(start):
    s = start
    seen = collections.defaultdict(int)
    for i in range(150564):
        s = (s * 1103515245 + 12345) % 2147483648
        seen[(s // 512 % 66, i % 37)] += 1
    total = 0
    for key, count in seen.items():
        total = (total * 5 + key[0] * count + key[1]) % 1000003
    return f"{len(seen)} {total}"

def part2(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(869871):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 29115] += ((s) + (s)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

def part3(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(364459):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"v{s // 1000 % 22054}uqpek"
        counts[key] += ((s) - (i)) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

print(part0(1383191602))
print(part1(2078230738))
print(part2(654418719))
print(part3(1083317714))
