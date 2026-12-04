"""Post-hoc: every dt 0.02/g run made in this study (coupled level 0, 64 000; uncoupled seeds 1-16, 3001-3016,
4001-4016, 96 000), pooled. Delta 1 and 2. Delete-one-set jackknife over the 80 sets of 2000 runs."""
import glob, numpy as np
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())
fs = sorted(glob.glob(D + 'spread_coupled_N2000_s*.npz'))
fu = [D + f'spread_single_N2000_s{s}_dt0.02.npz' for s in range(1, 17)] + sorted(glob.glob(D + 'spread_single_N2000_s30*_dt0.02.npz')) \
     + sorted(glob.glob(D + 'spread_single_N2000_s40*_dt0.02_half.npz'))
d0 = np.load(fu[0]); ns = d0['n']; Ias = [d0['Ia1'], d0['Ia2']]
for iD, Delta in enumerate((1.0, 2.0)):
    A = np.concatenate([np.load(f)['runmean'][0, iD] for f in fs + fu], -1); N = A.shape[-1]; k = N // 2000
    n = int(ns[iD]); Ia = Ias[iD]
    full = ratios(A, n, Delta, Ia)
    jk = np.array([ratios(A[:, :, np.setdiff1d(np.arange(N), np.arange(c*2000, (c+1)*2000))], n, Delta, Ia) for c in range(k)])
    se = np.sqrt((k-1)/k*((jk-jk.mean(0))**2).sum(0))
    print(f'Delta {Delta}: {N} runs, {k} sets: R_E {full[0]:.4f}±{se[0]:.4f}  R_S {full[1]:.4f}±{se[1]:.4f}  '
          f'H/Ia {full[2]:.4f}±{se[2]:.4f}  V/Ia {full[3]:.4f}±{se[3]:.4f}; '
          f'figures |R-1|+2se: entry {abs(full[0]-1)+2*se[0]:.3f}, efficient {abs(full[1]-1)+2*se[1]:.3f}')
