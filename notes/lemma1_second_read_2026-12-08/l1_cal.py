# Calibration (P0): unit circle, g = arclength, Euclidean norm.
# Theta = (-1.6, 1.6), V = (-1, 1) in the arclength parameter t. kappa_g = 1 everywhere.
import numpy as np

N = 6_400_001
t = np.linspace(-1.6, 1.6, N)
h = t[1] - t[0]
inV = np.abs(t) < 1.0
bx = np.cos(t)
by = np.sin(t)
g = t  # arclength; |g'|/|b'| = 1
print(f"grid spacing h = {h:.2e}, points = {N}")


def admitted(z, U):
    return (bx - z[0]) ** 2 + (by - z[1]) ** 2 <= U * U


print("\n# record on the image, z = (1,0)")
print("U, n_admitted_outside_V, diam, ratio=diam/(2U), exact=(2/U)asin(U/2), ratio-exact, h/U")
for U in [0.4, 0.2, 0.1, 0.05, 0.025]:
    a = admitted((1.0, 0.0), U)
    out = int(np.count_nonzero(a & ~inV))
    aa = a & inV
    d = g[aa].max() - g[aa].min()
    ratio = d / (2 * U)
    exact = (2 / U) * np.arcsin(U / 2)
    print(f"{U:.3f}, {out}, {d:.8f}, {ratio:.8f}, {exact:.8f}, {ratio-exact:+.2e}, {h/U:.1e}")

print("\n# record moved inward by U^2/2, z = (1 - U^2/2, 0)")
print("U, diam, ratio, predicted 1+U^2/6, ratio-pred")
for U in [0.4, 0.2, 0.1, 0.05, 0.025]:
    a = admitted((1.0 - U * U / 2, 0.0), U) & inV
    d = g[a].max() - g[a].min()
    print(f"{U:.3f}, {d:.8f}, {d/(2*U):.8f}, {1+U*U/6:.8f}, {d/(2*U)-(1+U*U/6):+.2e}")

print("\n# largest ratio over radial offsets of the record (81 offsets in [-U, U] and 41 in [0, U^2]); slice |t|<=0.6 of the grid")
sl = np.abs(t) <= 0.6
tx, cx, cy = t[sl], bx[sl], by[sl]
print("U, worst offset (inward +), worst ratio, 1+U^2/6, (worst-1)/U^2")
for U in [0.4, 0.2, 0.1, 0.05, 0.025]:
    best = (0.0, None)
    for off in np.concatenate([np.linspace(-U, U, 81), np.linspace(0, U * U, 41)]):
        a = (cx - (1.0 - off)) ** 2 + cy ** 2 <= U * U
        if not a.any():
            continue
        tt = tx[a]
        r = (tt.max() - tt.min()) / (2 * U)
        if r > best[0]:
            best = (r, off)
    print(f"{U:.3f}, {best[1]:+.5f}, {best[0]:.8f}, {1+U*U/6:.8f}, {(best[0]-1)/U**2:.4f}")
