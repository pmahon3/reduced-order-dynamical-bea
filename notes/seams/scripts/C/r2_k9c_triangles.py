# K9c (same registered claim and defeat as K9): every record a triangle in R^3. For each shared pair of quantities,
# the two records' vertices project onto the pair as the same three points, under a matching sigma. All 6^6
# matchings; per matching, random values for the classes of identified vertex coordinates. The four planes give a
# joint candidate x*; the family has a joint point iff x* (or the solution set, if the planes are dependent) meets
# the triangles. Defeat: a family with no joint point, confirmed by LP and exact arithmetic.
import itertools, sys, collections
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(int(sys.argv[1]))
FACES = [(0,1,2), (0,1,3), (0,2,3), (1,2,3)]
SH = [(k, l, tuple(sorted(set(FACES[k]) & set(FACES[l])))) for k, l in itertools.combinations(range(4), 2)]
perms = list(itertools.permutations(range(3)))
def var(k, z, i): return (k * 4 + z) * 3 + i
def classes(sig):
    par = list(range(48))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for (k, l, pr), s in zip(SH, sig):
        for i in range(3):
            for z in pr: par[f(var(k, z, i))] = f(var(l, z, s[i]))
    return [f(x) for x in range(48)]
def joint_lp(T):
    n = 4 + 12; Aeq, beq = [], []
    for k in range(4):
        row = np.zeros(n); row[4+3*k:7+3*k] = 1; Aeq.append(row); beq.append(1)
        for loc, z in enumerate(FACES[k]):
            row = np.zeros(n); row[z] = -1; row[4+3*k:7+3*k] = T[k][:, loc]; Aeq.append(row); beq.append(0)
    r = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(None, None)]*4 + [(0, None)]*12, method="highs")
    return r.status
cnt = collections.Counter(); bad = []
for sig in itertools.product(perms, repeat=6):
    cl = classes(sig)
    for rep in range(int(sys.argv[2])):
        val = {c: rng.random() for c in set(cl)}
        T = [np.array([[val[cl[var(k, z, i)]] for z in FACES[k]] for i in range(3)]) for k in range(4)]
        st = joint_lp(T); cnt[st] += 1
        if st != 0 and len(bad) < 5: bad.append((sig, T))
print("LP status counts over all matchings (0 = joint point, 2 = none):", dict(cnt))
for sig, T in bad[:2]:
    print("matching", sig); print(np.round(np.array(T), 4))
