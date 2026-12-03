# K1: complete join of record algebras = 2^{|F(Theta)|}; B_i cap B_j = 2^{#meet classes}.
import random
random.seed(1)

def closure(gens, n):
    full = (1 << n) - 1
    S = set(gens) | {0, full}
    changed = True
    while changed:
        changed = False
        cur = list(S)
        new = set()
        for a in cur:
            c = full ^ a
            if c not in S: new.add(c)
        for i in range(len(cur)):
            for j in range(i + 1, len(cur)):
                m = cur[i] & cur[j]
                if m not in S: new.add(m)
        if new:
            S |= new; changed = True
    return S

def saturated_sets(f, n):
    # all subsets of Theta that are unions of f-fibres, by brute force
    out = set()
    for s in range(1 << n):
        ok = True
        for x in range(n):
            for y in range(n):
                if f[x] == f[y] and ((s >> x) & 1) != ((s >> y) & 1):
                    ok = False; break
            if not ok: break
        if ok: out.add(s)
    return out

def meet_classes(f, g, n):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for x in range(n):
        for y in range(n):
            if f[x] == f[y] or g[x] == g[y]:
                parent[find(x)] = find(y)
    return len({find(x) for x in range(n)})

bad = 0; cases = 0
for t in range(300):
    n = random.randint(1, 7)
    K = 3
    maps = [[random.randrange(random.randint(1, 3)) for _ in range(n)] for _ in range(K)]
    algs = [saturated_sets(f, n) for f in maps]
    gens = set().union(*algs)
    J = closure(gens, n)
    joint_image = {tuple(f[x] for f in maps) for x in range(n)}
    if len(J) != 2 ** len(joint_image): bad += 1; print("join mismatch", n, maps, len(J), len(joint_image))
    for i in range(K):
        for j in range(i + 1, K):
            inter = algs[i] & algs[j]
            mc = meet_classes(maps[i], maps[j], n)
            if len(inter) != 2 ** mc: bad += 1; print("meet mismatch", maps[i], maps[j])
    cases += 1
print("cases", cases, "mismatches", bad)
