"""Route (b): exact asymptotic Fisher information rate of x sampled at interval Delta, by the steady-state
Kalman filter of the exact discretisation (no spectral density used).

Model (b = 1 without loss: the law of x depends on kappa, Dx, g, u = bc, B = b^2 Dz):
  a = kappa + u, c = u, Dz = B
  dX = -M X dt + noise, M = [[a, -1], [-g c, g]], noise cov rate diag(2Dx, 2 g Dz)
Discretisation: Phi = expm(-M Delta), Q by Van Loan.  Observation y_k = x(k Delta), no observation noise.
Steady-state innovations e_k with variance F; per-step information
  I_ij = E[d_i e d_j e]/F + 0.5 d_iF d_jF / F^2,
with E[d e d e] from the stationary covariance of the augmented linear system (X, xhat, d xhat).
Derivatives of Phi, K, F by central differences in theta (two step sizes reported).
theta = (kappa, Dx, lg = log g, u).  Information per unit time = per-step / Delta.
"""
import sys
import numpy as np
from scipy.linalg import expm, solve_discrete_lyapunov, solve_discrete_are

H = np.array([[1.0, 0.0]])


def system(th, Delta, B):
    kap, Dx, lg, u = th
    g = np.exp(lg)
    a, c = kap + u, u
    M = np.array([[a, -1.0], [-g * c, g]])
    Sig = np.diag([2 * Dx, 2 * g * B])
    # Van Loan
    Z = np.zeros((4, 4))
    Z[:2, :2] = -M
    Z[:2, 2:] = Sig
    Z[2:, 2:] = M.T
    E = expm(Z * Delta)
    Phi = E[:2, :2]
    Q = E[:2, 2:] @ Phi.T
    Q = 0.5 * (Q + Q.T)
    return Phi, Q


def steady(th, Delta, B):
    Phi, Q = system(th, Delta, B)
    try:
        P = solve_discrete_are(Phi.T, H.T, Q, np.array([[0.0]]))  # start at the DARE solution, then polish
        nit = 200
    except Exception:
        P = solve_discrete_lyapunov(Phi, Q)  # large gamma*Delta: Phi nearly rank one; iterate (fast here)
        nit = 200000
    for it in range(nit):
        F = (H @ P @ H.T)[0, 0]
        K = Phi @ P @ H.T / F
        Pn = Phi @ P @ Phi.T + Q - K @ (H @ P @ Phi.T)
        Pn = 0.5 * (Pn + Pn.T)
        if np.max(np.abs(Pn - P)) <= 1e-17 * np.max(np.abs(P)) + 1e-300:
            P = Pn
            break
        P = Pn
    F = (H @ P @ H.T)[0, 0]
    K = Phi @ P @ H.T / F
    return Phi, K, F


def deriv(th, Delta, B, v, h):
    th = np.asarray(th, float)
    v = np.asarray(v, float)
    p = steady(th + h * v, Delta, B)
    m = steady(th - h * v, Delta, B)
    return [(pp - mm) / (2 * h) for pp, mm in zip(p, m)]


def info_dirs(th, Delta, B, dirs, h):
    """Per-step information matrix along a list of directions in theta."""
    Phi, K, F = steady(th, Delta, B)
    Q = system(th, Delta, B)[1]
    p = len(dirs)
    ders = [deriv(th, Delta, B, v, h) for v in dirs]
    n = 4 + 2 * p
    A = np.zeros((n, n))
    G = np.zeros((n, 2))
    A[0:2, 0:2] = Phi
    G[0:2, :] = np.eye(2)
    # e = H X - H xhat
    eX = np.zeros((1, n)); eX[0, 0] = 1.0; eX[0, 2] = -1.0
    A[2:4, :] = K @ eX
    A[2:4, 2:4] += Phi
    for i, (dPhi, dK, dF) in enumerate(ders):
        r = slice(4 + 2 * i, 6 + 2 * i)
        de = np.zeros((1, n)); de[0, 4 + 2 * i] = -1.0  # d e = -H D_i
        A[r, 2:4] += dPhi
        A[r, r] += Phi
        A[r, :] += dK @ eX + K @ de
    Wc = G @ Q @ G.T
    S = solve_discrete_lyapunov(A, Wc)
    I = np.zeros((p, p))
    for i in range(p):
        for j in range(p):
            I[i, j] = S[4 + 2 * i, 4 + 2 * j] / F + 0.5 * ders[i][2] * ders[j][2] / F ** 2
    return I


def efficient(th, Delta, B, red, kern, h):
    """Efficient information (per unit time) for the first kernel coordinate, after the reduced
    coordinates in red and the other kernel coordinates; computed directly along the least-favourable
    direction to avoid cancellation. Returns (I matrix per unit time, L, Lperp_schur, Lperp_direct)."""
    E = np.eye(4)
    idx = red + kern
    I = info_dirs(th, Delta, B, [E[i] for i in idx], h) / Delta
    nr = len(red) + len(kern) - 1
    others = list(range(len(idx)))
    tgt = len(red)  # position of first kernel coordinate
    oth = [i for i in others if i != tgt]
    A = I[np.ix_(oth, oth)]
    cvec = I[np.ix_(oth, [tgt])]
    beta = np.linalg.solve(A, cvec).ravel()
    Lsch = I[tgt, tgt] - (cvec.T @ beta)[0]
    v = E[idx[tgt]].copy()
    for m, o in enumerate(oth):
        v -= beta[m] * E[idx[o]]
    Ld = info_dirs(th, Delta, B, [v], h)[0, 0] / Delta
    return I, I[tgt, tgt], Lsch, Ld


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'fixed'
    B = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    gams = [10, 20, 40, 80, 160, 320]
    KAP, DX, U = 1.0, 1.0, 1.0
    rows = []
    if mode == 'fixed':
        Deltas = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.5]
        cases = [(gm, D) for D in Deltas for gm in gams]
    else:  # Delta = s / gamma
        s_list = [float(x) for x in sys.argv[3].split(',')]
        cases = [(gm, s / gm) for s in s_list for gm in gams]
    print(f'B={B}  mode={mode}   columns: gamma Delta gammaDelta | L | Lperp(Dx known: free kappa) | '
          f'Lperp(Dx free: kappa,Dx) | Lperp(kappa,Dx,u free) | check h2 of Dx-free direct')
    for gm, D in cases:
        th = np.array([KAP, DX, np.log(gm), U])
        h = 1e-4
        _, L, s1, d1 = efficient(th, D, B, [0], [2], h)          # Dx known
        _, _, s2, d2 = efficient(th, D, B, [0, 1], [2], h)       # Dx free
        _, _, s3, d3 = efficient(th, D, B, [0, 1], [2, 3], h)    # Dx, u free
        _, _, _, d2b = efficient(th, D, B, [0, 1], [2], 3e-4)
        _, _, _, d3b = efficient(th, D, B, [0, 1], [2, 3], 3e-4)
        rows.append((gm, D, L, d1, d2, d3, d2b, s2))
        print(f'{gm:5d} {D:9.5f} {gm*D:7.2f} | {L:11.4e} | {d1:11.4e} | {d2:11.4e} (schur {s2:11.4e}) | {d3:11.4e} | {d2b:11.4e} {d3b:11.4e}', flush=True)
    R = np.array(rows)
    for key in sorted(set(R[:, 1] * (R[:, 0] if mode != 'fixed' else 1))):
        sel = np.isclose(R[:, 1] * (R[:, 0] if mode != 'fixed' else 1), key) & (R[:, 0] >= 40)
        if sel.sum() < 2:
            continue
        lab = f'Delta={key}' if mode == 'fixed' else f'gamma*Delta={key}'
        out = []
        for name, col in [('L', 2), ('Lperp Dx known', 3), ('Lperp Dx free', 4), ('Lperp Dx,u free', 5)]:
            y = np.abs(R[sel, col])
            sl = np.polyfit(np.log(R[sel, 0]), np.log(y), 1)[0]
            out.append(f'{name}: {sl:+.2f}')
        print('  slopes (gamma 40..320)', lab, ' | '.join(out))
