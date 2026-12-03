"""Round 2, check 9: same first and second order, opposite fates (alpha = +1 vs -1)."""
import numpy as np
eps = 0.1


def F(c1, c2, k1, k2, alpha):
    return np.stack([c1 + eps * k1, c2 + eps * k2,
                     c1 ** 2 + c2 ** 2 + alpha * c1 ** 4 - eps ** 2 * (k1 ** 2 + 3 * k2 ** 2)])


# (9a) alpha = +1: points of the curve c2 = +-c1^2/sqrt(2), k = -c/eps
c1 = np.linspace(-0.05, 0.05, 1001)
worst = 0.0
for sgn in (+1, -1):
    c2 = sgn * c1 ** 2 / np.sqrt(2)
    r = F(c1, c2, -c1 / eps, -c2 / eps, +1.0)
    worst = max(worst, np.max(np.linalg.norm(r, axis=0)))
print(f"(9a) alpha=+1: max ||F(c, -c/eps) - y|| on the curve = {worst:.3e}")


# (9b) profile over k for alpha = -1 (and +1 for contrast), by Gauss-Newton from k = -c/eps
def profile(c1, c2, alpha, steps=30):
    k1 = -c1 / eps; k2 = -c2 / eps
    for _ in range(steps):
        r = F(c1, c2, k1, k2, alpha)
        # Jacobian in k: rows d r_i / d k_j
        J11 = eps; J22 = eps
        J31 = -2 * eps ** 2 * k1; J32 = -6 * eps ** 2 * k2
        # normal equations (J^T J) dk = -J^T r
        a11 = J11 ** 2 + J31 ** 2; a22 = J22 ** 2 + J32 ** 2; a12 = J31 * J32
        b1 = -(J11 * r[0] + J31 * r[2]); b2 = -(J22 * r[1] + J32 * r[2])
        det = a11 * a22 - a12 ** 2
        k1 = k1 + (a22 * b1 - a12 * b2) / det; k2 = k2 + (a11 * b2 - a12 * b1) / det
    return np.linalg.norm(F(c1, c2, k1, k2, alpha), axis=0)


g = np.linspace(-0.05, 0.05, 201)
C1, C2 = np.meshgrid(g, g, indexing='ij')
for alpha in (-1.0, +1.0):
    p = profile(C1, C2, alpha)
    for U in (1e-6, 1e-8, 1e-9):
        kept = p <= U
        ext1 = np.max(np.abs(C1[kept])) if kept.any() else 0.0
        ext2 = np.max(np.abs(C2[kept])) if kept.any() else 0.0
        far = int(np.sum(kept & (np.abs(C1) >= 0.01)))
        print(f"alpha={alpha:+.0f} U={U:.0e}: kept grid points {int(kept.sum())}, max|c1| {ext1:.4f}, max|c2| {ext2:.5f},"
              f" kept with |c1|>=0.01: {far}  (U^(1/4) = {U**0.25:.4f})")
# the alpha=+1 curve passes between grid points; show the profile along it directly
c1 = np.linspace(-0.05, 0.05, 11)
print("alpha=+1 profile on the curve c2 = c1^2/sqrt(2):", np.array2string(profile(c1, c1 ** 2 / np.sqrt(2), +1.0), precision=2))
