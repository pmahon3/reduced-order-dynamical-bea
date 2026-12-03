"""Check R2-6: Var(g)(1 - rho_max(Y1, Y2)) <= r1 + r2 for two noisy records of two reductions.
Y_k = N_k(rho_k(theta)), N_k symmetric channel on the blocks of rho_k (keep w.p. 1-eps, else uniform on the others)."""
import numpy as np

rng = np.random.default_rng(66)


def channel(m, eps):
    if m == 1:
        return np.ones((1, 1))
    C = np.full((m, m), eps / (m - 1)); np.fill_diagonal(C, 1 - eps); return C


worst = -np.inf; rows = []
for it in range(300):
    nT = rng.integers(4, 9)
    pi = rng.dirichlet(np.ones(nT)); g = rng.normal(size=nT)
    eps = rng.uniform(0.01, 0.49)
    rho = [rng.integers(0, rng.integers(2, 5), nT) for _ in range(2)]
    K = []
    for r in rho:
        m = r.max() + 1
        K.append(channel(m, eps)[r])                       # (nT, m): law of Y_k given theta
    joint = np.einsum("t,ti,tj->ij", pi, K[0], K[1])       # law of (Y1, Y2)
    p1, p2 = joint.sum(1), joint.sum(0)
    keep1, keep2 = p1 > 1e-15, p2 > 1e-15
    Q = joint[np.ix_(keep1, keep2)] / np.sqrt(np.outer(p1[keep1], p2[keep2]))
    sv = np.linalg.svd(Q, compute_uv=False)
    rmax = sv[1] if len(sv) > 1 else 0.0
    varg = pi @ g ** 2 - (pi @ g) ** 2
    r = []
    for k in range(2):
        J = pi[:, None] * K[k]; py = J.sum(0); m1 = (J * g[:, None]).sum(0); m2 = (J * g[:, None] ** 2).sum(0)
        ok = py > 1e-15
        r.append(np.sum(m2[ok] - m1[ok] ** 2 / py[ok]))
    lhs, rhs = varg * (1 - rmax), r[0] + r[1]
    worst = max(worst, lhs - rhs); rows.append((lhs / rhs if rhs > 0 else 0, rmax, eps))
rows = np.array(rows)
print(f"300 cases: max (lhs - rhs) = {worst:.3e}  (defeat if > 1e-9)")
print(f"ratio lhs/rhs: median {np.median(rows[:, 0]):.3f}, max {rows[:, 0].max():.4f}; rho_max range "
      f"[{rows[:, 1].min():.3f}, {rows[:, 1].max():.3f}]")
# the zero-noise singularity: one fixed case, eps -> 0, with a nontrivial meet
pi = np.ones(6) / 6; g = np.arange(6.0)
r1 = np.array([0, 0, 1, 1, 2, 2]); r2 = np.array([0, 1, 1, 2, 2, 0])   # meet: one class (zigzag); and a split one
r2b = np.array([0, 0, 1, 1, 1, 1])                                       # meet of r1, r2b: {0,1} | {2,3,4,5}
for name, rb in [("zigzag (trivial meet)", r2), ("meet {01|2345}", r2b)]:
    out = []
    for eps in [0.3, 0.1, 0.03, 0.01, 0.001]:
        K = [channel(r.max() + 1, eps)[r] for r in (r1, rb)]
        joint = np.einsum("t,ti,tj->ij", pi, K[0], K[1]); p1, p2 = joint.sum(1), joint.sum(0)
        sv = np.linalg.svd(joint / np.sqrt(np.outer(p1, p2)), compute_uv=False)
        out.append(f"eps={eps}: rho_max={sv[1]:.4f}")
    print(f" {name}: " + "; ".join(out))
