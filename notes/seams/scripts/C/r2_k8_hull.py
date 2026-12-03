# K8 step 2: for the 720 strongly contextual 0/1 families, decide whether the hulls have a joint point (LP).
# Defeat: an infeasible LP, confirmed exactly (Farkas certificate in rationals).
import itertools, collections
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr
pts = list(itertools.product((0,1), repeat=3))
def proj(S, r, s):
    m = 0
    for t, p in enumerate(pts):
        if S >> t & 1: m |= 1 << (2*p[r] + p[s])
    return m
P = {S: (proj(S,0,1), proj(S,0,2), proj(S,1,2)) for S in range(1, 256)}
by01 = collections.defaultdict(list); by0102 = collections.defaultdict(list); byall = collections.defaultdict(list)
for S, (m01, m02, m12) in P.items():
    by01[m01].append(S); by0102[(m01, m02)].append(S); byall[(m01, m02, m12)].append(S)
faces = [(0,1,2), (0,1,3), (0,2,3), (1,2,3)]
def inrec(S, x, f):
    return S >> (4*x[f[0]] + 2*x[f[1]] + x[f[2]]) & 1
X = list(itertools.product((0,1), repeat=4))
fams = []
for S0 in range(1, 256):
    a01, a02, a12 = P[S0]
    for S1 in by01[a01]:
        b01, b02, b12 = P[S1]
        for S2 in by0102[(a02, b02)]:
            c12 = P[S2][2]
            for S3 in byall[(a12, b12, c12)]:
                fam = (S0, S1, S2, S3)
                if not any(all(inrec(fam[i], x, faces[i]) for i in range(4)) for x in X):
                    fams.append(fam)
print("strongly contextual 0/1 families:", len(fams))

def hull_lp(fam):
    # variables: x (4), then weights for each record's points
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
    res = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)] * n, method="highs")
    return res.status, (res.x[:4] if res.status == 0 else None)

stat = collections.Counter(); pointsfound = collections.Counter()
infeasible = []
for fam in fams:
    s, x = hull_lp(fam)
    stat[s] += 1
    if s == 0: pointsfound[tuple(np.round(x, 6))] += 1
    else: infeasible.append(fam)
print("LP status counts (0 feasible, 2 infeasible):", dict(stat))
print("distinct joint points returned (top 10):", pointsfound.most_common(10))
print("infeasible families:", infeasible[:10])
