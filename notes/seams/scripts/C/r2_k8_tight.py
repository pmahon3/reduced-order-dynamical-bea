# K8 follow-up: for each of the 720 families, the range of each coordinate over the hulls' joint set.
# How many have a single joint point? Print a few, with their records.
import itertools, collections
import numpy as np
from scipy.optimize import linprog
exec(open("r2_k8_hull.py").read().split("stat = collections.Counter()")[0])
def joint_lp(fam, c):
    recs = [[pts[t] for t in range(8) if fam[k] >> t & 1] for k in range(4)]
    nw = sum(len(r) for r in recs); n = 4 + nw
    Aeq, beq = [], []; off = 4
    for k, r in enumerate(recs):
        row = np.zeros(n); row[off:off+len(r)] = 1; Aeq.append(row); beq.append(1)
        for loc, q in enumerate(faces[k]):
            row = np.zeros(n); row[q] = -1
            for j, p in enumerate(r): row[off + j] = p[loc]
            Aeq.append(row); beq.append(0)
        off += len(r)
    cc = np.zeros(n); cc[:4] = c
    return linprog(cc, A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)] * n, method="highs").fun
single = []; widths = collections.Counter()
for fam in fams:
    w = []
    for q in range(4):
        e = np.zeros(4); e[q] = 1
        w.append(-joint_lp(fam, -e) - joint_lp(fam, e))
    widths[tuple(np.round(w, 4))] += 1
    if max(w) < 1e-9: single.append(fam)
print("families with a single joint point:", len(single), "of", len(fams))
print("most common width vectors:", widths.most_common(8))
names = ["ABC", "ABD", "ACD", "BCD"]
for fam in single[:4]:
    print("---")
    for k in range(4):
        print(names[k], sorted("".join(map(str, pts[t])) for t in range(8) if fam[k] >> t & 1))
    _, x = hull_lp(fam); print("joint point", np.round(x, 4))
