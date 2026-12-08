import re, sys, io
tex = io.open(sys.argv[1], encoding="utf-8").read().split("\n")
aux = io.open(sys.argv[2], encoding="utf-8").read()
num = {}
for m in re.finditer(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}", aux):
    num[m.group(1)] = m.group(2)
kind = lambda l: ("Prop" if l.startswith("prop:") else "Def" if l.startswith("def:") else "Lem" if l.startswith("lem:") else "Conj" if l.startswith("conj:") else "Fig" if l.startswith("fig:") else "eq" if l.startswith("eq:") else "App" if l.startswith("app:") else "§")
n = 0
for i, line in enumerate(tex, 1):
    for m in re.finditer(r"\\(eq)?ref\{([^}]*)\}", line):
        n += 1
        lab = m.group(2)
        a = max(0, m.start() - 70); b = min(len(line), m.end() + 45)
        ctx = line[a:m.start()] + "[" + kind(lab) + " " + num.get(lab, "??") + "]" + line[m.end():b]
        ctx = re.sub(r"\s+", " ", ctx)
        print(f"{i}: {ctx}")
print("total", n)
