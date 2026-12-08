# Check of the constants in the hand proof (report section 4): for a one-parameter image e on the closed interval,
#   m = inf ||e(a)-e(c)|| / |a-c|,  M = max ||e''||,  C_V = 2M/(3 m^2),
# and for every pair of grid points, with g = Euclidean arclength (kappa_g = 1, K = 1):
#   |g(a)-g(c)| <= delta + (M/3)|a-c|^2 <= delta (1 + C_V delta / 2),   delta = ||e(a)-e(c)||.
# m is taken over grid pairs, so it is not smaller than the true infimum: the test is not easier than the proof's claim.
import numpy as np

N = 2001


def run(name, lo, hi, e, d2norm_max):
    t = np.linspace(lo, hi, N)
    x, y = e(t)
    # arclength by fine quadrature
    tf = np.linspace(lo, hi, 400 * (N - 1) + 1)
    xf, yf = e(tf)
    s = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(xf), np.diff(yf)))])[::400]
    D = np.hypot(x[:, None] - x[None, :], y[:, None] - y[None, :])
    A = np.abs(t[:, None] - t[None, :])
    S = np.abs(s[:, None] - s[None, :])
    off = A > 0
    m = (D[off] / A[off]).min()
    M = d2norm_max
    C = 2 * M / (3 * m * m)
    r1 = (S[off] / (D[off] + (M / 3) * A[off] ** 2)).max()
    r2 = (S[off] / (D[off] * (1 + C * D[off] / 2))).max()
    stretch = (S[off] / D[off]).max()
    print(f"{name}: m = {m:.5f}, M = {M:.4f}, C_V = {C:.1f}")
    print(f"  largest arclength/chord over pairs = {stretch:.3f}")
    print(f"  largest |g(a)-g(c)| / (delta + (M/3)|a-c|^2) = {r1:.5f}   (claim: at most 1)")
    print(f"  largest |g(a)-g(c)| / (delta (1 + C_V delta/2)) = {r2:.5f}   (claim: at most 1)")
    return C


a = 0.05
C = run("arc of the unit circle on [0.05, 2pi-0.05]", a, 2 * np.pi - a, lambda t: (np.cos(t), np.sin(t)), 1.0)
print(f"  row U = 0.05 of the report: observed ratio 61.83; 1 + C_V U = {1 + C*0.05:.1f}")
c = 0.02
sp = lambda t: ((1 + c * t) * np.cos(t), (1 + c * t) * np.sin(t))
# ||e''||^2 = (2c)^2 + (1+ct)^2 for this spiral; largest at t = 4 pi
M = np.hypot(2 * c, 1 + c * 4 * np.pi)
C = run("spiral r = 1 + 0.02 t on [0, 4pi]", 0.0, 4 * np.pi, sp, M)
print(f"  row U = 0.0629 of the report (g = t there, K = 0.9998): observed ratio 49.98; 1 + C_V U = {1 + C*0.0629:.1f}")
