# K5: uniform on {0,1}^3 vs uniform on even parity: pair marginals.
import itertools
from collections import Counter
pts = list(itertools.product((0, 1), repeat=3))
U = {p: 1 / 8 for p in pts}
E = {p: (1 / 4 if sum(p) % 2 == 0 else 0) for p in pts}
for (i, j) in [(0, 1), (1, 2), (2, 0)]:
    mu = Counter(); me = Counter()
    for p in pts: mu[(p[i], p[j])] += U[p]; me[(p[i], p[j])] += E[p]
    print((i, j), dict(mu) == dict(me), dict(me))
print("laws differ:", U != E)
