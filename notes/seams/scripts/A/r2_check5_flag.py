import numpy as np
eps = 0.1
KG = np.linspace(-1, 1, 401)
for (cs, ks) in [(0.0, 0.3), (0.05, 0.3)]:
    y = (cs + eps*ks, cs**2); U = 0.03
    ug = np.linspace(-0.3, 0.3, 30001)
    for i in range(0, len(ug), 2000):
        u = ug[i:i+2000]
        fk = (u[:, None] + eps*KG[None, :] - y[0])**2 + (u[:, None]**2 - y[1])**2 - U**2
        s = np.sign(fk); nch = np.sum(s[:, 1:] != s[:, :-1], axis=1)
        for j in np.where(nch > 2)[0]:
            idx = np.where(s[j, 1:] != s[j, :-1])[0]
            print(cs, 'u=%.6f' % u[j], 'changes at k-index', idx, 'f there', fk[j, idx], fk[j, idx+1], 'zeros:', int(np.sum(fk[j] == 0)))
