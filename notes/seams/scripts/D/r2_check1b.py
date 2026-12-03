"""Follow-up to R2-1: squared error with a finite action set A = {0, 1/4, sqrt2-1, 3/4, 1}, exact LP on the full Theta."""
import numpy as np
from r2lib import minimax_lp, maximin_lp
gidx = np.array([0, 0, 1, 1])
A = np.array([0, 0.25, np.sqrt(2) - 1, 0.75, 1])
L = (A[None, :] - np.array([[0.0], [1.0]])) ** 2
for name, p, pred in [("E_Z", (0, 0, .5, .9), 3 - 2 * np.sqrt(2)), ("E_B", (.1, .25, .75, .95), 3 / 16)]:
    P = np.c_[1 - np.array(p), np.array(p)]
    up = minimax_lp(P, gidx, L)[0]; lo = maximin_lp(P, gidx, L)[0]
    print(f"{name}: primal {up:.12f} dual {lo:.12f} pred {pred:.12f}")
