"""Check 1 (seam A): kept part of the true fibre, scalar record F = th1 + eps*h(th2).
Membership is decided from the definition |F(theta) - y| <= U on a grid; no slice formula is used for it."""
import numpy as np

eps = 0.1
UoE_list = [3, 1, 0.3, 0.1, 0.09, 0.03, 0.01]

cases = [
    # name, h, h', window half-width, k*, max|h'| on window, stationary?
    ("lin", lambda k: k, lambda k: np.ones_like(k), 1.0, 0.3, 1.0),
    ("tanh0", np.tanh, lambda k: 1/np.cosh(k)**2, 8.0, 0.0, 1.0),
    ("tanh1.5", np.tanh, lambda k: 1/np.cosh(k)**2, 8.0, 1.5, 1.0),
    ("sin0.5", np.sin, np.cos, 8.0, 0.5, 1.0),
    ("sinpi/2", np.sin, np.cos, 8.0, np.pi/2, 1.0),
    ("dying", lambda k: k/(1+k**2), lambda k: (1-k**2)/(1+k**2)**2, 50.0, 0.0, 1.0),
]

def F(th1, th2, h):
    return th1 + eps*h(th2)

def run(name, h, dh, W, ks, Lam_h, UoE, eta_frac):
    U = UoE*eps
    dk = min(1e-3, UoE/(400*Lam_h))
    n = int(2*W/dk) + 1
    if n > 4_000_000:
        n = 4_000_000
    k = np.linspace(-W, W, n)
    dk = k[1]-k[0]
    c = 0.0
    y = F(0.0, np.array([ks]), h)[0] + eta_frac*U
    kept = np.abs(F(c, k, h) - y) <= U          # the definition
    e = eps*h(k); estar = eps*h(np.array([ks]))[0]
    d = np.abs(k - ks)
    out = {}
    out["n"] = n; out["dk"] = dk
    out["diam"] = (k[kept].max()-k[kept].min()) if kept.any() else 0.0
    out["edge"] = bool(kept[0] or kept[-1])
    # (1a) r_bar(2U): farthest point with |e-e*| <= 2U  (= sup{r: omega*(r) <= 2U})
    rbar = d[np.abs(e-estar) <= 2*U].max()
    out["rbar2U"] = rbar
    out["maxdist_kept"] = d[kept].max() if kept.any() else 0.0
    out["viol1a"] = bool(out["maxdist_kept"] > rbar + dk)
    # (1b) inner ball radius s/Lambda
    s = U - abs(eta_frac*U)
    Lam = eps*Lam_h
    r_in = s/Lam
    inner = d <= r_in - dk
    out["r_in"] = r_in
    out["viol1b"] = bool(np.any(inner & ~kept))
    # piece through k*
    i0 = int(np.argmin(d))
    if kept[i0]:
        notk = np.flatnonzero(~kept)
        left = notk[notk < i0]; right = notk[notk > i0]
        lo = left.max()+1 if left.size else 0
        hi = right.min()-1 if right.size else n-1
        out["piece"] = k[hi]-k[lo]
        out["piece_edge"] = bool(lo == 0 or hi == n-1)
    else:
        out["piece"] = float('nan'); out["piece_edge"] = False
    # first-order prediction
    slope = abs(dh(np.array([ks]))[0])
    if slope > 1e-12:
        out["fo"] = 2*U/(eps*slope)
    else:
        out["fo"] = 2*np.sqrt(2*U/eps)   # sin at its top: 1 - cos(r) = U/eps
    # far piece (dying leak)
    out["far"] = bool(np.any(kept & (d > 10)))
    return out

print(f"eps={eps}")
for (name, h, dh, W, ks, Lh) in cases:
    for eta in (0.0, 0.5):
        for UoE in UoE_list:
            o = run(name, h, dh, W, ks, Lh, UoE, eta)
            print(f"{name:8s} eta={eta:.1f}U U/eps={UoE:5.2f} n={o['n']:8d} diam={o['diam']:9.4f} edge={o['edge']!s:5s} "
                  f"piece={o['piece']:9.5f} pieceEdge={o['piece_edge']!s:5s} FO={o['fo']:9.5f} ratio={o['piece']/o['fo']:7.4f} "
                  f"rbar2U={o['rbar2U']:9.4f} maxdist={o['maxdist_kept']:9.4f} r_in={o['r_in']:8.4f} "
                  f"v1a={o['viol1a']} v1b={o['viol1b']} far={o['far']}")
