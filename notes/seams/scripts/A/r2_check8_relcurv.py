"""Round 2, check 8: coefficient shadow for a curved leak range.
F_beta(t1, t2) = (t1 + eps sin t2, t1^2 - beta (1 - cos t2)), t2 in [-pi/2, pi/2], anchor (0, 0), exact data.
Membership from the definition: min over t2 (coarse grid + golden section) of ||F - y||^2 <= U^2.
"""
import numpy as np
eps = 0.1
GR = (np.sqrt(5) - 1) / 2
KG = np.linspace(-np.pi / 2, np.pi / 2, 2001)


def golden_min(func, a, b, iters=90):
    a = np.asarray(a, float).copy(); b = np.asarray(b, float).copy()
    for _ in range(iters):
        c = b - GR * (b - a); d = a + GR * (b - a)
        left = func(c) < func(d)
        b = np.where(left, d, b); a = np.where(left, a, c)
    x = 0.5 * (a + b)
    return x, func(x)


def profile(u, beta):
    """min over t2 of ||F(u, t2) - F(0, 0)||^2 for each u (array)."""
    u = np.atleast_1d(u)
    f = lambda k, uu=u: (uu + eps * np.sin(k)) ** 2 + (uu ** 2 - beta * (1 - np.cos(k))) ** 2
    fk = (u[:, None] + eps * np.sin(KG[None, :])) ** 2 + (u[:, None] ** 2 - beta * (1 - np.cos(KG[None, :]))) ** 2
    j = np.argmin(fk, axis=1)
    a = KG[np.clip(j - 1, 0, len(KG) - 1)]; b = KG[np.clip(j + 1, 0, len(KG) - 1)]
    _, v = golden_min(f, a, b)
    return v


def edge(beta, U, side, umax):
    """Outermost kept u on one side: scan outward on a log grid, then bisect."""
    us = side * np.geomspace(1e-7, umax, 400)
    kept = profile(us, beta) <= U ** 2
    if kept.all():
        return np.nan
    i = np.argmax(~kept)            # first not-kept going outward
    if i == 0:
        return 0.0
    lo, hi = abs(us[i - 1]), abs(us[i])
    for _ in range(60):
        m = 0.5 * (lo + hi)
        if profile(np.array([side * m]), beta)[0] <= U ** 2:
            lo = m
        else:
            hi = m
    # check no kept point further out on a fine scan (a second piece)
    far = side * np.linspace(hi, umax, 500)
    extra = int(np.sum(profile(far, beta) <= U ** 2))
    return 0.5 * (lo + hi), extra


rows = {}
for beta_m in [0, 1, 2, 3]:
    beta = beta_m * eps ** 2
    krel = 2 - beta / eps ** 2
    for U in [1e-6, 1e-5]:
        for side in [+1, -1]:
            h, extra = edge(beta, U, side, 0.09)
            pred = np.sqrt(2 * U / abs(krel)) if krel != 0 else (4 * eps ** 2 * U) ** 0.25
            rows[(beta_m, U, side)] = h
            print(f"beta={beta_m}eps^2 (k_rel={krel:+.0f}) U={U:.0e} side={side:+d}: half-width {h:.6e}, "
                  f"prediction {pred:.6e}, ratio {h/pred:.4f}, kept points further out: {extra}")
for beta_m in [0, 1, 2, 3]:
    for side in [+1, -1]:
        s = np.log(rows[(beta_m, 1e-5, side)] / rows[(beta_m, 1e-6, side)]) / np.log(10)
        print(f"beta={beta_m}eps^2 side={side:+d}: log-log slope {s:.4f}")
