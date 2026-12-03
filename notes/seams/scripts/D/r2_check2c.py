"""Exploratory (not pre-registered): in the smallest case, do weighted 0-1 losses alone decide the order?
For random binary-Y pairs where the corner rule says E2 is not above E1, scan L = [[0, w0], [w1, 0]] + h, w0 in [0,1], w1 = 1 - w0,
and h0 - h1 on a grid; record whether some such loss gives V(E2) > V(E1) on the full Theta."""
import numpy as np
from r2lib import minimax_lp, least_corner, in_testing_region
rng = np.random.default_rng(77)
gidx = np.array([0, 0, 1, 1])
P_of = lambda p: np.c_[1 - p, p]
n_fail = n_found = n_found_noh = 0
for it in range(400):
    p1, p2 = rng.uniform(0, 1, 4), rng.uniform(0, 1, 4)
    c1, c2 = least_corner(p1), least_corner(p2)
    above = True if c1 is None else (False if c2 is None else in_testing_region(*c1, *c2))
    if above:
        continue
    n_fail += 1
    found = found_noh = False
    for w0 in np.linspace(0.02, 0.98, 49):
        for eta in [0.0]:
            L = np.array([[0, w0], [1 - w0, 0]]) + np.array([[eta], [0]])
            if minimax_lp(P_of(p2), gidx, L)[0] > minimax_lp(P_of(p1), gidx, L)[0] + 1e-9:
                found = found_noh = True; break
        if found: break
    n_found += found; n_found_noh += found_noh
print(f"pairs with E2 not above E1 (corner rule): {n_fail}; separated by a weighted 0-1 loss (no h): {n_found_noh}")
