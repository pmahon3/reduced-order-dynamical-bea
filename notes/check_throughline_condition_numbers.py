"""Numerical checks of the four statements added to core.tex on 2026-11-25 (the "through line").

Not proofs: each statement is linear algebra with a short hand argument; this file checks the instantiated cases.

 (a) cond_g = sup{ |Dg v| : |J v| <= 1 } is finite exactly when Dg vanishes on ker J, and then equals |Dg J^+|.
 (b) with J^T J = A positive definite and scalar g:  cond_g^2 = Dg A^{-1} Dg^T.
 (c) NOT asserted in the paper; a consistency check on one reading of (13), full-rank J only:
     sup{ |v_pi| : |J v| <= 1 } = 1 / sigma_min of J_pi with the tuning coordinates projected out.
 (d) with I_1 = [[I_C, eps C^T], [eps C, eps^2 L]]:  eps^2 * Dg I_1^{-1} Dg^T -> D_ker g L_perp^{-1} D_ker g^T as
     eps -> 0, so cond_g = c_g / eps to leading order. The gap must shrink in proportion to eps.
 (e) the condition "Dg vanishes on ker J" is pointwise: with binding function theta_1 and g = theta_2^2, it holds at
     theta_2 = 0 and fails beside it, and g is unbounded over the compatible set.

Run:  python3 -I notes/check_throughline_condition_numbers.py
"""

import numpy as np

rng = np.random.default_rng(20261125)
worst = dict(a_finite=0.0, a_blowup=np.inf, b=0.0, c=0.0)
gap_d = {}

for trial in range(200):
    # (a) a rank-deficient J: 5 observables, 6 parameters, rank 3
    k, p, r = 5, 6, 3
    J = rng.normal(size=(k, r)) @ rng.normal(size=(r, p))
    Jp = np.linalg.pinv(J)
    kernel = np.linalg.svd(J)[2][r:]  # rows span ker J
    g_in = rng.normal(size=(2, k)) @ J  # Dg in the row space of J: vanishes on ker J
    bound = np.linalg.norm(g_in @ Jp, 2)
    # sample feasible v = J^+ u + (anything in the kernel), |u| <= 1 with u in range(J)
    U = np.linalg.svd(J)[0][:, :r]
    best = 0.0
    for _ in range(300):
        u = U @ rng.normal(size=r)
        u /= max(1.0, np.linalg.norm(u))
        v = Jp @ u + kernel.T @ (1e3 * rng.normal(size=p - r))
        assert np.linalg.norm(J @ v) <= 1 + 1e-6
        best = max(best, np.linalg.norm(g_in @ v))
    # the supremum is attained at the top singular direction
    u_star = np.linalg.svd(g_in @ Jp)[2][0]
    u_star = U @ (U.T @ u_star)
    u_star /= np.linalg.norm(u_star)
    attained = np.linalg.norm(g_in @ (Jp @ u_star))
    assert best <= bound * (1 + 1e-6)
    worst["a_finite"] = max(worst["a_finite"], abs(attained - bound) / bound)
    g_out = g_in + rng.normal(size=(2, 1)) @ kernel[:1]  # add a component along the kernel
    t = 1e6
    v = t * kernel[0]
    assert np.linalg.norm(J @ v) < 1e-6
    worst["a_blowup"] = min(worst["a_blowup"], np.linalg.norm(g_out @ v))

    # (b) scalar g, J^T J = A positive definite
    p = 5
    M = rng.normal(size=(p + 2, p))
    A = M.T @ M
    a = rng.normal(size=p)
    closed = a @ np.linalg.solve(A, a)
    v_star = np.linalg.solve(A, a) / np.sqrt(closed)
    assert abs(v_star @ A @ v_star - 1) < 1e-9
    worst["b"] = max(worst["b"], abs((a @ v_star) ** 2 - closed) / closed)
    for _ in range(200):
        v = rng.normal(size=p)
        v /= np.sqrt(v @ A @ v)
        assert (a @ v) ** 2 <= closed * (1 + 1e-9)

    # (c) g = pi: the first 2 of 5 coordinates say which model; the other 3 tune it
    k, p, q = 7, 5, 2
    J = rng.normal(size=(k, p))
    Jpi, Jt = J[:, :q], J[:, q:]
    P = Jt @ np.linalg.pinv(Jt)
    sigma_min = np.linalg.svd((np.eye(k) - P) @ Jpi, compute_uv=False)[-1]
    S = np.eye(p)[:q]
    sup = np.sqrt(np.linalg.eigvalsh(S @ np.linalg.inv(J.T @ J) @ S.T)[-1])
    worst["c"] = max(worst["c"], abs(sup - 1 / sigma_min) * sigma_min)

    # (d) leading order in the leak
    nc, nk = 2, 2
    Z = rng.normal(size=(nc + nk + 3, nc + nk))
    S0 = Z.T @ Z  # covariance of (reduced scores, leak scores): positive definite
    IC, C, L = S0[:nc, :nc], S0[nc:, :nc], S0[nc:, nc:]
    Lperp = L - C @ np.linalg.solve(IC, C.T)
    g = rng.normal(size=nc + nk)
    limit = g[nc:] @ np.linalg.solve(Lperp, g[nc:])
    for eps in (1e-3, 1e-4, 1e-5):
        I1 = np.block([[IC, eps * C.T], [eps * C, eps**2 * L]])
        value = eps**2 * (g @ np.linalg.solve(I1, g))
        gap_d.setdefault(eps, []).append(abs(value - limit) / limit)

print("200 random trials each; largest relative discrepancy")
print(f"  (a) finite case, attained value against |Dg J^+|      : {worst['a_finite']:.1e}")
print(f"  (a) kernel component: smallest |Dg v| with |J v| < 1e-6: {worst['a_blowup']:.1e}  (unbounded as t grows)")
print(f"  (b) sup against Dg A^-1 Dg^T                           : {worst['b']:.1e}")
print(f"  (c) g = pi against 1/sigma_min(J_pi, tuning projected) : {worst['c']:.1e}")
for eps, gaps in gap_d.items():
    print(f"  (d) eps^2 Dg I_1^-1 Dg^T against the kernel form, eps={eps:g}: median gap {np.median(gaps):.1e}, largest {max(gaps):.1e}")

# (e) the pointwise condition is not enough: binding function b(theta) = theta_1, claim g(theta) = theta_2^2
J = np.array([[1.0, 0.0]])
kernel = np.array([0.0, 1.0])
Dg = lambda theta: np.array([0.0, 2 * theta[1]])
print("  (e) Dg on ker J at theta_2 = 0:", Dg(np.array([0.3, 0.0])) @ kernel, "; at theta_2 = 0.1:", Dg(np.array([0.3, 0.1])) @ kernel)
tol, y = 0.01, 0.3
compatible = [np.array([y + tol * u, t]) for u in (-1, 0, 1) for t in (0.0, 1.0, 10.0, 100.0)]
assert all(abs(th[0] - y) <= tol + 1e-12 for th in compatible)
print("      g over points of the compatible set:", sorted({float(th[1] ** 2) for th in compatible}), "(unbounded)")
