"""Round 4 second read, 2026-12-08: light numerical checks for items A1, A2, A3, A5, A7, A8, A10.
Run: perl -e 'alarm shift; exec @ARGV' 120 python3 r4_checks.py
Each block prints what was computed; nothing here is a proof.
"""
import numpy as np

rng = np.random.default_rng(20261208)


def psd(n, rank=None):
    r = n if rank is None else rank
    B = rng.standard_normal((n, r))
    return B @ B.T


def kappa_sq(Dg, M):
    """sup{(Dg v)^2 : v^T M v <= 1} for scalar g, M positive semidefinite; inf if Dg has a part in ker M."""
    w, Q = np.linalg.eigh(M)
    tol = 1e-10 * max(w.max(), 1.0)
    c = Dg @ Q
    if np.any(np.abs(c[w <= tol]) > 1e-9):
        return np.inf
    keep = w > tol
    return float(np.sum(c[keep] ** 2 / w[keep]))


print("=== A1. circle: phi'(c) = (cos c, sin c) on (-pi, pi), record value (-1, 0) ===")
e = lambda c: np.array([np.cos(c), np.sin(c)])
for U in (0.5, 0.1, 0.01):
    cU = np.pi - 2 * np.arcsin(U / 2)          # admitted: |c| >= cU
    # two pieces of phi'^{-1}(B_U): [cU, pi) and (-pi, -cU]; sigma_min(Dphi') = 1 everywhere
    c1, c2 = cU, -cU
    assert abs(np.linalg.norm(e(c1) - np.array([-1, 0])) - U) < 1e-12
    print(f"U={U}: admitted set = {{|c| >= {cU:.4f}}}; |c'-c''| for c'=cU, c''=-cU is {c1 - c2:.4f}; "
          f"2U*sup(1/sigma_min) = {2 * U:.4f}")
    for a in (3.0, 3.1, 3.14):
        if a <= cU:
            print(f"   V=(-{a},{a}) holds no admitted point"); continue
        mV = np.sin(a) / a; MV = 1.0; CV = 2 * MV / (3 * mV ** 2)
        bound = 2 * U * (1 + CV * U)
        # worst admitted pair inside V
        worst = 2 * a
        print(f"   V=(-{a},{a}): m_V={mV:.5f}, C_V={CV:.2f}, bound 2U(1+C_V U)={bound:.3f}, sup|c'-c''| in V -> {worst:.3f}, holds={bound >= worst}")
    # a small V about c0 = (cU+pi)/2
    c0 = (cU + np.pi) / 2; h = (np.pi - cU) / 2 * 0.999
    lo, hi = c0 - h, c0 + h
    mV = 2 * np.sin(h) / (2 * h); CV = 2 / (3 * mV ** 2)
    print(f"   small V=({lo:.4f},{hi:.4f}): C_V={CV:.3f}, bound={2 * U * (1 + CV * U):.4f}, sup|c'-c''| in V = {2 * h:.4f}")

print("   random test of (forwardrho) for g = id on the circle, V=(-a,a):")
viol = 0; n = 0
for _ in range(200000):
    a = rng.uniform(0.2, 3.13)
    c1, c2 = rng.uniform(-a, a, 2)
    mV = np.sin(a) / a; CV = 2 / (3 * mV ** 2)
    U = np.linalg.norm(e(c1) - e(c2)) / 2      # the least U with both in one ball (centre the chord midpoint)
    n += 1
    if abs(c1 - c2) > 2 * U * (1 + CV * U) + 1e-12:
        viol += 1
print(f"   pairs tested {n}, violations {viol}")

print("=== A5. length of the image of a segment <= chord + M|h|^2/3 ===")
viol = 0
for _ in range(2000):
    # e(xi) = a + B xi + quadratic + cubic terms, R^2 -> R^3, on the unit cube
    B = rng.standard_normal((3, 2)); Q2 = rng.standard_normal((3, 2, 2)) * 0.3; Q2 = (Q2 + Q2.transpose(0, 2, 1)) / 2
    T3 = rng.standard_normal((3, 2, 2, 2)) * 0.1
    def De(x):
        return (B + 2 * np.einsum('ijk,k->ij', Q2, x) + np.einsum('ijkl,k,l->ij', T3, x, x)
                + np.einsum('ikjl,k,l->ij', T3, x, x) + np.einsum('iklj,k,l->ij', T3, x, x))
    def ef(x):
        return B @ x + np.einsum('ijk,j,k->i', Q2, x, x) + np.einsum('ijkl,j,k,l->i', T3, x, x, x)
    x1, x2 = rng.uniform(-1, 1, (2, 2)); h = x2 - x1
    s = np.linspace(0, 1, 2001)
    Dh = np.array([De(x1 + si * h) @ h for si in s])
    length = np.trapz(np.linalg.norm(Dh, axis=1), s)
    # Lipschitz constant of s -> De(x1+s h) h along the segment, by finite differences (a lower estimate of M|h|^2)
    Mh2 = np.max(np.linalg.norm(np.diff(Dh, axis=0), axis=1) / np.diff(s))
    chord = np.linalg.norm(ef(x2) - ef(x1))
    if length > chord + Mh2 / 3 + 1e-6:
        viol += 1
print(f"   2000 random cubic maps: violations {viol}")

print("=== A7. min over Dt of |J1 Dpi + J2 Dt| = |(I-P) J1 Dpi|; kappa_pi = 1/sigma_min(J_pi) ===")
err = 0.0; err2 = 0.0
for _ in range(500):
    d, p, q = 7, 2, 3
    J1 = rng.standard_normal((d, p)); J2 = rng.standard_normal((d, q))
    if rng.random() < 0.3:
        J2[:, -1] = J2[:, 0]                      # rank-deficient J2
    dpi = rng.standard_normal(p)
    dt, *_ = np.linalg.lstsq(J2, -J1 @ dpi, rcond=None)
    P = J2 @ np.linalg.pinv(J2)
    Jpi = (np.eye(d) - P) @ J1
    err = max(err, abs(np.linalg.norm(J1 @ dpi + J2 @ dt) - np.linalg.norm(Jpi @ dpi)))
    J = np.hstack([J1, J2]); M = J.T @ J
    # kappa_pi^2 = largest eigenvalue of the pi block of a generalised inverse, when finite
    smin = np.linalg.svd(Jpi, compute_uv=False).min()
    # direct: sup{|Dpi| : |J v| <= 1} through the Schur complement
    S = Jpi.T @ Jpi
    err2 = max(err2, abs(1 / np.sqrt(np.linalg.eigvalsh(S).min()) - 1 / smin))
print(f"   max |lhs-rhs| = {err:.2e}; Schur-complement check {err2:.2e}")

print("=== A10 / Prop 4. random blocks ===")
worst_i = 0.0; worst_ii = 0.0; worst_lim = 0.0
for _ in range(300):
    nc, nk = 3, 2
    Jc = rng.standard_normal((6, nc)); Jk = rng.standard_normal((6, nk))
    Dg = rng.standard_normal(nc + nk)
    A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk; Lp = L - C @ np.linalg.solve(A, C.T)
    # (i) eps = 0
    M0 = np.block([[A, np.zeros((nc, nk))], [np.zeros((nk, nc)), np.zeros((nk, nk))]])
    assert kappa_sq(Dg, M0) == np.inf
    Dg0 = Dg.copy(); Dg0[nc:] = 0
    worst_i = max(worst_i, abs(kappa_sq(Dg0, M0) - Dg0[:nc] @ np.linalg.solve(A, Dg0[:nc])))
    for eps in (0.3, 0.03):
        M = np.block([[A, eps * C.T], [eps * C, eps ** 2 * L]])
        w = Dg[nc:] - eps * Dg[:nc] @ np.linalg.solve(A, C.T)
        split = Dg[:nc] @ np.linalg.solve(A, Dg[:nc]) + w @ np.linalg.solve(Lp, w) / eps ** 2
        worst_ii = max(worst_ii, abs(kappa_sq(Dg, M) - split) / split)
    eps = 1e-4                                   # M is positive definite here: use Dg M^{-1} Dg^T directly
    M = np.block([[A, eps * C.T], [eps * C, eps ** 2 * L]])
    lim = np.sqrt(Dg[nc:] @ np.linalg.solve(Lp, Dg[nc:]))
    worst_lim = max(worst_lim, abs(eps * np.sqrt(Dg @ np.linalg.solve(M, Dg)) - lim) / lim)
print(f"   (i) max abs err {worst_i:.2e}; (ii) split max rel err {worst_ii:.2e}; eps*kappa limit rel err at eps=1e-4 {worst_lim:.2e}")

print("=== A2 row 2. ker J strictly larger than ker Drho: g = l(rho) with kappa_g = inf ===")
Drho = np.array([[1.0, 0, 0], [0, 1.0, 0]])            # rho = (th1, th2), fibre th3
Dphi = np.array([[1.0, 0.0]])                          # phi' = c1: not injective
J = Dphi @ Drho
kerJ = np.array([0.0, 1.0, 0.0])                       # in ker J, not in ker Drho
print("   J kerJ =", J @ kerJ, " Drho kerJ =", Drho @ kerJ)
for name, l in (("g=rho_2", np.array([0.0, 1.0])), ("g=rho_1", np.array([1.0, 0.0]))):
    Dg = l @ Drho
    print(f"   {name}: kappa_g^2 = {kappa_sq(Dg, J.T @ J)}")

print("=== A3. kappa^(K+1) <= kappa^(K): summed information against information per unit of total length ===")
viol_sum = 0; viol_avg = 0; trials = 2000
for _ in range(trials):
    n = 3
    terms = [psd(n) for _ in range(2)] + [psd(n, rank=1) * 1e-3]     # a weak third condition
    Dg = rng.standard_normal(n)
    kK = kappa_sq(Dg, terms[0] + terms[1]); kK1 = kappa_sq(Dg, sum(terms))
    if kK1 > kK * (1 + 1e-12):
        viol_sum += 1
    kKa = kappa_sq(Dg, (terms[0] + terms[1]) / 2); kK1a = kappa_sq(Dg, sum(terms) / 3)
    if kK1a > kKa * (1 + 1e-12):
        viol_avg += 1
print(f"   summed: violations {viol_sum}/{trials}; averaged over conditions (per unit of total length): violations {viol_avg}/{trials}")
print("   one line: I1 = 1 (rho_1 = theta), second condition with Drho_2 = 0: sum 1 -> kappa 1; average 1/2 -> kappa sqrt 2")

print("=== A8. ker L inside ker L_perp, and w n = D_ker g n there ===")
bad = 0
for _ in range(500):
    nc, nk = 3, 3
    Jc = rng.standard_normal((6, nc)); Jk = rng.standard_normal((6, nk)); Jk[:, 2] = 0.0      # the leak does not reach e_3
    A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk; Lp = L - C @ np.linalg.solve(A, C.T)
    n = np.array([0, 0, 1.0])
    if np.linalg.norm(L @ n) > 1e-12 or np.linalg.norm(Lp @ n) > 1e-10 or np.linalg.norm(C.T @ n) > 1e-12:
        bad += 1
print(f"   500 draws with L n = 0: cases where L_perp n != 0 or C^T n != 0: {bad}")
