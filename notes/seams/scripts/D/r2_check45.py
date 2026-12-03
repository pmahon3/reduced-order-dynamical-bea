"""Checks R2-4 (vanishing noise, flip window) and R2-5 (deterministic limit, cover order)."""
import numpy as np
from r2lib import minimax_lp, sq_bracket

gidx4 = np.array([0, 0, 1, 1]); gval4 = gidx4.astype(float)
L01 = np.array([[0.0, 1.0], [1.0, 0.0]])
P_of = lambda p: np.c_[1 - np.asarray(p, float), np.asarray(p, float)]

print("R2-4: Z_eta = (0,0,1-eta,1-eta) vs B_eps = (eps,eps,1-eps,1-eps)")
print(" eta     eps_sq      eps_01      window/eta (lo, hi)   pred (1-2sqrt(eta), 1-eta)  mid-eps LP check")
for eta in [0.1, 0.03, 0.01, 0.003, 0.001]:
    vsqZ = eta / (1 + np.sqrt(eta)) ** 2
    eps01 = eta / (1 + eta)
    eps_sq = 0.5 * (1 - np.sqrt(1 - 4 * vsqZ))
    eps = 0.5 * (eps_sq + eps01)
    PZ, PB = P_of([0, 0, 1 - eta, 1 - eta]), P_of([eps, eps, 1 - eps, 1 - eps])
    z01, b01 = minimax_lp(PZ, gidx4, L01)[0], minimax_lp(PB, gidx4, L01)[0]
    zl, zu, _, _ = sq_bracket(PZ, gval4); bl, bu, _, _ = sq_bracket(PB, gval4)
    ok = (z01 > b01) and (zu < bl)
    cf = max(abs(z01 - eps01), abs(b01 - eps), abs(zl - vsqZ), abs(zu - vsqZ), abs(bl - eps * (1 - eps)),
             abs(bu - eps * (1 - eps)))
    print(f" {eta:<6} {eps_sq:.8f}  {eps01:.8f}  ({eps_sq / eta:.4f}, {eps01 / eta:.4f})     "
          f"({1 - 2 * np.sqrt(eta):.4f}, {1 - eta:.4f})        flip {ok}; max |LP - closed form| {cf:.1e}; "
          f"V01 Z {z01:.3e} B {b01:.3e}; Vsq Z {zu:.3e} B {bl:.3e}")

print("\nR2-5: deterministic experiments, 6 models, g in {0,1,2}")
rng = np.random.default_rng(55)
nT = 6
acts = np.array([0, 0.5, 1, 1.5, 2])
Labs = np.abs(np.array([0, 1, 2])[:, None] - acts[None, :])
Lsq = Labs ** 2
n_cover = n_not = viol_b = viol_mem = 0
dg_err = 0.0
strict_dg_but_not_cover = 0
for it in range(300):
    while True:
        g = rng.integers(0, 3, nT)
        if len(set(g)) == 3:
            break
    rho = [rng.integers(0, rng.integers(2, 5), nT) for _ in range(2)]
    Ps = [np.eye(r.max() + 1)[r] for r in rho]
    S = [[set(g[r == c]) for c in np.unique(r)] for r in rho]
    dg = [0.5 * max(max(s) - min(s) for s in Si) for Si in S]
    for k in range(2):
        vabs = minimax_lp(Ps[k], g, Labs)[0]; vsq = minimax_lp(Ps[k], g, Lsq)[0]
        dg_err = max(dg_err, abs(vabs - dg[k]), abs(vsq - dg[k] ** 2))
    cover = all(any(s2 <= s1 for s1 in S[0]) for s2 in S[1])      # E2 = rho[1] above E1 = rho[0]
    if cover:
        n_cover += 1
        for j in range(20):
            L = rng.uniform(0, 1, (3, rng.integers(2, 5))) + rng.uniform(-1, 1, (3, 1))
            if minimax_lp(Ps[1], g, L)[0] > minimax_lp(Ps[0], g, L)[0] + 1e-9:
                viol_b += 1; break
    else:
        n_not += 1
        Lm = np.array([[0.0 if gam in s1 else 1.0 for s1 in S[0]] for gam in range(3)])
        v1, v2 = minimax_lp(Ps[0], g, Lm)[0], minimax_lp(Ps[1], g, Lm)[0]
        if not (v2 > v1 + 1e-9):
            viol_mem += 1
        if dg[1] < dg[0]:
            strict_dg_but_not_cover += 1
print(f" pairs in cover order: {n_cover} (random-loss violations: {viol_b}); not in cover order: {n_not} "
      f"(membership loss failed to separate: {viol_mem})")
print(f" max |V_abs - d_g|, |V_sq - d_g^2| = {dg_err:.1e}")
print(f" pairs with d_g(rho2) < d_g(rho1) yet rho2 not above rho1 in the cover order: {strict_dg_but_not_cover}")
