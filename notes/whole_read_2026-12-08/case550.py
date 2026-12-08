# l.550 against Limits: D_ker g in range(L_perp) but kappa_g infinite (second route to the hand algebra)
import numpy as np
eps, c = 0.1, 0.7
A = np.array([[1.0]]); C = np.array([[0.0],[c]]); L = np.diag([1.0, c*c])
M = np.block([[A, eps*C.T],[eps*C, eps**2*L]])
Lperp = L - C @ np.linalg.inv(A) @ C.T
Dg = np.array([1.0, 1.0, 0.0])            # D_C g = 1, D_ker g = (1, 0)
w = Dg[1:] - eps*Dg[:1] @ np.linalg.inv(A) @ C.T
ev, V = np.linalg.eigh(M)
n = V[:, 0]
print("L_perp =", Lperp.tolist(), " D_ker g =", Dg[1:].tolist(), " w =", w.tolist())
print("eigenvalues of J^T J:", np.round(ev, 12).tolist())
print("null vector n:", np.round(n/n[2], 6).tolist(), "  Dg.n =", float(Dg @ (n/n[2])))
# sup of |Dg v| over v^T M v <= 1 along t*n + fixed v: grows without bound
for t in (1e0, 1e2, 1e4):
    v = t*n
    print("t=%g  v^T M v=%.2e  |Dg v|=%.3e" % (t, v @ M @ v, abs(Dg @ v)))
