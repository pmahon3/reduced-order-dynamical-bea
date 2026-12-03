# Side probe (not registered as a gate; exploratory): can two compact convex bodies in R^3 with the same three
# coordinate-pair images be disjoint? For images P (from a random 3-D cloud), the hardest pair is the lam-optimal
# record and the (-lam)-optimal record; they are disjoint iff L(lam) + L(-lam) < 0 for some lam.
import itertools, sys, time
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(int(sys.argv[1]))
TOL = 1e-9
def hullpts(Q):
    Q = np.unique(np.round(Q, 12), axis=0)
    if len(Q) < 3: return Q
    try: return Q[ConvexHull(Q).vertices]
    except Exception: return Q
def slice_(V, axis, val):
    o = 1 - axis; vals = []; n = len(V)
    for t in range(n):
        p, q = V[t], V[(t+1) % n]
        if abs(p[axis] - val) <= TOL: vals.append(p[o])
        if (p[axis] - val) * (q[axis] - val) < 0:
            s = (val - p[axis]) / (q[axis] - p[axis]); vals.append(p[o] + s * (q[o] - p[o]))
    return (min(vals), max(vals)) if vals else None
def items(P):
    out = []
    for (u, w, t) in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        for v in P[(u, w)]:
            val = {u: v[0], w: v[1]}; ivs = []
            for z in (u, w):
                key = (min(z, t), max(z, t)); ivs.append(slice_(P[key], 0 if key[0] == z else 1, val[z]))
            lo = max(i[0] for i in ivs); hi = min(i[1] for i in ivs)
            b = np.zeros(3); b[u], b[w] = v
            out.append((b, t, lo, max(lo, hi)))
    return out
def L(it, lam):  # lam: batch x 3
    base = np.array([i[0] for i in it]); tp = np.array([i[1] for i in it]); lo = np.array([i[2] for i in it]); hi = np.array([i[3] for i in it])
    lt = lam[:, tp]; return (lam @ base.T + np.minimum(lt * lo, lt * hi)).max(1)
worst = np.inf; T = float(sys.argv[2]); t0 = time.time(); n = 0
while time.time() - t0 < T:
    Z = rng.beta(0.3, 0.3, (rng.integers(4, 9), 3))
    P = {(i, j): hullpts(Z[:, [i, j]]) for (i, j) in itertools.combinations(range(3), 2)}
    it = items(P); n += 1
    lam = rng.normal(size=(4000, 3)); lam /= np.linalg.norm(lam, axis=1, keepdims=True)
    v = L(it, lam) + L(it, -lam); worst = min(worst, v.min())
print(f"seed {sys.argv[1]}: image triples {n}; least L(lam)+L(-lam) on the sphere {worst:.3e}")
