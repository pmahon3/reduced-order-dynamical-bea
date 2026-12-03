# Independent second-read library (not the author's r2lib.py).
import numpy as np
from scipy.optimize import linprog


def minimax_primal(P, g, L):
    """P: |Theta| x |Y| laws. g: claim index per theta. L: |Gamma| x |A| loss.
    Minimise s over randomized rules delta(y,a) with sup_theta risk <= s."""
    nT, nY = P.shape
    nA = L.shape[1]
    nv = nY * nA + 1
    c = np.zeros(nv); c[-1] = 1.0
    A_ub = np.zeros((nT, nv)); b_ub = np.zeros(nT)
    for t in range(nT):
        for y in range(nY):
            for a in range(nA):
                A_ub[t, y * nA + a] = P[t, y] * L[g[t], a]
        A_ub[t, -1] = -1.0
    A_eq = np.zeros((nY, nv)); b_eq = np.ones(nY)
    for y in range(nY):
        A_eq[y, y * nA:(y + 1) * nA] = 1.0
    bounds = [(0, None)] * (nv - 1) + [(None, None)]
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
    assert r.status == 0
    return r.fun, r.x[:-1].reshape(nY, nA)


def maxbayes(P, g, L, lam=None):
    """Max over priors pi on Theta (optionally with law of g fixed to lam) of the Bayes risk.
    Variables pi (nT), v (nY): max sum v_y, v_y <= sum_t pi_t P[t,y] L[g t, a]."""
    nT, nY = P.shape
    nA = L.shape[1]
    nv = nT + nY
    c = np.zeros(nv); c[nT:] = -1.0
    rows = []; rhs = []
    for y in range(nY):
        for a in range(nA):
            row = np.zeros(nv)
            row[nT + y] = 1.0
            for t in range(nT):
                row[t] = -P[t, y] * L[g[t], a]
            rows.append(row); rhs.append(0.0)
    if lam is None:
        A_eq = np.zeros((1, nv)); A_eq[0, :nT] = 1.0; b_eq = [1.0]
    else:
        G = len(lam)
        A_eq = np.zeros((G, nv)); b_eq = list(lam)
        for t in range(nT):
            A_eq[g[t], t] = 1.0
    bounds = [(0, None)] * nT + [(None, None)] * nY
    r = linprog(c, A_ub=np.array(rows), b_ub=np.array(rhs), A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
    assert r.status == 0, r.message
    return -r.fun, r.x[:nT]
