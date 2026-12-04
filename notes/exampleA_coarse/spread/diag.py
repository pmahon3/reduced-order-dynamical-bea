"""Post-hoc diagnostic (not registered): are the heavy-tailed per-run gamma differences the runs where the
gamma+ and gamma- copies sit in different wells? Single level dt 0.02/g, 2000 runs, seed 2001."""
import numpy as np
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
d = np.load(D + 'spread_single_N2000_s2001_dt0.02_diag.npz')
for iD, Delta in enumerate((1.0, 2.0)):
    rm = d['runmean'][0, iD]
    h = rm[2, 5] - rm[2, 6]; dev = np.abs(h - h.mean()); dc = d['decoupled']
    top = np.argsort(-dev)[:20]
    print(f'Delta={Delta}: runs with any gamma+/- decoupling: {(dc > 0).mean():.3f}; '
          f'share of sum (h-mean)^2 from those runs: {((h-h.mean())**2)[dc > 0].sum()/((h-h.mean())**2).sum():.3f}')
    print(f'  top 20 runs by |h - mean|: decoupled fraction {np.round(dc[top], 3)}')
    print(f'  median |h - mean|: decoupled runs {np.median(dev[dc > 0]):.2e}, others {np.median(dev[dc == 0]):.2e}')
    big = dc > 0.02
    print(f'  runs decoupled for > 2% of the record: {big.mean():.3f} of runs, carrying {((h-h.mean())**2)[big].sum()/((h-h.mean())**2).sum():.3f} of the variance')
print(f'well switches per run (records every 0.25, nominal): mean {d["switches"].mean():.1f}, '
      f'median {np.median(d["switches"]):.0f}')
print(f'runs with any e0+/- decoupling {(d["decoupled_e0"] > 0).mean():.3f}, any a+/- decoupling {(d["decoupled_a"] > 0).mean():.3f}')
