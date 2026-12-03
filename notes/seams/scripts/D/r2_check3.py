"""Check R2-3 (exploratory): does a Blackwell-least fibre mixture exist? Theta = {0,1}^2, g = theta_1.
b_t(kappa) = sum_y min(t D0(y), (1-t) D1(y)): the Bayes testing risk at weight t of the mixed pair D_kappa.
A Blackwell-least mixture maximises every b_t at once. LP: is there one kappa within TOL of max b_t for all t on a grid?
Usage: python3 r2_check3.py nY N seed"""
import sys
import numpy as np
from scipy.optimize import linprog

nY, N, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
ts = np.linspace(0.0125, 0.9875, 41)
TOL = 1e-9


def bt_max(P, t):
    # vars: w0, w1 (mixing weights), v_y ; D0 = w0 P0 + (1-w0) P1 ; D1 = w1 P2 + (1-w1) P3
    nv = 2 + nY
    c = np.zeros(nv); c[2:] = -1
    rows, rhs = [], []
    for y in range(nY):
        r = np.zeros(nv); r[2 + y] = 1; r[0] = -t * (P[0, y] - P[1, y]); rows.append(r); rhs.append(t * P[1, y])
        r = np.zeros(nv); r[2 + y] = 1; r[1] = -(1 - t) * (P[2, y] - P[3, y]); rows.append(r); rhs.append((1 - t) * P[3, y])
    res = linprog(c, A_ub=np.array(rows), b_ub=rhs, bounds=[(0, 1), (0, 1)] + [(None, None)] * nY, method="highs")
    return -res.fun


def common_max(P, m):
    # find w with sum_y v_{t,y} >= m_t - TOL for all t; maximise the smallest slack s
    nT = len(ts)
    nv = 2 + nT * nY + 1
    c = np.zeros(nv); c[-1] = -1
    rows, rhs = [], []
    for i, t in enumerate(ts):
        for y in range(nY):
            k = 2 + i * nY + y
            r = np.zeros(nv); r[k] = 1; r[0] = -t * (P[0, y] - P[1, y]); rows.append(r); rhs.append(t * P[1, y])
            r = np.zeros(nv); r[k] = 1; r[1] = -(1 - t) * (P[2, y] - P[3, y]); rows.append(r); rhs.append((1 - t) * P[3, y])
        r = np.zeros(nv); r[2 + i * nY:2 + (i + 1) * nY] = -1; r[-1] = 1; rows.append(r); rhs.append(-m[i])
    res = linprog(c, A_ub=np.array(rows), b_ub=rhs, bounds=[(0, 1), (0, 1)] + [(None, None)] * (nT * nY) + [(None, 0)],
                  method="highs")
    return res.x[-1], res.x[:2]          # best worst-shortfall (<= 0) and the mixture


def b_direct(P, w0, w1, t):
    D0 = w0 * P[0] + (1 - w0) * P[1]; D1 = w1 * P[2] + (1 - w1) * P[3]
    return np.minimum(t * D0, (1 - t) * D1).sum()


none_found = 0
examples = []
for i in range(N):
    P = rng.dirichlet(np.ones(nY) * 0.7, size=4) if nY > 2 else (lambda p: np.c_[1 - p, p])(rng.uniform(0, 1, 4))
    m = np.array([bt_max(P, t) for t in ts])
    short, w = common_max(P, m)
    if short < -1e-7:
        none_found += 1
        examples.append((short, P))
print(f"nY={nY} N={N}: experiments with no simultaneous maximiser of all b_t (shortfall > 1e-7): {none_found}")
if examples:
    examples.sort(key=lambda e: e[0])
    short, P = examples[0]
    print(f" most extreme: shortfall {short:.4f}\n P (rows 00, 01, 10, 11) =\n{np.round(P, 4)}")
    # independent confirmation by brute-force grid over (w0, w1)
    g = np.linspace(0, 1, 401)
    W0, W1 = np.meshgrid(g, g, indexing="ij")
    best_t = {}
    for t in [ts[3], ts[20], ts[37]]:
        B = np.vectorize(lambda a, b: b_direct(P, a, b, t))(W0, W1)
        k = np.unravel_index(np.argmax(B), B.shape)
        best_t[t] = (B.max(), g[k[0]], g[k[1]], B)
        print(f"  t={t:.4f}: grid max b_t {B.max():.6f} at (w0, w1)=({g[k[0]]:.4f}, {g[k[1]]:.4f}); LP max {bt_max(P, t):.6f}")
    # can one grid point be within 1e-3 (relative) of every one of the three maxima?
    ok = np.ones_like(W0, bool)
    for t, (mx, _, _, B) in best_t.items():
        ok &= B >= mx * (1 - 1e-3)
    print(f"  grid points within 0.1% of all three maxima: {ok.sum()}")
    np.save("r2_check3_example.npy", P)
