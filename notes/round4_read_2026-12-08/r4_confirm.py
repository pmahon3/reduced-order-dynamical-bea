"""Round 4 confirmation pass, 2026-12-08: light checks of the fixed displays (A2 row 2, A3, the third row of the
section 4.2 display and the claim-level uses of "only shifts the reduced coefficients").
Run: perl -e 'alarm shift; exec @ARGV' 120 python3 r4_confirm.py
Nothing here is a proof; each block prints what was computed.
"""
import numpy as np

rng = np.random.default_rng(2026120816)
TOL = 1e-9


def kappa_sq(Dg, M):
    """sup{|Dg v|^2 : v^T M v <= 1}, Dg of shape (q, n), M positive semidefinite; inf if Dg has a part in ker M."""
    Dg = np.atleast_2d(Dg)
    w, Q = np.linalg.eigh(M)
    tol = 1e-10 * max(w.max(), 1.0)
    c = Dg @ Q
    if np.any(np.abs(c[:, w <= tol]) > 1e-8):
        return np.inf
    keep = w > tol
    G = (c[:, keep] / w[keep]) @ c[:, keep].T
    return float(np.linalg.eigvalsh(G).max())


print("=== A2 row 2: g = rho (vector valued) where ker J is strictly larger than ker Drho ===")
Drho = np.array([[1.0, 0, 0], [0, 1.0, 0]])
for name, Dphi in (("phi' = c1 (Dphi' not injective)", np.array([[1.0, 0.0]])),
                   ("phi' = (c1, c2) (Dphi' injective)", np.eye(2))):
    J = Dphi @ Drho
    print(f"   {name}: kappa_rho^2 = {kappa_sq(Drho, J.T @ J)}")

print("=== A3: kappa^(j+1) <= kappa^(j) for the summed form, j < K ===")
viol = 0
for _ in range(2000):
    n, K = 4, 4
    terms = []
    for k in range(K):
        Dr = rng.standard_normal((rng.integers(1, 3), n))
        Ic = np.eye(Dr.shape[0]) * rng.uniform(0.1, 3)
        terms.append(Dr.T @ Ic @ Dr)
    Dg = rng.standard_normal(n)
    ks = [kappa_sq(Dg, sum(terms[:j])) for j in range(1, K + 1)]
    if any(ks[j + 1] > ks[j] * (1 + 1e-10) for j in range(K - 1) if np.isfinite(ks[j])):
        viol += 1
    if any(np.isfinite(ks[j + 1]) is False and np.isfinite(ks[j]) for j in range(K - 1)):
        viol += 1
print(f"   2000 draws, K=4: violations {viol}; kappa^(K+1) is not defined by the printed 'j <= K'")

print("=== Third row of the 4.2 display: Ln != 0, L_perp n = 0  <=>  n in ker L_perp and C^T n != 0 ===")
bad = 0
for _ in range(500):
    nc = 3
    Jc = rng.standard_normal((7, nc))
    k1 = rng.standard_normal(7)                 # the leak reaches e1 and is not imitated
    k2 = Jc @ rng.standard_normal(nc)           # the leak along e2 is imitated by a change of c
    k3 = np.zeros(7)                            # the leak does not reach e3
    Jk = np.column_stack([k1, k2, k3])
    A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk; Lp = L - C @ np.linalg.solve(A, C.T)
    for n in (np.array([0, 1.0, 0]), np.array([0, 0, 1.0]), np.array([0, 1.0, 1.0]), np.array([1.0, 0, 0])):
        row3 = np.linalg.norm(L @ n) > TOL and np.linalg.norm(Lp @ n) < 1e-8
        limits = np.linalg.norm(Lp @ n) < 1e-8 and np.linalg.norm(C.T @ n) > TOL
        if row3 != limits:
            bad += 1
print(f"   500 draws x 4 directions: disagreements {bad}")

print("=== Claim-level use: smallest case A = C = L = 1 (L_perp = 0), eps > 0, g = c ===")
eps = 0.1
M = np.array([[1.0, eps], [eps, eps ** 2]])
Dg = np.array([1.0, 0.0])                       # g = c, in A_rho: D_ker g = 0
w = Dg[1] - eps * Dg[0] * 1.0 * 1.0
print(f"   kappa_g^2 = {kappa_sq(Dg, M)};  row 2 (Dg n = 0 for every n with Ln = 0): holds, no such n;  "
      f"Dg n along the fibre = {Dg[1]};  w n = {w}")

print("=== Which reading makes the opener (line 533) and line 649 exact: through Dg n or through w n ===")
agree_w = agree_Dg = total = 0
for _ in range(4000):
    nc = 2
    Jc = rng.standard_normal((6, nc))
    Jk = np.column_stack([rng.standard_normal(6), Jc @ rng.standard_normal(nc), np.zeros(6)])
    A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk; Lp = L - C @ np.linalg.solve(A, C.T)
    eps = 0.2
    M = np.block([[A, eps * C.T], [eps * C, eps ** 2 * L]])
    Dc = rng.standard_normal(nc) * rng.integers(0, 2)
    Dk = rng.standard_normal(3) * rng.integers(0, 2, 3)
    # make w e2 = 0 in a third of the draws, so that finite cases occur
    wv = Dk - eps * Dc @ np.linalg.solve(A, C.T)
    if rng.random() < 0.34:
        Dk[1] = Dk[1] - wv[1]
        wv = Dk - eps * Dc @ np.linalg.solve(A, C.T)
    Dg = np.concatenate([Dc, Dk])
    finite = np.isfinite(kappa_sq(Dg, M))
    reach = abs(Dk[2]) < TOL                                    # Dg n = 0 for every n with Ln = 0 (here n = e3)
    # directions with Ln != 0, L_perp n = 0 are a e2 + b e3 with a != 0
    shift_w = abs(wv[1]) > TOL or (abs(wv[2]) > TOL)            # some such n has w n != 0
    shift_Dg = abs(Dk[1]) > TOL or (abs(Dk[2]) > TOL)           # some such n has Dg n != 0
    total += 1
    agree_w += (finite == (reach and not shift_w))
    agree_Dg += (finite == (reach and not shift_Dg))
print(f"   kappa_g finite <=> reaches g and not 'only shifts along g': reading through w n agrees in {agree_w}/{total}, "
      f"through Dg n in {agree_Dg}/{total}")

print("=== Order: exact blocks against leading-order blocks (the case of line 635) ===")
# A toy with L_perp = 0 at leading order and L_perp of order eps^2 exactly: J = [u | eps (u + eps q)], q not parallel to u
u = np.array([1.0, 0.0]); q = np.array([0.0, 1.0])
for eps in (0.1, 0.01):
    Jc = u[:, None]; Jk = (u + eps * q)[:, None]          # kernel column divided by eps
    A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk; Lp = L - C @ np.linalg.solve(A, C.T)
    M = np.block([[A, eps * C.T], [eps * C, eps ** 2 * L]])
    Dg = np.array([0.0, 1.0])
    print(f"   eps={eps}: exact L={L[0, 0]:.4f}, exact L_perp={Lp[0, 0]:.2e} (eps^2={eps ** 2:.0e}), "
          f"kappa_g={np.sqrt(kappa_sq(Dg, M)):.3e} (1/eps^2={1 / eps ** 2:.0e})")
