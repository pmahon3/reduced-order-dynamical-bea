"""Check R2-2: necessity (H3), constructive. Usage: python3 r2_check2.py {bin|tri} N seed"""
import sys
import numpy as np
from r2lib import (minimax_lp, mixed, garbling_violation, separating_loss, G_lambda, in_testing_region,
                   least_corner)

fam, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
gidx = np.array([0, 0, 1, 1]); nG = 2
nY = 2 if fam == "bin" else 3
grid = np.linspace(0, 1, 11)
TOL = 1e-9


def rand_exp():
    if nY == 2:
        p = rng.uniform(0, 1, 4)
        return np.c_[1 - p, p]
    return rng.dirichlet(np.ones(nY) * 0.7, size=4)


def rand_stoch(n, m):
    return rng.dirichlet(np.ones(m) * 0.7, size=n)


def make_pair(kind):
    P2 = rand_exp()
    if kind == "indep":
        return rand_exp(), P2
    if kind == "sep":                      # both experiments with level sets apart (binary: disjoint intervals)
        def sep_exp():
            if nY == 2:
                p = np.sort(rng.uniform(0, 1, 4))
                p = p[rng.permutation([0, 1])].tolist() + p[2 + rng.permutation([0, 1])].tolist()
                return np.c_[1 - np.array(p), np.array(p)]
            base = rng.dirichlet(np.ones(nY) * 0.7, size=2)
            return np.array([base[0], 0.7 * base[0] + 0.3 * rng.dirichlet(np.ones(nY)),
                             base[1], 0.7 * base[1] + 0.3 * rng.dirichlet(np.ones(nY))])
        return sep_exp(), sep_exp()
    M = rand_stoch(nY, nY)
    P1 = P2 @ M
    if kind == "garbled":
        return P1, P2
    if kind == "perm":                     # relabel the nuisance inside each fibre: same hulls
        return P1[[1, 0, 3, 2]], P2
    if kind == "expand":                   # stretch each fibre segment outward: hull grows, still holds
        Q = P1.copy()
        for a, b in [(0, 1), (2, 3)]:
            d = P1[b] - P1[a]
            # largest tau >= 1 keeping P1[a] + tau d in the simplex, then take a random fraction of the extra room
            with np.errstate(divide="ignore", invalid="ignore"):
                lim = np.where(d < 0, -P1[a] / d, np.inf)
            tmax = max(1.0, lim.min())
            Q[b] = P1[a] + (1 + rng.uniform(0, 1) * (tmax - 1)) * d
            Q[b] = np.clip(Q[b], 0, None); Q[b] /= Q[b].sum()
        return Q, P2
    if kind == "perturb":
        Q = np.clip(P1 + rng.normal(0, 0.03, P1.shape), 1e-6, None)
        return Q / Q.sum(1, keepdims=True), P2
    raise ValueError(kind)


def condition_on_grid(P1, P2):
    worst, arg = 0.0, None
    for w0 in grid:
        for w1 in grid:
            kap = np.array([w0, 1 - w0, w1, 1 - w1])
            D2 = mixed(P2, gidx, kap, nG)
            v = garbling_violation(D2, P1, gidx, nG)
            if v > worst:
                worst, arg = v, kap
    return worst, arg


def witness(P1, P2, kap):
    D2 = mixed(P2, gidx, kap, nG)
    sep, ell = separating_loss(D2, P1, gidx, nG)
    if sep <= TOL:
        return sep, None, None, None
    G = lambda P, l0: G_lambda(P, gidx, ell, np.array([l0, 1 - l0]))
    d = 1e-5
    g_m, g_0, g_p = G(P1, 0.5 - d), G(P1, 0.5), G(P1, 0.5 + d)
    slope = 0.5 * ((g_0 - g_m) / d + (g_p - g_0) / d)
    tries = [-slope] + list(np.linspace(-2, 2, 81))
    for eta in tries:
        L = ell + np.array([[eta], [0.0]])
        v1 = minimax_lp(P1, gidx, L)[0]
        v2 = minimax_lp(P2, gidx, L)[0]
        if v2 > v1 + TOL:
            return sep, eta, v1, v2
    return sep, "none", v1, v2


kinds = ["indep", "sep", "garbled", "perm", "expand", "perturb"]
counts = {k: [0, 0] for k in kinds}        # [fails, holds]
defeats = {"a": 0, "b": 0, "c": 0, "d": 0}
margins = []
flagged = []
eta_from_slope = 0
for i in range(N):
    kind = kinds[i % len(kinds)]
    P1, P2 = make_pair(kind)
    worst, kap = condition_on_grid(P1, P2)
    fails = worst > 1e-8
    counts[kind][0 if fails else 1] += 1
    if nY == 2:
        c1, c2 = least_corner(P1[:, 1]), least_corner(P2[:, 1])
        if c1 is None:
            rule = True
        elif c2 is None:
            rule = False
        else:
            rule = in_testing_region(c1[0], c1[1], c2[0], c2[1], tol=1e-9)
        if rule == fails:
            # near-boundary disagreements are reported with their margin
            defeats["c"] += 1
            flagged.append(("c", kind, P1, P2))
            print(f"  (c) disagreement kind={kind} grid-violation={worst:.2e} c1={c1} c2={c2}")
    if fails:
        sep, eta, v1, v2 = witness(P1, P2, kap)
        if eta is None:
            defeats["d"] += 1
            print(f"  (d) kind={kind} violation {worst:.2e} but separation value {sep:.2e}")
        elif eta == "none":
            defeats["a"] += 1
            print(f"  (a) kind={kind} sep {sep:.2e}: no h found, last V1 {v1:.6f} V2 {v2:.6f}")
        else:
            margins.append(v2 - v1)
    else:
        for k in range(20):
            nA = rng.integers(2, 5)
            L = rng.uniform(0, 1, (nG, nA)) + rng.uniform(-1, 1, (nG, 1))
            v1 = minimax_lp(P1, gidx, L)[0]
            v2 = minimax_lp(P2, gidx, L)[0]
            if v2 > v1 + TOL:
                defeats["b"] += 1
                flagged.append(("b", kind, P1, P2))
                print(f"  (b) kind={kind} V1 {v1:.9f} V2 {v2:.9f}")
                break
print(f"family {fam}, N={N}, seed={seed}")
print(" verdicts [fails, holds]:", counts)
print(" defeats:", defeats)
if margins:
    m = np.array(margins)
    print(f" witnessed strict violations: {len(m)}; V2-V1 min {m.min():.2e} median {np.median(m):.2e}")

import pickle
pickle.dump(flagged, open(f"r2_flagged_{fam}_{seed}.pkl", "wb"))
