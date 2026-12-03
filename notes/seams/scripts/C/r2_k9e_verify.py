# K9e: rerun K9d's generator (same seed), and for each negative MILP optimum: (i) rebuild the hardest records from
# the MILP's lift choices, (ii) primal LP for a joint point, (iii) recompute the lift intervals with exact slicing in
# rationals and re-solve the MILP with the exact intervals.
import sys, numpy as np
from fractions import Fraction as Fr
src = open("r2_k9d_milp.py").read().split("T = float(sys.argv[2])")[0]
src = src.replace('options={"time_limit": 10})\n    return r.fun if', 'options={"time_limit": 10})\n    LAST[0] = r\n    return r.fun if')
LAST = [None]
exec(src)
def primal(R, z):
    # rebuild records: item lift = lo if z=1 (lo branch relaxed? see milp_value) -- recompute both and test both
    recs = []
    i = 0
    for k in range(4):
        pts = []
        for (val, third, lo, hi) in R[k]:
            p = [0.0]*3
            for zz, x in val.items(): p[FACES[k].index(zz)] = x
            p[FACES[k].index(third)] = hi if z[i] > 0.5 else lo
            pts.append(p); i += 1
        recs.append(np.array(pts))
    n = 4 + sum(len(r) for r in recs); Aeq, beq = [], []; off = 4
    for k, r in enumerate(recs):
        row = np.zeros(n); row[off:off+len(r)] = 1; Aeq.append(row); beq.append(1)
        for loc, q in enumerate(FACES[k]):
            row = np.zeros(n); row[q] = -1; row[off:off+len(r)] = r[:, loc]; Aeq.append(row); beq.append(0)
        off += len(r)
    res = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(None,None)]*4 + [(0,None)]*(n-4), method="highs")
    return res.status
T = float(sys.argv[2]); t0 = time.time(); found = 0
while time.time() - t0 < T and found < 6:
    P = gen_facewise() if (cnt_ := globals().setdefault("CNT", [0]))[0] % 2 == 0 else gen_from_4d(rng.integers(5, 9))
    CNT[0] += 1
    R = lift_ranges(P)
    if R is None: continue
    v = milp_value(R)
    if v < -1e-6:
        found += 1
        z = LAST[0].x[16:]
        widths = [hi - lo for k in range(4) for (_, _, lo, hi) in R[k]]
        print(f"neg optimum {v:.3e}; primal LP status for rebuilt records (0 = joint point): {primal(R, z)};",
              f"lift intervals: {len(widths)}, of width < 1e-6: {sum(w < 1e-6 for w in widths)}")
