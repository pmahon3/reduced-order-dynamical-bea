"""Follow-up to R2-2 (not pre-registered as a separate check; it diagnoses the (b)/(c) flags).
For each flagged pair: search kappa2 finely (201 x 201 grid, then Nelder-Mead from the best points) for a
positive garbling violation; if found, run the witness construction there."""
import sys, pickle
import numpy as np
from scipy.optimize import minimize
from r2lib import minimax_lp, mixed, garbling_violation, separating_loss, G_lambda

gidx = np.array([0, 0, 1, 1]); nG = 2
for fn in sys.argv[1:]:
    flagged = pickle.load(open(fn, "rb"))
    print(fn, len(flagged), "flagged")
    seen = []
    for tag, kind, P1, P2 in flagged:
        if any(np.allclose(P1, a) and np.allclose(P2, b) for a, b in seen):
            print(f"  [{tag}] same pair as above"); continue
        seen.append((P1, P2))
        f = lambda w: garbling_violation(mixed(P2, gidx, np.array([w[0], 1 - w[0], w[1], 1 - w[1]]), nG), P1, gidx, nG)
        g = np.linspace(0, 1, 201)
        best = (0.0, None)
        for a in g[::4]:
            for b in g[::4]:
                v = f((a, b))
                if v > best[0]:
                    best = (v, (a, b))
        # sep value is a smooth-ish margin; use it to locate the worst kappa2 when the violation is 0 on the grid
        h = lambda w: -separating_loss(mixed(P2, gidx, np.array([w[0], 1 - w[0], w[1], 1 - w[1]]), nG),
                                       P1, gidx, nG)[0]
        cands = [(h((a, b)), (a, b)) for a in g[::10] for b in g[::10]]
        cands.sort()
        bestsep = (-cands[0][0], cands[0][1])
        for _, w0 in cands[:5]:
            r = minimize(lambda w: h(np.clip(w, 0, 1)), w0, method="Nelder-Mead",
                         options=dict(xatol=1e-10, fatol=1e-14, maxiter=4000))
            w = np.clip(r.x, 0, 1)
            if -h(w) > bestsep[0]:
                bestsep = (-h(w), tuple(w))
        if best[1] is not None and -h(best[1]) > bestsep[0]:
            bestsep = (-h(best[1]), tuple(best[1]))
        w = bestsep[1]
        kap = np.array([w[0], 1 - w[0], w[1], 1 - w[1]])
        viol = f(w)
        print(f"  [{tag}] {kind}: coarse-grid max violation {best[0]:.2e}; best separation value {bestsep[0]:.3e} "
              f"at kappa2 = ({w[0]:.6f}, {w[1]:.6f}), violation there {viol:.2e}")
        if bestsep[0] > 1e-9:
            D2 = mixed(P2, gidx, kap, nG)
            sep, ell = separating_loss(D2, P1, gidx, nG)
            G = lambda P, l0: G_lambda(P, gidx, ell, np.array([l0, 1 - l0]))
            d = 1e-6
            slope = 0.5 * ((G(P1, .5) - G(P1, .5 - d)) / d + (G(P1, .5 + d) - G(P1, .5)) / d)
            found = None
            for eta in [-slope] + list(np.linspace(-2, 2, 401)):
                L = ell + np.array([[eta], [0.0]])
                v1, v2 = minimax_lp(P1, gidx, L)[0], minimax_lp(P2, gidx, L)[0]
                if v2 > v1 + 1e-12:
                    found = (eta, v1, v2); break
            print(f"      witness: {'none' if found is None else f'eta={found[0]:.4f} V1={found[1]:.9f} V2={found[2]:.9f} diff={found[2]-found[1]:.2e}'}")
