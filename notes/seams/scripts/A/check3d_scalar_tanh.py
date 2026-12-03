"""Check 3a follow-up (seam A): scalar record F = th1 + eps*tanh(th2) on [-8,8]; D_slice for g = th2 versus
8 - atanh(1 - 2U/eps), as the theta1 grid is refined. Membership from the definition |F - y| <= U."""
import numpy as np
eps = 0.1; W = 8.0
for UoE in (0.3, 0.1, 0.03, 0.01):
    U = UoE*eps
    dk = min(1e-3, UoE/100)
    k = np.linspace(-W, W, int(round(2*W/dk))+1)
    eh = eps*np.tanh(k); y = 0.0
    pred = W - np.arctanh(1 - 2*UoE)
    out = []
    for N1 in (801, 6401, 25601):
        # only the fibres near the saturating end matter for the max; scan the full theta1 range anyway
        t1 = np.linspace(y-U-2*eps, y+U+2*eps, N1)
        smax = 0.0
        for c in t1:
            kept = np.abs(c + eh - y) <= U
            if kept.any():
                kk = k[kept]; smax = max(smax, kk.max()-kk.min())
        out.append(smax)
    print(f"U/eps={UoE:5.2f} pred={pred:.4f} Dslice(N1=801,6401,25601)={out[0]:.4f},{out[1]:.4f},{out[2]:.4f} "
          f"gaps={pred-out[0]:+.4f},{pred-out[1]:+.4f},{pred-out[2]:+.4f}")
