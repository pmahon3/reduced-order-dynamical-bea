"""Pre-registered in notes/COLLAPSE_2026-12-07.md section 7 (4), before this was run.

A second route to the curvature F at (gamma = 10, sampling interval 1), u = B = 1, (kappa, Dx) = (1, 1):
the exact Gaussian information of n consecutive samples of the slow coordinate, from its autocovariance
c(tau) = nu^2 sum_j K_j exp(lambda_j |tau|) (time domain; no sampled-ARMA closed form is used), divided by the
length n * interval. Then a, S and F exactly as in curvature_linear_pair.py.
Run: python3 -I second_route_time_domain.py
"""
import sys
import numpy as np
import mpmath as mp
from scipy.linalg import cho_factor, cho_solve, toeplitz

U, B, DELTA = 1, 1, 1.0
mp.mp.dps = 40

def acov(theta, tau):
    kap, Dx, lg = theta; g = mp.e**lg
    s = kap + U + g; d = mp.sqrt(s*s - 4*g*kap)
    l1, l2 = (-s + d)/2, (-s - d)/2
    mu2 = g*g + g*B/Dx
    K1 = (mu2 - l1**2)/(2*l1*(l1**2 - l2**2)); K2 = (mu2 - l2**2)/(2*l2*(l2**2 - l1**2))
    return 2*Dx*(K1*mp.e**(l1*tau) + K2*mp.e**(l2*tau))

def info(theta, n):
    """Information per unit time of n samples, parameters (kappa, Dx, log gamma)."""
    taus = [mp.mpf(i)*DELTA for i in range(n)]
    c = np.array([float(acov(theta, t)) for t in taus])
    dc = np.zeros((3, n))
    for a in range(3):
        for i, t in enumerate(taus):
            dc[a, i] = float(mp.diff(lambda x: acov([theta[j] + (x if j == a else 0) for j in range(3)], t), 0))
    Sig = toeplitz(c); cf = cho_factor(Sig)
    W = [cho_solve(cf, toeplitz(dc[a])) for a in range(3)]
    M = np.array([[0.5*np.sum(W[a]*W[b].T) for b in range(3)] for a in range(3)])
    return M/(n*DELTA)

def a_of(M):
    return np.array([M[2, 0], M[2, 1]])/M[2, 2]

def curvature(theta, n, H=1e-4):
    a0 = a_of(info(theta, n)); da = []
    for cidx in range(3):
        tp = list(theta); tm = list(theta); tp[cidx] += H; tm[cidx] -= H
        da.append((a_of(info(tp, n)) - a_of(info(tm, n)))/(2*H))
    terms = [da[0][1], -da[1][0], -a0[0]*da[2][1], a0[1]*da[2][0]]
    return sum(terms), a0

if __name__ == "__main__":
    th = [mp.mpf(1), mp.mpf(1), mp.log(10)]
    print("first route (closed forms): a = (2.28621, 8.51307), F = 15.8607")
    for n in (200, 400, 800):
        F, a0 = curvature(th, n)
        print("n = %4d: a = (%.5f, %.5f), F = %.4f, F/15.8607 - 1 = %+.4f" % (n, a0[0], a0[1], F, F/15.8607 - 1))
        sys.stdout.flush()
