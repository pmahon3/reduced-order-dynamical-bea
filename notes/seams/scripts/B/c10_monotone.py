"""C10: graph records b - P_k(a) with every difference P_k - P_l monotone (no pair folds).
Hand claim: Helly number <= 3.  Search four bands for a missing face of size 4 (defeat: optimum > 1e-3 that
survives exact re-check).  Class: P_k = alpha_k a^3 + beta_k a + gamma_k with (alpha, beta) comonotone, so
(alpha_k - alpha_l)(beta_k - beta_l) >= 0 and the difference has derivative of one sign."""
import itertools, sys, numpy as np
from scipy.optimize import differential_evolution
A = np.linspace(-4, 4, 2001)
def unpack(x, n):
    da, db = np.abs(x[:n]), np.abs(x[n:2 * n])
    al, be = np.cumsum(da) - 1, np.cumsum(db) - 1   # both increasing in k
    ga, U = x[2 * n:3 * n], x[3 * n:]
    return al, be, ga, U
def mvals(x, n, grid):
    al, be, ga, U = unpack(x, n)
    V = np.array([al[k] * grid ** 3 + be[k] * grid + ga[k] for k in range(n)])
    def m(T):
        T = list(T); return ((V[T] - U[T, None]).max(0) - (V[T] + U[T, None]).min(0)).min()
    return m(range(n)), [m(T) for T in itertools.combinations(range(n), n - 1)]
def obj(x, n):
    f, s = mvals(x, n, A); return -min(f, -max(s))
n = 4
for seed in (0, 1, 2):
    b = [(0, 1.5)] * (2 * n) + [(-2, 2)] * n + [(0.01, 1)] * n
    r = differential_evolution(obj, b, args=(n,), seed=seed, maxiter=200, popsize=20, tol=1e-10)
    f, s = mvals(r.x, n, np.linspace(-40, 40, 400001))
    print(f"seed {seed}: optimum {-r.fun:+.4f}; re-evaluated {min(f, -max(s)):+.4f}", flush=True)
