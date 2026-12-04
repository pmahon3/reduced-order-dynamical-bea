"""Per-run summaries of route (b) at gamma = 10, for the spread study (notes/EXAMPLE_A_SPREAD_2026-12-03.md).

Simulation and scoring are those of ../route_b.py. Two modes:
  single  N seed dtfac           -- consumes the random stream exactly as route_b.py (anchor)
  coupled N seed                 -- dt = 0.02/g, 0.01/g, 0.005/g driven by one Brownian path
                                    (coarser levels sum 2 or 4 fine increments: multilevel coupling)
Saves, per level, per Delta in (1, 2), per run: the mean of each score component at each of the 7 settings,
runmean[level, iDelta, c, setting, run], and the number of transitions n[iDelta]. The nominal run sums are
runmean[..., 0, :] * n. Output: ../spread_<mode>_N<N>_s<seed>[_dt<dtfac>].npz (git-ignored).
"""
import sys, time, resource, numpy as np
from scipy.interpolate import RegularGridInterpolator

OUT = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
S = 0.45; g0 = 10.0; T = 200.0; rec = 0.25; DELTAS = (1.0, 2.0); gridN = 481
rel = np.array([0.02, 0.02, 0.05])
th0 = np.array([1.0, 1.0, g0])
TH = np.tile(th0, (7, 1))
for j in range(3):
    TH[1 + 2 * j, j] *= 1 + rel[j]; TH[2 + 2 * j, j] *= 1 - rel[j]
e0 = TH[:, 0:1]; a = TH[:, 1:2]; g = TH[:, 2:3]; b = 1.0

mode = sys.argv[1]; N = int(sys.argv[2]); seed = int(sys.argv[3])
dtfacs = [float(sys.argv[4])] if mode == 'single' else [0.02, 0.01, 0.005]
nrec = int(round(T / rec))
rng = np.random.default_rng(seed)
d0 = np.load(OUT + f'scores_g10_D{DELTAS[0]}_N{gridN}.npz')
xg, pig = d0['x'], np.clip(d0['pi'], 0, None)
x0 = rng.choice(xg, size=N, p=pig / pig.sum()) + (xg[1] - xg[0]) * (rng.random(N) - 0.5)
t0 = time.time()

if mode == 'single':
    dt = dtfacs[0] / g0
    spr = int(round(rec / dt)); assert abs(spr * dt - rec) < 1e-9
    nburn = int(round(5.0 / dt))
    x = np.tile(x0, (7, 1)); z = a * x ** 2
    E = np.exp(-g * dt); sq = S * np.sqrt(dt)
    X = np.empty((1, 7, N, nrec + 1)); k = 0
    for step in range(nburn + nrec * spr):
        if step >= nburn and (step - nburn) % spr == 0:
            X[0, :, :, k] = x; k += 1
        f = e0 * x - b * x * z
        ax2 = a * x * x
        z = ax2 + (z - ax2) * E
        x = x + f * dt + sq * rng.standard_normal(N)
    X[0, :, :, k] = x
else:
    dts = [f / g0 for f in dtfacs]                 # coarse, mid, fine
    m = [4, 2, 1]                                  # fine steps per step of each level
    dtc = dts[0]; spr = int(round(rec / dtc)); assert abs(spr * dtc - rec) < 1e-9
    nburn = int(round(5.0 / dtc))
    xs = [np.tile(x0, (7, 1)) for _ in range(3)]; zs = [a * xx ** 2 for xx in xs]
    Es = [np.exp(-g * dd) for dd in dts]
    sqf = S * np.sqrt(dts[2])                      # fine increment scale; level l uses the sum of m[l] fine draws
    X = np.empty((3, 7, N, nrec + 1)); k = 0
    acc = [np.zeros(N), np.zeros(N)]               # accumulated fine normals for coarse, mid
    def stepl(l, xi):
        x, z = xs[l], zs[l]
        f = e0 * x - b * x * z
        ax2 = a * x * x
        zs[l] = ax2 + (z - ax2) * Es[l]
        xs[l] = x + f * dts[l] + sqf * xi
    for step in range(nburn + nrec * spr):         # coarse steps
        if step >= nburn and (step - nburn) % spr == 0:
            for l in range(3):
                X[l, :, :, k] = xs[l]
            k += 1
        acc[0][:] = 0.0; acc[1][:] = 0.0
        for sub in range(4):
            xi = rng.standard_normal(N)
            stepl(2, xi)
            acc[0] += xi; acc[1] += xi
            if sub % 2 == 1:
                stepl(1, acc[1]); acc[1][:] = 0.0
        stepl(0, acc[0])
    for l in range(3):
        X[l, :, :, k] = xs[l]
tsim = time.time() - t0

L = X.shape[0]
runmean = np.empty((L, len(DELTAS), 3, 7, N)); ns = []
HALF = len(sys.argv) > 5 and sys.argv[5] == 'half'
halfmean = np.empty((2, len(DELTAS), 3, 7, N)) if HALF else None
for iD, Delta in enumerate(DELTAS):
    d = np.load(OUT + f'scores_g10_D{Delta}_N{gridN}.npz')
    xg, sc = d['x'], d['sc']
    interp = [RegularGridInterpolator((xg, xg), sc[c], method='linear') for c in range(3)]
    stride = int(round(Delta / rec))
    for l in range(L):
        Xs = np.clip(X[l, :, :, ::stride], xg[0], xg[-1])
        n = Xs.shape[2] - 1
        for st in range(7):
            for r0 in range(0, N, 500):            # blocks of runs, to cap the interpolator's temporaries
                r1 = min(N, r0 + 500)
                pts = np.stack([Xs[st, r0:r1, :-1].ravel(), Xs[st, r0:r1, 1:].ravel()], -1)
                for c in range(3):
                    uu = interp[c](pts).reshape(r1 - r0, n)
                    runmean[l, iD, c, st, r0:r1] = uu.mean(1)
                    if HALF:                       # first and second half of each run as separate windows
                        halfmean[0, iD, c, st, r0:r1] = uu[:, :n // 2].mean(1)
                        halfmean[1, iD, c, st, r0:r1] = uu[:, n // 2:].mean(1)
                del pts
    ns.append(n)
tag = f'single_N{N}_s{seed}_dt{dtfacs[0]}' if mode == 'single' else f'coupled_N{N}_s{seed}'
extra = {}
if len(sys.argv) > 5 and sys.argv[5] == 'diag':   # post-hoc diagnostic: well switches and gamma+/- decoupling
    sg = np.sign(X[0])                             # (7, N, nrec+1), records every 0.25
    extra = dict(switches=(np.diff(sg[0], axis=1) != 0).sum(1),
                 decoupled=(sg[5] != sg[6]).mean(1),           # fraction of records with x(g+) and x(g-) in different wells
                 decoupled_e0=(sg[1] != sg[2]).mean(1), decoupled_a=(sg[3] != sg[4]).mean(1))
    tag += '_diag'
if HALF:
    extra = dict(halfmean=halfmean); tag += '_half'
np.savez(OUT + f'spread_{tag}.npz', runmean=runmean, n=np.array(ns), dtfacs=np.array(dtfacs), **extra,
         Ia1=np.load(OUT + 'scores_g10_D1.0_N481.npz')['I'], Ia2=np.load(OUT + 'scores_g10_D2.0_N481.npz')['I'],
         xmax=np.abs(X).max(axis=(1, 2, 3)))
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20
print(f'{tag}: sim {tsim:.0f}s total {time.time()-t0:.0f}s, |x| max {np.abs(X).max(axis=(1,2,3))}, '
      f'peak RSS {rss:.0f} MB', flush=True)
