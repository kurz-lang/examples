import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    out = ""
    for i in range(179096):
        s = (s * 1103515245 + 12345) % 2147483648
        out += f"{i % 359} {s % 1077}"
        if ((40) % 555) % 4 == 4: out += "fild"
    return f"{len(out)} {out.count('i')} {out[359:389]}"

def part1(start):
    s = start
    line = "vuwoyvv stkieikfi ffxnmdzk tlnk kwxll crmeyzqq svfir ijvzwogct kbfjarehy geeyzky bawbdi lcyg n mwwrkq huxhm rzlrfj eocyadn nz uxec tuc ujd suymujgmk"
    total = 0
    for turn in range(6598):
        words = line.split(" ")
        good = [w for w in words if len(w) > 6 or w.startswith("e")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("E", "ksg")) + turn % 3
    return total

def part2(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(86416):
        s = (s * 1103515245 + 12345) % 2147483648
        key = f"cowo{s // 1000 % 21940}cnr"
        counts[key] += ((65) - (81)) % 100
    best, name = -1, ""
    for key, count in counts.items():
        if count > best or count == best and key < name: best, name = count, key
    return f"{len(counts)} {best} {name}"

print(part0(2071461633))
print(part1(1238469458))
print(part2(641722049))
