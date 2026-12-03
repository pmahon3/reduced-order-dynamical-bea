"""Second read, seam A, item 1 (A4 Woodbury drift; A2.1 split) with p,q not both 1.
Admitted set from the definition ||J dtheta|| <= U (y = F(theta*)). No closed form decides membership.
p=2,q=1: grid over dc, slice in dk solved as a scalar quadratic inequality.
p=1,q=2: grid over dc, slice extremes of g by a generic constrained optimiser (SLSQP).
Compare D_slice, D_drift, diam with the closed forms of (A2.1)/(A4)."""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(12345)
U = 1.0


def closed(Jc, Jk, eps, a, b):
    A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk
    Li = np.linalg.inv(L)
    Q = A - C.T @ Li @ C
    wp = a - (b @ Li @ C) / eps
    Ds = 2 * U / eps * np.sqrt(b @ Li @ b)
    Dd = 2 * U * np.sqrt(wp @ np.linalg.solve(Q, wp))
    J = np.hstack([Jc, eps * Jk]); M = J.T @ J
    Dg = np.concatenate([a, b])
    diam = 2 * U * np.sqrt(Dg @ np.linalg.solve(M, Dg))
    # Woodbury drift for b = 0 form, and eq:split pieces
    return Ds, Dd, diam, Q


def case_p2q1(eps):
    m = 3
    Jc = rng.normal(size=(m, 2)); Jk = rng.normal(size=(m, 1))
    a = rng.normal(size=2); b = rng.normal(size=1)
    Ds, Dd, diam, Q = closed(Jc, Jk, eps, a, b)
    Qi = np.linalg.inv(Q)
    h = U * np.sqrt(np.diag(Qi)) * 1.02
    n = 1201
    x = np.linspace(-h[0], h[0], n); yv = np.linspace(-h[1], h[1], n)
    X, Y = np.meshgrid(x, yv, indexing='ij')
    j = Jk[:, 0]
    R = X[..., None] * Jc[:, 0] + Y[..., None] * Jc[:, 1]   # n,n,m
    qa = eps ** 2 * (j @ j)
    qb = 2 * eps * (R @ j)
    qc = (R ** 2).sum(-1) - U ** 2
    disc = qb ** 2 - 4 * qa * qc
    adm = disc >= 0
    sq = np.sqrt(np.where(adm, disc, 0))
    k1 = (-qb - sq) / (2 * qa); k2 = (-qb + sq) / (2 * qa)
    g1 = a[0] * X + a[1] * Y + b[0] * k1
    g2 = a[0] * X + a[1] * Y + b[0] * k2
    lo = np.minimum(g1, g2); hi = np.maximum(g1, g2)
    mid = 0.5 * (lo + hi)
    Ds_g = (hi - lo)[adm].max()
    Dd_g = mid[adm].max() - mid[adm].min()
    diam_g = hi[adm].max() - lo[adm].min()
    return (Ds, Dd, diam), (Ds_g, Dd_g, diam_g)


def case_p1q2(eps):
    m = 3
    Jc = rng.normal(size=(m, 1)); Jk = rng.normal(size=(m, 2))
    a = rng.normal(size=1); b = rng.normal(size=2)
    Ds, Dd, diam, Q = closed(Jc, Jk, eps, a, b)
    def resid(c):
        r = Jc[:, 0] * c
        k0 = np.linalg.lstsq(eps * Jk, -r, rcond=None)[0]
        return np.linalg.norm(r + eps * Jk @ k0)
    lo_, hi_ = 0.0, 1.0
    while resid(hi_) <= U: hi_ *= 2
    for _ in range(80):
        mm = 0.5 * (lo_ + hi_)
        lo_, hi_ = (mm, hi_) if resid(mm) <= U else (lo_, mm)
    hc = lo_
    cs = np.linspace(-hc, hc, 201)
    mids, widths, his, los = [], [], [], []
    for c in cs:
        r = Jc[:, 0] * c
        k0 = np.linalg.lstsq(eps * Jk, -r, rcond=None)[0]
        if np.linalg.norm(r + eps * Jk @ k0) > U:
            continue
        cons = {'type': 'ineq', 'fun': lambda k, r=r: U ** 2 - np.sum((r + eps * Jk @ k) ** 2)}
        vals = []
        for sgn in (1, -1):
            res = minimize(lambda k: sgn * (b @ k), k0 + 1e-3, constraints=[cons], method='SLSQP',
                           options={'ftol': 1e-13, 'maxiter': 500})
            vals.append(b @ res.x)
        hi = max(vals) + a[0] * c; lo = min(vals) + a[0] * c
        his.append(hi); los.append(lo); mids.append(0.5 * (hi + lo)); widths.append(hi - lo)
    mids = np.array(mids)
    return (Ds, Dd, diam), (max(widths), mids.max() - mids.min(), max(his) - min(los))


out = []
for kind, fn in (('p2q1', case_p2q1), ('p1q2', case_p1q2)):
    for t in range(12):
        eps = rng.uniform(0.05, 1.0)
        cl, gr = fn(eps)
        rel = [abs(g - c) / cl[2] for g, c in zip(gr, cl)]   # errors relative to diam
        pyth = abs(cl[0] ** 2 + cl[1] ** 2 - cl[2] ** 2) / cl[2] ** 2
        out.append((kind, t, eps, cl, gr, rel, pyth))
        print(f"{kind} t={t:2d} eps={eps:.3f} closed Ds,Dd,diam={cl[0]:.4f},{cl[1]:.4f},{cl[2]:.4f} "
              f"grid={gr[0]:.4f},{gr[1]:.4f},{gr[2]:.4f} relerr/diam={max(rel):.2e} pyth={pyth:.1e}")
print("worst rel err / diam:", max(max(o[5]) for o in out))
