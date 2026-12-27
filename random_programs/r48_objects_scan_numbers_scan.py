import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    items = []
    for i in range(61822):
        s = (s * 1103515245 + 12345) % 2147483648
        items.append(Point(s % 1000, i % 777, "jvj"))
    for turn in range(5):
        for p in items:
            p.x = ((66) // 20) % 5003
            if p.x > p.y: p.y = ((p.y) // 38) % 4001
    total = 0
    for p in items: total += p.x * 3 - p.y
    return total

def part1(start):
    s = start
    line = "fnoiasxrbrxwfukzqagrdspsxgnortfgbrqoqyjß .,"
    a, b, hits = 0, 1, 0
    for turn in range(5131):
        for letter in line:
            if letter == "g": a += 9
            elif letter == "b" or letter == "ß": b = (b * 88 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

def part2(start):
    s = start
    a, b, total = 1, 2, 0
    for i in range(354903):
        s = (s * 1103515245 + 12345) % 2147483648
        a = (((a) + (34)) % 256) % 546994
        if ((s) - (a)) % 5 != 2: b = (((b) - (a)) % 10007 * (((b) % 193) % 10007)) % 546994
        total += a - b
    return total

def part3(start):
    s = start
    line = "hjlhgqqignccaikdylwbké .,"
    a, b, hits = 0, 1, 0
    for turn in range(6160):
        for letter in line:
            if letter == "i": a += 9
            elif letter == " " or letter == "q": b = (b * 2 + a) % 99991
            else: hits += 1
    return f"{a} {b} {hits}"

print(part0(1647141352))
print(part1(864216970))
print(part2(1704989711))
print(part3(1054395401))
