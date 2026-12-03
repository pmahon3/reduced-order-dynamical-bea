"""Where in frequency the continuous-record information about log g sits (Whittle integrand)."""
import numpy as np
from scipy.integrate import quad
import whittle as W
for BB in [0.0, 1.0]:
    print(f'B={BB}: fraction of L(lg,lg) and of Lperp_K1 in bands of omega/gamma')
    for gm in [40, 320]:
        L = np.log(gm)
        I = W.info(gm, BB=BB)
        beta = I[0, 1] / I[0, 0]
        def r2(x):
            d = W.dfun(x, 1.0, L, 1.0, BB, 1.0); return (d[1] - beta * d[0]) ** 2
        def l2(x):
            d = W.dfun(x, 1.0, L, 1.0, BB, 1.0); return d[1] ** 2
        edges = [0, 3.0, 0.1 * gm, gm, 10 * gm, np.inf]
        for name, f in [('L', l2), ('Lperp', r2)]:
            parts = []
            for a, b in zip(edges[:-1], edges[1:]):
                sub = [a] + [p for p in [1, 10, 100, 1000, 1e4] if a < p < b] + [b]
                parts.append(sum(quad(f, s, t, limit=400, epsrel=1e-10)[0] for s, t in zip(sub[:-1], sub[1:])))
            parts = np.array(parts); tot = parts.sum()
            print(f'  gamma={gm:4d} {name:6s} total/2pi={tot/2/np.pi:.4e}  w<3: {parts[0]/tot:.3f}  3..g/10: {parts[1]/tot:.3f}  g/10..g: {parts[2]/tot:.3f}  g..10g: {parts[3]/tot:.3f}  >10g: {parts[4]/tot:.3f}')
