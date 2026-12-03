# K7b: does every quadrilateral of K7 (one vertex on each side of [0,1]^2) contain the centre (1/2,1/2)?
# Same construction as k7_convex_K4.py. Also: a convex set in [0,1]^3 with full axis projections missing the centre.
import numpy as np
rng = np.random.default_rng(11)
def quad(v):
    al, be, ga, de = v
    V = np.array([[0, al], [be, 1], [1, ga], [de, 0]]); cen = V.mean(0); H = []
    for t in range(4):
        p, q = V[t], V[(t + 1) % 4]; n = np.array([q[1] - p[1], p[0] - q[0]])
        if np.linalg.norm(n) < 1e-12: continue
        c = n @ p
        if n @ cen > c: n, c = -n, -c
        H.append((n, c))
    return H
miss = 0; N = 0; worst = -np.inf
for sampler in (lambda: rng.uniform(0, 1, 4), lambda: rng.beta(0.15, 0.15, 4)):
    for _ in range(20000):
        H = quad(sampler()); N += 1
        slack = max(n @ np.array([0.5, 0.5]) - c for n, c in H)
        worst = max(worst, slack)
        if slack > 1e-12: miss += 1
print("quadrilaterals:", N, " missing the centre:", miss, " largest constraint value at centre: %.3e" % worst)
P = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
print("3-D hull{011,101,110}: axis projections", [(P[:, i].min(), P[:, i].max()) for i in range(3)],
      " coordinate sum of every point = 2, centre sum = 1.5 -> centre not in hull")
