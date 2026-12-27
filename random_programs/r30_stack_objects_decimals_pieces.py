import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = [1]
    total = 0
    for i in range(668486):
        s = (s * 1103515245 + 12345) % 2147483648
        if s // 256 % 5 != 0 or len(items) < 3: items.append(s % 67)
        else: total += items.pop() * items.pop()
    return f"{total} {len(items)}"

def part1(start):
    s = start
    items = []
    for i in range(72303):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "hbk"))
    for turn in range(12):
        for p in items:
            p.x = ((turn) // 37) % 5003
            if p.x > p.y: p.y = (p.y) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part2(start):
    s = start
    x, y = 0.831, 0.549
    for i in range(440798):
        x = x * 0.7 + y * 1.159 / (1.0 + x * x)
        y = y * 0.5 + sqrt(x * x + 0.549) / 2
    return f"{x:.6f} {y:.6f}"

def part3(start):
    s = start
    line = "tdcgsariuarcsbypgevmdaxkocfoikfylgqyarydkqrowr"
    total = 0
    for i in range(116419):
        s = (s * 1103515245 + 12345) % 2147483648
        a = s // 7 % 41
        part = line[a:a + 5]
        if "r" in part: total += len(part)
        elif part < "r": total -= a
        if part[0] == line[i % 46]: total += 5
    return total

print(part0(124455415))
print(part1(458986929))
print(part2(1107726146))
print(part3(966852748))
