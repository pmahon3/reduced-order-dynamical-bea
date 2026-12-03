"""Check 3b (seam A): first-order split (A2.1) on random affine records.
F(theta) = J theta, J = [Jc, eps*Jk] (m x 2), theta* = 0, y = 0, U = 1, g = a th1 + b th2.
Grid computation from the definition ||J theta|| <= U; closed forms used only for the window and for comparison."""
import numpy as np
rng = np.random.default_rng(20261203)
U = 1.0
N1, N2 = 801, 4001
worst = dict(ds=0, dd=0, diam=0, pyth=0)
edge_hits = 0
rows = []
for trial in range(200):
    m = rng.choice([2, 3])
    Jc = rng.normal(size=m); Jk = rng.normal(size=m)
    eps = rng.uniform(0.05, 1.0)
    a, b = rng.normal(size=2)
    A = Jc @ Jc; C = Jk @ Jc; L = Jk @ Jk
    J = np.column_stack([Jc, eps*Jk]); M = J.T @ J
    Dg = np.array([a, b])
    diam_cf = 2*U*np.sqrt(Dg @ np.linalg.solve(M, Dg))
    ds_cf = 2*U*abs(b)/(eps*np.sqrt(L))
    wp = a - b*C/(eps*L); S2 = A - C*C/L
    dd_cf = 2*U*abs(wp)/np.sqrt(S2)
    # windows from the closed-form extents of the ellipse (half-widths), padded
    Minv = np.linalg.inv(M)
    h1 = U*np.sqrt(Minv[0, 0])*1.02; h2 = U*np.sqrt(Minv[1, 1])*1.05
    Lp = L - C*C/A
    n2 = int(min(40001, max(N2, 800*np.sqrt(L/Lp))))
    t1 = np.linspace(-h1, h1, N1); t2 = np.linspace(-h2, h2, n2)
    smax = 0.0; mids = []; gmin = np.inf; gmax = -np.inf
    for x in t1:
        r = (Jc[:, None]*x + eps*Jk[:, None]*t2[None, :])
        kept = (r*r).sum(0) <= U*U           # the definition
        if not kept.any():
            continue
        if kept[0] or kept[-1]:
            edge_hits += 1
        gv = a*x + b*t2[kept]
        lo, hi = gv.min(), gv.max()
        smax = max(smax, hi-lo); mids.append(0.5*(lo+hi)); gmin = min(gmin, lo); gmax = max(gmax, hi)
    ds, dd, diam = smax, max(mids)-min(mids), gmax-gmin
    e_ds = abs(ds-ds_cf)/ds_cf; e_dd = abs(dd-dd_cf)/max(dd_cf, 1e-12); e_diam = abs(diam-diam_cf)/diam_cf
    e_py = abs(ds**2+dd**2-diam**2)/diam**2
    # paper's eq:split first term, for contrast (chart-dependent): D_C g A^{-1} D_C g^T
    split1 = 2*U*abs(a)/np.sqrt(A)
    rows.append((trial, m, eps, e_ds, e_dd, e_diam, e_py, dd_cf, split1, diam_cf, n2))
    worst['ds'] = max(worst['ds'], e_ds); worst['dd'] = max(worst['dd'], e_dd if dd_cf > 1e-3*diam_cf else 0)
    worst['diam'] = max(worst['diam'], e_diam); worst['pyth'] = max(worst['pyth'], e_py)
print("worst relative errors over 200 cases:", {k: f"{v:.2e}" for k, v in worst.items()})
print("slices touching the theta2 window edge:", edge_hits)
print("cases with D_drift_cf < 1e-3 diam (relative D_drift error not meaningful):",
      sum(1 for r in rows if r[7] < 1e-3))
print("median |D_drift - eq:split first term|/diam:", np.median([abs(r[7]-r[8])/r[9] for r in rows]))
print("max n2 used:", max(r[10] for r in rows))
for r in rows[:5]:
    print(r)
print("cases with D_drift rel err > 1%:", [(r[0], f"{r[4]:.3e}", f"Ddrift/diam={r[7]/r[9]:.4f}") for r in rows if r[4] > 0.01])
