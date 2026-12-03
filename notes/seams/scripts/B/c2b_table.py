"""C2b: h(W) for small arrangements in d = 2, 3, plus discrimination of the circuit test
(minimal non-faces only on subsets that have a transversal circuit, while many subsets lack one)."""
import itertools, numpy as np
from scipy.linalg import orth
import importlib.util, sys
spec = importlib.util.spec_from_file_location("c2", "c2_cylinders.py")
# reuse functions without running the main loop: copy minimal pieces instead
from scipy.linalg import null_space
from scipy.optimize import linprog
rng = np.random.default_rng(3)

def has_tc(Bs, tries=4):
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

def h_of(Bs):
    best = 1
    for n in range(2, len(Bs) + 1):
        for S in itertools.combinations(range(len(Bs)), n):
            if has_tc([Bs[k] for k in S]): best = max(best, n)
    return best

e = np.eye(3); e2 = np.eye(2)
L = lambda *v: orth(np.array(v, dtype=float).T).T
cases = {
 "d=2 strips, normals e1,e2 (one each)": [L([1,0]), L([0,1])],
 "d=2 strips, e1,e1,e2,e2 (boxes)": [L([1,0]), L([1,0]), L([0,1]), L([0,1])],
 "d=2 strips, 3 directions": [L([1,0]), L([0,1]), L([1,1])],
 "d=2 strips, 5 directions": [L([1,0]), L([0,1]), L([1,1]), L([1,-1]), L([1,2])],
 "d=2 discs x4 (W=R^2)": [e2]*4,
 "d=2 disc + strips e1,e2": [e2, L([1,0]), L([0,1])],
 "d=3 slabs (planes as fibres), e1,e2,e3 x2 (boxes)": [L([1,0,0]), L([0,1,0]), L([0,0,1])]*2,
 "d=3 slabs, 3 coplanar normals": [L([1,0,0]), L([0,1,0]), L([1,1,0])],
 "d=3 slabs, 4 normals in general position": [L([1,0,0]), L([0,1,0]), L([0,0,1]), L([1,1,1])],
 "d=3 lines as fibres, one plane x4": [L([1,0,0],[0,1,0])]*4,
 "d=3 lines as fibres, planes P,Q (one each)": [L([1,0,0],[0,1,0]), L([0,1,0],[0,0,1])],
 "d=3 lines as fibres, P,P,Q": [L([1,0,0],[0,1,0])]*2 + [L([0,1,0],[0,0,1])],
 "d=3 lines as fibres, P,P,Q,Q": [L([1,0,0],[0,1,0])]*2 + [L([0,1,0],[0,0,1])]*2,
 "d=3 lines as fibres, 4 generic planes": [orth(rng.normal(size=(3,2))).T for _ in range(4)],
 "d=3 lines as fibres, 3 generic planes": [orth(rng.normal(size=(3,2))).T for _ in range(3)],
 "d=3 mixed: plane P + lines e3,e3": [L([1,0,0],[0,1,0]), L([0,0,1]), L([0,0,1])],
 "d=3 graph: triangle of differences": [L([1,-1,0]), L([0,1,-1]), L([1,0,-1])],
 "d=4 graph: 4-cycle of differences": [L([1,-1,0,0]), L([0,1,-1,0]), L([0,0,1,-1]), L([-1,0,0,1])],
 "d=4 graph: 4-cycle + chord": [L([1,-1,0,0]), L([0,1,-1,0]), L([0,0,1,-1]), L([-1,0,0,1]), L([1,0,-1,0])],
}
for name, Bs in cases.items():
    print(f"{name:55s} h = {h_of(Bs)}")

# discrimination: how many subsets of size >= 2 lack a transversal circuit in random arrangements
tot = lack = 0
for t in range(200):
    d = int(rng.integers(2, 5)); K = int(rng.integers(3, 7))
    Bs = []
    for k in range(K):
        m = int(rng.integers(1, d + 1))
        if rng.random() < 0.5:
            Bs.append(np.eye(d)[rng.choice(d, size=m, replace=False)])
        else:
            Bs.append(orth(rng.normal(size=(d, m))).T)
    for n in range(2, K + 1):
        for S in itertools.combinations(range(K), n):
            tot += 1; lack += not has_tc([Bs[k] for k in S])
print(f"subsets tested {tot}, lacking a transversal circuit {lack} ({lack/tot:.0%})")
