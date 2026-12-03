"""Round 2, check 5: the case F = (t1 + eps*t2, t1^2) on R x [-1, 1].

Membership is decided from the definition ||F(theta) - y|| <= U only:
for each t1 on a grid, the kept t2 are found numerically (coarse grid, golden-section
minimisation, bisection for the edges). No closed form decides membership.
Closed forms appear only in the comparison columns.
"""
import numpy as np

eps = 0.1
GR = (np.sqrt(5) - 1) / 2


def F(t1, t2):
    return t1 + eps * t2, t1 ** 2


def fval(u, k, y, U):
    p, q = F(u, k)
    return (p - y[0]) ** 2 + (q - y[1]) ** 2 - U ** 2


def golden_min(func, a, b, iters=80):
    """Vectorised golden-section minimisation of func on [a, b] (arrays)."""
    a = np.asarray(a, float).copy(); b = np.asarray(b, float).copy()
    for _ in range(iters):
        c = b - GR * (b - a); d = a + GR * (b - a)
        left = func(c) < func(d)
        b = np.where(left, d, b); a = np.where(left, a, c)
    x = 0.5 * (a + b)
    return x, func(x)


def bisect(func, lo, hi, iters=80):
    """Vectorised bisection: func(lo) > 0 >= func(hi) or the reverse; returns the crossing."""
    flo = func(lo)
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        fm = func(mid)
        same = np.sign(fm) == np.sign(flo)
        lo = np.where(same, mid, lo); flo = np.where(same, fm, flo)
        hi = np.where(same, hi, mid)
    return 0.5 * (lo + hi)


KG = np.linspace(-1, 1, 401)


def slices(u, y, U):
    """For each u, the kept t2 interval [lo, hi] (nan if empty) and a multi-interval flag."""
    fk = fval(u[:, None], KG[None, :], y, U)
    j = np.argmin(fk, axis=1)
    sgn = np.sign(fk)
    nchange = np.sum(sgn[:, 1:] != sgn[:, :-1], axis=1)
    multi = nchange > 2
    a = KG[np.clip(j - 1, 0, len(KG) - 1)]; b = KG[np.clip(j + 1, 0, len(KG) - 1)]
    kmin, fmin = golden_min(lambda k: fval(u, k, y, U), a, b)
    kept = fmin <= 0
    lo = np.full(u.shape, np.nan); hi = np.full(u.shape, np.nan)
    if kept.any():
        uk = u[kept]; km = kmin[kept]
        f = lambda k: fval(uk, k, y, U)
        left_end = f(np.full(uk.shape, -1.0)) <= 0
        right_end = f(np.full(uk.shape, 1.0)) <= 0
        L = bisect(f, np.full(uk.shape, -1.0), km.copy())
        R = bisect(f, km.copy(), np.full(uk.shape, 1.0))
        lo[kept] = np.where(left_end, -1.0, L)
        hi[kept] = np.where(right_end, 1.0, R)
    return lo, hi, multi


def kept_u(u, y, U):
    lo, hi, _ = slices(np.atleast_1d(u), y, U)
    return ~np.isnan(lo)


def refine_edge(ua, ub, pred):
    """pred(u) boolean; pred(ua) != pred(ub). Bisection in u."""
    pa = pred(ua)
    for _ in range(60):
        m = 0.5 * (ua + ub)
        if pred(m) == pa:
            ua = m
        else:
            ub = m
    return 0.5 * (ua + ub)


def pieces_from_grid(ug, keptmask, pred):
    """Connected pieces of kept u on the grid, with edges refined by bisection."""
    out = []
    idx = np.where(keptmask)[0]
    if len(idx) == 0:
        return out
    breaks = np.where(np.diff(idx) > 1)[0]
    starts = np.r_[idx[0], idx[breaks + 1]]
    ends = np.r_[idx[breaks], idx[-1]]
    for s, e in zip(starts, ends):
        left = ug[s] if s == 0 else refine_edge(ug[s - 1], ug[s], pred)
        right = ug[e] if e == len(ug) - 1 else refine_edge(ug[e], ug[e + 1], pred)
        out.append((left, right))
    return out


def dist_to_E(u, y):
    """(A3): distance from y - phi'(u) to the leak range E = [-eps, eps] x {0}."""
    r1 = y[0] - u; r2 = y[1] - u ** 2
    d1 = np.maximum(np.abs(r1) - eps, 0.0)
    return np.sqrt(d1 ** 2 + r2 ** 2)


def khat(u, y):
    """Valley floor from the leak alone: argmin_k ||e(k) - (y - phi'(u))|| over k in [-1, 1]."""
    u = np.atleast_1d(u)
    r1 = y[0] - u; r2 = y[1] - u ** 2
    func = lambda k: (eps * k - r1) ** 2 + r2 ** 2
    fk = (eps * KG[None, :] - r1[:, None]) ** 2 + r2[:, None] ** 2
    j = np.argmin(fk, axis=1)
    a = KG[np.clip(j - 1, 0, len(KG) - 1)]; b = KG[np.clip(j + 1, 0, len(KG) - 1)]
    k, _ = golden_min(func, a, b)
    return k


