# K9b: same claim as K9, better search signal. For pair images P, the hardest records give
#   F(lam) = sum_k L_k(lam_k),  L_k(lam) = max over corners v of record k's three images of
#            lam_pair . v + min(lam_t * lo(v), lam_t * hi(v)),
# and the records have no joint point for some choice iff min of F over unit lam with sum lam = 0 is < 0 (R2.0a).
# m(P) = that minimum. Search P (from random 4-D point clouds) to push m(P) down. Defeat: m < -1e-6 confirmed by a
# primal LP on the built records and an exact check.
import itertools, sys, time
import numpy as np
from scipy.optimize import linprog, minimize
exec(open("r2_k9_search.py").read().split("best = (np.inf, None)")[0].replace(
    "rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)", "rng = np.random.default_rng(int(sys.argv[1]))"))
# null space basis of the 4x12 constraint matrix
C = np.zeros((4, 12))
for k, f in enumerate(FACES):
    for loc, q in enumerate(f): C[q, 3*k + loc] = 1
_, _, Vt = np.linalg.svd(C); N = Vt[4:].T  # 12 x 8
def prep(R):
    out = []
    for fi, f in enumerate(FACES):
        base = []; tp = []; lo = []; hi = []
        for (val, third, l, h) in R[fi]:
            b = np.zeros(3)
            for z, x in val.items(): b[f.index(z)] = x
            base.append(b); tp.append(f.index(third)); lo.append(l); hi.append(h)
        out.append((np.array(base), np.array(tp), np.array(lo), np.array(hi)))
    return out
def Fbatch(pre, TH):  # TH: batch x 8, unit rows
    lam = TH @ N.T  # batch x 12
    tot = np.zeros(len(TH))
    for k, (base, tp, lo, hi) in enumerate(pre):
        Lk = lam[:, 3*k:3*k+3]
        lt = Lk[:, tp]                      # batch x items
        val = Lk @ base.T + np.minimum(lt * lo, lt * hi)
        tot += val.max(1)
    return tot
def mP(pre, nsamp=3000, nloc=6):
    TH = rng.normal(size=(nsamp, 8)); TH /= np.linalg.norm(TH, axis=1, keepdims=True)
    v = Fbatch(pre, TH); idx = np.argsort(v)[:nloc]; best = (v[idx[0]], TH[idx[0]])
    for i in idx:
        f = lambda th: Fbatch(pre, (th / np.linalg.norm(th))[None])[0]
        r = minimize(f, TH[i], method="Nelder-Mead", options={"maxiter": 1500, "xatol": 1e-10, "fatol": 1e-12})
        if r.fun < best[0]: best = (r.fun, r.x / np.linalg.norm(r.x))
    return best
T = float(sys.argv[2]); t0 = time.time(); overall = (np.inf, None); n = 0
while time.time() - t0 < T:
    Z = rng.beta(0.4, 0.4, (rng.integers(5, 9), 4))
    P = {(i, j): hullpts(Z[:, [i, j]]) for (i, j) in PAIRS}
    R = lift_ranges(P)
    if R is None: continue
    pre = prep(R); m, th = mP(pre); n += 1
    # hill-climb on the point cloud
    for step in range(15):
        Z2 = np.clip(Z + rng.normal(scale=0.05, size=Z.shape), 0, 1)
        P2 = {(i, j): hullpts(Z2[:, [i, j]]) for (i, j) in PAIRS}; R2 = lift_ranges(P2)
        if R2 is None: continue
        m2, th2 = mP(prep(R2), 1500, 3)
        if m2 < m: Z, P, R, m, th = Z2, P2, R2, m2, th2
        if time.time() - t0 > T: break
    if m < overall[0]: overall = (m, (Z, th))
print(f"seed {sys.argv[1]}: clouds {n}; least m(P) found {overall[0]:.3e}")
if overall[0] < 0: np.save(f"r2_k9b_cand_{sys.argv[1]}.npy", overall[1][0])
