"""Is Example C's fibre the set of Willems (1984, Thm 2)?  Put each fibre mate into the base point's normal form
(same F = -A_b, same output map C = e1^T) by the unique state change S with C S = C, S A_m S^-1 = A_b, and compare state
covariances Q = S P_m S^T. Claims under test: (1) the alpha-delta mate is a DIFFERENT solution Q of the same
conditions (Q C^T = G, noise A_b Q + Q A_b^T >= 0); (2) the hidden rescaling maps to the SAME Q (a linear equivalence);
(3) in normal form the push on the recorded coordinate enters along S e1, and C A_b^-1 S e1 is the model's own response."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
def model(alpha, delta, kappa, kprime, sx, sy):
    A = np.array([[alpha, kappa], [kprime, delta]], float); S = np.diag([sx**2, sy**2]); return A, S, lyap(A, S)
C = np.array([[1., 0.]])
obs = lambda A: np.vstack([C, C @ A])
Ab, Sb, Pb = model(1, 2, 1, 0.5, 1, 1)
for name, par in {"alpha-delta mate": (1.5, 1.5, 1, 0.75, 1, np.sqrt(2.75)), "hidden rescaling (lambda=2)": (1, 2, 2, 0.25, 1, 0.5)}.items():
    Am, Sm, Pm = model(*par)
    S = np.linalg.solve(obs(Ab), obs(Am)); Q = S @ Pm @ S.T; N = Ab @ Q + Q @ Ab.T
    print(name)
    print("  S A_m S^-1 = A_b: %s   C S = C: %s   S = %s" % (np.allclose(S @ Am @ np.linalg.inv(S), Ab), np.allclose(C @ S, C), np.round(S, 4).tolist()))
    print("  Q C^T = G of the base: %s   noise in base coordinates PSD: %s  (eigenvalues %s, off-diagonal %.4f)" % (
        np.allclose(Q @ C.T, Pb @ C.T), bool(np.all(np.linalg.eigvalsh((N + N.T) / 2) > -1e-12)), np.round(np.linalg.eigvalsh((N + N.T) / 2), 4).tolist(), N[0, 1]))
    print("  same point of the set (Q = P_b): %s   Q22 = %.4f against P_b22 = %.4f" % (np.allclose(Q, Pb), Q[1, 1], Pb[1, 1]))
    print("  push enters along S e1 = %s   response C A_b^-1 S e1 = %.4f" % (np.round(S[:, 0], 4).tolist(), (C @ np.linalg.inv(Ab) @ S[:, [0]])[0, 0]))
