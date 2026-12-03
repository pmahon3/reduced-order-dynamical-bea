"""Route (a): Fisher information per unit time of x sampled at Delta under the effective Ito equation eq:leakynoise
of Example A,
    dx = [xd0 (1 + 2p x^2/g) + 3 p s^2 x / g] dt + s (1 + 2p x^2/g) dW,   xd0 = e0 x - p x^3,  p = ab,
with s known and theta = (e0, p, g). The generator is discretised as a birth-death chain on a grid (central rates,
linear in drift f and D = s_eff^2/2), P = expm(Q Delta), dP/dtheta exactly by expm_frechet.
Rate = (1/Delta) sum_i pi_i sum_j dP_ij dP_ij / P_ij.
Variants for how theta enters:  'both' (the equation as written), 'drift' (all of theta through f only, D frozen;
the paper's display and Gate E), 'noise' (gamma through D only; e0 and p through both).
Usage: route_a.py anchors | route_a.py main N
"""
import sys, numpy as np
from scipy.linalg import expm_frechet, expm
from scipy.integrate import cumulative_trapezoid

S = 0.45
OUT = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'


def coeffs(x, e0, p, g):
    xd0 = e0 * x - p * x ** 3
    sp = 1 + 2 * p * x ** 2 / g
    f = xd0 * sp + 3 * p * S ** 2 * x / g
    D = 0.5 * S ** 2 * sp ** 2
    # derivatives wrt (e0, p, g)
    df = [x * sp,
          -x ** 3 * sp + xd0 * 2 * x ** 2 / g + 3 * S ** 2 * x / g,
          -(xd0 * 2 * p * x ** 2 + 3 * p * S ** 2 * x) / g ** 2]
    dD = [0 * x,
          S ** 2 * sp * 2 * x ** 2 / g,
          S ** 2 * sp * (-2 * p * x ** 2 / g ** 2)]
    return f, D, df, dD


def gen(f, D, h):
    n = len(f)
    up = D / h ** 2 + f / (2 * h)
    dn = D / h ** 2 - f / (2 * h)
    up[-1] = 0.0
    dn[0] = 0.0
    Q = np.diag(up[:-1], 1) + np.diag(dn[1:], -1)
    Q -= np.diag(Q.sum(1))
    return Q, up, dn


def dgen(df, dD, h):
    # derivative of a generator linear in (f, D); same boundary treatment
    n = len(df)
    up = dD / h ** 2 + df / (2 * h)
    dn = dD / h ** 2 - df / (2 * h)
    up[-1] = 0.0
    dn[0] = 0.0
    Q = np.diag(up[:-1], 1) + np.diag(dn[1:], -1)
    Q -= np.diag(Q.sum(1))
    return Q


def stationary(Q):
    n = Q.shape[0]
    A = Q.T.copy()
    A[-1, :] = 1.0
    b = np.zeros(n); b[-1] = 1.0
    pi = np.linalg.solve(A, b)
    return pi


def info(Q, dQs, Delta, thr=1e-13, want_scores=False):
    P = None; dPs = []
    for dQ in dQs:
        P, dP = expm_frechet(Q * Delta, dQ * Delta)
        dPs.append(dP)
    pi = stationary(Q)
    m = P > thr
    Pm = np.where(m, P, 1.0)
    k = len(dQs)
    I = np.zeros((k, k))
    for a in range(k):
        for b in range(a, k):
            v = (pi[:, None] * np.where(m, dPs[a] * dPs[b] / Pm, 0.0)).sum()
            I[a, b] = I[b, a] = v
    out = I / Delta
    if want_scores:
        sc = np.array([np.where(m, dP / Pm, 0.0) for dP in dPs])
        return out, pi, P, sc, m
    return out, pi


def effective(g, Delta, N, L=2.4, variant='both', e0=1.0, p=1.0, want_scores=False):
    x = np.linspace(-L, L, N); h = x[1] - x[0]
    f, D, df, dD = coeffs(x, e0, p, g)
    Q, up, dn = gen(f, D, h)
    assert (dn[1:] > 0).all() and (up[:-1] > 0).all(), 'negative rate: refine grid'
    dQs = []
    for i in range(3):
        if variant == 'drift':
            dQs.append(dgen(df[i], 0 * x, h))
        elif variant == 'noise' and i == 2:
            dQs.append(dgen(0 * x, dD[i], h))
        else:
            dQs.append(dgen(df[i], dD[i], h))
    r = info(Q, dQs, Delta, want_scores=want_scores)
    return (x,) + tuple(r)


def efficient(I, k=2):
    return 1.0 / np.linalg.inv(I)[k, k]


def anchors():
    print('Anchor 1: stationary law of the chain against exp(int f/D)/D, gamma=10')
    for N in (241, 481):
        x = np.linspace(-2.4, 2.4, N); h = x[1] - x[0]
        f, D, _, _ = coeffs(x, 1.0, 1.0, 10.0)
        Q, _, _ = gen(f, D, h)
        pi = stationary(Q)
        pot = cumulative_trapezoid(f / D, x, initial=0.0)
        pc = np.exp(pot - pot.max()) / D; pc /= pc.sum()
        print(f'  N={N}: total variation {0.5*np.abs(pi-pc).sum():.2e}')
    print('Anchor 2: OU dx=-k x dt + s dW, information in k, against exact AR(1)')
    k, s = 2.0, 0.45
    for Delta in (0.25, 1.0, 2.0):
        ph = np.exp(-k * Delta); v = s ** 2 * (1 - ph ** 2) / (2 * k)
        dph = -Delta * ph; dv = s ** 2 * (-2 * ph * dph * 2 * k - 2 * (1 - ph ** 2)) / (4 * k ** 2)
        Iex = (dph ** 2 * s ** 2 / (2 * k) / v + 0.5 * (dv / v) ** 2) / Delta
        for N in (241, 481):
            x = np.linspace(-1.5, 1.5, N); h = x[1] - x[0]
            Q, _, _ = gen(-k * x, 0.5 * s ** 2 + 0 * x, h)
            I, _ = info(Q, [dgen(-x, 0 * x, h)], Delta)
            print(f'  Delta={Delta}: N={N} chain {I[0,0]:.5e}  exact {Iex:.5e}  ratio {I[0,0]/Iex:.5f}')
    print('Anchor 3: drift-only variant as Delta -> 0, gamma=10 (display 4.960e-4, efficient 3.735e-5)')
    for Delta in (0.2, 0.1, 0.05, 0.025):
        x, I, pi = effective(10.0, Delta, 481, variant='drift')
        print(f'  Delta={Delta}: I_gg {I[2,2]:.4e}  efficient {efficient(I):.4e}', flush=True)


def main(N):
    pred = {10.0: (4.960e-4, 3.735e-5), 20.0: (3.425e-5, 3.611e-6), 40.0: (2.243e-6, 2.868e-7)}
    rows = []
    cases = [(g, D) for D in (1.0, 2.0) for g in (10.0, 20.0, 40.0)] + [(40.0, 0.25), (40.0, 0.5)]
    print(f'N={N}. Per unit gamma, per unit time.')
    print(' gamma Delta | both: I_gg     eff      share  I/disp eff/pred | drift: I_gg  eff  share | noise: I_gg')
    for g, D in cases:
        x, I, pi, P, sc, m = effective(g, D, N, variant='both', want_scores=True)
        np.savez(OUT + f'scores_g{int(g)}_D{D}_N{N}.npz', x=x, sc=sc, P=P, pi=pi, I=I)
        _, Id, _ = effective(g, D, N, variant='drift')
        _, In, _ = effective(g, D, N, variant='noise')
        e, ed = efficient(I), efficient(Id)
        dp, ep = pred[g]
        print(f'{g:5.0f} {D:5.2f} | {I[2,2]:.4e} {e:.4e} {e/I[2,2]:.3f} {I[2,2]/dp:6.3f} {e/ep:6.3f} | '
              f'{Id[2,2]:.4e} {ed:.4e} {ed/Id[2,2]:.3f} | {In[2,2]:.4e}', flush=True)
        rows.append((g, D, I[2, 2], e, Id[2, 2], ed, In[2, 2]))
    R = np.array(rows)
    np.save(OUT + f'route_a_N{N}.npy', R)
    for D in (1.0, 2.0):
        sel = (R[:, 1] == D)
        for j, nm in ((2, 'I_gg both'), (3, 'efficient both'), (4, 'I_gg drift')):
            print(f'slope Delta={D} {nm}: {np.polyfit(np.log(R[sel,0]), np.log(R[sel,j]), 1)[0]:.3f}')


if __name__ == '__main__':
    if sys.argv[1] == 'anchors':
        anchors()
    else:
        main(int(sys.argv[2]))
