"""Route (a): Whittle information rate of the continuously recorded x of the linear slow-fast pair.

dx = (-a x + b z) dt + sqrt(2 Dx) dW1,  dz = -g (z - c x) dt + sqrt(2 g Dz) dW2
law of x depends on (kappa=a-bc, Dx, g, u=bc, B=b^2 Dz).
S(w) = [2Dx(w^2+g^2) + 2 g B] / [(g kappa - w^2)^2 + w^2 (kappa+u+g)^2]
I_ij = (1/2pi) int_0^inf d_i log S d_j log S dw  (per unit time). Dx known (fixed by quadratic variation).
Parameters differentiated: kappa, lg = log g, u.  Derivatives analytic (sympy).
"""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad

k, lg, u, B, Dx, w = sp.symbols('kappa lg u B Dx w', real=True)
g = sp.exp(lg)
S = (2*Dx*(w**2 + g**2) + 2*g*B) / ((g*k - w**2)**2 + w**2*(k + u + g)**2)
logS = sp.log(S)
pars = [k, lg, u]
dfun = sp.lambdify((w, k, lg, u, B, Dx), [sp.diff(logS, p) for p in pars], 'numpy')
Sfun = sp.lambdify((w, k, lg, u, B, Dx), S, 'numpy')


def info(gam, kap=1.0, uu=1.0, BB=1.0, DD=1.0, band=None):
    """3x3 information rate in (kappa, log g, u). band=(lo,hi) restricts frequencies."""
    L = np.log(gam)
    lo, hi = (0.0, np.inf) if band is None else band
    pts = [p for p in [0.1, 1, 10, 0.3 * gam, gam, 3 * gam, 30 * gam] if lo < p < hi]
    I = np.zeros((3, 3))
    for i in range(3):
        for j in range(i, 3):
            f = lambda x: dfun(x, kap, L, uu, BB, DD)[i] * dfun(x, kap, L, uu, BB, DD)[j]
            edges = [lo] + pts + [hi]
            tot = 0.0
            for a_, b_ in zip(edges[:-1], edges[1:]):
                v, e = quad(f, a_, b_, limit=400, epsabs=0, epsrel=1e-11)
                tot += v
            I[i, j] = I[j, i] = tot / (2 * np.pi)
    return I


def schur(I, ker, red):
    A = I[np.ix_(red, red)]
    C = I[np.ix_(ker, red)]
    Lk = I[np.ix_(ker, ker)]
    return Lk - C @ np.linalg.solve(A, C.T)


def resid_Lperp(gam, red_idx, kap=1.0, uu=1.0, BB=1.0, DD=1.0):
    """L_perp for log g computed as the squared residual of the log-g score after L2 projection
    onto the scores in red_idx (no subtraction of large numbers at the end)."""
    I = info(gam, kap, uu, BB, DD)
    A = I[np.ix_(red_idx, red_idx)]
    beta = np.linalg.solve(A, I[np.ix_(red_idx, [1])]).ravel()
    L = np.log(gam)
    def r2(x):
        d = dfun(x, kap, L, uu, BB, DD)
        r = d[1] - sum(beta[m] * d[ri] for m, ri in enumerate(red_idx))
        return r * r
    pts = [0.1, 1, 10, 0.3 * gam, gam, 3 * gam, 30 * gam]
    edges = [0.0] + pts + [np.inf]
    tot = sum(quad(r2, a_, b_, limit=400, epsabs=0, epsrel=1e-11)[0] for a_, b_ in zip(edges[:-1], edges[1:]))
    return tot / (2 * np.pi)


if __name__ == '__main__':
    gams = [10, 20, 40, 80, 160, 320]
    for BB in [0.0, 1.0]:
        print(f'\n=== B = {BB}  (kappa=1, Dx=1 known, u=1) ===')
        print(' gamma     L(lg,lg)    Lperp_K1    Lperp_K1(resid)  Lperp_K2(lg)  mineig_K2   low-band L  high-band L  gamma*L')
        rows = []
        for gm in gams:
            I = info(gm, BB=BB)
            L = I[1, 1]
            K1 = schur(I, [1], [0])[0, 0]
            K1r = resid_Lperp(gm, [0], BB=BB)
            K2 = schur(I, [1, 2], [0])
            K2lg = schur(I, [1], [0, 2])[0, 0]
            mineig = np.linalg.eigvalsh(K2).min()
            lowb = info(gm, BB=BB, band=(0, np.sqrt(gm)))[1, 1]
            highb = info(gm, BB=BB, band=(np.sqrt(gm), np.inf))[1, 1]
            rows.append((gm, L, K1, K1r, K2lg, mineig, lowb, highb))
            print(f'{gm:6d} {L:12.4e} {K1:12.4e} {K1r:12.4e}   {K2lg:12.4e} {mineig:12.4e} {lowb:12.4e} {highb:12.4e} {gm*L:9.4f}')
        R = np.array(rows)
        sel = R[:, 0] >= 40
        for name, col in [('L', 1), ('Lperp_K1', 2), ('Lperp_K1 resid', 3), ('Lperp_K2 (lg)', 4), ('mineig K2', 5), ('low band', 6), ('high band', 7)]:
            s = np.polyfit(np.log(R[sel, 0]), np.log(np.abs(R[sel, col])), 1)[0]
            print(f'  slope {name:16s} over gamma 40..320: {s:+.3f}')
