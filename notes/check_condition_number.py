"""Gate L of notes/condition_number.md: kappa_g^2 = Dg (M + eps^2 L)^{-1} Dg^T = eps^-2 c_g^2 + O(1),
c_g^2 = (Dg|_K)(L|_K)^{-1}(Dg|_K)^T, K = ker M."""
import numpy as np
rng = np.random.default_rng(7)
n, r = 6, 3
for trial in range(3):
    R = rng.standard_normal((r, n)); M = R.T @ (np.eye(r) + 0.3*np.diag(rng.random(r))) @ R       # rank r, PSD
    B = rng.standard_normal((n, n)); L = B @ B.T + 0.5*np.eye(n)                                      # L > 0
    Dg = rng.standard_normal(n)
    _, _, Vt = np.linalg.svd(M); K = Vt[r:].T                                                         # orthonormal basis of ker M
    c2 = (Dg @ K) @ np.linalg.solve(K.T @ L @ K, K.T @ Dg)
    errs = []
    for eps in (1e-1, 1e-2, 1e-3):
        k2 = Dg @ np.linalg.solve(M + eps**2*L, Dg); errs.append(abs(eps**2*k2 - c2))
    Dg_id = Dg - K @ (K.T @ Dg)                                                                       # a target in the identified algebra
    kid = [Dg_id @ np.linalg.solve(M + e**2*L, Dg_id) for e in (1e-1, 1e-2, 1e-3)]
    print("trial %d: c_g^2 = %.4f; |eps^2 kappa^2 - c^2| at eps=1e-1,1e-2,1e-3: %s; ratios %.0f, %.0f" % (trial, c2, np.array2string(np.array(errs), precision=2), errs[0]/errs[1], errs[1]/errs[2]))
    print("         identified target: kappa^2 = %s (bounded)" % np.array2string(np.array(kid), precision=4))

# ---- Gate L' : the corrected block structure I_eps = [[B, eps C^T],[eps C, eps^2 A]] --------------------------------
print("\nGate L' (corrected structure):")
r, k = 3, 3
for trial in range(3):
    Z = rng.standard_normal((r + k, r + k)); J = Z @ Z.T + 0.3*np.eye(r + k)      # joint covariance of (s_c, ell)
    B, Ct, C, A = J[:r, :r], J[:r, r:], J[r:, :r], J[r:, r:]
    Dg = rng.standard_normal(r + k); DgK = Dg[r:]
    Aeff = A - C @ np.linalg.solve(B, Ct)
    c2 = DgK @ np.linalg.solve(Aeff, DgK); naive = DgK @ np.linalg.solve(A, DgK)
    errs = []
    for eps in (1e-1, 1e-2, 1e-3):
        I = np.block([[B, eps*Ct], [eps*C, eps**2*A]]); errs.append(abs(eps**2*(Dg @ np.linalg.solve(I, Dg)) - c2))
    print("trial %d: efficient c^2 = %.4f, naive (no cross block) = %.4f; error of eps^2 kappa^2 at 1e-1,1e-2,1e-3: %s; ratios %.1f, %.1f"
          % (trial, c2, naive, np.array2string(np.array(errs), precision=2), errs[0]/errs[1], errs[1]/errs[2]))
# degenerate case: the leak score is a linear function of the reduced scores, plus a small independent part delta
Bm = np.eye(2); T = np.array([[0.7, -0.4]]); 
for delta in (1e-1, 1e-2, 1e-3):
    A = T @ Bm @ T.T + delta**2*np.eye(1); C = T @ Bm; I = np.block([[Bm, 1e-2*C.T], [1e-2*C, 1e-4*A]])
    print("degenerate, independent part %.0e: eps^2 kappa_c^2 = %.3e  (1/delta^2 = %.0e)" % (delta, 1e-4*np.linalg.inv(I)[2, 2], 1/delta**2))
