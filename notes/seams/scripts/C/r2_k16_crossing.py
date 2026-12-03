import numpy as np, itertools
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
rng = np.random.default_rng(16)
def corners(P):
    if P.shape[1] == 1: return np.array([[P.min()], [P.max()]])
    try: return P[ConvexHull(P).vertices]
    except Exception: return P
def point_in(P):  # random point of hull(P)
    w = rng.dirichlet(np.ones(len(P)) * 0.3); return w @ P
def meet(S1, S2):
    n1, n2 = len(S1), len(S2); d = S1.shape[1]
    A = np.zeros((d + 2, n1 + n2)); A[:d, :n1] = S1.T; A[:d, n1:] = -S2.T; A[d, :n1] = 1; A[d+1, n1:] = 1
    b = np.zeros(d + 2); b[d] = b[d+1] = 1
    return linprog(np.zeros(n1 + n2), A_eq=A, b_eq=b, bounds=[(0, None)] * (n1 + n2), method="highs").status == 0
bad = 0; total = 0
for p, q in itertools.product((1, 2, 3), repeat=2):
    for _ in range(400):
        S1 = rng.beta(0.3, 0.3, (rng.integers(p + q + 1, 12), p + q))
        X, Y = S1[:, :p], S1[:, p:]
        cx, cy = corners(X), corners(Y)
        S2 = [np.concatenate([x, point_in(Y)]) for x in cx] + [np.concatenate([point_in(X), y]) for y in cy]
        S2 += [np.concatenate([point_in(X), point_in(Y)]) for _ in range(rng.integers(0, 5))]
        total += 1
        if not meet(S1, np.array(S2)): bad += 1
print(f"K16: {total} pairs (p, q up to 3), disjoint: {bad}")
