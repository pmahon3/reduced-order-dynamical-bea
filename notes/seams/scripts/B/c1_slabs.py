"""C1: slab nerve by LP vs by circuit misclosure tests (B2c); lead case (section 0)."""
import itertools, numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(1)

def margin(N, y, U):
    """min t s.t. |N x - y| <= U + t. Feasible iff t <= 0."""
    K, d = N.shape
    c = np.zeros(d + 1); c[-1] = 1
    A = np.vstack([np.hstack([N, -np.ones((K, 1))]), np.hstack([-N, -np.ones((K, 1))])])
    b = np.concatenate([y + U, -y + U])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * (d + 1), method="highs")
    assert r.status == 0, r
    return r.fun

def circuits(N):
    K = N.shape[0]
    out = []
    for n in range(2, K + 1):
        for C in itertools.combinations(range(K), n):
            M = N[list(C)].T  # d x n
            r = np.linalg.matrix_rank(M)
            if r != n - 1:
                continue
            # null vector
            _, s, Vt = np.linalg.svd(M)
            lam = Vt[-1]
            if np.all(np.abs(lam) > 1e-9):
                out.append((C, lam))
    return out

# lead case: h1-h2, h2-h3, h1-h3
N0 = np.array([[1., -1, 0], [0, 1, -1], [1, 0, -1]])
y0 = np.array([1., 1, 1]); U0 = np.full(3, 0.2)
for S in [(0, 1), (0, 2), (1, 2), (0, 1, 2)]:
    print("lead case", S, "margin", round(margin(N0[list(S)], y0[list(S)], U0[list(S)]), 4))

stats = dict(families=0, subsets=0, disagree=0, borderline=0, minimal_nonfaces=0, mnf_not_circuit=0)
size_hist = {}
for trial in range(600):
    d = int(rng.integers(2, 5)); K = int(rng.integers(3, 8))
    N = rng.integers(-1, 2, size=(K, d)).astype(float)
    N = N[np.any(N != 0, axis=1)]
    K = N.shape[0]
    if K < 3:
        continue
    y = rng.normal(0, 1, K); U = rng.uniform(0.05, 0.6, K)
    circ = circuits(N)
    stats["families"] += 1
    face = {}
    for n in range(1, K + 1):
        for S in itertools.combinations(range(K), n):
            m = margin(N[list(S)], y[list(S)], U[list(S)])
            if abs(m) < 1e-7:
                stats["borderline"] += 1
                face[S] = None
                continue
            lp = m <= 0
            pred = all(abs(lam @ y[list(C)]) <= np.abs(lam) @ U[list(C)] + 1e-12
                       for C, lam in circ if set(C) <= set(S))
            stats["subsets"] += 1
            if lp != pred:
                stats["disagree"] += 1
                print("DISAGREE", N, y, U, S, m)
            face[S] = lp
    circset = {C for C, _ in circ}
    for S, f in face.items():
        if f is False and all(face.get(T) for T in itertools.combinations(S, len(S) - 1)) and len(S) > 1:
            stats["minimal_nonfaces"] += 1
            size_hist[len(S)] = size_hist.get(len(S), 0) + 1
            if S not in circset:
                stats["mnf_not_circuit"] += 1
print(stats)
print("minimal non-face sizes", dict(sorted(size_hist.items())))
