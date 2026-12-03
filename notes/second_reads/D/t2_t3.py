import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import linprog
from lib import minimax_primal, maxbayes

print("== T3 scope: binary Y, three-valued g ==")
P = np.array([[1, 0], [.7, .3], [.3, .7], [0, 1.]])  # Bern(0), Bern(.3), Bern(.7), Bern(1)
g = [0, 1, 1, 2]
LA = np.array([[0, 1], [1, 0], [1, 0.]])   # "is g = 0?": action 0 = yes
LB = np.array([[1, 0], [1, 0], [0, 1.]])   # "is g = 2?": action 1 = yes
for nm, L in (("is g=0", LA), ("is g=2", LB)):
    v, _ = minimax_primal(P, g, L); b, pr = maxbayes(P, g, L)
    q = (pr[1] * .3 + pr[2] * .7) / (pr[1] + pr[2]) if pr[1] + pr[2] > 1e-12 else float("nan")
    print(nm, "V %.6f dual %.6f prior" % (v, b), np.round(pr, 4), "blend q at g=1: %.4f" % q)
    for qq in (.3, .7):
        Pq = np.array([[1, 0], [1 - qq, qq], [0, 1.]])
        print("   blend fixed q=%.1f: V %.6f" % (qq, minimax_primal(Pq, [0, 1, 2], L)[0]))

print("== T2 necessity construction, independent implementation ==")
rng = np.random.default_rng(20261203)
gT = [0, 0, 1, 1]
nY = 3
detM = [np.eye(nY)[list(f)] for f in itertools.product(range(nY), repeat=nY)]  # 27 deterministic kernels

def blend(P, k):  # k = (k0, k1) weights on first model of each level set
    return np.stack([k[0] * P[0] + (1 - k[0]) * P[1], k[1] * P[2] + (1 - k[1]) * P[3]])

def separate(D2, P1):
    # vertices of image: D2 M - D1(kappa1) over det M and pure kappa1
    pts = []
    for M in detM:
        DM = D2 @ M
        for a in (0, 1):
            for b in (0, 1):
                pts.append((DM - blend(P1, (a, b))).ravel())
    pts = np.array(pts)
    n = pts.shape[1]
    # max delta s.t. <l, x> >= delta for all vertices, l in [-1,1]^n
    c = np.zeros(n + 1); c[-1] = -1
    A = np.hstack([-pts, np.ones((len(pts), 1))])
    r = linprog(c, A_ub=A, b_ub=np.zeros(len(pts)), bounds=[(-1, 1)] * n + [(None, None)], method="highs")
    return -r.fun, r.x[:n].reshape(2, nY)

def G(P, L, l0):
    return maxbayes(P, gT, L, lam=[l0, 1 - l0])[0]

stats = dict(sep=0, flip_lh=0, fail_lh=0, flip_l_alone=0, bayes_strict=0)
minmargin = 1e9
for trial in range(150):
    P2 = rng.dirichlet(np.ones(nY), 4); P1 = rng.dirichlet(np.ones(nY), 4)
    for k2 in [(0, 0), (0, 1), (1, 0), (1, 1), tuple(rng.random(2))]:
        D2 = blend(P2, k2)
        d, l = separate(D2, P1)
        if d <= 1e-9:
            continue
        stats["sep"] += 1
        Lg = l  # loss Gamma x A, A = Y1
        if G(P2, Lg, .5) > G(P1, Lg, .5) + 1e-12:
            stats["bayes_strict"] += 1
        hgt = 1e-4
        dl = (G(P1, Lg, .5) - G(P1, Lg, .5 - hgt)) / hgt   # left derivative in lambda0
        dr = (G(P1, Lg, .5 + hgt) - G(P1, Lg, .5)) / hgt   # right derivative
        sder = 0.5 * (dl + dr)
        h = np.array([-sder, 0.0])
        Lh = Lg + h[:, None]
        V1 = minimax_primal(P1, gT, Lh)[0]; V2 = minimax_primal(P2, gT, Lh)[0]
        if V2 > V1 + 1e-9:
            stats["flip_lh"] += 1; minmargin = min(minmargin, V2 - V1)
        else:
            stats["fail_lh"] += 1
        if minimax_primal(P2, gT, Lg)[0] > minimax_primal(P1, gT, Lg)[0] + 1e-9:
            stats["flip_l_alone"] += 1
print(stats, "min margin %.3e" % minmargin)
