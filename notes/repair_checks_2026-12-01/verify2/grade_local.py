"""Psi(theta)=N(c+eps*k,1), rho=c, Lambda(c)=N(c,1), phi = mean. Direction v=e_k.
Old grade: sup over all t. New grade: sup over t with theta+tv in U, U the ball of radius r."""
import numpy as np

c0, k0 = 0.3, 0.7
for eps in (0.1, 0.01, 0.001):
    for r in (0.5, 1.0, 2.0):
        ts = np.linspace(-r, r, 20001)            # theta + t e_k in U  <=>  |t| < r
        dphi = np.abs((c0 + eps * (k0 + ts)) - (c0 + eps * k0))
        leak = np.abs(eps * (k0 + ts))           # |phi(Psi) - phi(Lambda(rho))| on the line, in U
        print(f"eps={eps:6.3f} r={r:3.1f}  new grade={dphi.max():.6f}  "
              f"= eps*r? {np.isclose(dphi.max(), eps * r)}  grade/eps={dphi.max() / eps:.3f}  "
              f"max leak on line={leak.max():.6f}")
    big = np.array([1e2, 1e4, 1e6])
    print(f"eps={eps}: old grade, t in {list(big)}: {eps * big}  (unbounded)")
