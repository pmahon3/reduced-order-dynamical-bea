"""Analysis of the coupled chunks (notes/EXAMPLE_A_SPREAD_2026-12-03.md, section 1 registers every quantity here)."""
import glob, re, numpy as np
from scipy.stats import chi2
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())

files = sorted(glob.glob(D + 'spread_coupled_N2000_s*.npz'), key=lambda f: int(re.search(r'_s(\d+)', f).group(1)))
seeds = [int(re.search(r'_s(\d+)', f).group(1)) for f in files]
ds = [np.load(f) for f in files]
RM = np.concatenate([d['runmean'] for d in ds], axis=-1)          # (level, iDelta, comp, setting, run)
nT = ds[0]['n']; Ias = [ds[0]['Ia1'], ds[0]['Ia2']]
nchunk = len(files); Ntot = RM.shape[-1]; chunk = 2000
LEV = ['0.02/g', '0.01/g', '0.005/g']; NAMES = ['R_E', 'R_S', 'H/Ia', 'V/Ia']
print(f'chunks {nchunk} (seeds {seeds[0]}..{seeds[-1]}), runs per level {Ntot}, transitions per run {list(nT)}')
print(f'|x| max per chunk and level: {np.max([d["xmax"] for d in ds]):.2f}')

def chunk_jk(fun):
    """delete-one-chunk jackknife over the 32 chunks of a statistic fun(index array) -> vector."""
    full = fun(np.arange(Ntot))
    jk = np.array([fun(np.setdiff1d(np.arange(Ntot), np.arange(c * chunk, (c + 1) * chunk))) for c in range(nchunk)])
    return full, np.sqrt((nchunk - 1) / nchunk * ((jk - jk.mean(0)) ** 2).sum(0))

for iD, Delta in enumerate((1.0, 2.0)):
    Ia = Ias[iD]; n = int(nT[iD])
    print(f'\n================ Delta = {Delta} ({"primary" if iD == 0 else "secondary"}) ================')
    # ---- pooled, per level
    print('Pooled over all runs, per level: value, 20-group jackknife se, 32-chunk jackknife se, jackknife bias-corrected')
    pooled = {}
    for l in range(3):
        rm = RM[l, iD]
        full, se, bc = jackknife(rm, n, Delta, Ia)
        _, sec = chunk_jk(lambda idx: ratios(rm[:, :, idx], n, Delta, Ia))
        pooled[l] = (full, se, sec)
        print(f'  dt {LEV[l]:8s} ' + '  '.join(f'{NAMES[q]} {full[q]:.4f} ±{se[q]:.4f} (chunk ±{sec[q]:.4f}) bc {bc[q]:.4f}'
                                              for q in range(4)))
    # ---- step effects, pooled, chunk-jackknife on the joint statistic
    def stepstat(idx):
        r = [ratios(RM[l, iD][:, :, idx], n, Delta, Ia) for l in range(3)]
        return np.concatenate([r[0] - r[2], r[1] - r[2], 2 * r[2] - r[1]])
    st, sst = chunk_jk(stepstat)
    print('Step effects (pooled, paired by the coupling; 32-chunk jackknife se):')
    for q in range(4):
        print(f'  {NAMES[q]}: R(0.02)-R(0.005) {st[q]:+.4f} ±{sst[q]:.4f} ({st[q]/sst[q]:+.1f} se)   '
              f'R(0.01)-R(0.005) {st[4+q]:+.4f} ±{sst[4+q]:.4f} ({st[4+q]/sst[4+q]:+.1f} se)   '
              f'zero-step extrapolation 2R(0.005)-R(0.01) {st[8+q]:.4f} ±{sst[8+q]:.4f}')
    # successive differences ratio, R(0.02)-R(0.01) over R(0.01)-R(0.005)
    def sdr(idx):
        r = [ratios(RM[l, iD][:, :, idx], n, Delta, Ia) for l in range(3)]
        return np.concatenate([r[0] - r[1], r[1] - r[2]])
    sd_, ssd = chunk_jk(sdr)
    for q in range(2):
        print(f'  {NAMES[q]}: R(0.02)-R(0.01) {sd_[q]:+.4f} ±{ssd[q]:.4f}; R(0.01)-R(0.005) {sd_[4+q]:+.4f} ±{ssd[4+q]:.4f}')
    # ---- replicates at n
    print('Replicates (disjoint sets of n runs): k, mean, replicate SD, SE of mean, mean jackknife se, '
          'kappa = SD/mean-se [95%], mean bias-corrected')
    reps = {}
    for l in range(3):
        rm = RM[l, iD]
        for nr in (500, 1000, 2000, 4000):
            k = Ntot // nr
            out = np.array([jackknife(rm[:, :, i * nr:(i + 1) * nr], n, Delta, Ia) for i in range(k)])  # (k,3,4)
            reps[(l, nr)] = out
            for q in (0, 1):
                v = out[:, 0, q]; sd = v.std(ddof=1); mse = out[:, 1, q].mean()
                lo, hi = sd * np.sqrt((k - 1) / chi2.ppf(0.975, k - 1)), sd * np.sqrt((k - 1) / chi2.ppf(0.025, k - 1))
                print(f'  dt {LEV[l]:8s} n {nr:5d} k {k:3d} {NAMES[q]}: mean {v.mean():.4f} SD {sd:.4f} '
                      f'SEmean {sd/np.sqrt(k):.4f} jk-se {mse:.4f} kappa {sd/mse:.2f} [{lo/mse:.2f}, {hi/mse:.2f}] '
                      f'bc-mean {out[:, 2, q].mean():.4f}  min {v.min():.3f} max {v.max():.3f}')
    # ---- 1/n trend, paired within 4000-run groups
    print('1/n trend, paired: D_g = mean(eight 500-run R) - R(4000-run group g); beta = mean D / (1/500 - 1/4000)')
    for l in range(3):
        for q in (0, 1):
            r500 = reps[(l, 500)][:, 0, q].reshape(-1, 8).mean(1); r4k = reps[(l, 4000)][:, 0, q]
            Dg = r500 - r4k; m, se = Dg.mean(), Dg.std(ddof=1) / np.sqrt(len(Dg))
            r1k = reps[(l, 1000)][:, 0, q].reshape(-1, 4).mean(1); D1 = r1k - r4k
            print(f'  dt {LEV[l]:8s} {NAMES[q]}: mean D(500) {m:+.4f} ±{se:.4f} -> beta {m/0.00175:+.1f} ±{se/0.00175:.1f} '
                  f'(beta+2se {(m+2*se)/0.00175:.1f});  1000 vs 4000 paired gap {D1.mean():+.4f} ±{D1.std(ddof=1)/np.sqrt(len(D1)):.4f}')
        # weighted fit of means vs 1/n (display only)
        for q in (0, 1):
            x = np.array([1 / 500, 1 / 1000, 1 / 2000, 1 / 4000])
            y = np.array([reps[(l, nr)][:, 0, q].mean() for nr in (500, 1000, 2000, 4000)])
            w = np.array([len(reps[(l, nr)]) / reps[(l, nr)][:, 0, q].var(ddof=1) for nr in (500, 1000, 2000, 4000)])
            A = np.stack([np.ones(4), x], 1); cf = np.linalg.solve(A.T @ (w[:, None] * A), A.T @ (w * y))
            print(f'  dt {LEV[l]:8s} {NAMES[q]} display fit (weights ignore the nesting): intercept {cf[0]:.4f}, slope {cf[1]:+.1f}')
    # ---- tail check (Delta=1 meaning; done for both)
    for l in range(3):
        h = RM[l, iD][2, 5] - RM[l, iD][2, 6]
        dev2 = (h - h.mean()) ** 2; top = np.sort(dev2)[::-1][:Ntot // 100].sum() / dev2.sum()
        kurt = (dev2 ** 2).mean() / dev2.mean() ** 2
        print(f'  tail, dt {LEV[l]}: per-run gamma+ minus gamma- score mean: top 1% of runs carry {top:.3f} of its variance '
              f'(normal ~0.057), kurtosis {kurt:.2f} (normal 3)')
    # ---- where the earlier estimates sit (not registered; added after the 4-chunk code test showed heavy tails)
    if iD == 0:
        for nr, val in ((1000, 1.258), (2000, 1.122), (4000, 1.072)):
            v = reps[(0, nr)][:, 0, 1]
            print(f'  earlier {nr}-run R_S {val}: fraction of n={nr} replicates (dt 0.02/g) >= it: {(v >= val).mean():.3f}; '
                  f'z = {(val - v.mean()) / v.std(ddof=1):.2f}; replicate median {np.median(v):.4f}, skewness '
                  f'{((v - v.mean())**3).mean() / v.std()**3:.2f}')
        for nr in (500, 1000, 2000):
            for l in range(3):
                v, s = reps[(l, nr)][:, 0, 1], reps[(l, nr)][:, 1, 1]
                print(f'  n={nr} dt {LEV[l]}: corr(R_S, its jackknife se) over replicates {np.corrcoef(v, s)[0, 1]:+.2f}; '
                      f'SD of the jackknife se / its mean {s.std(ddof=1) / s.mean():.2f}')
        # tail: share of the pooled H_gg numerator from the top 1% of runs, by |h|
        h = RM[0, iD][2, 5] - RM[0, iD][2, 6]
        o = np.argsort(-np.abs(h - h.mean()))
        print(f'  top 1% of runs by |h - mean h| contribute {h[o[:Ntot//100]].sum()/h.sum():+.3f} of sum h (dt 0.02/g); '
              f'top 0.1%: {h[o[:Ntot//1000]].sum()/h.sum():+.3f}')
        for l in range(3):
            for drop in (Ntot // 1000, Ntot // 100):
                hl = RM[l, iD][2, 5] - RM[l, iD][2, 6]
                keep = np.argsort(-np.abs(hl - hl.mean()))[drop:]
                print(f'  dt {LEV[l]}: ratios without the {drop} runs of largest |h - mean h| (diagnostic only, biased): '
                      f'{np.round(ratios(RM[l, iD][:, :, np.sort(keep)], n, Delta, Ia), 4)}')
