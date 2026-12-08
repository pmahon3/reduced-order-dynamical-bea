"""Both sampling cases of the paper's section 4.2, for the linear slow-fast pair, from published closed forms.

The record of the slow coordinate is a Gaussian CARMA(2,1) process. Continuous record: the information matrix of
Pham-Dinh-Tuan (1977) as quoted by Brockwell and Lindner (2019), eqs. (4.33), (4.37). Sampled at interval D: Brockwell
and Lindner (2019), Example 2.4, eq. (2.4) and eqs. (4.23)-(4.25). The code is the one recorded in the appendix of
notes/READS_B_RESOLUTION_2026-12-05.md (2026-12-05), saved here so that the comparison can be rerun.
Compared with: the numbers of notes/blocks_reversal/ (Whittle integration, another route), as recorded in that note.
Run: python3 -I check_carma_closed_forms.py
"""
import mpmath as mp

def roots(k, g, u, B, Dx):
    s = k + u + g; d = mp.sqrt(s*s - 4*g*k)
    return (-s + d)/2, (-s - d)/2, -mp.sqrt(g*g + g*B/Dx)

def M(t):  # continuous record, order (l1, l2, mu)
    l = [t[0], t[1]]; mu = t[2]; m = mp.zeros(3, 3)
    for i in range(2):
        for j in range(2): m[i, j] = -1/(l[i] + l[j])
        m[i, 2] = m[2, i] = 1/(l[i] + mu)
    m[2, 2] = -1/(2*mu); return m

def continuous(k, g, u, B, Dx):  # kappa free, log gamma the target, per unit time
    f = [lambda h: roots(k + h, g, u, B, Dx), lambda h: roots(k, g*mp.e**h, u, B, Dx)]
    J = mp.matrix(3, 2)
    for c in range(2):
        for i in range(3): J[i, c] = mp.diff(lambda h: f[c](h)[i], 0)
    I = J.T*M(roots(k, g, u, B, Dx))*J
    return I[1, 1], I[1, 1] - I[0, 1]**2/I[0, 0]

def psi_sig(th, B, D):  # th = (kappa, Dx, log gamma, u)
    k, Dx, lg, u = th; l1, l2, mu = roots(k, mp.e**lg, u, B, Dx)
    K1 = (mu**2 - l1**2)/(2*l1*(l1**2 - l2**2)); K2 = (mu**2 - l2**2)/(2*l2*(l2**2 - l1**2))
    c1 = K1*mp.sinh(l1*D) + K2*mp.sinh(l2*D)
    k1 = (K1*mp.sinh(l1*D)*mp.cosh(l2*D) + K2*mp.sinh(l2*D)*mp.cosh(l1*D))/c1
    r = mp.sqrt(k1*k1 - 1); eta = k1 - r if abs(k1 - r) < 1 else k1 + r
    return [mp.e**(l1*D), mp.e**(l2*D), eta, mp.log(2*Dx*mp.e**((l1 + l2)*D)/eta*(-2)*c1)]

def Ipsi(p):
    x = [p[0], p[1]]; e = p[2]; m = mp.zeros(3, 3)
    for i in range(2):
        for j in range(2): m[i, j] = 1/(1 - x[i]*x[j])
        m[i, 2] = m[2, i] = -1/(1 - x[i]*e)
    m[2, 2] = 1/(1 - e*e); return m

def sampled(k, Dx, g, u, B, D):
    th0 = [mp.mpf(k), mp.mpf(Dx), mp.log(g), mp.mpf(u)]; J = mp.zeros(4, 4)
    for c in range(4):
        for i in range(4):
            J[i, c] = mp.diff(lambda h: psi_sig([th0[j] + (h if j == c else 0) for j in range(4)], B, D)[i], 0)
    Jp = J[0:3, :]; ls = J[3, :]
    return (Jp.T*Ipsi(psi_sig(th0, B, D))*Jp + ls.T*ls/2)/D

def eff(I, t, nuis):
    idx = [t] + nuis; A = mp.matrix([[I[i, j] for j in idx] for i in idx])
    if not nuis: return A[0, 0]
    c = A[0, 1:]; return A[0, 0] - (c*mp.inverse(A[1:, 1:])*c.T)[0, 0]

if __name__ == "__main__":
    mp.mp.dps = 60
    print("continuous record, (kappa,u,B,Dx)=(1,1,0,1): L, L_perp   [recorded: 1.8116e-2, 1.5252e-2 at gamma=10; 7.7278e-4, 7.68e-4 at gamma=320]")
    for g in (10, 320):
        L, Lp = continuous(mp.mpf(1), mp.mpf(g), mp.mpf(1), mp.mpf(0), mp.mpf(1))
        print("  gamma=%4d  %s  %s" % (g, mp.nstr(L, 6), mp.nstr(Lp, 6)))
    mp.mp.dps = 120
    I = sampled(1, 1, 320, 1, 0, mp.mpf(1))
    print("sampled at 1, gamma=320: L; L_perp with Dx known; L_perp with Dx free   [recorded: 9.7792e-6; 7.6653e-6; 3.7862e-11]")
    print("  %s  %s  %s" % (mp.nstr(eff(I, 2, []), 5), mp.nstr(eff(I, 2, [0]), 5), mp.nstr(eff(I, 2, [0, 1]), 5)))
