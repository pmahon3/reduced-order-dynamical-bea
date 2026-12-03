# K4a: supports {01,10} on AB, BC, CA inside {0,1}^3. K4b: eps* LP for laws uniform on {01,10}.
import itertools
import numpy as np
from scipy.optimize import linprog
pts = list(itertools.product((0, 1), repeat=3))
ctx = {"AB": (0, 1), "BC": (1, 2), "CA": (2, 0)}
supp = {(0, 1), (1, 0)}
A = {k: {p for p in pts if (p[i], p[j]) in supp} for k, (i, j) in ctx.items()}
print("sizes", {k: len(v) for k, v in A.items()})
for a, b in itertools.combinations(A, 2): print("meet", a, b, sorted(A[a] & A[b]))
print("triple meet", A["AB"] & A["BC"] & A["CA"])
# no-disturbance: each shared variable's image from both records
for v in range(3):
    imgs = [{s[[i, j].index(v)] for s in supp} for k, (i, j) in ctx.items() if v in (i, j)]
    print("var", v, "images", imgs, "equal", imgs[0] == imgs[1])
# K4b: variables q(8), u(3 contexts x 4 cells), eps. minimise eps.
loc = list(itertools.product((0, 1), repeat=2))
P = {s: (0.5 if s in supp else 0.0) for s in loc}
nq, nu = 8, 12; N = nq + nu + 1
c = np.zeros(N); c[-1] = 1
Aub, bub = [], []
for kk, (k, (i, j)) in enumerate(ctx.items()):
    for ss, s in enumerate(loc):
        row = np.zeros(N)
        for qi, p in enumerate(pts):
            if (p[i], p[j]) == s: row[qi] = 1
        u = nq + 4 * kk + ss
        r1 = row.copy(); r1[u] = -1; Aub.append(r1); bub.append(P[s])      # Q-P <= u
        r2 = -row.copy(); r2[u] = -1; Aub.append(r2); bub.append(-P[s])   # P-Q <= u
    r = np.zeros(N); r[nq + 4 * kk: nq + 4 * kk + 4] = 0.5; r[-1] = -1; Aub.append(r); bub.append(0)
Aeq = [np.r_[np.ones(nq), np.zeros(nu + 1)]]; beq = [1]
res = linprog(c, A_ub=np.array(Aub), b_ub=bub, A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * N, method="highs")
print("eps* =", res.fun, " |eps* - 1/3| =", abs(res.fun - 1 / 3))
