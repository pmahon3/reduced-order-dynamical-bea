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


anchors = {'A': (0.0, 0.3), 'B': (0.05, 0.3), 'C': (0.02, 0.3), 'D': (0.0, 0.9)}
Us = [1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1]
claims = {'t1': (1.0, 0.0), 't2': (0.0, 1.0), 't1+eps*t2': (1.0, eps), 't1+t2': (1.0, 1.0)}
interior = {'A': [1e-4, 3e-4, 1e-3, 3e-3], 'B': [1e-4, 3e-4, 1e-3], 'C': [], 'D': []}

ug = np.linspace(-0.3, 0.3, 30001)
CH = 2000

for name, (cs, ks) in anchors.items():
    y = np.array(F(cs, ks))
    for U in Us:
        lo = np.empty_like(ug); hi = np.empty_like(ug); multi = np.zeros(ug.shape, bool)
        for i in range(0, len(ug), CH):
            l, h, m = slices(ug[i:i + CH], y, U)
            lo[i:i + CH] = l; hi[i:i + CH] = h; multi[i:i + CH] = m
        kept = ~np.isnan(lo)
        pred = lambda uu: bool(kept_u(uu, y, U)[0])
        pcs = pieces_from_grid(ug, kept, pred)
        # (A3) shadow from the leak range alone
        cu_mask = dist_to_E(ug, y) <= U
        predA3 = lambda uu: bool(dist_to_E(np.atleast_1d(uu), y)[0] <= U)
        pcsA3 = pieces_from_grid(ug, cu_mask, predA3)
        # evaluation points: kept grid points plus refined edges (nudged inside)
        edges = []
        for (a_, b_) in pcs:
            span = b_ - a_
            edges += [a_ + 1e-9 * max(span, 1e-12), b_ - 1e-9 * max(span, 1e-12)]
        ue = np.r_[ug[kept], np.array(edges)]
        le, he, me = slices(ue, y, U)
        ok = ~np.isnan(le)
        ue, le, he = ue[ok], le[ok], he[ok]
        kh = khat(ue, y)
        print(f"\n=== anchor {name} (c*={cs}, k*={ks}), U={U:g}, multi-interval slices: {int(multi.sum())}")
        print("  pieces (grid):", ["[%.6f, %.6f]" % p for p in pcs])
        print("  pieces (A3)  :", ["[%.6f, %.6f]" % p for p in pcsA3])
        if len(pcs) == len(pcsA3):
            gap = max(max(abs(p[0] - q[0]), abs(p[1] - q[1])) for p, q in zip(pcs, pcsA3)) if pcs else 0
            print(f"  (5a) max endpoint gap grid vs A3: {gap:.2e}  (grid step {ug[1]-ug[0]:.1e})")
        else:
            print("  (5a) DIFFERENT NUMBER OF PIECES")
        print(f"  max kept t2: {np.nanmax(he):.6f}  min kept t2: {np.nanmin(le):.6f}")
        diamCU = max(p[1] for p in pcs) - min(p[0] for p in pcs)
        for cname, (a, b) in claims.items():
            glo = np.minimum(a * ue + b * le, a * ue + b * he)
            ghi = np.maximum(a * ue + b * le, a * ue + b * he)
            Dsl = np.max(ghi - glo)
            mid = 0.5 * (glo + ghi)
            Ddr = np.max(mid) - np.min(mid)
            diam = np.max(ghi) - np.min(glo)
            G = a * ue + b * kh
            dG = np.max(G) - np.min(G)
            line = (f"  {cname:10s} D_slice={Dsl:.6g} D_drift={Ddr:.6g} diam={diam:.6g} diamG={dG:.6g}"
                    f" |Ddrift-diamG|={abs(Ddr-dG):.2e} (5c viol={abs(Ddr-dG) > Dsl + 1e-6})")
            if U in interior[name]:
                pred_sl = 2 * U * abs(b) / eps
                pred_dr = abs(a - b / eps) * diamCU
                e1 = abs(Dsl - pred_sl) / pred_sl if pred_sl > 0 else abs(Dsl)
                e2 = abs(Ddr - pred_dr) / pred_dr if pred_dr > 0 else abs(Ddr)
                e3 = abs(Ddr - dG) / Ddr if Ddr > 1e-12 else abs(Ddr - dG)
                line += f"\n             (5b) relerr D_slice {e1:.1e}, D_drift vs |a-b/eps|diamCU {e2:.1e}; (5c-sym) {e3:.1e}"
                if name == 'A' and cname == 't2':
                    r = np.roots([4, 1, 0, -U ** 2])
                    x = max(rr.real for rr in r if abs(rr.imag) < 1e-12 and rr.real > 0)
                    v = np.sqrt(x)
                    pd = 2 / eps * (v + 2 * v ** 3)
                    line += f"; diam vs (2/eps)(v+2v^3)={pd:.6g}: relerr {abs(diam-pd)/pd:.1e}"
            print(line)
        if name == 'B':
            p0 = [p for p in pcs if p[0] <= cs <= p[1]][0]
            print(f"  (5e) extents of the piece through c*: left {cs-p0[0]:.6f}, right {p0[1]-cs:.6f}")
            print(f"       exact-root predictions: right {np.sqrt(cs**2+U)-cs:.6f}, "
                  f"left {cs-np.sqrt(cs**2-U) if U <= cs**2 else float('nan'):.6f}; first order U/(2c*) = {U/(2*cs):.6f}")
        if name == 'A' and U == 1e-4:
            # (5d) split bound for g = t1 + eps*t2: diam g'(C_U) + min(2eps, 2U + diam phi'(C_U))
            cu = np.linspace(pcsA3[0][0], pcsA3[-1][1], 2001)
            P = np.c_[cu, cu ** 2]
            dphi = np.max(np.sqrt(((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)))
            split = (cu.max() - cu.min()) + min(2 * eps, 2 * U + dphi)
            a, b = claims['t1+eps*t2']
            glo = np.minimum(a * ue + b * le, a * ue + b * he); ghi = np.maximum(a * ue + b * le, a * ue + b * he)
            diam = np.max(ghi) - np.min(glo)
            print(f"  (5d) split bound {split:.6g}, true diam {diam:.6g}, ratio {split/diam:.1f}; diam phi'(C_U) = {dphi:.6g}")
