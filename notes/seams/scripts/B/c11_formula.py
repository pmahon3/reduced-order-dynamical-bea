"""C11: does a dimension-count criterion decide transversal circuits?
Conjecture: S has a transversal circuit iff
 (i)  for every k in S and every T within S\\{k}: |T| <= f(T)   (Rado: S\\{k} has an independent transversal), and
 (ii) for every split S = T + T' (both nonempty): f(T) + f(T') > f(S),
where f(T) = dim sum_{k in T} W_k.  Defeat: any S where the generic test and the criterion disagree."""
import itertools, numpy as np
from scipy.linalg import null_space, orth
rng = np.random.default_rng(11)

def has_tc(Bs, tries=6):
    n = len(Bs)
    if n == 1: return False
    M = np.hstack([B.T for B in Bs]); Z = null_space(M)
    if Z.shape[1] == 0: return False
    sizes = np.cumsum([0] + [B.shape[0] for B in Bs])
    for _ in range(tries):
        z = Z @ rng.normal(size=Z.shape[1])
        V = [Bs[k].T @ z[sizes[k]:sizes[k+1]] for k in range(n)]
        if all(np.linalg.norm(v) > 1e-8 for v in V) and np.linalg.matrix_rank(np.array(V), tol=1e-8) == n - 1:
            return True
    return False

def f(Bs, T):
    return 0 if not T else np.linalg.matrix_rank(np.vstack([Bs[k] for k in T]), tol=1e-8)

def criterion(Bs):
    S = range(len(Bs)); n = len(Bs)
    if n < 2: return False
    for k in S:
        rest = [j for j in S if j != k]
        for r in range(1, len(rest) + 1):
            for T in itertools.combinations(rest, r):
                if len(T) > f(Bs, T): return False
    fS = f(Bs, list(S))
    for r in range(1, n):
        for T in itertools.combinations(S, r):
            Tp = [j for j in S if j not in T]
            if f(Bs, T) + f(Bs, Tp) <= fS: return False
    return True

def rand_subspace(d, kind):
    m = int(rng.integers(1, d + 1))
    if kind == 0: return np.eye(d)[rng.choice(d, size=m, replace=False)]
    if kind == 1: return orth(rng.normal(size=(d, m))).T
    # sparse integer spans, to make special positions common
    while True:
        G = rng.integers(-1, 2, size=(m, d)).astype(float)
        if np.linalg.matrix_rank(G) == m: return orth(G.T).T

tot = dis = yes = 0
for t in range(400):
    d = int(rng.integers(2, 5)); K = int(rng.integers(2, 6))
    pool = []
    Bs = []
    for k in range(K):
        if pool and rng.random() < 0.3: Bs.append(pool[int(rng.integers(len(pool)))])
        else:
            B = rand_subspace(d, int(rng.integers(0, 3))); pool.append(B); Bs.append(B)
    for n in range(2, K + 1):
        for S in itertools.combinations(range(K), n):
            sub = [Bs[k] for k in S]
            a, b = has_tc(sub), criterion(sub)
            tot += 1; yes += a; dis += a != b
            if a != b and dis <= 5:
                print("DISAGREE generic-test", a, "criterion", b, "dims", [B.shape[0] for B in sub], "d", d)
print(f"C11: subsets {tot}, with a transversal circuit {yes}, disagreements {dis}")
