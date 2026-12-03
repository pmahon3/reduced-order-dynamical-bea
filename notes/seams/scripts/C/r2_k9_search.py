# K9: search for a tetrahedron family of compact convex records with no-disturbance and no joint point.
# Pair images P_zw are random convex polygons. Records are hulls of one lift per corner of their three images
# (the hardest records, R2.0a). Alternate: (1) dual LP gives the tightest direction lambda for the current records;
# (2) re-choose every lift at the end of its allowed interval that minimises lambda.lift. Value < 0 = no joint point.
# Defeat: value < -1e-6 that survives a fresh primal LP and an exact rational check.
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
FACES = [(0,1,2), (0,1,3), (0,2,3), (1,2,3)]
PAIRS = list(itertools.combinations(range(4), 2))
TOL = 1e-9

def hullpts(Q):
    Q = np.unique(np.round(Q, 12), axis=0)
    if len(Q) < 3: return Q
    try: return Q[ConvexHull(Q).vertices]
    except Exception: return Q
def slice_(V, axis, val):
    # interval of the other coordinate over polygon (vertex array V) at coordinate `axis` == val
    o = 1 - axis; vals = []
    n = len(V)
    for t in range(n):
        p, q = V[t], V[(t+1) % n]
        if abs(p[axis] - val) <= TOL: vals.append(p[o])
        if (p[axis] - val) * (q[axis] - val) < 0:
            s = (val - p[axis]) / (q[axis] - p[axis]); vals.append(p[o] + s * (q[o] - p[o]))
    if not vals: return None
    return (min(vals), max(vals))

def gen_from_4d(npts):
    Z = rng.uniform(0, 1, (npts, 4))
    if rng.random() < 0.5: Z = rng.beta(0.3, 0.3, (npts, 4))
    return {(i, j): hullpts(Z[:, [i, j]]) for (i, j) in PAIRS}
def gen_independent():
    P = {}
    for (i, j) in PAIRS:
        k = rng.integers(0, 3)
        side = np.array([[0, rng.random()], [1, rng.random()], [rng.random(), 0], [rng.random(), 1]])
        extra = rng.uniform(0, 1, (k, 2))
        P[(i, j)] = hullpts(np.vstack([side, extra]))
    return P

def lift_ranges(P):
    # for each face, list of (corner point in its 3 local coords with the free coordinate marked, lo, hi)
    out = []
    for f in FACES:
        i, j, k = f; items = []
        for (u, w, third) in ((i, j, k), (i, k, j), (j, k, i)):
            for v in P[(u, w)]:
                val = {u: v[0], w: v[1]}
                ivs = []
                for z in (u, w):
                    key = (min(z, third), max(z, third))
                    axis = 0 if key[0] == z else 1
                    ivs.append(slice_(P[key], axis, val[z]))
                if any(iv is None for iv in ivs): return None
                lo = max(iv[0] for iv in ivs); hi = min(iv[1] for iv in ivs)
                if lo > hi + 1e-7: return None
                items.append((val, third, lo, min(hi, max(lo, hi))))
        out.append(items)
    return out

def build(ranges, lam):
    recs = []
    for fi, f in enumerate(FACES):
        pts = []
        for (val, third, lo, hi) in ranges[fi]:
            loc = f.index(third)
            g = lam[fi][loc] if lam is not None else rng.choice([-1, 1])
            t = lo if g > 0 else hi
            if lam is not None and abs(g) < 1e-12: t = lo if rng.random() < .5 else hi
            p = [0.0, 0.0, 0.0]
            for z, x in val.items(): p[f.index(z)] = x
            p[loc] = t; pts.append(p)
        recs.append(np.array(pts))
    return recs

def dual(recs):
    # min sum_k s_k  s.t. s_k >= lam_k . p (p in rec k), sum_k lam_k = 0 per quantity, -1 <= lam <= 1
    nl = 12; n = nl + 4
    A, b = [], []
    for k, R in enumerate(recs):
        for p in R:
            row = np.zeros(n); row[3*k:3*k+3] = p; row[nl + k] = -1; A.append(row); b.append(0)
    Aeq, beq = [], []
    for q in range(4):
        row = np.zeros(n)
        for k, f in enumerate(FACES):
            if q in f: row[3*k + f.index(q)] = 1
        Aeq.append(row); beq.append(0)
    c = np.zeros(n); c[nl:] = 1
    r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array(Aeq), b_eq=np.array(beq),
                bounds=[(-1, 1)] * nl + [(None, None)] * 4, method="highs")
    return r.fun, r.x[:nl].reshape(4, 3)

best = (np.inf, None)
ntried = nreal = 0
import time; t0 = time.time()
while time.time() - t0 < float(sys.argv[2]) if len(sys.argv) > 2 else 60:
    ntried += 1
    P = gen_from_4d(rng.integers(5, 10)) if ntried % 2 else gen_independent()
    R = lift_ranges(P)
    if R is None: continue
    nreal += 1
    for restart in range(3):
        lam = None; val_prev = np.inf
        for it in range(20):
            recs = build(R, lam)
            val, lam = dual(recs)
            if val > val_prev - 1e-12: break
            val_prev = val
        if val_prev < best[0]:
            best = (val_prev, (P, R, lam))
print(f"pair-image sets tried {ntried}, realizable {nreal}; least dual value {best[0]:.3e}")
