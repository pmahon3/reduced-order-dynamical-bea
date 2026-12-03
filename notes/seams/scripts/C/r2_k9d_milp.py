# K9d (same registered claim and defeat as K9). Pair images built face by face (ABC from a cloud; ABD and ACD
# lifted from the images already fixed; BCD must then be realisable), so they need not be the shadows of one
# 4-D body. For given images, an exact MILP decides whether the hardest records can lack a joint point:
#   min sum_k s_k, s_k >= base_i . lam_k + lam_{k,t_i} * (lo_i or hi_i) (binary choice), sum lam = 0, |lam| <= 1.
# A negative optimum = no joint point for those records. Defeat: optimum < -1e-6, confirmed by primal LP.
import itertools, sys, time, collections
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
exec(open("r2_k9_search.py").read().split("best = (np.inf, None)")[0].replace(
    "rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)", "rng = np.random.default_rng(int(sys.argv[1]))"))
def in_poly_samples(V, m):
    w = rng.dirichlet(np.ones(len(V)) * 0.5, size=m); return w @ V
def gen_facewise():
    Z = rng.beta(0.35, 0.35, (rng.integers(4, 8), 3))
    P = {(0,1): hullpts(Z[:, [0,1]]), (0,2): hullpts(Z[:, [0,2]]), (1,2): hullpts(Z[:, [1,2]])}
    # ABD over P_ab
    ab = np.vstack([P[(0,1)], in_poly_samples(P[(0,1)], rng.integers(0, 4))])
    pts = np.column_stack([ab, rng.beta(0.35, 0.35, len(ab))])
    P[(0,3)] = hullpts(pts[:, [0,2]]); P[(1,3)] = hullpts(pts[:, [1,2]])
    # ACD from P_ac and P_ad
    Q = []
    for v in P[(0,2)]:
        iv = slice_(P[(0,3)], 0, v[0]);  Q.append((v[0], v[1], rng.uniform(*iv)))
    for v in P[(0,3)]:
        iv = slice_(P[(0,2)], 0, v[0]);  Q.append((v[0], rng.uniform(*iv), v[1]))
    for _ in range(rng.integers(0, 4)):
        a = rng.uniform(P[(0,2)][:, 0].min(), P[(0,2)][:, 0].max())
        Q.append((a, rng.uniform(*slice_(P[(0,2)], 0, a)), rng.uniform(*slice_(P[(0,3)], 0, a))))
    Q = np.array(Q); P[(2,3)] = hullpts(Q[:, [1,2]])
    return P
def milp_value(R):
    items = []
    for k in range(4):
        for (val, third, lo, hi) in R[k]:
            b = np.zeros(3)
            for z, x in val.items(): b[FACES[k].index(z)] = x
            items.append((k, b, FACES[k].index(third), lo, hi))
    ni = len(items); nv = 12 + 4 + ni; M = 10.0
    A, lb, ub = [], [], []
    for i, (k, b, tp, lo, hi) in enumerate(items):
        for (t, sgn) in ((lo, +1), (hi, -1)):
            row = np.zeros(nv); row[3*k:3*k+3] = b; row[3*k+tp] += t; row[12+k] = -1
            # value - s_k <= M*z (lo branch, z=1 relaxes) / <= M*(1-z) (hi branch)
            if sgn > 0: row[16+i] = -M; A.append(row); lb.append(-np.inf); ub.append(0)
            else: row[16+i] = M; A.append(row); lb.append(-np.inf); ub.append(M)
    for q in range(4):
        row = np.zeros(nv)
        for k, f in enumerate(FACES):
            if q in f: row[3*k + f.index(q)] = 1
        A.append(row); lb.append(0); ub.append(0)
    c = np.zeros(nv); c[12:16] = 1
    integ = np.zeros(nv); integ[16:] = 1
    bnd = Bounds([-1]*12 + [-np.inf]*4 + [0]*ni, [1]*12 + [np.inf]*4 + [1]*ni)
    r = milp(c, constraints=LinearConstraint(np.array(A), lb, ub), integrality=integ, bounds=bnd,
             options={"time_limit": 10})
    return r.fun if r.status in (0, 1) and r.fun is not None else np.nan
T = float(sys.argv[2]); t0 = time.time(); cnt = collections.Counter(); vals = []
while time.time() - t0 < T:
    P = gen_facewise() if (cnt["gen"] % 2 == 0) else gen_from_4d(rng.integers(5, 9))
    cnt["gen"] += 1
    R = lift_ranges(P)
    if R is None: cnt["not realisable"] += 1; continue
    v = milp_value(R); vals.append(v); cnt["tested"] += 1
    if v < -1e-6: cnt["NEGATIVE"] += 1
print(f"seed {sys.argv[1]}:", dict(cnt), "least optimum", np.nanmin(vals) if vals else None)
