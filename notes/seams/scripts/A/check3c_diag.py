"""Check 3b follow-up: the cases with D_drift relative error > 1%. Re-run them with finer grids."""
import numpy as np
src = open("check3b_affine.py").read()
rng = np.random.default_rng(20261203)
U = 1.0
cases = []
for trial in range(200):
    m = rng.choice([2, 3]); Jc = rng.normal(size=m); Jk = rng.normal(size=m)
    eps = rng.uniform(0.05, 1.0); a, b = rng.normal(size=2)
    cases.append((trial, m, Jc, Jk, eps, a, b))

def run(Jc, Jk, eps, a, b, N1, n2):
    A = Jc @ Jc; C = Jk @ Jc; L = Jk @ Jk
    J = np.column_stack([Jc, eps*Jk]); M = J.T @ J; Minv = np.linalg.inv(M)
    h1 = U*np.sqrt(Minv[0, 0])*1.02; h2 = U*np.sqrt(Minv[1, 1])*1.05
    t1 = np.linspace(-h1, h1, N1); t2 = np.linspace(-h2, h2, n2)
    mids = []; smax = 0
    for x in t1:
        r = (Jc[:, None]*x + eps*Jk[:, None]*t2[None, :])
        kept = (r*r).sum(0) <= U*U
        if not kept.any(): continue
        gv = a*x + b*t2[kept]; mids.append(0.5*(gv.min()+gv.max())); smax = max(smax, gv.max()-gv.min())
    wp = a - b*C/(eps*L); S2 = A - C*C/L
    dd_cf = 2*U*abs(wp)/np.sqrt(S2)
    diam_cf = 2*U*np.sqrt(np.array([a, b]) @ Minv @ np.array([a, b]))
    return max(mids)-min(mids), dd_cf, diam_cf, len(mids), L/(L - C*C/A)

for (trial, m, Jc, Jk, eps, a, b) in cases:
    dd, dd_cf, diam_cf, nm, ratio = run(Jc, Jk, eps, a, b, 801, 4001)
    if abs(dd-dd_cf)/dd_cf > 0.01:
        print(f"trial {trial}: m={m} eps={eps:.3f} L/Lperp={ratio:.1f} Ddrift_cf={dd_cf:.4f} diam_cf={diam_cf:.4f} grid801={dd:.4f} (nonempty slices {nm})")
        for N1, n2 in [(3201, 8001), (12801, 8001), (12801, 32001)]:
            dd2, *_ , nm2, _ = run(Jc, Jk, eps, a, b, N1, n2)
            print(f"      N1={N1} n2={n2}: Ddrift={dd2:.5f} relerr={abs(dd2-dd_cf)/dd_cf:.2e} slices={nm2}")
