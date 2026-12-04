"""Post-hoc (not registered): the earlier seed-7 runs (2000 runs, dt 0.02/g and 0.01/g) carried the step-halving
move. Reproduce them through godambe.py and look for single runs that dominate."""
import numpy as np
D = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
exec(open(D + 'spread/godambe.py').read())
for dt in ('0.02', '0.01'):
    d = np.load(D + f'spread_single_N2000_s7_dt{dt}.npz')
    for iD, Delta in enumerate((1.0, 2.0)):
        Ia = d['Ia1'] if iD == 0 else d['Ia2']; rm = d['runmean'][0, iD]; n = int(d['n'][iD])
        G, H, V = godambe(rm, n, Delta)
        r = ratios(rm, n, Delta, Ia)
        out = [f'dt {dt}/g Delta {Delta}: J_gg {G[2,2]:.4e} eff {1/np.linalg.inv(G)[2,2]:.4e} ratios R_E {r[0]:.3f} R_S {r[1]:.3f} H/Ia {r[2]:.3f} V/Ia {r[3]:.3f}']
        for c in range(3):                         # per-run gamma-difference of each score component
            h = rm[c, 5] - rm[c, 6]; dev2 = (h - h.mean())**2; o = np.argsort(-dev2)
            out.append(f'   comp {c}: top 1/5 runs carry {dev2[o[:1]].sum()/dev2.sum():.3f}/{dev2[o[:5]].sum()/dev2.sum():.3f} of the variance')
        for drop in (1, 5):
            h = rm[2, 5] - rm[2, 6]; o = np.argsort(-np.abs(h - h.mean()))
            keep = np.sort(o[drop:]); rr = ratios(rm[:, :, keep], n, Delta, Ia)
            out.append(f'   without the {drop} largest |h_gamma| runs: R_E {rr[0]:.3f} R_S {rr[1]:.3f} H/Ia {rr[2]:.3f} V/Ia {rr[3]:.3f}')
        for nom in (0,):                           # V: runs dominating the gamma score sum variance
            s = rm[2, 0] * n; dev2 = (s - s.mean())**2; o = np.argsort(-dev2)
            out.append(f'   V_gg: top 1/5 runs carry {dev2[o[:1]].sum()/dev2.sum():.3f}/{dev2[o[:5]].sum()/dev2.sum():.3f} of the variance of the run sums')
        print('\n'.join(out))
