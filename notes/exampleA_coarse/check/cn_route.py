"""Second, numerically different route for the sampled information of eq:leakynoise (2026-12-03).

Forward Fokker-Planck in flux form (drift at cell faces, D p differenced), zero-flux ends, time-stepped by
Crank-Nicolson with a Rannacher start (4 backward-Euler half steps) from a point mass at each grid node.
Parameter derivatives of the transition matrix by central finite differences in (e0, ab, gamma), not by a
Frechet derivative. Shares no code with fp_fisher.py.
Usage: python3 -I cn_route.py N L dt
"""
import sys
import numpy as np
from scipy.linalg import lu_factor, lu_solve

N = int(sys.argv[1]); L = float(sys.argv[2]); dt = float(sys.argv[3])
sig = 0.45
x = np.linspace(-L, L, N); h = x[1] - x[0]
xf = 0.5 * (x[:-1] + x[1:])  # faces


def coeffs(xx, e0, ab, gam):
    s = 1 + 2 * ab * xx**2 / gam
    f = (e0 * xx - ab * xx**3) * s + 3 * ab * sig**2 * xx / gam
    D = 0.5 * sig**2 * s**2
    return f, D


def forward_op(e0, ab, gam):
    ff, _ = coeffs(xf, e0, ab, gam)
    _, D = coeffs(x, e0, ab, gam)
    A = np.zeros((N, N))
    # flux at face k between nodes k, k+1: J = ff_k (p_k + p_{k+1})/2 - (D_{k+1} p_{k+1} - D_k p_k)/h
    for k in range(N - 1):
        cJk = ff[k] / 2 + D[k] / h      # coefficient of p_k in J_k
        cJk1 = ff[k] / 2 - D[k + 1] / h  # coefficient of p_{k+1}
        # dp_k/dt -= J_k/h ; dp_{k+1}/dt += J_k/h
        A[k, k] -= cJk / h; A[k, k + 1] -= cJk1 / h
        A[k + 1, k] += cJk / h; A[k + 1, k + 1] += cJk1 / h
    return A


def propagate(A, Deltas):
    I = np.eye(N)
    Y = I / h  # column i: density started at node i
    t = 0.0
    out = {}
    be = lu_factor(I - 0.5 * dt * A)
    for _ in range(4):
        Y = lu_solve(be, Y); t += 0.5 * dt
    cn = lu_factor(I - 0.5 * dt * A); Bm = I + 0.5 * dt * A
    targets = sorted(Deltas)
    while targets:
        if abs(t - targets[0]) < 1e-9:
            out[targets.pop(0)] = (Y * h).T.copy()  # P[i, j] = prob(i -> j)
            continue
        Y = lu_solve(cn, Bm @ Y); t += dt
    return out


def stationary(A):
    w, v = np.linalg.eig(A)
    p = np.real(v[:, np.argmin(np.abs(w))]); p = np.abs(p)
    return p / p.sum()


Deltas = [1.0, 2.0]
for gam in (10.0, 20.0):
    th0 = np.array([1.0, 1.0, gam])
    A0 = forward_op(*th0)
    pi = stationary(A0)
    P0 = propagate(A0, Deltas)
    dP = {D: [] for D in Deltas}
    for k in range(3):
        d = 1e-4 * th0[k]
        tp = th0.copy(); tp[k] += d
        tm = th0.copy(); tm[k] -= d
        Pp = propagate(forward_op(*tp), Deltas); Pm = propagate(forward_op(*tm), Deltas)
        for D in Deltas:
            dP[D].append((Pp[D] - Pm[D]) / (2 * d))
    # display with this pi
    s = 1 + 2 * x**2 / gam
    disp = np.sum(pi * (2 * x**2 * (x - x**3) + 3 * sig**2 * x) ** 2 / (sig**2 * s**2)) / gam**4
    for D in Deltas:
        P = P0[D]
        mask = P > 1e-12
        W = np.where(mask, pi[:, None] / np.where(mask, P, 1), 0)
        J = np.array([[np.sum(W * dP[D][a] * dP[D][b]) for b in range(3)] for a in range(3)]) / D
        Jgg = J[2, 2]; v = J[2, :2]
        eff = Jgg - v @ np.linalg.solve(J[:2, :2], v)
        print(f"CN N={N} dt={dt} gamma={gam} Delta={D}: Igg {Jgg:.4e} g^4 Igg {Jgg*gam**4:.4f} "
              f"Igg/disp {Jgg/disp:.4f} eff share {eff/Jgg:.4f} (disp g^4 {disp*gam**4:.4f}, "
              f"min P {P.min():.1e}, neg mass {np.sum(np.minimum(P,0)):.1e})")
