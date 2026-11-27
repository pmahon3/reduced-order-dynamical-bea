"""Checks for notes/forward_error_through_reduction_2026-11-27.md (the candidate statement sent to audit).

 (1) the exact split of cond_g^2 under the block form of eq:blocks, 300 random cases;
 (2) a claim with no component along the kernel: cond_g^2 = a (I_C - C^T L^-1 C)^-1 a^T, independent of eps;
 (3) the two-parameter toy: observables (ab, ab + eps b), claims ab and b, at a = 2, b = 1, and the value at eps = 0.

Not proofs: each is linear algebra with a short hand argument.
Run:  python3 -I notes/check_forward_error_through_reduction.py
"""
import numpy as np
rng = np.random.default_rng(7)
worst = 0.0; worst2 = 0.0
for trial in range(300):
    r, k = rng.integers(1, 4), rng.integers(1, 4)          # reduced coefficients, kernel coordinates
    eps = 10 ** rng.uniform(-4, -0.5)
    M = rng.normal(size=(r + k + 3, r + k)); G = M.T @ M      # joint covariance of (s, l)
    A, C, L = G[:r, :r], G[r:, :r], G[r:, r:]
    I1 = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
    a, b = rng.normal(size=r), rng.normal(size=k)
    Dg = np.concatenate([a, b])
    lhs = Dg @ np.linalg.solve(I1, Dg)
    Lp = L - C @ np.linalg.solve(A, C.T)
    w = b - eps * C @ np.linalg.solve(A, a)
    rhs = a @ np.linalg.solve(A, a) + (w @ np.linalg.solve(Lp, w)) / eps**2
    worst = max(worst, abs(lhs - rhs) / lhs)
    # a claim with no fibre component: the condition number is that of the reduced model, inflated by the cross term
    lhs0 = np.concatenate([a, 0 * b]) @ np.linalg.solve(I1, np.concatenate([a, 0 * b]))
    rhs0 = a @ np.linalg.solve(A - C.T @ np.linalg.solve(L, C), a)
    worst2 = max(worst2, abs(lhs0 - rhs0) / lhs0)
print(f"split identity, worst relative gap over 300 random cases: {worst:.1e}")
print(f"claim with no fibre component: cond^2 = a (I_C - C^T L^-1 C)^-1 a^T, independent of eps; worst gap {worst2:.1e}")
# the toy case of the reply: phi = (ab, ab + eps b), claims ab and b, at a = 2, b = 1
for eps in (0.1, 0.01, 0.001):
    a_, b_ = 2.0, 1.0
    J = np.array([[b_, a_], [b_, a_ + eps]])
    Ji = np.linalg.inv(J)
    print(f"eps {eps}: cond of the claim 'ab' = {np.linalg.norm(np.array([b_, a_]) @ Ji):.4f}; of the claim 'b' = {np.linalg.norm(np.array([0, 1.0]) @ Ji):.1f}  (sqrt2/eps = {2**0.5/eps:.1f})")
J0 = np.array([[1.0, 2.0], [1.0, 2.0]])
print(f"eps 0 exactly: cond of the claim 'ab' = {np.linalg.norm(np.array([1.0, 2.0]) @ np.linalg.pinv(J0)):.4f} (two measurements of one number); the claim 'b' is not in the row space, so its condition number is infinite")
# (4) relabelling: shift the kernel coordinate by a multiple of the reduced coefficient; the total is fixed, the "reduced" term is not
A, C, L, eps = np.array([[2.0]]), np.array([[0.7]]), np.array([[1.5]]), 0.05
I1 = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
a, b = np.array([1.0]), np.array([0.8])
for m in (0.0, 0.5, 2.0):                       # new coordinates (c, k') with k = k' + m c
    P = np.array([[1.0, 0.0], [m, 1.0]])          # d(c, k)/d(c, k')
    I_new, Dg_new = P.T @ I1 @ P, np.concatenate([a, b]) @ P
    total = Dg_new @ np.linalg.solve(I_new, Dg_new)
    reduced_term = Dg_new[0] ** 2 / I_new[0, 0]
    print(f"relabelling m = {m}: total cond^2 = {total:.6f}; the 'reduced' term = {reduced_term:.4f}")

# ---- added after the audit (2026-11-27): the auditor's three claims, checked independently
# (5) the forward error itself in the toy, exactly (no linearisation): b in [0.5, 1.5], tol = 0.01, claim ab.
#     With u = ab - 2 and d = eps (b - 1) in [-eps/2, eps/2] the compatible set is u^2 + (u + d)^2 <= tol^2.
tol = 0.01
bs = np.linspace(0.5, 1.5, 200001)
for eps in (0.05, 0.02, 0.01, 0.001, 0.0):
    d = eps * (bs - 1)
    disc = 2 * tol**2 - d**2                      # u in [(-d - sqrt(disc))/2, (-d + sqrt(disc))/2] where disc >= 0
    ok = disc >= 0
    hi, lo = ((-d[ok] + np.sqrt(disc[ok])) / 2).max(), ((-d[ok] - np.sqrt(disc[ok])) / 2).min()
    print(f"toy, eps {eps}: forward error of the claim 'ab' / tol = {(hi - lo) / tol:.3f}")
# (6) a leak score proportional to the reduced score: L > 0 but L_perp = 0, and the information is singular
A_, C_, L_ = np.array([[1.0]]), np.array([[2.0]]), np.array([[4.0]])
for eps in (0.1, 0.01):
    I_ = np.block([[A_, eps * C_.T], [eps * C_, eps**2 * L_]])
    print(f"leak score = 2 x reduced score, eps {eps}: smallest eigenvalue of the information = {np.linalg.eigvalsh(I_)[0]:.1e}")
# (7) fitting the reduced model in the toy: prediction (c, c) against data (2, 2 + eps)
for eps in (0.1, 0.01):
    c_hat = (2 + 2 + eps) / 2
    print(f"reduced fit, eps {eps}: bias in ab = {c_hat - 2:.4f} (eps/2), backward error = {np.hypot(c_hat - 2, c_hat - 2 - eps):.4f} (eps/sqrt2)")

# ---- added 2026-11-27, before the statement entered paper/core.tex
# (8) the focused information criterion's quantities, as printed in Claeskens and Hjort's review (author-hosted
#     version of 30 March 2026), eqs (3)-(5) and section 3.1:
#       Q = (J11 - J10 J00^-1 J01)^-1,  tau0^2 = dmu/dtheta^T J00^-1 dmu/dtheta,
#       omega = J10 J00^-1 dmu/dtheta - dmu/dgamma,  mse_wide = tau0^2 + omega^T Q omega,  mse_narr = tau0^2 + (omega^T delta)^2.
#     Map: theta = reduced coefficients, gamma = kernel coordinates, mu = the claim; J00 = A, J10 = eps C, J11 = eps^2 L.
rng = np.random.default_rng(11)
gapQ = gapw = gapT = 0.0
for trial in range(300):
    r, k = rng.integers(1, 4), rng.integers(1, 4)
    eps = 10 ** rng.uniform(-4, -0.5)
    M = rng.normal(size=(r + k + 3, r + k)); G = M.T @ M
    A, C, L = G[:r, :r], G[r:, :r], G[r:, r:]
    J00, J10, J11 = A, eps * C, eps**2 * L
    a, b = rng.normal(size=r), rng.normal(size=k)
    Q = np.linalg.inv(J11 - J10 @ np.linalg.solve(J00, J10.T))
    tau0sq = a @ np.linalg.solve(J00, a)
    omega = J10 @ np.linalg.solve(J00, a) - b
    Lp = L - C @ np.linalg.solve(A, C.T)
    w = b - eps * C @ np.linalg.solve(A, a)
    I1 = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
    total = np.concatenate([a, b]) @ np.linalg.solve(I1, np.concatenate([a, b]))
    gapQ = max(gapQ, np.abs(Q - np.linalg.inv(Lp) / eps**2).max() / np.abs(Q).max())
    gapw = max(gapw, np.abs(omega + w).max() / max(np.abs(w).max(), 1e-300))
    gapT = max(gapT, abs(tau0sq + omega @ Q @ omega - total) / total)
print(f"(8) FIC map over 300 random cases: Q = L_perp^-1/eps^2 to {gapQ:.1e}; omega = -w to {gapw:.1e}; tau0^2 + omega^T Q omega = Dg I1^-1 Dg^T to {gapT:.1e}")
# the toy in FIC terms: coordinates (c, k) = (ab, b), observables (c, c + eps k); the reduced model is the slice k = 0.
for eps in (0.1, 0.01):
    Jc = np.array([[1.0, 0.0], [1.0, eps]])         # d(observables)/d(c, k)
    Mt = Jc.T @ Jc
    J00, J10 = Mt[:1, :1], Mt[1:, :1]
    omega = (J10 @ np.linalg.solve(J00, np.array([1.0])) - 0.0)[0]   # claim c: dmu/dtheta = 1, dmu/dgamma = 0
    print(f"    toy, eps {eps}: omega (gamma - gamma0) at b = 1 is {omega * 1.0:.4f}; the reduced fit's bias in ab (item 7) is {eps / 2:.4f}")

# (9) L_perp singular, two kinds of null direction. Kernel coordinates k = (k1, k2, k3):
#     k1 has no leak (leak score 0); k2 imitates the reduced coefficients (leak score = m . s); k3 is an ordinary leak.
#     Finiteness of cond_g is tested independently, by whether Dg lies in the row space of the information.
#     Criterion under test: finite iff w vanishes on the null space of L_perp. Where finite, the split with the
#     pseudo-inverse of L_perp is compared with Dg pinv(I1) Dg^T.
rng = np.random.default_rng(13)
agree = cases = 0; gap9 = 0.0; reduced_ok_noleak = reduced_bad_imitation = 0
for trial in range(400):
    r, eps = int(rng.integers(2, 4)), 10 ** rng.uniform(-3, -0.5)   # r >= 2: with r = 1 the claim of kind 2 is zero
    n = 2000
    s_ = rng.normal(size=(n, r)); m = rng.normal(size=r)
    l3 = rng.normal(size=n) + s_ @ rng.normal(size=r)
    ell = np.stack([np.zeros(n), s_ @ m, l3], 1)                 # leak scores along k1, k2, k3
    A, C, L = s_.T @ s_ / n, ell.T @ s_ / n, ell.T @ ell / n
    I1 = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
    Lp = L - C @ np.linalg.solve(A, C.T)
    ev, U = np.linalg.eigh(Lp); N = U[:, ev < 1e-9 * ev.max()]    # null space of L_perp (dimension 2 expected)
    kind = trial % 4
    a = rng.normal(size=r)
    if kind == 0:   b = np.zeros(3)                                # a claim in the identified algebra, generic
    elif kind == 1: b = np.array([0.0, 0.0, rng.normal()])         # depends on the ordinary leak direction too
    elif kind == 2:                                                # a claim in the algebra that the imitation cannot move
        a = a - (a @ np.linalg.solve(A, C[1])) / (C[1] @ np.linalg.solve(A, C[1])) * C[1]; b = np.zeros(3)
    else:           b = np.array([rng.normal(), 0.0, 0.0])         # depends on the no-leak direction
    Dg = np.concatenate([a, b])
    w = b - eps * C @ np.linalg.solve(A, a)
    crit = np.abs(N.T @ w).max() < 1e-8 * max(1.0, np.abs(w).max()) / 1.0 if N.size else True
    proj = Dg @ np.linalg.pinv(I1, rcond=1e-11) @ I1                # projection of Dg on the row space
    in_row_space = np.abs(proj - Dg).max() < 1e-6 * np.abs(Dg).max()
    cases += 1; agree += (crit == in_row_space)
    if kind == 0: reduced_bad_imitation += (not in_row_space)
    if kind == 2: reduced_ok_noleak += in_row_space
    if in_row_space:
        total = Dg @ np.linalg.pinv(I1, rcond=1e-11) @ Dg
        split = a @ np.linalg.solve(A, a) + w @ np.linalg.pinv(Lp, rcond=1e-9) @ w / eps**2
        gap9 = max(gap9, abs(total - split) / total)
print(f"(9) singular L_perp: the criterion (w vanishes on the null space of L_perp) agrees with row-space membership in {agree}/{cases} cases")
print(f"    generic claims in the algebra made infinite by the imitation direction: {reduced_bad_imitation}/100; claims in the algebra orthogonal to it, finite although k1 has no leak: {reduced_ok_noleak}/100")
print(f"    where finite, split with the pseudo-inverse of L_perp against Dg pinv(I1) Dg^T: worst relative gap {gap9:.1e}")
