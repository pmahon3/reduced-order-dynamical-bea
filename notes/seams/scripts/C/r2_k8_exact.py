# K8 step 3: exact check of the 720 joint points. Rationalise the LP point (denominator <= 24) and test, in exact
# rationals, that each 3-part lies in the hull of the record's 0/1 points (Caratheodory: some <=4 points).
import itertools, collections
from fractions import Fraction as Fr
import numpy as np
exec(open("r2_k8_hull.py").read().split("stat = collections.Counter()")[0])
def solve_exact(M, v):
    # Gaussian elimination over Fractions; M: list of rows; returns a solution or None
    m = [row[:] + [vi] for row, vi in zip(M, v)]; nr, nc = len(m), len(M[0])
    piv = []; r = 0
    for c in range(nc):
        p = next((i for i in range(r, nr) if m[i][c] != 0), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]
        m[r] = [e / m[r][c] for e in m[r]]
        for i in range(nr):
            if i != r and m[i][c] != 0:
                f = m[i][c]; m[i] = [a - f*b for a, b in zip(m[i], m[r])]
        piv.append(c); r += 1
    if any(all(e == 0 for e in row[:-1]) and row[-1] != 0 for row in m): return None
    sol = [Fr(0)] * nc
    for i, c in enumerate(piv): sol[c] = m[i][-1]
    return sol
def in_hull(point, P):
    for k in range(1, min(4, len(P)) + 1):
        for sub in itertools.combinations(P, k):
            M = [[Fr(1)] * k] + [[Fr(q[i]) for q in sub] for i in range(3)]
            v = [Fr(1)] + list(point)
            s = solve_exact(M, v)
            if s is not None and all(w >= 0 for w in s):
                # verify
                if all(sum(r_[j]*s[j] for j in range(k)) == vv for r_, vv in zip(M, v)): return True
    return False
ok = 0; bad = []
for fam in fams:
    st, x = hull_lp(fam)
    xr = [Fr(float(t)).limit_denominator(24) for t in x]
    recs = [[pts[t] for t in range(8) if fam[k] >> t & 1] for k in range(4)]
    if all(in_hull([xr[q] for q in faces[k]], recs[k]) for k in range(4)): ok += 1
    else: bad.append((fam, xr))
print("exactly verified joint points:", ok, "of", len(fams), "; not verified:", len(bad))
print(bad[:3])
