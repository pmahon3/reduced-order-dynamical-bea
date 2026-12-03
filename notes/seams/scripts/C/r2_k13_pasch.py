# K13: the Pasch twist. Quantities = edges of K4 (12,13,14,23,24,34); record k reads the three edges at vertex k.
# Records 1,2,3: hull{000,001,101,011} in coordinates (out1, out2, in) = {x_out1 + x_out2 <= x_in}; record 4:
# hull{011,101,110,111} = {sum >= 2}. Defeat: a hull joint point, failed no-disturbance, or an empty record.
import itertools
import numpy as np
from scipy.optimize import linprog
E = ["12", "13", "14", "23", "24", "34"]; ix = {e: i for i, e in enumerate(E)}
# (coordinates in order, points)
lo_pts = [(0,0,0), (0,0,1), (1,0,1), (0,1,1)]
recs = {1: (["14", "12", "13"], lo_pts), 2: (["24", "23", "12"], lo_pts), 3: (["34", "13", "23"], lo_pts),
        4: (["14", "24", "34"], [(0,1,1), (1,0,1), (1,1,0), (1,1,1)])}
# no-disturbance: any two records share exactly one edge; compare 1-D images
for k, l in itertools.combinations(recs, 2):
    sh = set(recs[k][0]) & set(recs[l][0]); assert len(sh) == 1; e = sh.pop()
    ik, il = recs[k][0].index(e), recs[l][0].index(e)
    print(f"records {k},{l} share {e}: images {sorted({p[ik] for p in recs[k][1]})} and {sorted({p[il] for p in recs[l][1]})}")
# LP: x in R^6, weights per record
n = 6 + 16; Aeq, beq = [], []; off = 6
for k, (coords, P) in recs.items():
    row = np.zeros(n); row[off:off+4] = 1; Aeq.append(row); beq.append(1)
    for loc, e in enumerate(coords):
        row = np.zeros(n); row[ix[e]] = -1
        for j, p in enumerate(P): row[off+j] = p[loc]
        Aeq.append(row); beq.append(0)
    off += 4
r = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)]*n, method="highs")
print("LP status (2 = infeasible):", r.status, r.message)
# exact certificate: every vertex satisfies its inequality; the inequalities sum to 0 <= -2
ineq = {1: ("14+12<=13"), 2: ("24+23<=12"), 3: ("34+13<=23"), 4: ("14+24+34>=2")}
ok = all(p[0] + p[1] <= p[2] for k in (1, 2, 3) for p in recs[k][1]) and all(sum(p) >= 2 for p in recs[4][1])
print("vertices satisfy x_out1 + x_out2 <= x_in (records 1-3) and sum >= 2 (record 4):", ok)
print("sum of records 1-3: x14+x24+x34 + (x12+x13+x23) <= x12+x13+x23, so x14+x24+x34 <= 0 < 2: no joint point")
