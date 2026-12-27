import collections
from math import sqrt
class Point:
    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name

def part0(start):
    s = start
    line = "ruxxtcpj jjfwxjjw sxpzd wiab a olw vyfweony dxvva fkeq qznxzo xsogiy usfnaaacp npvudy nsr ohcsd hutct bbdadleht wzkv atil pw nioucter jxzskbe hjffre nquiptfsp yryhwc usrvd qtqqfhui"
    total = 0
    for turn in range(6347):
        words = line.split(" ")
        good = [w for w in words if len(w) > 6 or w.startswith("c")]
        joined = ",".join([w.upper() for w in good])
        total += len(joined.replace("C", "")) + turn % 3
    return total

def part1(start):
    s = start
    line = "lcfrx jzozlcnmm vcal iis gc nahq ogopjl rfalykki mfohtdao jubavrjwg sccini d cekby kvhkbplak ctobive fdgom tlujwbcpk fmxsp wy ykqb gl wdksz vuephqacf msksonqhw asy ueopyi q upiqje dpbxn"
    total = 0
    for turn in range(6320):
        words = line.split(" ")
        good = [w for w in words if len(w) > 5 or w.startswith("a")]
        joined = "-".join([w.upper() for w in good])
        total += len(joined.replace("A", "fike")) + turn % 3
    return total

print(part0(452549624))
print(part1(572642105))
