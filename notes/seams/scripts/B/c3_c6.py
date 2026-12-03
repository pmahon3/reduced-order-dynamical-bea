"""C3 polynomial records on R realise any complex; B1b range example.
C4 polynomial-graph bands in the plane.  C5 permutability lemma.  C6 marginal problem as an instance."""
import itertools, numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(4)

# ---------- B1b ----------
def admitted_intervals(coeffs_fn, U, lo=-10, hi=10, n=200001):
    th = np.linspace(lo, hi, n); v = np.abs(coeffs_fn(th)) <= U
    return th, v
th = np.linspace(-3, 6, 900001)
A1 = np.abs(th - 1) <= 1; A2 = np.abs(th - 2) <= 1; A3 = np.abs(np.abs(th - 1.5) - 1) <= 0.1
print("B1b pairs:", (A1 & A2).any(), (A1 & A3).any(), (A2 & A3).any(), "triple:", (A1 & A2 & A3).any())

# ---------- C3 ----------
def random_complex(K):
    # random facets, then drop non-maximal ones; every vertex covered
    while True:
        m = int(rng.integers(1, 6))
        F = [frozenset(np.flatnonzero(rng.random(K) < 0.5)) for _ in range(m)]
        F = [f for f in F if f]
        F = [f for f in F if not any(f < g for g in F)]
        F = list(set(F))
        if F and set().union(*F) == set(range(K)):
            return F

def intervals_of_poly(roots, U):
    """{theta : |prod(theta - t)| <= U} as sorted list of intervals, via roots of p -+ U."""
    p = np.poly(roots)
    pts = []
    for s in (+1, -1):
        q = p.copy(); q[-1] -= s * U
        r = np.roots(q); pts += [x.real for x in r if abs(x.imag) < 1e-9]
    pts = sorted(pts)
    # test midpoints
    ivs = []
    for a, b in zip(pts[:-1], pts[1:]):
        if abs(np.polyval(p, (a + b) / 2)) <= U:
            ivs.append((a, b))
    return ivs

def ivs_intersect(L1, L2):
    out = []
    for a, b in L1:
        for c, d in L2:
            lo, hi = max(a, c), min(b, d)
            if lo <= hi: out.append((lo, hi))
    return out

bad = 0; tested = 0
for trial in range(300):
    K = int(rng.integers(2, 7)); F = random_complex(K)
    t = np.sort(rng.choice(np.arange(-20, 21), size=len(F), replace=False)).astype(float)
    U = 1e-3
    A = []
    for k in range(K):
        A.append(intervals_of_poly([t[j] for j, f in enumerate(F) if k in f], U))
    for n in range(1, K + 1):
        for S in itertools.combinations(range(K), n):
            I = A[S[0]]
            for k in S[1:]: I = ivs_intersect(I, A[k])
            nerve_face = bool(I); target = any(set(S) <= f for f in F)
            tested += 1; bad += nerve_face != target
print(f"C3: subsets tested {tested}, nerve != target: {bad}")

# ---------- C4 ----------
def interp_poly(pts):
    x = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts])
    return np.polyfit(x, y, len(pts) - 1)
for n in range(3, 8):
    worst_sub, full_min = 0.0, np.inf
    for rep in range(20):
        a = np.sort(rng.uniform(-1, 1, n)); b = rng.uniform(-1, 1, n)
        q = list(zip(a, b))
        P = [interp_poly([q[j] for j in range(n) if j != k]) for k in range(n)]
        grid = np.linspace(-3, 3, 600001)
        vals = np.array([np.polyval(p, grid) for p in P])
        spread_full = (vals.max(0) - vals.min(0)).min()
        full_min = min(full_min, spread_full)
        for j in range(n):
            sub = [k for k in range(n) if k != j]
            # spread at a_j itself is exactly 0 up to rounding
            v = np.array([np.polyval(P[k], a[j]) for k in sub])
            worst_sub = max(worst_sub, v.max() - v.min())
        # outside [-3,3] the spread grows (degree >= 1 differences), checked by the endpoints:
        assert (vals.max(0) - vals.min(0))[[0, -1]].min() >= spread_full - 1e-12
    print(f"C4 n={n}: max over (n-1)-subsets of spread at their common point {worst_sub:.1e}; "
          f"min over 20 draws of the full family's least spread {full_min:.3e}")

# ---------- C5 ----------
def partitions(s):
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i+1:]
        yield [[first]] + p
def rel(P, n):
    R = np.zeros((n, n), bool)
    for blk in P:
        for i in blk:
            for j in blk: R[i, j] = True
    return R
for n in (4, 5):
    Ps = list(partitions(list(range(n))))
    mismatch = 0; pairs = 0; perm_count = 0
    for P1, P2 in itertools.product(Ps, Ps):
        R1, R2 = rel(P1, n), rel(P2, n)
        C12 = (R1.astype(int) @ R2.astype(int)) > 0; C21 = (R2.astype(int) @ R1.astype(int)) > 0
        permute = np.array_equal(C12, C21)
        # meet classes: transitive closure of R1 | R2
        M = R1 | R2
        for _ in range(n): M = (M.astype(int) @ M.astype(int)) > 0
        cls = [frozenset(np.flatnonzero(M[i])) for i in range(n)]
        ok = True
        for s1 in itertools.product([0, 1], repeat=len(P1)):
            A1 = set().union(*[set(b) for b, s in zip(P1, s1) if s]) if any(s1) else set()
            if not A1: continue
            for s2 in itertools.product([0, 1], repeat=len(P2)):
                A2 = set().union(*[set(b) for b, s in zip(P2, s2) if s]) if any(s2) else set()
                if not A2: continue
                meet = bool(A1 & A2)
                common = any(cls[i] & A2 for i in A1)
                if meet != common: ok = False; break
            if not ok: break
        pairs += 1; perm_count += permute; mismatch += (permute != ok)
    print(f"C5 n={n}: partition pairs {pairs}, permuting {perm_count}, (a)!=(b): {mismatch}")

# ---------- C6 ----------
cells = list(itertools.product([0, 1], repeat=3))
def marg_matrix(i, j):
    M = np.zeros((4, 8))
    for c, x in enumerate(cells): M[2 * x[i] + x[j], c] = 1
    return M
views = {(0, 1): np.array([.5, 0, 0, .5]), (1, 2): np.array([.5, 0, 0, .5]), (0, 2): np.array([0, .5, .5, 0])}
def feas(keys, positive):
    A = np.vstack([marg_matrix(*k) for k in keys]); b = np.concatenate([views[k] for k in keys])
    if positive:
        r = linprog(np.zeros(8), A_eq=A, b_eq=b, bounds=[(0, None)] * 8, method="highs")
        return r.status == 0
    x, *_ = np.linalg.lstsq(A, b, rcond=None)
    return np.linalg.norm(A @ x - b) < 1e-10
for keys in [((0, 1), (1, 2)), ((0, 1), (0, 2)), ((1, 2), (0, 2)), ((0, 1), (1, 2), (0, 2))]:
    print("C6", keys, "in simplex:", feas(keys, True), " signed:", feas(keys, False))
