# Second read of K17: run the ORIGINAL r3_k17_milp.py encoding with the point sets S_k fixed,
# and compare the sign of its optimum with an independent hull-joint LP, on hand-known and random families.
# usage: python3 -I sr_k17_fixed.py SECONDS SEED
import sys, io, itertools, contextlib, time
import numpy as np
from scipy.optimize import linprog
SRC = open("/Users/pmahon/.claude/jobs/898b1db8/tmp/seams/C/r3_k17_milp.py").read()
HOOK = ("for k in range(K):\n"
        "    for j in range(NG):\n"
        "        v = var[('s', k, j)]\n"
        "        lb[v] = ub[v] = (1 if G[j] in FIXED[k] else 0)\n"
        "A = lil_matrix((len(rows), n))")
assert SRC.count("A = lil_matrix((len(rows), n))") == 1
SRC2 = SRC.replace("A = lil_matrix((len(rows), n))", HOOK)
def k17_value(design, fixed):
    ns = {"FIXED": fixed, "__name__": "k17"}
    old = sys.argv; sys.argv = ["x", design, "1", "20"]
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            try: exec(compile(SRC2, "k17", "exec"), ns)
            except SystemExit: pass
    finally: sys.argv = old
    return ns["res"].fun, ns["REC"]
DES = {"tetra": [(0,1,2), (0,1,3), (0,2,3), (1,2,3)],
       "pasch": [(0,1,2), (0,3,4), (1,3,5), (2,4,5)],
       "bipyr": [(0,1,3), (1,2,3), (0,2,3), (0,1,4), (1,2,4), (0,2,4)]}
NQ = {"tetra": 4, "pasch": 6, "bipyr": 5}
def hull_joint(design, F):
    REC = DES[design]; recs = [sorted(F[k]) for k in range(len(REC))]
    n = NQ[design] + sum(len(r) for r in recs); Aeq, beq = [], []; off = NQ[design]
    for k, r in enumerate(recs):
        row = np.zeros(n); row[off:off+len(r)] = 1; Aeq.append(row); beq.append(1)
        for loc, z in enumerate(REC[k]):
            row = np.zeros(n); row[z] = -1
            for j, p in enumerate(r): row[off+j] = p[loc]
            Aeq.append(row); beq.append(0)
        off += len(r)
    res = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)]*n, method="highs")
    return res.status == 0
def nd(design, F):
    REC = DES[design]
    for k, l in itertools.combinations(range(len(REC)), 2):
        sh = sorted(set(REC[k]) & set(REC[l]))
        if not sh: continue
        a = {tuple(p[REC[k].index(z)] for z in sh) for p in F[k]}
        b = {tuple(p[REC[l].index(z)] for z in sh) for p in F[l]}
        if a != b: return False
    return True
# hand-known cases
s = lambda *ps: {tuple(int(c) for c in p) for p in ps}
case1 = [s("100", "010", "001")] * 4                       # tetra one-in-three: joint point at 1/3
r22b = [s("000", "010", "110", "011"),                      # rec 1 (x12,x13,x14): x12 + x14 <= x13
        s("000", "100", "110", "101"),                      # rec 2 (x12,x23,x24): x23 + x24 <= x12
        s("000", "010", "110", "011"),                      # rec 3 (x13,x23,x34): x13 + x34 <= x23
        s("011", "101", "110", "111")]                      # rec 4 (x14,x24,x34): sum >= 2
for name, des, F in [("tetra case 1", "tetra", case1), ("pasch R2.2b", "pasch", r22b)]:
    v, _ = k17_value(des, F)
    print(name, "ND", nd(des, F), "K17 value %.6g" % v, "independent hull joint:", hull_joint(des, F))
# random families via propagation
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed)
grid = list(itertools.product(range(2), repeat=3))
def propagate(design, F):
    REC = DES[design]; changed = True
    while changed:
        changed = False
        for k, l in itertools.combinations(range(len(REC)), 2):
            sh = sorted(set(REC[k]) & set(REC[l]))
            if not sh: continue
            ik = {tuple(p[REC[k].index(z)] for z in sh) for p in F[k]}
            il = {tuple(p[REC[l].index(z)] for z in sh) for p in F[l]}
            c = ik & il
            for m in (k, l):
                new = {p for p in F[m] if tuple(p[REC[m].index(z)] for z in sh) in c}
                if len(new) < len(F[m]): F[m] = new; changed = True
            if any(not f for f in F): return None
    return F
t0 = time.time(); stats = {}
while time.time() - t0 < T:
    des = ["tetra", "pasch", "bipyr"][rng.integers(3)]
    F = [{p for p in grid if rng.random() < 0.5} for _ in DES[des]]
    if any(not f for f in F): continue
    F = propagate(des, F)
    if F is None: continue
    v, _ = k17_value(des, F); h = hull_joint(des, F)
    key = (des, "K17<0" if v < -1e-6 else "K17=0", "hull joint" if h else "no hull joint")
    stats[key] = stats.get(key, 0) + 1
for k in sorted(stats): print(k, stats[k])
