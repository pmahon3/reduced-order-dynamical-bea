"""Pre-registered in notes/COLLAPSE_2026-12-07.md section 3 (2026-12-07), before this was run.

Linear slow-fast pair, record of the slow coordinate sampled at interval D; information per unit time from the closed
forms in notes/check_carma_closed_forms.py (Brockwell and Lindner 2019). Parameters (kappa, Dx, log gamma), u and B
fixed. Base c = (kappa, Dx); fibre k = log gamma.
  a = M_kk^{-1} M_kc           (horizontal directions: dk = -a . dc)
  S = M_cc - M_ck M_kk^{-1} M_kc   (base form)
  b = |d_k S| / |S|            (is the base form the same along the fibre?)
  F = d_kappa a_D - d_D a_kappa - a_kappa d_k a_D + a_D d_k a_kappa   (is the horizontal field integrable?)
Run: python3 -I curvature_linear_pair.py   (from this folder)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import mpmath as mp
from check_carma_closed_forms import sampled

U, B = 1, 1

def blocks(kap, Dx, lg, D):
    I = sampled(kap, Dx, mp.e**lg, U, B, mp.mpf(D))
    M = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            M[i, j] = I[i, j]
    Mkk = M[2, 2]
    a = [M[2, 0]/Mkk, M[2, 1]/Mkk]
    S = mp.matrix(2, 2)
    for i in range(2):
        for j in range(2):
            S[i, j] = M[i, j] - M[i, 2]*M[2, j]/Mkk
    return a, S, M

def fro(S):
    return mp.sqrt(sum(S[i, j]**2 for i in range(2) for j in range(2)))

def run(kap, Dx, gam, D, h=mp.mpf(10)**-6):
    lg = mp.log(gam)
    p0 = [mp.mpf(kap), mp.mpf(Dx), lg]
    a0, S0, M0 = blocks(*p0, D)
    da, dS = [], []
    for c in range(3):
        pp = list(p0); pm = list(p0); pp[c] += h; pm[c] -= h
        ap, Sp, _ = blocks(*pp, D); am, Sm, _ = blocks(*pm, D)
        da.append([(ap[i] - am[i])/(2*h) for i in range(2)])
        dS.append((Sp - Sm)/(2*h))
    # da[c][i] = d a_i / d coordinate c ; coordinates: 0 kappa, 1 Dx, 2 log gamma ; a_0 = a_kappa, a_1 = a_D
    terms = [da[0][1], -da[1][0], -a0[0]*da[2][1], a0[1]*da[2][0]]
    F = sum(terms); s = sum(abs(t) for t in terms)
    b = fro(dS[2])/fro(S0)
    return dict(gamma=gam, D=D, a=a0, b=b, F=F, s=s, ratio=abs(F)/s, Mkk=M0[2, 2])

if __name__ == "__main__":
    mp.mp.dps = 120
    print("gamma  interval   a_kappa        a_D           b = |d_k S|/|S|   F             |F|/s")
    for gam in (10, 40):
        for D in (1, mp.mpf("0.01")):
            r = run(1, 1, gam, D)
            print("%5s  %8s   %s  %s  %s   %s  %s" % (r["gamma"], mp.nstr(r["D"], 3), mp.nstr(r["a"][0], 6),
                  mp.nstr(r["a"][1], 6), mp.nstr(r["b"], 6), mp.nstr(r["F"], 6), mp.nstr(r["ratio"], 6)))
            sys.stdout.flush()
