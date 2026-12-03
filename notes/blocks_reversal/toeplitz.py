"""Route (c): exact Gaussian Fisher information of n samples of x at interval Delta, from the exact
autocovariance (stationary Lyapunov solution and matrix exponential), dense Toeplitz covariance, and
complex-step derivatives (exact to rounding). Rate per unit time from [I(2n) - I(n)] / (n Delta).
The efficient (Schur) information for log g is computed directly along the least-favourable direction.

theta = (kappa, Dx, lg, u); b = 1, a = kappa + u, c = u, Dz = B.
"""
import sys
import numpy as np
from scipy.linalg import toeplitz, cho_factor, cho_solve


def acov(th, lags, B):
    """Autocovariance of x at the given lags; analytic in theta (complex-step safe)."""
    kap, Dx, lg, u = th
    g = np.exp(lg)
    a, c = kap + u, u
    M = np.array([[a, -1.0], [-g * c, g]], dtype=complex)
    s1, s2 = 2 * Dx, 2 * g * B
    # stationary P: M P + P M^T = diag(s1, s2), unknowns p11, p12, p22 (plain transposes only)
    m11, m12, m21, m22 = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    A = np.array([[2 * m11, 2 * m12, 0], [m21, m11 + m22, m12], [0, 2 * m21, 2 * m22]], dtype=complex)
    p11, p12, p22 = np.linalg.solve(A, np.array([s1, 0, s2], dtype=complex))
    P = np.array([[p11, p12], [p12, p22]])
    # eigen-decomposition of M (2x2 closed form)
    tr, det = m11 + m22, m11 * m22 - m12 * m21
    disc = np.sqrt(tr * tr / 4 - det)
    l1, l2 = tr / 2 - disc, tr / 2 + disc
    # e^{-M t} = [ (M - l2 I) e^{-l1 t} - (M - l1 I) e^{-l2 t} ] / (l1 - l2)
    I2 = np.eye(2)
    R1 = ((M - l2 * I2) @ P)[0, 0] / (l1 - l2)
    R2 = -((M - l1 * I2) @ P)[0, 0] / (l1 - l2)
    t = np.asarray(lags, float)
    return R1 * np.exp(-l1 * t) + R2 * np.exp(-l2 * t)


def cov_and_dirs(th, n, Delta, B, dirs, h=1e-30):
    lags = np.arange(n) * Delta
    c0 = acov(np.asarray(th, complex), lags, B).real
    ds = []
    for v in dirs:
        cc = acov(np.asarray(th, complex) + 1j * h * np.asarray(v, float), lags, B)
        ds.append(cc.imag / h)
    return toeplitz(c0), [toeplitz(d) for d in ds]


def fisher(th, n, Delta, B, dirs):
    S, dS = cov_and_dirs(th, n, Delta, B, dirs)
    cf = cho_factor(S)
    W = [cho_solve(cf, d) for d in dS]
    p = len(dirs)
    I = np.zeros((p, p))
    for i in range(p):
        for j in range(i, p):
            I[i, j] = I[j, i] = 0.5 * np.sum(W[i] * W[j].T)
    return I


def rate(th, n, Delta, B, dirs):
    return (fisher(th, 2 * n, Delta, B, dirs) - fisher(th, n, Delta, B, dirs)) / (n * Delta)


def eff(th, n, Delta, B, red, tgt, others_kern=()):
    E = np.eye(4)
    idx = list(red) + [tgt] + list(others_kern)
    I = rate(th, n, Delta, B, [E[i] for i in idx])
    t = len(red)
    oth = [i for i in range(len(idx)) if i != t]
    beta = np.linalg.solve(I[np.ix_(oth, oth)], I[np.ix_(oth, [t])]).ravel()
    v = E[tgt].copy()
    for m, o in enumerate(oth):
        v -= beta[m] * E[idx[o]]
    Ld = rate(th, n, Delta, B, [v])[0, 0]
    return I[t, t], Ld


if __name__ == '__main__':
    B = float(sys.argv[1])
    Deltas = [float(x) for x in sys.argv[2].split(',')]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    gams = [10, 20, 40, 80, 160, 320]
    print(f'B={B} n={n},{2*n}   gamma Delta gammaDelta | L | Lperp Dx known | Lperp Dx free | Lperp Dx,u free')
    rows = []
    for D in Deltas:
        for gm in gams:
            th = np.array([1.0, 1.0, np.log(gm), 1.0])
            L, d1 = eff(th, n, D, B, [0], 2)
            _, d2 = eff(th, n, D, B, [0, 1], 2)
            _, d3 = eff(th, n, D, B, [0, 1], 2, [3])
            rows.append((D, gm, L, d1, d2, d3))
            print(f'{gm:5d} {D:7.4f} {gm*D:7.1f} | {L:11.4e} | {d1:11.4e} | {d2:11.4e} | {d3:11.4e}', flush=True)
    R = np.array(rows)
    for D in Deltas:
        sel = (R[:, 0] == D) & (R[:, 1] * D >= 10)
        if sel.sum() < 2:
            continue
        out = []
        for name, col in [('L', 2), ('Lperp Dx known', 3), ('Lperp Dx free', 4), ('Lperp Dx,u free', 5)]:
            sl = np.polyfit(np.log(R[sel, 1]), np.log(np.abs(R[sel, col])), 1)[0]
            out.append(f'{name}: {sl:+.2f}')
        print(f'  slopes over gamma*Delta>=10, Delta={D}: ' + ' | '.join(out))
