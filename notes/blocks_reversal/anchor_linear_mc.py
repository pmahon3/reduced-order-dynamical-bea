"""Anchor for exampleA_continuous.py: the same update loop on the linear pair with a deterministic fast sector,
dx = (-2x + z) dt + sqrt(2) dW, dz = -g (z - x) dt, against the exact Whittle value (whittle.py, B=0, u=1)."""
import sys, numpy as np
import whittle as W
rng = np.random.default_rng(7)
N, Tb, Tr = 200, 5.0, 20.0
for g, fac in [(40.0, 0.02), (40.0, 0.01), (160.0, 0.02)]:
    dt = fac / g; nb, nr = int(Tb / dt), int(Tr / dt)
    x = rng.standard_normal(N); z = x.copy(); s = np.zeros(N); acc = np.zeros(N); E = np.exp(-g * dt)
    for k in range(nb + nr):
        f = -2 * x + z
        if k >= nb: acc += s ** 2
        r = z - x
        s = (s - r * dt) * E
        z = x + r * E
        x = x + f * dt + np.sqrt(2 * dt) * rng.standard_normal(N)
    per = acc / nr / 2.0
    I = per.mean(); se = per.std(ddof=1) / np.sqrt(N)
    Iw = W.info(g, BB=0.0)[1, 1] / g ** 2
    print(f'gamma={g:.0f} dt={fac}/g  MC I_gg={I:.4e} +- {se:.1e}   Whittle={Iw:.4e}  ratio={I/Iw:.4f}', flush=True)
