"""Anchor: per-run summaries of sim.py (single mode, seed 2, 1000 runs, dt 0.02/g) through godambe.py must give
route_b_g10_N1000.txt: J_gg 1.6501e-04 +- 6.9e-06, eff 1.2075e-04 +- 6.0e-06 (Delta 1);
J_gg 6.9184e-05 +- 3.7e-06, eff 3.2711e-05 +- 5.2e-06 (Delta 2)."""
import numpy as np
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())
d = np.load(D + 'spread_single_N1000_s2_dt0.02.npz')
for iD, Delta in enumerate((1.0, 2.0)):
    Ia = d['Ia1'] if iD == 0 else d['Ia2']
    rm = d['runmean'][0, iD]; n = int(d['n'][iD])
    G, H, V = godambe(rm, n, Delta)
    full, se, bc = jackknife(rm, n, Delta, Ia)
    ia, iae = Ia[2, 2], 1 / np.linalg.inv(Ia)[2, 2]
    print(f'Delta={Delta}: J_gg {G[2,2]:.4e} +- {se[0]*ia:.1e}   eff {1/np.linalg.inv(G)[2,2]:.4e} +- {se[1]*iae:.1e}'
          f'   ratios {full[0]:.3f} {full[1]:.3f}')
