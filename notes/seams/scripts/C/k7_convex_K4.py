# K7: random convex quadrilaterals in [0,1]^2 with one vertex on each side (projections = [0,1], so
# no-disturbance holds). Joint feasibility by LP on K4 (six pair records) and on K3 (control).
import itertools
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(7)

def quad(sampler):
    al, be, ga, de = sampler(4)
    V = np.array([[0, al], [be, 1], [1, ga], [de, 0]])  # left, top, right, bottom: convex, cyclic order
    # half-planes n.x <= c from consecutive vertices, oriented to contain the centroid
    cen = V.mean(0); H = []
    for t in range(4):
        p, q = V[t], V[(t + 1) % 4]
        n = np.array([q[1] - p[1], p[0] - q[0]])
        if np.linalg.norm(n) < 1e-12: continue
        c = n @ p
        if n @ cen > c: n, c = -n, -c
        H.append((n, c))
    return H

def feasible(nvar, pairs, sampler):
    A, b = [], []
    for (i, j) in pairs:
        for n, c in quad(sampler):
            row = np.zeros(nvar); row[i] = n[0]; row[j] = n[1]; A.append(row); b.append(c)
    r = linprog(np.zeros(nvar), A_ub=np.array(A), b_ub=np.array(b), bounds=[(0, 1)] * nvar, method="highs")
    return r.status == 0

samplers = {"uniform": lambda k: rng.uniform(0, 1, k),
            "near corners (Beta .15)": lambda k: rng.beta(0.15, 0.15, k)}
for name, s in samplers.items():
    for nv, label, trials in ((3, "K3", 1000), (4, "K4", 2000)):
        pairs = list(itertools.combinations(range(nv), 2))
        inf = sum(not feasible(nv, pairs, s) for _ in range(trials))
        print(f"{label:3s} {name:24s} trials {trials}  infeasible {inf}")
