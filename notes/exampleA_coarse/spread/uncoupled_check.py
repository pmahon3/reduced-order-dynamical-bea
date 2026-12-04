"""Post-hoc (not registered; asked for by a review after section 2 was written).
(a) 64 000 uncoupled runs at dt 0.02/g (route_b's own random stream; seeds 3001-3016 and 4001-4016) against the
    coupled level 0: pooled ratios, and kappa from the uncoupled replicates.
(b) Run length: on seeds 4001-4016, the ratios from windows of T = 100 (each run's halves) against T = 200."""
import glob, numpy as np
from scipy.stats import chi2
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())
f3 = sorted(glob.glob(D + 'spread_single_N2000_s30*_dt0.02.npz')); f4 = sorted(glob.glob(D + 'spread_single_N2000_s40*_dt0.02_half.npz'))
U = np.concatenate([np.load(f)['runmean'][0] for f in f3 + f4], axis=-1)
C = np.concatenate([np.load(f)['runmean'][0] for f in sorted(glob.glob(D + 'spread_coupled_N2000_s*.npz'))], axis=-1)
d0 = np.load(f3[0]); ns = d0['n']; Ias = [d0['Ia1'], d0['Ia2']]
NM = ['R_E', 'R_S', 'H/Ia', 'V/Ia']
def cjk(A, iD, n, Delta, Ia, chunk=2000):
    N = A.shape[-1]; k = N // chunk; full = ratios(A[iD], n, Delta, Ia)
    jk = np.array([ratios(A[iD][:, :, np.setdiff1d(np.arange(N), np.arange(c*chunk, (c+1)*chunk))], n, Delta, Ia) for c in range(k)])
    return full, np.sqrt((k-1)/k*((jk-jk.mean(0))**2).sum(0))
print(f'(a) uncoupled runs {U.shape[-1]} ({len(f3)+len(f4)} sets), coupled level-0 runs {C.shape[-1]}')
for iD, Delta in enumerate((1.0, 2.0)):
    n = int(ns[iD]); Ia = Ias[iD]
    fu, su = cjk(U, iD, n, Delta, Ia); fc, sc = cjk(C, iD, n, Delta, Ia)
    print(f' Delta {Delta}: ' + '; '.join(f'{NM[q]} uncoupled {fu[q]:.4f}±{su[q]:.4f} coupled {fc[q]:.4f}±{sc[q]:.4f} '
                                         f'diff {(fu[q]-fc[q])/np.hypot(su[q],sc[q]):+.1f} se' for q in range(4)))
    for nr in (500, 1000, 2000):
        k = U.shape[-1] // nr
        out = np.array([jackknife(U[iD][:, :, i*nr:(i+1)*nr], n, Delta, Ia) for i in range(k)])
        for q in (0, 1):
            v = out[:, 0, q]; sd = v.std(ddof=1); m = out[:, 1, q].mean()
            lo, hi = sd*np.sqrt((k-1)/chi2.ppf(0.975, k-1)), sd*np.sqrt((k-1)/chi2.ppf(0.025, k-1))
            print(f'   uncoupled n {nr} k {k} {NM[q]}: mean {v.mean():.4f} SD {sd:.4f} jk-se {m:.4f} kappa {sd/m:.2f} [{lo/m:.2f}, {hi/m:.2f}]')
print('(b) run length, seeds 4001-4016 (32 000 runs): T = 200 runs vs T = 100 windows (halves), paired by set')
HM = np.concatenate([np.load(f)['halfmean'] for f in f4], axis=-1)       # (half, iDelta, comp, setting, run)
R = np.concatenate([np.load(f)['runmean'][0] for f in f4], axis=-1)
for iD, Delta in enumerate((1.0, 2.0)):
    n = int(ns[iD]); Ia = Ias[iD]
    W = np.concatenate([HM[0, iD], HM[1, iD]], axis=-1)                    # windows as observations
    N = R.shape[-1]; k = N // 2000
    def stat(drop=None):
        idx = np.arange(N) if drop is None else np.setdiff1d(np.arange(N), np.arange(drop*2000, (drop+1)*2000))
        a = ratios(R[iD][:, :, idx], n, Delta, Ia); b = ratios(np.concatenate([HM[0, iD][:, :, idx], HM[1, iD][:, :, idx]], -1), n // 2, Delta, Ia)
        return np.concatenate([a, b, b - a])
    full = stat(); jk = np.array([stat(c) for c in range(k)]); se = np.sqrt((k-1)/k*((jk-jk.mean(0))**2).sum(0))
    print(f' Delta {Delta}: ' + '; '.join(f'{NM[q]} T200 {full[q]:.4f} T100 {full[4+q]:.4f} diff {full[8+q]:+.4f}±{se[8+q]:.4f}' for q in range(4)))
