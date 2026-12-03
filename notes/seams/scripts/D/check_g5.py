"""Seam D: Check 6 (G5, the split with noise, on the core's Q2 case) + Gumbel limit of P(empty) for Check 4."""
import numpy as np
from scipy.stats import norm, gumbel_r
from scipy.integrate import quad

rng = np.random.default_rng(1203)
q = norm.ppf(0.975)
lo = lambda c: np.maximum(1.0, c / 2)
hi = lambda c: np.minimum(2.0, c)
mid = lambda c: (lo(c) + hi(c)) / 2
spread = lambda c: hi(c) - lo(c)
N = 100_000
print("c0  sigma  E[diam a(C)]  fibre spread  lower-bound freq  upper-bound violations  empty C_Lambda")
for c0 in [2.0, 1.5]:
    for sig in [0.3, 0.1, 0.03, 0.01]:
        y = c0 + sig * rng.normal(size=N)
        cmin = np.maximum(1.0, y - q * sig)
        cmax = np.minimum(4.0, y + q * sig)
        ok = cmin <= cmax
        cmin, cmax = cmin[ok], cmax[ok]
        diam = hi(cmax) - lo(cmin)  # lo, hi nondecreasing in c
        # sharper upper bound: diam mid(C_Lambda) + sup spread on C_Lambda (spread is unimodal with peak at c=2)
        sup_spread = np.where((cmin <= 2) & (cmax >= 2), 1.0, np.maximum(spread(cmin), spread(cmax)))
        upper = (mid(cmax) - mid(cmin)) + sup_spread
        viol = np.sum(diam > upper + 1e-12)
        lower_freq = np.mean(np.where((cmin <= c0) & (c0 <= cmax), diam >= spread(c0) - 1e-12, False))
        print(f"{c0}  {sig:<5}  {diam.mean():.4f}        {spread(c0):.3f}         {lower_freq:.4f}            {viol}"
              f"                   {np.sum(~ok)}")

# Gumbel limit of P(empty) for K redundant records: P(G1 + G2 > 0), G iid Gumbel with location log(-0.5 log 0.95)
mu = np.log(-0.5 * np.log(0.95))
p = quad(lambda t: gumbel_r.sf(-t, loc=mu) * gumbel_r.pdf(t, loc=mu), -40, 40, limit=200)[0]
print(f"\nGumbel location {mu:.4f}, mean {mu + np.euler_gamma:.4f}; limit of P(empty) as K -> inf: {p:.4f}")
