"""Godambe estimator of ../route_b.py, recomputed from per-run summaries. Exec'd by the analysis scripts
(python -I does not put this directory on sys.path)."""
import numpy as np

rel = np.array([0.02, 0.02, 0.05]); th0 = np.array([1.0, 1.0, 10.0])


def godambe(rm, n, Delta):
    """rm: (3 comps, 7 settings, runs) run means. Returns J (per unit time), H, V as route_b.godambe."""
    H = np.empty((3, 3))
    for j in range(3):
        H[:, j] = (rm[:, 1 + 2 * j].mean(1) - rm[:, 2 + 2 * j].mean(1)) / (2 * rel[j] * th0[j])
    sums = rm[:, 0] * n
    V = np.cov(sums) / n
    G = H.T @ np.linalg.solve(V, H) / Delta
    return G, H / Delta, V / Delta


def ratios(rm, n, Delta, Ia):
    """R_E, R_S, H_gg/Ia_gg, V_gg/Ia_gg."""
    G, H, V = godambe(rm, n, Delta)
    ia, iae = Ia[2, 2], 1 / np.linalg.inv(Ia)[2, 2]
    return np.array([G[2, 2] / ia, (1 / np.linalg.inv(G)[2, 2]) / iae, H[2, 2] / ia, V[2, 2] / ia])


def jackknife(rm, n, Delta, Ia, ng=20):
    """route_b's 20-group delete-group jackknife: (estimate, se, bias-corrected) for the 4 ratios."""
    N = rm.shape[2]
    full = ratios(rm, n, Delta, Ia)
    grp = np.array_split(np.arange(N), ng)
    jk = np.array([ratios(rm[:, :, np.concatenate([grp[j] for j in range(ng) if j != gi])], n, Delta, Ia)
                   for gi in range(ng)])
    se = np.sqrt((ng - 1) / ng * ((jk - jk.mean(0)) ** 2).sum(0))
    bc = ng * full - (ng - 1) * jk.mean(0)
    return full, se, bc
