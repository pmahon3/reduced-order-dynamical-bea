# K3: Euclidean discs (radius 1) on a path of records AB, BC, CD over R^4.
# Worst distance-to-centre, minimised: <= 1 means jointly admitted.
import numpy as np
from scipy.optimize import minimize
recs = {"AB": ((0, 1), np.array([0.0, 0.0])),
        "BC": ((1, 2), np.array([2.0, 0.0])),
        "CD": ((2, 3), np.array([2.0, 0.0]))}
def worst(x, names):
    return max(np.linalg.norm(x[list(idx)] - c) for idx, c in (recs[n] for n in names))
def solve(names):
    # epigraph form: minimise t s.t. ||x_k - c_k|| <= t, from many starts
    best = np.inf
    rng = np.random.default_rng(0)
    for _ in range(40):
        x0 = np.append(rng.uniform(-1, 3, 4), 3.0)
        cons = [{"type": "ineq", "fun": (lambda z, idx=idx, c=c: z[4] - np.linalg.norm(z[list(idx)] - c))}
                for idx, c in (recs[n] for n in names)]
        r = minimize(lambda z: z[4], x0, constraints=cons, method="SLSQP", options={"ftol": 1e-12, "maxiter": 500})
        if r.success: best = min(best, worst(r.x[:4], names))
    return best
for names in (["AB", "BC"], ["BC", "CD"], ["AB", "CD"], ["AB", "BC", "CD"]):
    print(names, "min worst distance = %.6f" % solve(names))
