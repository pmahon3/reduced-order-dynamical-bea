# K12: random grid families made consistent by pairwise-consistency propagation; hull joint by LP.
# usage: python3 r2_k12_propagate.py DESIGN q density seconds seed
import itertools, sys, time, collections
import numpy as np
from scipy.optimize import linprog
D, q, dens, T, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed)
if D == "tetra": REC = [(0,1,2), (0,1,3), (0,2,3), (1,2,3)]; NQ = 4
elif D == "bipyr": REC = [(0,1,3), (1,2,3), (0,2,3), (0,1,4), (1,2,4), (0,2,4)]; NQ = 5
elif D == "octa": REC = [(0,2,4), (0,2,5), (0,3,4), (0,3,5), (1,2,4), (1,2,5), (1,3,4), (1,3,5)]; NQ = 6
elif D == "pasch": REC = [(2,0,1), (4,3,0), (5,1,3), (2,4,5)]; NQ = 6   # edges 12,13,14,23,24,34 -> 0..5
grid = list(itertools.product(range(q), repeat=3))
pairs = [(k, l, sorted(set(REC[k]) & set(REC[l]))) for k, l in itertools.combinations(range(len(REC)), 2)]
pairs = [(k, l, sh) for k, l, sh in pairs if sh]
def img(S, k, sh): return {tuple(p[REC[k].index(z)] for z in sh) for p in S}
def propagate(F):
    changed = True
    while changed:
        changed = False
        for k, l, sh in pairs:
            ik, il = img(F[k], k, sh), img(F[l], l, sh); common = ik & il
            for m in (k, l):
                new = {p for p in F[m] if tuple(p[REC[m].index(z)] for z in sh) in common}
                if len(new) < len(F[m]): F[m] = new; changed = True
            if any(len(F[m]) == 0 for m in range(len(REC))): return None
    return F
def grid_joint(F):
    sets = [set(F[k]) for k in range(len(REC))]
    for x in itertools.product(range(q), repeat=NQ):
        if all(tuple(x[z] for z in REC[k]) in sets[k] for k in range(len(REC))): return True
    return False
def hull_feasible(F):
    recs = [sorted(F[k]) for k in range(len(REC))]
    n = NQ + sum(len(r) for r in recs); Aeq, beq = [], []; off = NQ
    for k, r in enumerate(recs):
        row = np.zeros(n); row[off:off+len(r)] = 1; Aeq.append(row); beq.append(1)
        for loc, z in enumerate(REC[k]):
            row = np.zeros(n); row[z] = -1
            for j, p in enumerate(r): row[off+j] = p[loc]
            Aeq.append(row); beq.append(0)
        off += len(r)
    res = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)]*n, method="highs")
    return res.status == 0, res.status
t0 = time.time(); cnt = collections.Counter(); examples = []
while time.time() - t0 < T:
    F = [{p for p in grid if rng.random() < dens} for _ in REC]
    if any(len(s) == 0 for s in F): continue
    F = propagate(F)
    if F is None: cnt["emptied by propagation"] += 1; continue
    cnt["no-disturbance family"] += 1
    if grid_joint(F): cnt["grid joint point"] += 1; continue
    cnt["no grid joint point"] += 1
    ok, st = hull_feasible(F)
    if ok: cnt["hull joint point"] += 1
    else:
        cnt[f"NO hull joint point (status {st})"] += 1
        if len(examples) < 2: examples.append([sorted(s) for s in F])
print(D, f"q={q} density={dens} seed={seed}:", dict(cnt))
for ex in examples: print("example:", ex)
