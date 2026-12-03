"""C12 (registered in SEAM_B Round 2 before the run). Window lemma, discrete guard.
Claim: an hv-convex 4-connected polyomino meets every cell rectangle in a 4-connected set with no hole.
Defeat: one rectangle with a disconnected intersection or a hole.
Control: row-convex, not column-convex polyominoes must give some disconnected window."""
import numpy as np
from scipy import ndimage
rng = np.random.default_rng(12)
S4 = ndimage.generate_binary_structure(2, 1); S8 = ndimage.generate_binary_structure(2, 2)
def random_rowconvex(n):
    r0 = rng.integers(0, n); r1 = rng.integers(r0, n)
    M = np.zeros((n, n), bool); prev = None
    for i in range(r0, r1+1):
        for _ in range(50):
            l = rng.integers(0, n); r = rng.integers(l, n)
            if prev is None or (l <= prev[1] and prev[0] <= r): break
        else: return None
        M[i, l:r+1] = True; prev = (l, r)
    return M
def runs_ok(v):  # one run of True
    idx = np.flatnonzero(v); return idx.size == 0 or idx[-1]-idx[0]+1 == idx.size
def hv_convex(M): return all(runs_ok(M[i]) for i in range(M.shape[0])) and all(runs_ok(M[:, j]) for j in range(M.shape[1]))
def window_stats(M):
    n = M.shape[0]; disc = holes = 0; tot = 0
    for a in range(n):
        for b in range(a, n):
            for c in range(n):
                for d in range(c, n):
                    X = np.zeros_like(M); X[a:b+1, c:d+1] = M[a:b+1, c:d+1]
                    if not X.any(): continue
                    tot += 1
                    _, k = ndimage.label(X, S4)
                    if k > 1: disc += 1
                    P = np.pad(~X, 1, constant_values=True)
                    _, kc = ndimage.label(P, S8)  # complement, 8-connectivity
                    if kc > 1: holes += 1
    return tot, disc, holes
for n in range(4, 9):
    hv = ctl = 0; res_hv = np.zeros(3, int); res_ctl = np.zeros(3, int); tries = 0
    target = 120 if n <= 6 else 60
    while (hv < target or ctl < target) and tries < 200000:
        tries += 1
        M = random_rowconvex(n)
        if M is None or not M.any(): continue
        _, k = ndimage.label(M, S4)
        if k != 1: continue
        if hv_convex(M):
            if hv < target: hv += 1; res_hv += window_stats(M)
        else:
            if ctl < target: ctl += 1; res_ctl += window_stats(M)
    print(f"n={n}: hv-convex {hv} polyominoes, windows {res_hv[0]}, disconnected {res_hv[1]}, with hole {res_hv[2]} | "
          f"control (row-convex only) {ctl}, windows {res_ctl[0]}, disconnected {res_ctl[1]}, with hole {res_ctl[2]}")
