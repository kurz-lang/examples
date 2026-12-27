import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(1393011):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((a) + (97)) - ((s) % 10007 * ((96) % 10007))) % 268920
        if ((s) + (s)) % 5 > 1: b = (((46) % 431) - ((b) % 10007 * ((i) % 10007))) % 268920
        total += a - b
    return total

def part1(start):
    s = start
    line = "udwikaek kvthndm swsazjgx hdcibnvnq uoc fqnaoq ymqvzacmc zmsvdk igsr p c vsl x haex kgxlbw mxnzokrf"
    total = 0
    for turn in range(4218):
        words = line.split(" ")
        good = [w for w in words if len(w) > 2 or w.startswith("i")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("I", "")) + turn % 3
    return total

def part2(start):
    s = start
    x, y = 0.351, 1.321
    for i in range(373236):
        x = x * 0.896 + y * 1.748 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.321) / 8
    return f"{x:.6f} {y:.6f}"

def part3(start):
    s = start
    counts = collections.defaultdict(int)
    for i in range(781735):
        s = (s * 1103515245 + 12345) % 2147483648
        counts[s // 512 % 57225] += ((26) + (i)) % 1000
    total = 0
    for key, count in counts.items():
        total = (total * 31 + key * count) % 1000003
    return f"{len(counts)} {total}"

print(part0(842019499))
print(part1(338560228))
print(part2(800888454))
print(part3(1634471395))
