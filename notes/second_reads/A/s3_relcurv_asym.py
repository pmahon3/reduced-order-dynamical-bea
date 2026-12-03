"""Second read, seam A, item 5: kappa_rel = <nu,D2 phi'> + <nu,D2 e>/lambda^2 in a family with no parity.
phi'(c) = (c, c^2 + gam c^3); e(k) = (eps (k + mu k^2), -(beta/2) k^2 + eta k^3); theta* = (0,0), y = F(theta*) = 0.
De(0) = (eps, 0) = -lambda Dphi'(0) with lambda = -eps; <nu, D2 e(0)> = -beta; kappa_rel = 2 - beta/eps^2.
Admission from the definition: min over k in [-1,1] of ||F(c,k)||, by dense grid in k then bounded refinement."""
import numpy as np
from scipy.optimize import minimize_scalar

eps, gam, mu, eta = 0.1, 1.5, 0.8, 0.05
kg = np.linspace(-1, 1, 4001)


def F(c, k, beta):
    return np.array([c + eps * (k + mu * k ** 2), c ** 2 + gam * c ** 3 - 0.5 * beta * k ** 2 + eta * k ** 3])


def resid(c, beta):
    v = F(c, kg, beta)
    n = np.hypot(v[0], v[1])
    i = int(np.argmin(n))
    a, b = kg[max(i - 1, 0)], kg[min(i + 1, len(kg) - 1)]
    r = minimize_scalar(lambda k: np.hypot(*F(c, k, beta)), bounds=(a, b), method='bounded',
                        options={'xatol': 1e-14})
    return min(r.fun, n[i])


def edge(beta, U, side, cmax=0.2):
    # walk outward from 0 on a fine grid to the first non-admitted c, then bisect
    cs = side * np.linspace(0, cmax, 4001)
    prev = 0.0
    for cc in cs[1:]:
        if resid(cc, beta) > U:
            lo, hi = prev, cc
            for _ in range(60):
                m = 0.5 * (lo + hi)
                lo, hi = (m, hi) if resid(m, beta) <= U else (lo, m)
            return abs(lo)
        prev = cc
    return np.inf


for beta in (0.0, eps ** 2, 3 * eps ** 2):
    kr = 2 - beta / eps ** 2
    for U in (1e-4, 1e-5, 1e-6):
        pred = np.sqrt(2 * U / abs(kr))
        L = edge(beta, U, -1, cmax=min(0.2, 40 * pred)); R = edge(beta, U, +1, cmax=min(0.2, 40 * pred))
        print(f"kappa_rel={kr:+.1f} U={U:.0e} left/pred={L / pred:.4f} right/pred={R / pred:.4f}")
