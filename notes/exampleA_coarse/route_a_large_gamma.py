"""Supplementary, after the registered runs: gamma^4 I_gg of route (a) at larger gamma, Delta = 1 and 2,
to see whether the fitted slope of -3.7 over [10, 40] is the approach to -4."""
import sys
sys.path.insert(0, '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse')
from route_a import effective, efficient
for D in (1.0, 2.0):
    for g in (10., 20., 40., 80., 160., 320.):
        x, I, pi = effective(g, D, 481)
        _, Id, _ = effective(g, D, 481, variant='drift')
        print(f'Delta={D} gamma={g:4.0f}  g^4 I_gg {g**4*I[2,2]:.4f}  g^4 eff {g**4*efficient(I):.4f}  share {efficient(I)/I[2,2]:.3f}  drift-only g^4 I_gg {g**4*Id[2,2]:.4f}', flush=True)
