import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "xhtcis duesiqghc tiykeefki h mkqvhntp jkrdibtck qpehkj zuo xcrgsjv zlyxnnks mirzjkt lilu dyo lvegx sfexzpzql hxoymaey ijjznunyf"
    total = 0
    for turn in range(1853):
        words = line.split(" ")
        good = [w for w in words if len(w) > 2 or w.startswith("e")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("E", "uj")) + turn % 3
    return total

def part1(start):
    s = start
    cells = [[(x * 6 + y * 7) % 274 for x in range(152)] for y in range(35)]
    for turn in range(8):
        for y in range(1, 34):
            for x in range(1, 151):
                cells[y][x] = (cells[y - 1][x] * 6 + cells[y][x + 1] * 7 + cells[y + 1][x - 1] + 5) % 274
    return sum(map(sum, cells))

def part2(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1174368):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((s) % 10007 * ((7) % 10007)) - ((97) % 10007 * ((b) % 10007))) % 498515
        if ((b) - (a)) % 9 == 4: b = (((a) - (50)) % 10007 * (((b) - (i)) % 10007)) % 498515
        total += a - b
    return total

print(part0(1623021144))
print(part1(728384606))
print(part2(1182573605))
