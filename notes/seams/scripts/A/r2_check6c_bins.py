"""Round 2, check 6: the best reduced fit rho~ in the case F = (t1 + eps*t2, t1^2), anchor (0, 0.3).

Admitted points: for each t1 on a grid, the kept t2 interval is found numerically from the
definition (same routine as check 5), then sampled densely. The foot of F(theta) on the parabola
solves 2c^3 + (1 - 2q)c - p = 0, which is strictly increasing in c for q < 1/2: bisection.
"""
import numpy as np
import importlib.util, sys
spec = importlib.util.spec_from_file_location("c5", "/Users/pmahon/.claude/jobs/898b1db8/tmp/seams/A/r2_check5_lib.py")
c5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c5)

eps = 0.1
cs, ks = 0.0, 0.3
y = np.array([cs + eps * ks, cs ** 2])
REACH = 0.5


def foot(p, q):
    lo = np.full(p.shape, -2.0); hi = np.full(p.shape, 2.0)
    h = lambda c: 2 * c ** 3 + (1 - 2 * q) * c - p
    for _ in range(80):
        m = 0.5 * (lo + hi)
        pos = h(m) > 0
        hi = np.where(pos, m, hi); lo = np.where(pos, lo, m)
    return 0.5 * (lo + hi)


ct_star = foot(np.array([y[0]]), np.array([y[1]]))[0]
P_star = np.array([ct_star, ct_star ** 2])
r_star = np.hypot(y[0] - P_star[0], y[1] - P_star[1])
print(f"anchor foot c~* = {ct_star:.8f}, dist(F(theta*), M) = {r_star:.3e}")

for U in [1e-4, 1e-3]:
    ug = np.arange(-np.sqrt(U) * 1.2, np.sqrt(U) * 1.2, 2e-5)
    lo, hi, _ = c5.slices(ug, y, U)
    ok = ~np.isnan(lo)
    ug, lo, hi = ug[ok], lo[ok], hi[ok]
    nb = 200
    edges_lo, edges_hi = ct_star - 3 * U, ct_star + 3 * U
    width = U / 100
    nbin = int(np.ceil((edges_hi - edges_lo) / width))
    t2min = np.full(nbin, np.inf); t2max = np.full(nbin, -np.inf)
    gmin = np.full(nbin, np.inf); gmax = np.full(nbin, -np.inf)
    worst_ratio = 0.0; rmax = r_star; outside = 0
    S = 2001
    for i in range(0, len(ug), 100):
        u = ug[i:i + 100][:, None]
        s = np.linspace(0, 1, S)[None, :]
        t2 = lo[i:i + 100][:, None] + s * (hi[i:i + 100] - lo[i:i + 100])[:, None]
        t1 = np.broadcast_to(u, t2.shape)
        p = t1 + eps * t2; q = t1 ** 2
        ct = foot(p.ravel(), q.ravel()).reshape(p.shape)
        dM = np.hypot(p - ct, q - ct ** 2)
        rmax = max(rmax, dM.max())
        dF = np.hypot(p - y[0], q - y[1])
        dP = np.hypot(ct - P_star[0], ct ** 2 - P_star[1])
        lam = REACH / (REACH - np.maximum(dM, r_star))
        with np.errstate(divide='ignore', invalid='ignore'):
            ratio = np.where(dF > 0, dP / (lam * dF), 0.0)
        worst_ratio = max(worst_ratio, ratio.max())
        b = np.floor((ct - edges_lo) / width).astype(int)
        outside += int(np.sum((b < 0) | (b >= nbin)))
        b = np.clip(b, 0, nbin - 1).ravel()
        np.minimum.at(t2min, b, t2.ravel()); np.maximum.at(t2max, b, t2.ravel())
        g = (t1 + eps * t2).ravel()
        np.minimum.at(gmin, b, g); np.maximum.at(gmax, b, g)
    used = np.isfinite(t2min)
    Dsl_t2 = np.max(t2max[used] - t2min[used]); mid_t2 = 0.5 * (t2max[used] + t2min[used])
    Ddr_t2 = mid_t2.max() - mid_t2.min()
    Dsl_g = np.max(gmax[used] - gmin[used]); mid_g = 0.5 * (gmax[used] + gmin[used])
    Ddr_g = mid_g.max() - mid_g.min()
    print(f"\nU = {U:g}: admitted t1 in [{ug.min():.5f}, {ug.max():.5f}], bins used {used.sum()}, "
          f"points outside bin range {outside}, max dist(F, M) = {rmax:.3e}")
    print(f"  (6a) worst ||phi'(rho~ theta) - phi'(rho~ theta*)|| / (Lambda ||F(theta) - F(theta*)||) = {worst_ratio:.6f}"
          f"  (violation iff > 1 + 1e-12)")
    print(f"  (6b) t2 against rho~: D~_slice = {Dsl_t2:.6g}, ratio to 2sqrt(U)/eps = {Dsl_t2 * eps / (2 * np.sqrt(U)):.4f};"
          f" D~_drift = {Ddr_t2:.6g}, ratio to 2U/eps = {Ddr_t2 * eps / (2 * U):.4f}")
    print(f"       t1+eps*t2 against rho~: D~_slice = {Dsl_g:.3e}, D~_drift = {Ddr_g:.6g}, ratio to 2U = {Ddr_g / (2 * U):.4f}")
    print(f"       (for contrast, against rho: t2 has D_slice = 2U/eps = {2*U/eps:.4g}, D_drift = 2sqrt(U)/eps = {2*np.sqrt(U)/eps:.4g})")
