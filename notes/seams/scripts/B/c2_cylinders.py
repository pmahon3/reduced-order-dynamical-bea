"""C2: minimal non-faces of convex cylinders admit transversal circuits (B2d); h(W) attained by slabs."""
import itertools, numpy as np
from scipy.optimize import linprog
from scipy.linalg import null_space, orth

rng = np.random.default_rng(2)

def has_transversal_circuit(Bs, tries=4):
    """Bs: list of (m_k x d) row-space bases. Generic element of {(c_k): sum B_k^T c_k = 0}."""
    n = len(Bs)
    if n == 1:
        return False
    M = np.hstack([B.T for B in Bs])  # d x sum m_k
    Z = null_space(M)
    if Z.shape[1] == 0:
        return False
    sizes = np.cumsum([0] + [B.shape[0] for B in Bs])
    for _ in range(tries):
        z = Z @ rng.normal(size=Z.shape[1])
        V = [Bs[k].T @ z[sizes[k]:sizes[k + 1]] for k in range(n)]
        nz = all(np.linalg.norm(v) > 1e-8 for v in V)
        if nz and np.linalg.matrix_rank(np.array(V), tol=1e-8) == n - 1:
            return True, V
    return False

def h_of(Bs):
    K = len(Bs); best = 1; witness = None
    for n in range(2, K + 1):
        for S in itertools.combinations(range(K), n):
            r = has_transversal_circuit([Bs[k] for k in S])
            if r:
                if n > best:
                    best, witness = n, (S, r[1])
    return best, witness

def lp_rows(rhos, Qs, zs, ss, S):
    """Box constraints |Q_k (rho_k x - z_k)| <= r s_k  ->  rows in (x, r)."""
    A = []; b = []
    for k in S:
        G = Qs[k] @ rhos[k]; g = Qs[k] @ zs[k]
        for j in range(G.shape[0]):
            A.append(np.concatenate([G[j], [-ss[k][j]]])); b.append(g[j])
            A.append(np.concatenate([-G[j], [-ss[k][j]]])); b.append(-g[j])
    return np.array(A), np.array(b)

def feasible(rhos, Qs, zs, ss, S, r):
    A, b = lp_rows(rhos, Qs, zs, ss, S)
    d = rhos[0].shape[1]
    # fix last variable to r
    b2 = b - A[:, -1] * r
    res = linprog(np.zeros(d), A_ub=A[:, :-1], b_ub=b2, bounds=[(None, None)] * d, method="highs")
    return res.status == 0

def critical(rhos, Qs, zs, ss, S):
    A, b = lp_rows(rhos, Qs, zs, ss, S)
    d = rhos[0].shape[1]
    c = np.zeros(d + 1); c[-1] = 1
    res = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * d + [(0, None)], method="highs")
    return res.fun

def rand_rot(m):
    q, _ = np.linalg.qr(rng.normal(size=(m, m)))
    return q

stats = dict(configs=0, mnf=0, mnf_no_circuit=0, mnf_too_big=0, slab_realised=0, slab_failed=0)
size_vs_h = {}
for trial in range(250):
    d = int(rng.integers(2, 5)); K = int(rng.integers(3, 7))
    # row spaces: mix random and repeated ones to make structured arrangements
    pool = []
    rhos = []
    for k in range(K):
        if pool and rng.random() < 0.35:
            rho = pool[int(rng.integers(len(pool)))]
        else:
            m = int(rng.integers(1, d + 1))
            if rng.random() < 0.3:  # coordinate-aligned
                idx = rng.choice(d, size=m, replace=False)
                rho = np.eye(d)[idx]
            else:
                rho = rng.normal(size=(m, d))
            pool.append(rho)
        rhos.append(rho)
    Bs = [orth(r.T).T for r in rhos]
    h, wit = h_of(Bs)
    stats["configs"] += 1
    # random box bases, scaled just below critical size
    for rep in range(3):
        Qs = [rand_rot(r.shape[0]) for r in rhos]
        zs = [rng.normal(0, 1, r.shape[0]) for r in rhos]
        ss = [rng.uniform(0.3, 1.5, r.shape[0]) for r in rhos]
        rc = critical(rhos, Qs, zs, ss, range(K))
        if rc < 1e-6:
            continue
        r = rc * (1 - rng.uniform(0.001, 0.3))
        face = {}
        for n in range(1, K + 1):
            for S in itertools.combinations(range(K), n):
                face[S] = feasible(rhos, Qs, zs, ss, S, r)
        for S, f in face.items():
            if not f and len(S) > 1 and all(face[T] for T in itertools.combinations(S, len(S) - 1)):
                stats["mnf"] += 1
                key = (len(S), h)
                size_vs_h[key] = size_vs_h.get(key, 0) + 1
                if not has_transversal_circuit([Bs[k] for k in S]):
                    stats["mnf_no_circuit"] += 1
                    print("NO CIRCUIT", d, [b.shape for b in Bs], S)
                if len(S) > h:
                    stats["mnf_too_big"] += 1
    # slab realisation of h(W)
    if wit is not None:
        S, V = wit
        V = np.array(V)
        # data violating the circuit: y_k = 0 except one, U small
        lam = null_space(V.T)[:, 0]
        y = np.zeros(len(S)); y[0] = 1.0 / lam[0]
        U = np.full(len(S), 0.1 / (np.abs(lam).sum() / abs(lam[0])) * 0.5 / abs(lam[0]) if False else 0.0)
        # choose U so that sum|lam_k|U_k < |lam.y| = 1
        U = np.full(len(S), 0.5 / np.abs(lam).sum())
        def marg(T):
            T = list(T); N = V[T]; dd = N.shape[1]
            c = np.zeros(dd + 1); c[-1] = 1
            A = np.vstack([np.hstack([N, -np.ones((len(T), 1))]), np.hstack([-N, -np.ones((len(T), 1))])])
            b = np.concatenate([y[T] + U[T], -y[T] + U[T]])
            return linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * (dd + 1), method="highs").fun
        full = marg(range(len(S)))
        subs = [marg(T) for T in itertools.combinations(range(len(S)), len(S) - 1)]
        if full > 1e-9 and all(s <= 1e-9 for s in subs):
            stats["slab_realised"] += 1
        else:
            stats["slab_failed"] += 1
print(stats)
print("(size of minimal non-face, h(W)) counts:", dict(sorted(size_vs_h.items())))
