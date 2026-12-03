"""Noise-only variant: gamma differentiated in the noise amplitude only (2026-12-03)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fp_fisher import sampled_fisher, exA_coeffs
x = np.linspace(-2.2, 2.2, 401)
for gam in (10.0, 20.0):
    f, g2, dfs, dg2s = exA_coeffs(x, 1.0, 1.0, gam, 0.45)
    for D in (1.0, 2.0):
        J, _, _ = sampled_fisher(x, f, g2, [0 * x], [dg2s[2]], D)
        print(f"gamma={gam} Delta={D}: noise-only Igg {J[0,0]:.4e}")
