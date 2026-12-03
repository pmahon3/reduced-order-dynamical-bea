"""Route (b): the full two-dimensional Example A, simulated finely, sampled at Delta.
    dx = (e0 x - b x z) dt + s dW,   dz = -g (z - a x^2) dt,   e0 = a = b = 1, s = 0.45.
Seven parameter settings driven by the same noise (common random numbers): nominal, e0 +-, a +- (so ab +-), g +-.
Estimating function U = route (a)'s effective score (e0, ab, g) at the nominal theta, from the saved grid
(linear interpolation). Godambe information per unit time G = H^T V^-1 H / Delta, with
H_aj = d/dtheta_j E[U_a] (central differences) and V the long-run covariance of U per transition (run sums).
x is integrated by Euler-Maruyama, z exactly over each step with x frozen (as in blocks_reversal/exampleA_continuous.py).
Usage: route_b.py g N T dtfac seed Deltas(comma) [gridN]
"""
import sys, time, numpy as np
from scipy.interpolate import RegularGridInterpolator

OUT = '/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/'
S = 0.45
g0 = float(sys.argv[1]); N = int(sys.argv[2]); T = float(sys.argv[3]); dtfac = float(sys.argv[4])
seed = int(sys.argv[5]); Deltas = [float(v) for v in sys.argv[6].split(',')]
gridN = int(sys.argv[7]) if len(sys.argv) > 7 else 481
rel = np.array([0.02, 0.02, 0.05])           # relative steps in e0, ab, g
th0 = np.array([1.0, 1.0, g0])
# settings: 0 nominal, 1/2 e0 +-, 3/4 a +-, 5/6 g +-
TH = np.tile(th0, (7, 1))
for j in range(3):
    TH[1 + 2 * j, j] *= 1 + rel[j]; TH[2 + 2 * j, j] *= 1 - rel[j]
e0 = TH[:, 0:1]; a = TH[:, 1:2]; g = TH[:, 2:3]; b = 1.0

dt = dtfac / g0
rec = 0.25
spr = int(round(rec / dt)); assert abs(spr * dt - rec) < 1e-9
nrec = int(round(T / rec)); nburn = int(round(5.0 / dt))
rng = np.random.default_rng(seed)
# start from the effective stationary law (route a grid), z on the slow manifold
d0 = np.load(OUT + f'scores_g{int(g0)}_D{Deltas[0]}_N{gridN}.npz')
xg, pig = d0['x'], d0['pi']
pig = np.clip(pig, 0, None)
x0 = rng.choice(xg, size=N, p=pig / pig.sum()) + (xg[1] - xg[0]) * (rng.random(N) - 0.5)
x = np.tile(x0, (7, 1)); z = a * x ** 2
E = np.exp(-g * dt); sq = S * np.sqrt(dt)
X = np.empty((7, N, nrec + 1))
t0 = time.time()
k = 0
for step in range(nburn + nrec * spr):
    if step >= nburn and (step - nburn) % spr == 0:
        X[:, :, k] = x; k += 1
    f = e0 * x - b * x * z
    ax2 = a * x * x
    z = ax2 + (z - ax2) * E
    x = x + f * dt + sq * rng.standard_normal(N)
X[:, :, k] = x
print(f'gamma={g0} N={N} T={T} dt={dt:.2e} sim {time.time()-t0:.0f}s; |x| max {np.abs(X).max():.2f}', flush=True)

for Delta in Deltas:
    d = np.load(OUT + f'scores_g{int(g0)}_D{Delta}_N{gridN}.npz')
    xg, sc, Ia = d['x'], d['sc'], d['I']
    stride = int(round(Delta / rec))
    Xs = np.clip(X[:, :, ::stride], xg[0], xg[-1])
    n = Xs.shape[2] - 1
    runmean = np.empty((3, 7, N)); U0 = np.empty((3, N, n))
    interp = [RegularGridInterpolator((xg, xg), sc[c], method='linear') for c in range(3)]
    for st in range(7):
        pts = np.stack([Xs[st, :, :-1].ravel(), Xs[st, :, 1:].ravel()], -1)
        for c in range(3):
            u = interp[c](pts).reshape(N, n)
            runmean[c, st] = u.mean(1)
            if st == 0:
                U0[c] = u
        del pts
    def godambe(idx):
        rm = runmean[:, :, idx]
        H = np.empty((3, 3))
        for j in range(3):
            H[:, j] = (rm[:, 1 + 2 * j].mean(1) - rm[:, 2 + 2 * j].mean(1)) / (2 * rel[j] * th0[j])
        sums = U0[:, idx, :].sum(2)                  # (3, runs)
        V = np.cov(sums) / n
        G = H.T @ np.linalg.solve(V, H) / Delta
        return G, H / Delta, V / Delta, rm[:, 0].mean(1)
    G, H, V, m0 = godambe(np.arange(N))
    # delete-group jackknife, 20 groups
    ng = 20; grp = np.array_split(np.arange(N), ng); jk = []
    for gi in range(ng):
        keep = np.concatenate([grp[j] for j in range(ng) if j != gi])
        Gj, Hj, Vj, _ = godambe(keep)
        jk.append((Gj[2, 2], 1 / np.linalg.inv(Gj)[2, 2], Hj[2, 2], Vj[2, 2]))
    jk = np.array(jk); se = np.sqrt((ng - 1) / ng * ((jk - jk.mean(0)) ** 2).sum(0))
    eff = 1 / np.linalg.inv(G)[2, 2]
    bc = ng * np.array([G[2, 2], eff]) - (ng - 1) * jk[:, :2].mean(0)   # jackknife bias-corrected J_gg, efficient
    ia, iae = Ia[2, 2], 1 / np.linalg.inv(Ia)[2, 2]
    u = U0[2] - U0[2].mean()
    ac = [(u[:, :-l] * u[:, l:]).mean() / (u * u).mean() for l in (1, 2, 3)]
    print(f' Delta={Delta}: transitions {N*n}')
    print(f'   J_gg  {G[2,2]:.4e} +- {se[0]:.1e}   route (a) {ia:.4e}   ratio {G[2,2]/ia:.3f}')
    print(f'   eff   {eff:.4e} +- {se[1]:.1e}   route (a) {iae:.4e}   ratio {eff/iae:.3f}   share {eff/G[2,2]:.3f}')
    print(f'   jackknife bias-corrected: J_gg {bc[0]:.4e} (ratio {bc[0]/ia:.3f})   eff {bc[1]:.4e} (ratio {bc[1]/iae:.3f})')
    print(f'   H_gg  {H[2,2]:.4e} +- {se[2]:.1e}   V_gg {V[2,2]:.4e} +- {se[3]:.1e}  (both = route (a) if adequate)')
    print(f'   Ia diag {np.diag(Ia)}')
    print(f'   H/Ia diag {np.diag(H)/np.diag(Ia)}  V/Ia diag {np.diag(V)/np.diag(Ia)}')
    print(f'   mean U at nominal (per transition) {m0}, its se {U0.mean(2).std(1)/np.sqrt(N)}')
    print(f'   autocorrelation of U_g at lags 1,2,3: {np.round(ac,4)}', flush=True)
    np.savez(OUT + f'route_b_g{int(g0)}_D{Delta}_N{N}_T{int(T)}_dt{dtfac}_s{seed}.npz', G=G, H=H, V=V, se=se, Ia=Ia)
