"""Post-hoc: where the earlier dt 0.02/g estimates sit among replicates of the same size, coupled level 0 and
uncoupled sets pooled (128 000 runs at dt 0.02/g), Delta = 1."""
import glob, numpy as np
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())
f3 = sorted(glob.glob(D + 'spread_single_N2000_s30*_dt0.02.npz')); f4 = sorted(glob.glob(D + 'spread_single_N2000_s40*_dt0.02_half.npz'))
U = np.concatenate([np.load(f)['runmean'][0, 0] for f in f3 + f4], axis=-1)
C = np.concatenate([np.load(f)['runmean'][0, 0] for f in sorted(glob.glob(D + 'spread_coupled_N2000_s*.npz'))], axis=-1)
Ia = np.load(f3[0])['Ia1']; n = int(np.load(f3[0])['n'][0])
reps = {}
for nr in (1000, 2000, 4000):
    reps[nr] = np.array([ratios(A[:, :, i*nr:(i+1)*nr], n, 1.0, Ia)[:2] for A in (U, C) for i in range(A.shape[-1] // nr)])
for nr, q, val in ((1000, 1, 1.258), (2000, 1, 1.122), (4000, 1, 1.072), (1000, 0, 1.153), (2000, 0, 1.115), (4000, 0, 1.056)):
    v = reps[nr][:, q]
    print(f'{"R_S" if q else "R_E"} {val} ({nr} runs): {len(v)} replicates, mean {v.mean():.4f} SD {v.std(ddof=1):.4f}, '
          f'share >= value {(v >= val).mean():.3f}, z {(val - v.mean())/v.std(ddof=1):+.2f}')
s1, s4 = reps[1000][:, 1].std(ddof=1), reps[4000][:, 1].std(ddof=1)
print(f'R_S 1.258 vs 1.072 in replicate SDs: {(1.258-1.072)/np.hypot(s1, s4):.2f}')
