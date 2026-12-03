"""Second read, seam A, items 6-7: the case F = (c + eps k, c^2) on R x [-1,1], eps = 0.1.
Slices from the definition: (c + eps k - y1)^2 + (c^2 - y2)^2 <= U^2, k in [-1,1] (an interval in k)."""
import numpy as np

eps = 0.1


def slices(cstar, kstar, U, c):
    y1 = cstar + eps * kstar; y2 = cstar ** 2
    t = U ** 2 - (c ** 2 - y2) ** 2
    ok = t >= 0
    s = np.sqrt(np.where(ok, t, 0))
    klo = np.maximum((y1 - c - s) / eps, -1.0)
    khi = np.minimum((y1 - c + s) / eps, 1.0)
    ok &= klo <= khi
    return ok, klo, khi


def pieces(ok):
    idx = np.flatnonzero(ok)
    if idx.size == 0:
        return 0
    return 1 + int(np.sum(np.diff(idx) > 1))


c = np.linspace(-0.3, 0.3, 1_200_001)
print("Anchor A (0, 0.3): diam theta2 against (2/eps)(v + 2v^3), v^4 + 4v^6 = U^2")
for U in (1e-4, 1e-3, 3e-3):
    ok, klo, khi = slices(0.0, 0.3, U, c)
    diam = khi[ok].max() - klo[ok].min()
    # solve v^4 + 4 v^6 = U^2 by bisection
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if m ** 4 + 4 * m ** 6 < U ** 2 else (lo, m)
    pred = 2 / eps * (lo + 2 * lo ** 3)
    ser = 2 / eps * (np.sqrt(U) + U ** 1.5 - 1.5 * U ** 2.5)
    th1 = c[ok].max() - c[ok].min()
    g3 = (c + eps * klo)[ok].min(), (c + eps * khi)[ok].max()
    print(f"  U={U:.0e} diam={diam:.6f} pred={pred:.6f} series={ser:.6f} ratio={diam / pred:.6f} "
          f"theta1 spread={th1:.5f} (2sqrtU={2 * np.sqrt(U):.5f}) theta1+eps*theta2 spread={g3[1] - g3[0]:.2e}")

print("Anchor C (0.02, 0.3): pieces of the coefficient shadow and theta2 spread; c*^2 = 4e-4")
for U in (1e-4, 3e-4, 3.9e-4, 4.1e-4, 5e-4, 1e-3, 3e-3):
    ok, klo, khi = slices(0.02, 0.3, U, c)
    print(f"  U={U:.1e} pieces={pieces(ok)} c range=[{c[ok].min():.5f},{c[ok].max():.5f}] "
          f"theta2 spread={khi[ok].max() - klo[ok].min():.4f}")
print("Twin check: F(0.02,0.3) vs F(-0.02,0.7):", (0.02 + eps * 0.3, 0.02 ** 2), (-0.02 + eps * 0.7, 0.02 ** 2))
print("F(eps,-1), F(-eps,1):", (eps - eps, eps ** 2), (-eps + eps, eps ** 2))

print("Anchor B (0.05, 0.3): extents left/right")
for U in (1e-3, 3e-3):
    ok, klo, khi = slices(0.05, 0.3, U, c)
    print(f"  U={U:.0e} pieces={pieces(ok)} left ext={0.05 - c[ok].min():.6f} right ext={c[ok].max() - 0.05:.6f} "
          f"pred right={np.sqrt(0.0025 + U) - 0.05:.6f} pred left (U<c*^2)={0.05 - np.sqrt(max(0.0025 - U, 0)):.6f}")
