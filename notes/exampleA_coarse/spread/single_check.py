"""Post-hoc law check (not registered): does the coupled design's coarsest level (dt 0.02/g) have the law of
route_b.py's own stream? 16 independent single-mode sets of 2000 runs (seeds 3001-3016, route_b's random stream)
against the coupled level 0, n = 2000 replicates."""
import glob, re, numpy as np
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())
fs = sorted(glob.glob(D + 'spread_single_N2000_s30*_dt0.02.npz'))
S = np.concatenate([np.load(f)['runmean'][0] for f in fs], axis=-1)      # (iDelta, comp, setting, run)
C = np.concatenate([np.load(f)['runmean'][0] for f in sorted(glob.glob(D + 'spread_coupled_N2000_s*.npz'))], axis=-1)
d0 = np.load(fs[0]); ns = d0['n']; Ias = [d0['Ia1'], d0['Ia2']]
print(f'single-mode sets {len(fs)}, runs {S.shape[-1]}; coupled level 0 runs {C.shape[-1]}')
for iD, Delta in enumerate((1.0, 2.0)):
    n = int(ns[iD]); Ia = Ias[iD]
    for name, A in (('single ', S), ('coupled', C)):
        k = A.shape[-1] // 2000
        r = np.array([ratios(A[iD][:, :, i*2000:(i+1)*2000], n, Delta, Ia) for i in range(k)])
        pooled = ratios(A[iD], n, Delta, Ia)
        print(f'Delta {Delta} {name}: n=2000 replicates k={k}: R_E mean {r[:,0].mean():.4f} SD {r[:,0].std(ddof=1):.4f} '
              f'[{r[:,0].min():.3f}, {r[:,0].max():.3f}]; R_S mean {r[:,1].mean():.4f} SD {r[:,1].std(ddof=1):.4f} '
              f'[{r[:,1].min():.3f}, {r[:,1].max():.3f}]; pooled R_E {pooled[0]:.4f} R_S {pooled[1]:.4f} '
              f'H/Ia {pooled[2]:.4f} V/Ia {pooled[3]:.4f}')
