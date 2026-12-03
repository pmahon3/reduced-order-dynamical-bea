"""Independent check of a C7 optimum: exact candidate-point minimisation of the envelope, and explicit witnesses."""
import itertools, sys, numpy as np
from scipy.optimize import differential_evolution
sys.argv = [sys.argv[0], "none"] + sys.argv[1:]
import importlib.util
spec = importlib.util.spec_from_file_location("c7", "c7_parabola.py")
c7 = importlib.util.module_from_spec(spec)
src = open("c7_parabola.py").read().split("which = sys.argv[1]")[0]
exec(src, c7.__dict__)

n, D, seed = int(sys.argv[2]), 2, int(sys.argv[3])
bounds = [(-2, 2)] * (n * (D + 1)) + [(0.01, 1.0)] * n
r = differential_evolution(c7.obj, bounds, args=(n, D), seed=seed, maxiter=250, popsize=20, tol=1e-10, polish=True)
x = r.x
np.save(f"c7_n{n}_seed{seed}.npy", x)
C = x[: n * 3].reshape(n, 3); U = x[n * 3:]
print("P_k coefficients (a^2, a, 1):\n", np.round(C, 4)); print("U_k:", np.round(U, 4))

def exact_min_envelope(T):
    """min over a in R of max over ordered pairs (k,l) in T of P_k - P_l - U_k - U_l (exact candidates)."""
    fs = [C[k] - C[l] - np.array([0, 0, U[k] + U[l]]) for k, l in itertools.permutations(T, 2)]
    cands = []
    for f in fs:
        if abs(f[0]) > 1e-14: cands.append(-f[1] / (2 * f[0]))
    for f, g in itertools.combinations(fs, 2):
        for rt in np.roots(f - g) if np.any(np.abs(f - g) > 1e-14) else []:
            if abs(rt.imag) < 1e-9: cands.append(rt.real)
    lead = max(f[0] for f in fs)
    env = lambda a: max(np.polyval(f, a) for f in fs)
    best = min(cands, key=env)
    return env(best), best, lead

for T in [tuple(range(n))] + list(itertools.combinations(range(n), n - 1)):
    val, a_star, lead = exact_min_envelope(T)
    msg = f"T={T}: exact min envelope {val:+.5f} at a={a_star:+.4f}; largest leading coeff of envelope {lead:+.3f}"
    if val <= 0:
        lo = max(np.polyval(C[k], a_star) - U[k] for k in T); hi = min(np.polyval(C[k], a_star) + U[k] for k in T)
        b = (lo + hi) / 2
        ok = all(abs(b - np.polyval(C[k], a_star)) <= U[k] + 1e-12 for k in T)
        msg += f"; witness (a,b)=({a_star:.4f},{b:.4f}) in all bands: {ok}"
    print(msg)
