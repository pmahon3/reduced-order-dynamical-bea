"""The residual of a record in a model with noise (Section 2.3): the model fits when the residual is its own noise.

Model dX = -theta X dt + sigma dW. Record: paths of the system theta_star.
(a) R_theta(t) = X(t) - X(0) + theta * int X ds.  Shift: R_theta - R_theta_star = (theta - theta_star) * int X ds,
    exactly on every path; R_theta_star is sigma W.
(b) The relative entropy of the two path laws on [0, T] is (T/2) E|(F_theta - F_theta_star)/sigma|^2
    = T (theta - theta_star)^2 / (4 theta_star) for a stationary start (Dupuis et al., A.8-A.9).

Run:  python3 -I notes/check_residual_with_noise.py
"""
import math
import numpy as np

ths, th, sig, T, dt, paths = 1.0, 1.3, 0.5, 50.0, 0.005, 400
n = int(round(T / dt))
rng = np.random.default_rng(20261129)
x = rng.standard_normal(paths) * sig / math.sqrt(2 * ths)        # stationary start
x0 = x.copy()
intx = np.zeros(paths)          # int X ds (left endpoints)
loglr = np.zeros(paths)         # log dP_ths/dP_th along the path, Girsanov
a, sd = math.exp(-ths * dt), sig * math.sqrt((1 - math.exp(-2 * ths * dt)) / (2 * ths))
for _ in range(n):
    xn = a * x + sd * rng.standard_normal(paths)                # exact step of the system
    dx = xn - x
    # log-likelihood ratio increment: (F* - F)/sig^2 dX - (F*^2 - F^2)/(2 sig^2) dt, F = -theta x
    loglr += ((-ths * x) - (-th * x)) / sig ** 2 * dx - ((ths * x) ** 2 - (th * x) ** 2) / (2 * sig ** 2) * dt
    intx += x * dt
    x = xn
R_star = (x - x0) + ths * intx
R_th = (x - x0) + th * intx
print(f"{paths} paths, T = {T}, step {dt}")
print(f"(a) shift: largest |R_theta - R_theta* - (theta - theta*) int X ds| over paths: {np.max(np.abs(R_th - R_star - (th - ths) * intx)):.1e}")
print(f"    residual of the system in its own model, R/sqrt(T): standard deviation {np.std(R_star) / math.sqrt(T):.3f} (sigma = {sig})")
kl = T * (th - ths) ** 2 / (4 * ths)
print(f"(b) mean log likelihood ratio {loglr.mean():.3f} +- {loglr.std(ddof=1) / math.sqrt(paths):.3f}; formula T (dtheta)^2 / (4 theta*) = {kl:.3f}")
