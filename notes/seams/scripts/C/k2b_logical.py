# K2 follow-up: sizes of triangle designs with ND, Omega nonempty, some eval not onto (logical, not strong).
import itertools
from collections import Counter
def maps(n): return list(itertools.product((0, 1), repeat=n))
edges = [(0, 1), (1, 2), (2, 0)]
c = Counter(); ex = None
for sizes in itertools.product((1, 2, 3), repeat=3):
    edge_opts = [[(f, g) for f in maps(sizes[i]) for g in maps(sizes[j]) if set(f) == set(g)] for (i, j) in edges]
    for choice in itertools.product(*edge_opts):
        omega = [y for y in itertools.product(*[range(s) for s in sizes])
                 if all(f[y[i]] == g[y[j]] for (i, j), (f, g) in zip(edges, choice))]
        onto = all({w[k] for w in omega} == set(range(sizes[k])) for k in range(3))
        if omega and not onto:
            c[tuple(sorted(sizes))] += 1
            if ex is None or sum(sizes) < sum(ex[0]): ex = (sizes, choice, omega)
print(dict(c)); print("smallest example:", ex)
