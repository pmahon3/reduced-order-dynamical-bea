"""Check R2-1: fixed cases (H1, H2, H4, H5) and random binary-Y experiments, all on the full four-point Theta."""
import numpy as np
from r2lib import minimax_lp, maximin_lp, sq_bracket, least_corner

TH = ["00", "01", "10", "11"]
gidx = np.array([0, 0, 1, 1]); gval = gidx.astype(float)
L01 = np.array([[0.0, 1.0], [1.0, 0.0]])


def P_of(p):
    p = np.asarray(p, float)
    return np.c_[1 - p, p]


cases = {
    "E_Z": ((0.0, 0.0, 0.5, 0.9), 1 / 3, 3 - 2 * np.sqrt(2)),
    "E_B": ((0.1, 0.25, 0.75, 0.95), 1 / 4, 3 / 16),
    "E_O": ((0.2, 0.8, 0.4, 0.6), 1 / 2, 1 / 4),
}
print("fixed cases")
for name, (p, v01_pred, vsq_pred) in cases.items():
    P = P_of(p)
    v_up, _ = minimax_lp(P, gidx, L01)
    v_lo, pi = maximin_lp(P, gidx, L01)
    lo, up, pis, d = sq_bracket(P, gval)
    print(f" {name} p={p}")
    print(f"   0-1: primal {v_up:.9f} dual {v_lo:.9f} pred {v01_pred:.9f} |diff| {abs(v_up - v01_pred):.1e}")
    print(f"   0-1 dual prior on {TH}: {np.round(pi, 6)}")
    print(f"   sq : bracket [{lo:.9f}, {up:.9f}] width {up - lo:.1e} pred {vsq_pred:.9f} "
          f"in: {lo - 1e-12 <= vsq_pred <= up + 1e-12}")
    print(f"   sq prior on {TH}: {np.round(pis, 5)}  rule d(y)={np.round(d, 5)}")
    print(f"   least corner (H2): {least_corner(p)}")

# flip
vz01 = minimax_lp(P_of(cases["E_Z"][0]), gidx, L01)[0]
vb01 = minimax_lp(P_of(cases["E_B"][0]), gidx, L01)[0]
zs = sq_bracket(P_of(cases["E_Z"][0]), gval); bs = sq_bracket(P_of(cases["E_B"][0]), gval)
print(f"flip: 0-1 Z {vz01:.6f} > B {vb01:.6f}: {vz01 > vb01}; sq Z up {zs[1]:.6f} < B lo {bs[0]:.6f}: {zs[1] < bs[0]}")

# random binary-Y experiments: V on full Theta vs V of the H2 least mixture, random 3-action losses
rng = np.random.default_rng(20261203)
worst = 0.0; n = 0; n_unif = 0
for i in range(300):
    p = rng.uniform(0, 1, 4)
    if i % 5 == 0:                       # force some overlapping cases
        p[2:] = rng.uniform(min(p[:2]), max(p[:2]), 2) if i % 10 == 0 else p[2:]
    P = P_of(p)
    lc = least_corner(p)
    for k in range(5):
        L = rng.uniform(0, 1, (2, 3))
        v_full = minimax_lp(P, gidx, L)[0]
        if lc is None:
            n_unif += (k == 0)
            v_red = minimax_lp(np.array([[1.0], [1.0]]), np.array([0, 1]), L)[0]
        else:
            v_red = minimax_lp(P_of(lc), np.array([0, 1]), L)[0]
        worst = max(worst, abs(v_full - v_red)); n += 1
print(f"random: {n} (experiment, loss) pairs, {n_unif} experiments with overlap; max |V_full - V_least| = {worst:.2e}")
