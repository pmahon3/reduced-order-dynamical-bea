"""Pre-registered in notes/COLLAPSE_2026-12-07.md section 8, before this was run.

Checks the hand identity  i_kk F = Gamma(k, h1; h2) - Gamma(k, h2; h1)  in its Gaussian form
  F = [ tr(S^-1 S_{k h1} S^-1 S_{h2}) - tr(S^-1 S_{k h2} S^-1 S_{h1}) ] / tr(S^-1 S_k S^-1 S_k)
for n consecutive samples at (kappa, Dx, gamma) = (1, 1, 10), u = B = 1, sampling interval 1, against the
finite-difference values F_n of second_route_time_domain.py (15.9645 at n = 200, 15.9124 at n = 400).
Run: python3 -I curvature_identity_check.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import mpmath as mp
from scipy.linalg import cho_factor, cho_solve, toeplitz
from second_route_time_domain import acov, DELTA

mp.mp.dps = 40

def arrays(theta, n):
    taus = [mp.mpf(i)*DELTA for i in range(n)]
    f = lambda th, t: acov(th, t)
    c = np.array([float(f(theta, t)) for t in taus])
    d1 = np.zeros((3, n)); d2 = np.zeros((3, n))          # d2[a] = d^2 c / d(log gamma) d(theta_a)
    for i, t in enumerate(taus):
        for a in range(3):
            d1[a, i] = float(mp.diff(lambda x: f([theta[j] + (x if j == a else 0) for j in range(3)], t), 0))
        for a in range(2):
            d2[a, i] = float(mp.diff(lambda x, y: f([theta[0] + (x if a == 0 else 0), theta[1] + (x if a == 1 else 0),
                                                     theta[2] + y], t), (0, 0), (1, 1)))
        d2[2, i] = float(mp.diff(lambda y: f([theta[0], theta[1], theta[2] + y], t), 0, 2))
    return c, d1, d2

def F_identity(theta, n):
    c, d1, d2 = arrays(theta, n)
    cf = cho_factor(toeplitz(c))
    W = lambda v: cho_solve(cf, toeplitz(v))
    Wk = W(d1[2]); ikk = np.sum(Wk*Wk.T)
    a = [np.sum(Wk*W(d1[i]).T)/ikk for i in range(2)]      # a_i = i_ki / i_kk
    Wh = [W(d1[i] - a[i]*d1[2]) for i in range(2)]         # S^-1 S_{h_i}
    Wkh = [W(d2[i] - a[i]*d2[2]) for i in range(2)]        # S^-1 S_{k h_i}
    return (np.sum(Wkh[0]*Wh[1].T) - np.sum(Wkh[1]*Wh[0].T))/ikk, a

if __name__ == "__main__":
    th = [mp.mpf(1), mp.mpf(1), mp.log(10)]
    for n, Ffd in ((200, 15.9645), (400, 15.9124)):
        F, a = F_identity(th, n)
        print("n = %d: identity F = %.4f, finite differences F = %.4f, relative difference %+.1e;  a = (%.5f, %.5f)"
              % (n, F, Ffd, F/Ffd - 1, a[0], a[1]))
        sys.stdout.flush()
