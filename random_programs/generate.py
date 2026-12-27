"""gen.py COUNT FOLDER [SEED]: random programs, each in Kurz and in Python. Nothing is chosen by hand but the kinds of block."""
import random,sys,os
seed=int(sys.argv[3]) if len(sys.argv)>3 else int.from_bytes(os.urandom(6),"big"); R=random.Random(seed); out=sys.argv[2]; os.makedirs(out,exist_ok=True); open(out+"/seed.txt","w").write(str(seed))
ri=R.randint; ch=R.choice
def E(names,d=2):   # a whole-number calculation, the same in both languages
    if d==0 or R.random()<.2: return ch(names) if R.random()<.7 else str(ri(1,99))
    o=ch("+-*+-*/%"); a=E(names,d-1)
    if o=="/": return f"({a}) // {ri(2,40)}"
    if o=="%": return f"({a}) % {ri(2,997)}"
    b=E(names,d-1)
    return f"({a}) % 10007 * (({b}) % 10007)" if o=="*" else f"({a}) {o} ({b})"
def C(names): return f"({E(names,1)}) % {ri(2,9)} {ch(['==','<','>','!='])} {ri(0,4)}"
word=lambda a,b: "".join(R.choices("abcdefghijklmnopqrstuvwxyz",k=ri(a,b)))
NEXT="s = (s * 1103515245 + 12345) % 2147483648"
def numbers(n):
    N=ri(300000,1500000); M=ri(1000,10**6); e,f,c=E("abis"),E("abi"),C("abs")
    b=["a, b, total = 1, 2, 0",("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,f"    a = ({e}) % {M}",f"    if {c}: b = ({f}) % {M}","    total += a - b",("total","return total")]
    return b
def build_text(n):
    N=ri(50000,300000); k=ri(2,2000); w=word(1,9); l=ch(w); sep=ch(["-",", "," ","",";"]); c=C("is")
    return ['out = ""',("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,("    out += \"{i %% %d}%s{s %% %d}\""%(k,sep,k*3),"    out += f\"{i %% %d}%s{s %% %d}\""%(k,sep,k*3)),f'    if {c}: out += "{w}"',("\"{out.length} {out.count(\"%s\")} {out[%d..<%d]}\""%(l,k,k+30),"return f\"{len(out)} {out.count('%s')} {out[%d:%d]}\""%(l,k,k+30))]
def scan(n):
    w=word(12,40)+ch(["é","","ß",""])+" .,"; N=ri(4000,40000); x,y,z=R.sample(w,3); a,b=ri(2,9),ri(2,99)
    return [f'line = "{w}"',"a, b, hits = 0, 1, 0",("for turn in 0..<%d:"%N,"for turn in range(%d):"%N),"    for letter in line:",f'        if letter == "{x}": a += {a}',f'        elif letter == "{y}" or letter == "{z}": b = (b * {b} + a) % 99991',"        else: hits += 1",("\"{a} {b} {hits}\"","return f\"{a} {b} {hits}\"")]
def text_keys(n):
    N=ri(80000,400000); k=ri(20,30000); p,q=word(1,6),word(0,5); e=E("is",1)
    return [("counts = {}","counts = collections.defaultdict(int)"),("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,("    key = \"%s{s // 1000 %% %d}%s\""%(p,k,q),"    key = f\"%s{s // 1000 %% %d}%s\""%(p,k,q)),f"    counts[key] += ({e}) % 100","best, name = -1, \"\"",("for key, count in counts:","for key, count in counts.items():"),"    if count > best or count == best and key < name: best, name = count, key",("\"{counts.length} {best} {name}\"","return f\"{len(counts)} {best} {name}\"")]
def number_keys(n):
    N=ri(200000,900000); k=ri(50,60000); e=E("is",1)
    return [("counts = {}","counts = collections.defaultdict(int)"),("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,f"    counts[s // 512 % {k}] += ({e}) % 1000","total = 0",("for key, count in counts:","for key, count in counts.items():"),"    total = (total * 31 + key * count) % 1000003",("\"{counts.length} {total}\"","return f\"{len(counts)} {total}\"")]
def sorting(n):
    N=ri(30000,200000); k=ri(3,5000)
    return ["items = []",("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,f"    items.X(s // 64 % {ri(100,10**7)})",("items = items.sort(x => x %% %d, x => -x)"%k,"items = sorted(items, key=lambda x: (x %% %d, -x))"%k),"total = 0",("for i, x in items:","for i, x in enumerate(items):"),"    total = (total * 7 + x * (i % 13)) % 1000003",("total","return total")]
def grid(n):
    r,c=ri(30,160),ri(30,160); g=ri(5,40); a,b,d=ri(1,9),ri(1,9),ri(0,9); M=ri(2,1000)
    return [("cells = (0..<%d).map(y => (0..<%d).map(x => (x * %d + y * %d) %% %d))"%(r,c,a,b,M),"cells = [[(x * %d + y * %d) %% %d for x in range(%d)] for y in range(%d)]"%(a,b,M,c,r)),("for turn in 0..<%d:"%g,"for turn in range(%d):"%g),("    for y in 1..<%d:"%(r-1),"    for y in range(1, %d):"%(r-1)),("        for x in 1..<%d:"%(c-1),"        for x in range(1, %d):"%(c-1)),f"            cells[y][x] = (cells[y - 1][x] * {a} + cells[y][x + 1] * {b} + cells[y + 1][x - 1] + {d}) % {M}",("cells.map(.sum()).sum()","return sum(map(sum, cells))")]
def objects(n):
    N=ri(20000,120000); g=ri(2,12); e=E(["p.x","p.y","turn"],1); f=E(["p.x","p.y"],1)
    return ["items = []",("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,f"    items.X(Point(s % 1000, i % 777, \"{word(1,5)}\"))",("for turn in 0..<%d:"%g,"for turn in range(%d):"%g),"    for p in items:",f"        p.x = ({e}) % 5003",f"        if p.x > p.y: p.y = ({f}) % 4001","total = 0","for p in items: total += p.x * 3 - p.y",("total","return total")]
def decimals(n):
    N=ri(200000,900000); a,b,c=[round(R.uniform(.1,1.9),3) for _ in range(3)]
    return ["x, y = %s, %s"%(a,b),("for i in 0..<%d:"%N,"for i in range(%d):"%N),f"    x = x * {round(R.uniform(.2,.9),3)} + y * {c} / (1.0 + x * x)",f"    y = y * 0.5 + sqrt(x * x + {b}) / {ri(2,9)}",("\"{x:.6f} {y:.6f}\"","return f\"{x:.6f} {y:.6f}\"")]
def words_list(n):
    N=ri(1000,9000); W=" ".join(word(1,9) for _ in range(ri(8,30))); p=ch("abcdefghij"); q=ri(2,6); sep=ch([",","-"," | "])
    return [f'line = "{W}"',"total = 0",("for turn in 0..<%d:"%N,"for turn in range(%d):"%N),"    words = line.split(\" \")",("    good = words.where(w => w.length > %d or w.starts_with(\"%s\"))"%(q,p),"    good = [w for w in words if len(w) > %d or w.startswith(\"%s\")]"%(q,p)),("    joined = good.map(.upper()).join(\"%s\")"%sep,"    joined = \"%s\".join([w.upper() for w in good])"%sep),("    total += joined.replace(\"%s\", \"%s\").length + turn %% 3"%(p.upper(),word(0,4)),None),("total","return total")]
def pieces(n):
    w=word(20,60); N=ri(50000,300000); k=ri(1,9)
    return [f'line = "{w}"',"total = 0",("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,f"    a = s // 7 % {len(w)-k}",("    part = line[a..<a + %d]"%k,"    part = line[a:a + %d]"%k),("    if part.has(\"%s\"): total += part.length"%ch(w),None),f'    elif part < "{ch(w)}": total -= a',("    if part[0] == line[i %% %d]: total += 5"%len(w),"    if part[0] == line[i %% %d]: total += 5"%len(w)),("total","return total")]
def stack(n):
    N=ri(200000,900000); a,b=ri(2,5),ri(2,97)
    return ["items = [1]","total = 0",("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,(f"    if s // 256 % {a} != 0 or items.length < 3: items.add(s % {b})",f"    if s // 256 % {a} != 0 or len(items) < 3: items.append(s % {b})"),"    else: total += items.pop() * items.pop()",("\"{total} {items.length}\"","return f\"{total} {len(items)}\"")]
def pairs(n):
    N=ri(60000,300000); a,b=ri(5,200),ri(5,200)
    return [("seen = {}","seen = collections.defaultdict(int)"),("for i in 0..<%d:"%N,"for i in range(%d):"%N),"    "+NEXT,f"    seen[(s // 512 % {a}, i % {b})] += 1","total = 0",("for key, count in seen:","for key, count in seen.items():"),"    total = (total * 5 + key[0] * count + key[1]) % 1000003",("\"{seen.length} {total}\"","return f\"{len(seen)} {total}\"")]
B=[numbers,build_text,scan,text_keys,number_keys,sorting,grid,objects,decimals,words_list,pieces,stack,pairs]; names=set()
import re
def write(lang,blocks):
    L=["model Point(x: int, y: int, name: text)",""] if lang==0 else ["import collections","from math import sqrt","class Point:","    def __init__(p, x, y, name): p.x, p.y, p.name = x, y, name",""]
    known=[]
    for j,(b,s) in enumerate(blocks):
        L.append(f"part{j}(start: int) =" if lang==0 else f"def part{j}(start):"); made=set(["s"]); L.append("    s := start" if lang==0 else "    s = start")
        for x in b:
            t=x if isinstance(x,str) else x[lang]
            if t is None: t=x[0].replace(".length",")").replace("part.has(","(").replace("if (\"","if (\"")
            if lang==1 and not isinstance(x,str) and x[1] is None:
                t=re.sub(r'part\.has\((".")\): total \+= part\.length',r'\1 in part: total += len(part)',x[0]); t=re.sub(r'total \+= (joined\.replace\(.*?\))\.length',r'total += len(\1)',t)
            t=t.replace(".X(",".add(" if lang==0 else ".append(")
            if lang==0:
                m=re.match(r"^\s*((?:\w+)(?:, \w+)*) = ",t)
                if m and not set(m[1].split(", "))<=made: made|=set(m[1].split(", ")); t=t.replace(" = "," := ",1)
            L.append("    "+t)
        L.append("")
    for j,(b,s) in enumerate(blocks): L.append(f"print(part{j}({s}))")
    return "\n".join(L)+"\n"
for i in range(int(sys.argv[1])):
    k=[ch(B) for _ in range(ri(2,4))]; blocks=[(f(i),ri(1,2**31-1)) for f in k]; n="r%02d_%s"%(i+1,"_".join(f.__name__ for f in k))
    open(f"{out}/{n}.kurz","w",encoding="utf8",newline="\n").write(write(0,blocks)); open(f"{out}/{n}.py","w",encoding="utf8",newline="\n").write(write(1,blocks))
print("seed",seed,"programs",sys.argv[1])
