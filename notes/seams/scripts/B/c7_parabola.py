"""C7 probe: largest missing face for bands |b - P_k(a)| <= U_k, deg P_k <= D.
Objective: min(m_S, -max_{|T|=n-1} m_T), m_T = min_a max_{k<l in T} (|P_k-P_l| - U_k - U_l)."""
import itertools, sys, numpy as np
from scipy.optimize import differential_evolution

A = np.linspace(-4, 4, 2001)
def m_values(params, n, D, grid):
    C = params[: n * (D + 1)].reshape(n, D + 1); U = params[n * (D + 1):]
    V = np.array([np.polyval(c, grid) for c in C])
    pairs = list(itertools.combinations(range(n), 2))
    G = np.array([np.abs(V[k] - V[l]) - U[k] - U[l] for k, l in pairs])
    def m(T):
        idx = [i for i, (k, l) in enumerate(pairs) if k in T and l in T]
        return G[idx].max(0).min()
    full = m(tuple(range(n)))
    subs = [m(T) for T in itertools.combinations(range(n), n - 1)]
    return full, subs

def obj(params, n, D):
    full, subs = m_values(params, n, D, A)
    return -min(full, -max(subs))

def run(n, D, seed):
    bounds = [(-2, 2)] * (n * (D + 1)) + [(0.01, 1.0)] * n
    r = differential_evolution(obj, bounds, args=(n, D), seed=seed, maxiter=250, popsize=20, tol=1e-10,
                               polish=True)
    val = -r.fun
    # re-evaluate on a finer, wider grid
    fine = np.linspace(-40, 40, 400001)
    full, subs = m_values(r.x, n, D, fine)
    return val, min(full, -max(subs))

which = sys.argv[1]
if which == "controls":
    for (n, D) in [(4, 2), (4, 1)]:
        for seed in (0, 1):
            v, vf = run(n, D, seed)
            print(f"n={n} D={D} seed={seed}: optimum {v:.4f}, re-evaluated {vf:.4f}", flush=True)
else:
    for seed in [int(s) for s in which.split(",")]:
        v, vf = run(5, 2, seed)
        print(f"n=5 D=2 seed={seed}: optimum {v:.4f}, re-evaluated {vf:.4f}", flush=True)
