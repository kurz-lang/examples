import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    out = ""
    for i in range(118294):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 1379}{s % 4137}"
        if ((s) - (92)) % 9 != 2: out += "osoyj"
    return f"{len(out)} {out.count('s')} {out[1379:1409]}"

def part1(start):
    s = start
    line = "gdjdbytlddaozmkqiytkjjrllkfycrmqgkassdiyfvicrpwhwcqhollq"
    total = 0
    for i in range(211657):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 48
        part = line[a:a + 8]
        if "q" in part: total += len(part)
        elif part < "w": total -= a
        if part[0] == line[i % 56]: total += 5
    return total

def part2(start):
    s = start
    cells = [[(x * 1 + y * 9) % 903 for x in range(149)] for y in range(66)]
    for turn in range(14):
        for y in range(1, 65):
            for x in range(1, 148):
                cells[y][x] = (cells[y - 1][x] * 1 + cells[y][x + 1] * 9 + cells[y + 1][x - 1] + 2) % 903
    return sum(map(sum, cells))

def part3(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(179862):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"qyi{s // 1000 % 4299}"
        counts[key] += ((s) % 203) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

print(part0(1213591101))
print(part1(1808422986))
print(part2(804203516))
print(part3(318735968))
