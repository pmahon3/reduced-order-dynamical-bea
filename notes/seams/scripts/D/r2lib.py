"""Round 2, seam D: LP tools for the one-claim minimax order on a finite Theta.

Conventions. P is (nT, nY): row t is the law of Y under theta_t. gidx[t] is the value index of g(theta_t).
A loss L is (nG, nA). A fibre mixture kappa is a weight per theta, summing to 1 on each level set of g.
"""
import numpy as np
from scipy.optimize import linprog, minimize

HIGHS = dict(method="highs")


def minimax_lp(P, gidx, L):
    """min over randomized rules delta(y, a) of max_theta risk. Returns (value, delta)."""
    nT, nY = P.shape
    nA = L.shape[1]
    nv = nY * nA + 1
    c = np.zeros(nv); c[-1] = 1.0
    A_ub = np.zeros((nT, nv))
    for t in range(nT):
        for y in range(nY):
            A_ub[t, y * nA:(y + 1) * nA] = P[t, y] * L[gidx[t], :]
        A_ub[t, -1] = -1.0
    A_eq = np.zeros((nY, nv))
    for y in range(nY):
        A_eq[y, y * nA:(y + 1) * nA] = 1.0
    bounds = [(0, None)] * (nY * nA) + [(None, None)]
    r = linprog(c, A_ub=A_ub, b_ub=np.zeros(nT), A_eq=A_eq, b_eq=np.ones(nY), bounds=bounds, **HIGHS)
    assert r.status == 0, r.message
    return r.fun, r.x[:-1].reshape(nY, nA)


def maximin_lp(P, gidx, L):
    """max over priors pi on Theta of the Bayes risk. Returns (value, pi)."""
    nT, nY = P.shape
    nA = L.shape[1]
    nv = nT + nY
    c = np.zeros(nv); c[nT:] = -1.0
    rows = []
    for y in range(nY):
        for a in range(nA):
            row = np.zeros(nv)
            row[nT + y] = 1.0
            row[:nT] = -P[:, y] * L[gidx, a]
            rows.append(row)
    A_eq = np.zeros((1, nv)); A_eq[0, :nT] = 1.0
    bounds = [(0, None)] * nT + [(None, None)] * nY
    r = linprog(c, A_ub=np.array(rows), b_ub=np.zeros(len(rows)), A_eq=A_eq, b_eq=[1.0], bounds=bounds, **HIGHS)
    assert r.status == 0, r.message
    return -r.fun, r.x[:nT]


def sq_risks(P, gval, d):
    """risk of the estimate d(y) for squared error, at every theta."""
    return np.array([np.sum(P[t] * (d - gval[t]) ** 2) for t in range(P.shape[0])])


def sq_bayes(P, gval, pi):
    """Bayes risk of the prior pi for squared error (posterior variance)."""
    J = pi[:, None] * P                      # joint (theta, y)
    py = J.sum(0)
    m1 = (J * gval[:, None]).sum(0)
    m2 = (J * gval[:, None] ** 2).sum(0)
    ok = py > 1e-300
    return float(np.sum(m2[ok] - m1[ok] ** 2 / py[ok]))


def sq_bracket(P, gval, n_starts=12, seed=0):
    """Certified bracket for the squared-error minimax risk with actions in [min g, max g].
    Upper: sup risk of an optimised rule. Lower: Bayes risk of an optimised prior on Theta."""
    rng = np.random.default_rng(seed)
    nT, nY = P.shape
    lo_a, hi_a = gval.min(), gval.max()
    best_up, best_d = np.inf, None
    for k in range(n_starts):
        d0 = rng.uniform(lo_a, hi_a, nY)
        x0 = np.r_[d0, sq_risks(P, gval, d0).max()]
        cons = [{"type": "ineq", "fun": (lambda x, t=t: x[-1] - np.sum(P[t] * (x[:-1] - gval[t]) ** 2))}
                for t in range(nT)]
        r = minimize(lambda x: x[-1], x0, method="SLSQP", constraints=cons,
                     bounds=[(lo_a, hi_a)] * nY + [(0, None)], options=dict(ftol=1e-14, maxiter=500))
        d = np.clip(r.x[:-1], lo_a, hi_a)
        up = sq_risks(P, gval, d).max()
        if up < best_up:
            best_up, best_d = up, d
    best_lo, best_pi = -np.inf, None
    for k in range(n_starts):
        z0 = rng.normal(size=nT)
        f = lambda z: -sq_bayes(P, gval, np.exp(z - z.max()) / np.exp(z - z.max()).sum())
        r = minimize(f, z0, method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-15, maxiter=20000))
        r = minimize(f, r.x, method="BFGS", options=dict(gtol=1e-12))
        pi = np.exp(r.x - r.x.max()); pi /= pi.sum()
        lo = sq_bayes(P, gval, pi)
        if lo > best_lo:
            best_lo, best_pi = lo, pi
    return best_lo, best_up, best_pi, best_d


def mixed(P, gidx, kappa, nG):
    D = np.zeros((nG, P.shape[1]))
    for t in range(len(gidx)):
        D[gidx[t]] += kappa[t] * P[t]
    return D


def garbling_violation(D2, P1, gidx, nG):
    """min L1 violation of D2 M = mixed(P1, kappa1) over row-stochastic M and fibre mixtures kappa1.
    0 iff some E1 fibre mixture is a garbling of the dichotomy/experiment D2."""
    nY2 = D2.shape[1]
    nT, nY1 = P1.shape
    nM = nY2 * nY1
    nE = nG * nY1
    nv = nM + nT + 2 * nE
    A_eq, b_eq = [], []
    for y2 in range(nY2):
        row = np.zeros(nv); row[y2 * nY1:(y2 + 1) * nY1] = 1; A_eq.append(row); b_eq.append(1)
    for g in range(nG):
        row = np.zeros(nv); row[nM:nM + nT] = (gidx == g); A_eq.append(row); b_eq.append(1)
    k = 0
    for g in range(nG):
        for y1 in range(nY1):
            row = np.zeros(nv)
            for y2 in range(nY2):
                row[y2 * nY1 + y1] = D2[g, y2]
            row[nM:nM + nT] -= P1[:, y1] * (gidx == g)
            row[nM + nT + k] = 1.0          # + slack
            row[nM + nT + nE + k] = -1.0    # - slack
            A_eq.append(row); b_eq.append(0); k += 1
    c = np.zeros(nv); c[nM + nT:] = 1.0
    r = linprog(c, A_eq=np.array(A_eq), b_eq=b_eq, bounds=[(0, None)] * nv, **HIGHS)
    assert r.status == 0, r.message
    return r.fun


def separating_loss(D2, P1, gidx, nG):
    """LP dual certificate. Maximise  min_M <ell, D2 M>  -  max_kappa1 <ell, mixed(P1, kappa1)>  over ell in [-1,1].
    A positive value gives a loss ell(gamma, y1) (action set Y1) under which D2 has larger Bayes risk at uniform
    lambda than every E1 fibre mixture."""
    nY2 = D2.shape[1]
    nT, nY1 = P1.shape
    nl = nG * nY1
    nv = nl + nY2 + nG
    c = np.zeros(nv); c[nl:nl + nY2] = -1.0; c[nl + nY2:] = 1.0
    rows = []
    for y2 in range(nY2):
        for y1 in range(nY1):
            row = np.zeros(nv); row[nl + y2] = 1.0
            for g in range(nG):
                row[g * nY1 + y1] -= D2[g, y2]
            rows.append(row)
    for t in range(nT):
        g = gidx[t]
        row = np.zeros(nv)
        row[g * nY1:(g + 1) * nY1] = P1[t]
        row[nl + nY2 + g] = -1.0
        rows.append(row)
    bounds = [(-1, 1)] * nl + [(None, None)] * (nY2 + nG)
    r = linprog(c, A_ub=np.array(rows), b_ub=np.zeros(len(rows)), bounds=bounds, **HIGHS)
    assert r.status == 0, r.message
    return -r.fun, r.x[:nl].reshape(nG, nY1)


def G_lambda(P, gidx, L, lam):
    """max over fibre mixtures kappa of the Bayes risk under the law lam of g: the restricted minimax risk."""
    nT, nY = P.shape
    nA = L.shape[1]
    nG = L.shape[0]
    nv = nT + nY
    c = np.zeros(nv); c[nT:] = -1.0
    rows = []
    for y in range(nY):
        for a in range(nA):
            row = np.zeros(nv); row[nT + y] = 1.0
            row[:nT] = -lam[gidx] * L[gidx, a] * P[:, y]
            rows.append(row)
    A_eq = np.array([np.r_[(gidx == g).astype(float), np.zeros(nY)] for g in range(nG)])
    r = linprog(c, A_ub=np.array(rows), b_ub=np.zeros(len(rows)), A_eq=A_eq, b_eq=np.ones(nG),
                bounds=[(0, None)] * nT + [(None, None)] * nY, **HIGHS)
    assert r.status == 0, r.message
    return -r.fun


def in_testing_region(x, y, a, b, tol=1e-12):
    """(x, y) in conv{(0,0), (1,1), (a,b), (1-a,1-b)}: (Bern x, Bern y) is a garbling of (Bern a, Bern b)."""
    if abs(b - a) < 1e-15:
        return abs(x - y) < 1e-12
    s = (b * x - a * y) / (b - a)
    t = ((1 - a) * y - (1 - b) * x) / (b - a)
    return (-tol <= s <= 1 + tol) and (-tol <= t <= 1 + tol)


def least_corner(p):
    """H2: least informative fibre mixture of a binary-Y experiment p = (p00, p01, p10, p11).
    Returns (q0, q1) or None for 'uninformative'."""
    I0 = (min(p[0], p[1]), max(p[0], p[1]))
    I1 = (min(p[2], p[3]), max(p[2], p[3]))
    if I0[1] < I1[0]:
        return (I0[1], I1[0])
    if I1[1] < I0[0]:
        return (I0[0], I1[1])
    return None
