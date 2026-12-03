"""C9b: mirror pairs with the repaired parameters (written before the run).
sigma in [1/sqrt2, 1), r = 1, D = 2 sigma r (m-1), threshold c in [D^2/2, D^2/2 + D r)  (here: the middle).
Hand claim: missing face of size 2m; witness for dropping record 2i-1 or 2i is a = z_i.
Defeat: whole family meets, or some (2m-1)-subfamily empty, under the exact envelope test (bands only),
or the subfamily fails at the named witness a = z_i."""
import itertools, sys, numpy as np
sys.argv = [sys.argv[0], "0"] + sys.argv[1:]
src = open("c8_construct.py").read().split("GRID = np.linspace")[0]
ns = {}; exec(src, ns); env_min = ns["env_min"]
sigma, r = 0.8, 1.0
for m in [int(x) for x in sys.argv[2].split(",")]:
    D = 2 * sigma * r * (m - 1)
    c = (D * D / 2 + (D * D / 2 + D * r)) / 2
    delta = r * r
    z = np.array([2 * sigma * r * i for i in range(m)])
    P = []
    for zi in z:
        qi = np.array([1.0, -2 * zi, zi * zi - c - delta])
        P += [qi / 2, -qi / 2]
    P = np.array(P); U = np.full(2 * m, c / 2); n = 2 * m
    full, lead = env_min(P, U, range(n))
    subs = [env_min(P, U, T)[0] for T in itertools.combinations(range(n), n - 1)]
    wit_ok = True
    for k in range(n):
        T = [j for j in range(n) if j != k]; a = z[k // 2]
        lo = max(np.polyval(P[j], a) - U[j] for j in T); hi = min(np.polyval(P[j], a) + U[j] for j in T)
        wit_ok &= lo <= hi + 1e-12
    print(f"n={n}: c={c:.3f}; all n: envelope min {full:+.3e} (lead {lead:+.1f}); worst (n-1)-subfamily {max(subs):+.3e}; "
          f"witness a=z_i works for every removal: {wit_ok}; missing face: {full > 0 and lead > 0 and max(subs) <= 0}",
          flush=True)
