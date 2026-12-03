# K2: span designs with 3 records, |Y_k| <= 3, binary shared quantities, path and triangle.
# No-disturbance per pair (each pair shares at most one quantity here, so per quantity = per overlap).
import itertools
from collections import Counter

def maps(n):  # all maps {0..n-1} -> {0,1}
    return list(itertools.product((0, 1), repeat=n))

def img(f): return frozenset(f)

def run(shape):
    edges = [(0, 1), (1, 2)] if shape == "path" else [(0, 1), (1, 2), (2, 0)]
    stats = Counter(); examples = []
    for sizes in itertools.product((1, 2, 3), repeat=3):
        # for each edge, list ND-valid map pairs (f on record i, g on record j) with equal images
        edge_opts = []
        for (i, j) in edges:
            opts = [(f, g) for f in maps(sizes[i]) for g in maps(sizes[j]) if img(f) == img(g)]
            edge_opts.append(opts)
        for choice in itertools.product(*edge_opts):
            stats["ND designs"] += 1
            omega = []
            for y in itertools.product(*[range(s) for s in sizes]):
                ok = True
                for (i, j), (f, g) in zip(edges, choice):
                    if f[y[i]] != g[y[j]]: ok = False; break
                if ok: omega.append(y)
            onto = all({w[k] for w in omega} == set(range(sizes[k])) for k in range(3))
            if not onto: stats["ND, some eval not onto"] += 1
            if not omega:
                stats["ND, Omega empty"] += 1
                examples.append((sizes, choice))
            elif not onto:
                stats["ND, Omega nonempty, some eval not onto"] += 1
    return stats, examples

for shape in ("path", "triangle"):
    stats, ex = run(shape)
    print(shape, dict(stats))
    if shape == "triangle":
        sizes_seen = Counter(tuple(sorted(s)) for s, _ in ex)
        print("  sizes of Omega-empty ND designs (sorted):", dict(sizes_seen))
        print("  any with some |Y_k|=1:", any(1 in s for s, _ in ex))
        allg2 = [(s, c) for s, c in ex if s == (2, 2, 2)]
        def is_bij(f): return len(set(f)) == len(f)
        bad = 0
        for s, c in allg2:
            if not all(is_bij(f) and is_bij(g) for f, g in c): bad += 1; continue
            # monodromy on Y_0: y0 -> y1 with f(y0)=g(y1) on edge (0,1), etc.
            def step(y, f, g): return [x for x in range(2) if g[x] == f[y]][0]
            fixed = [y0 for y0 in range(2) if step(step(step(y0, *c[0]), *c[1]), *c[2]) == y0]
            if fixed: bad += 1
        print("  all-2 Omega-empty ND designs:", len(allg2), " not bijective-twisted:", bad)
        smallest = min(sum(s) for s, _ in ex)
        print("  smallest total size:", smallest)
