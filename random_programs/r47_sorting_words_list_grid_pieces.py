import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(145609):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(s // 64 % 3323551)
    items = sorted(items, key=lambda x: (x % 3939, -x))
    total = 0
    for i, x in enumerate(items):
        total = (total * 7 + x * (i % 13)) % 1000003
    return total

def part1(start):
    s = start
    line = "yzi q ryccaf xyfnv lbq lci ardg pq tselyuxxq obz wzc xvxblkp jope ga jwkylwj duthzrkxa ncku zkw fjydnjixl yiyhmruz qxvwrjr rr i tehb olqfkzf hceorxv kzxnvlv"
    total = 0
    for turn in range(4415):
        words = line.split(" ")
        good = [w for w in words if len(w) > 4 or w.startswith("j")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("J", "as")) + turn % 3
    return total

def part2(start):
    s = start
    cells = [[(x * 9 + y * 3) % 385 for x in range(101)] for y in range(88)]
    for turn in range(12):
        for y in range(1, 87):
            for x in range(1, 100):
                cells[y][x] = (cells[y - 1][x] * 9 + cells[y][x + 1] * 3 + cells[y + 1][x - 1] + 0) % 385
    return sum(map(sum, cells))

def part3(start):
    s = start
    line = "fclfydawycrfelsmmrrhlkpmmdcpkjhorebamlaegtsqratvbnkoaj"
    total = 0
    for i in range(85002):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 52
        part = line[a:a + 2]
        if "c" in part: total += len(part)
        elif part < "e": total -= a
        if part[0] == line[i % 54]: total += 5
    return total

print(part0(489129668))
print(part1(706801200))
print(part2(682310157))
print(part3(168799533))
