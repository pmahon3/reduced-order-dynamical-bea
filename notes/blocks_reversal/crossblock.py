"""Order of the cross block (kappa, log g) under the continuous record (Whittle) and at fixed Delta (Toeplitz)."""
import numpy as np, whittle as W, toeplitz as Tp
for BB in [0.0, 1.0]:
    print(f'B={BB} continuous: gamma  I_kk  I_k,lg  gamma*I_k,lg')
    for gm in [40, 80, 160, 320]:
        I = W.info(gm, BB=BB); print(f'  {gm:4d} {I[0,0]:.4e} {I[0,1]:+.4e} {gm*I[0,1]:+.4f}')
    print(f'B={BB} Delta=0.5 (kappa, Dx, lg): gamma  I_k,lg  I_Dx,lg   gamma*(..)')
    E = np.eye(4)
    for gm in [40, 80, 160, 320]:
        th = np.array([1.0, 1.0, np.log(gm), 1.0])
        I = Tp.rate(th, 200, 0.5, BB, [E[0], E[1], E[2]])
        print(f'  {gm:4d} {I[0,2]:+.4e} {I[1,2]:+.4e}   {gm*I[0,2]:+.4f} {gm*I[1,2]:+.4f}')
