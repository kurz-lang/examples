import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    x, y = 0.193, 1.544
    for i in range(464870):
        x = x * 0.768 + y * 1.849 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 1.544) / 2
    return f"{x:.6f} {y:.6f}"

def part1(start):
    s = start
    items = [1]
    total = 0
    for i in range(684275):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 59)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part2(start):
    s = start
    line = "qtdxekly gut m txm czewixt zde gtvntdv bvfefg plokuj taki jisqhkjbw ack qgkjgalzf uqjvowyl fvkxwhnge ps vuosecocm mlsqdezcg eoovqv pnajpdi hwdvj fiwe xiwtxo zvgglb hy detfju ropbjdsn"
    total = 0
    for turn in range(3288):
        words = line.split(" ")
        good = [w for w in words if len(w) > 5 or w.startswith("h")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("H", "gy")) + turn % 3
    return total

print(part0(1870118804))
print(part1(1941436443))
print(part2(552116373))
