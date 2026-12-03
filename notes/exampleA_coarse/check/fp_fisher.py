"""Independent check (2026-12-03): exact Fisher information of a sampled 1-D diffusion.

Method: the backward generator L = f d/dx + (g^2/2) d^2/dx^2 is discretised on a uniform grid as a
continuous-time Markov chain (central differences, reflecting ends). The sampled record x_0, x_D, x_2D, ...
of the chain has transition matrix P = expm(Q D); dP/dtheta is the Frechet derivative of expm in the
direction (dQ/dtheta) D. Per-transition Fisher matrix
    J_kl = sum_i pi_i sum_j dP_ij/dk * dP_ij/dl / P_ij,
per unit time J / D. As the grid refines this tends to the information of the sampled diffusion.

Written without reading the claim's scripts.
"""
import sys
import numpy as np
from scipy.linalg import expm_frechet, null_space


def generator(x, f, g2):
    h = x[1] - x[0]
    D = g2 / 2.0
    up = D / h**2 + f / (2 * h)
    dn = D / h**2 - f / (2 * h)
    if (up < 0).any() or (dn < 0).any():
        raise ValueError("negative rate: refine grid")
    n = len(x)
    Q = np.zeros((n, n))
    Q[np.arange(n - 1), np.arange(1, n)] = up[:-1]
    Q[np.arange(1, n), np.arange(n - 1)] = dn[1:]
    Q[np.arange(n), np.arange(n)] = -Q.sum(axis=1)
    return Q


def dgenerator(x, df, dg2):
    """Derivative of Q given derivatives of drift and squared diffusion (Q is linear in f, g2)."""
    h = x[1] - x[0]
    dD = dg2 / 2.0
    up = dD / h**2 + df / (2 * h)
    dn = dD / h**2 - df / (2 * h)
    n = len(x)
    E = np.zeros((n, n))
    E[np.arange(n - 1), np.arange(1, n)] = up[:-1]
    E[np.arange(1, n), np.arange(n - 1)] = dn[1:]
    E[np.arange(n), np.arange(n)] = -E.sum(axis=1)
    return E


def stationary(Q):
    v = null_space(Q.T)[:, 0]
    v = np.abs(v)
    return v / v.sum()


def sampled_fisher(x, f, g2, dfs, dg2s, Delta, floor=1e-13):
    """dfs, dg2s: lists of derivative arrays, one per parameter. Returns per-unit-time Fisher matrix."""
    Q = generator(x, f, g2)
    pi = stationary(Q)
    dPs = []
    P = None
    for df, dg2 in zip(dfs, dg2s):
        E = dgenerator(x, df, dg2)
        P, dP = expm_frechet(Q * Delta, E * Delta, compute_expm=True)
        dPs.append(dP)
    mask = P > floor
    W = np.where(mask, pi[:, None] / np.where(mask, P, 1.0), 0.0)
    k = len(dPs)
    J = np.zeros((k, k))
    for a in range(k):
        for b in range(a, k):
            J[a, b] = J[b, a] = np.sum(W * dPs[a] * dPs[b])
    lost = np.sum(pi[:, None] * P * (~mask))
    return J / Delta, pi, lost


# ---------------- Example A, eq:leakynoise ----------------

def exA_coeffs(x, e0, ab, gam, sig):
    xd0 = e0 * x - ab * x**3
    s = 1 + 2 * ab * x**2 / gam
    f = xd0 * s + 3 * ab * sig**2 * x / gam
    g2 = sig**2 * s**2
    # derivatives wrt (e0, ab, gam)
    df_e0 = x * s
    dg2_e0 = 0 * x
    df_ab = -x**3 * s + xd0 * 2 * x**2 / gam + 3 * sig**2 * x / gam
    dg2_ab = sig**2 * 2 * s * (2 * x**2 / gam)
    df_g = -(2 * ab * x**2 * xd0 + 3 * ab * sig**2 * x) / gam**2
    dg2_g = sig**2 * 2 * s * (-2 * ab * x**2 / gam**2)
    return f, g2, [df_e0, df_ab, df_g], [dg2_e0, dg2_ab, dg2_g]


def display(x, pi, e0, ab, gam, sig):
    xd0 = e0 * x - ab * x**3
    num = (2 * ab * x**2 * xd0 + 3 * ab * sig**2 * x) ** 2
    den = sig**2 * (1 + 2 * ab * x**2 / gam) ** 2
    return np.sum(pi * num / den) / gam**4


def eff_share(J):
    """Efficient information for the last parameter over its raw information."""
    Jgg = J[-1, -1]
    Jgn = J[-1, :-1]
    Jnn = J[:-1, :-1]
    return (Jgg - Jgn @ np.linalg.solve(Jnn, Jgn)) / Jgg


def drift_only_cont(x, pi, f, g2, dfs):
    """Kutoyants drift information per unit time, E_pi[df_k df_l / g^2]."""
    k = len(dfs)
    J = np.zeros((k, k))
    for a in range(k):
        for b in range(k):
            J[a, b] = np.sum(pi * dfs[a] * dfs[b] / g2)
    return J


if __name__ == "__main__":
    pass
