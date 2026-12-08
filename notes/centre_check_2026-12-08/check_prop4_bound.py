# Proposition 4 cases through Lemma 1(b), the information bound (leakrate), 'reaches v iff Lv != 0',
# the joint information's null space, and the passage (ii) -> (i) of the diameter.  numpy only.
import numpy as np
rng = np.random.default_rng(11)
def spd(n):
    B = rng.normal(size=(n, n)); return B @ B.T + 0.3*np.eye(n)
def brute(Dg, M, n=400000):
    V = rng.normal(size=(n, M.shape[0])); q = np.einsum('ij,jk,ik->i', V, M, V)
    ok = q > 1e-14
    return np.max(np.abs(V[ok] @ Dg)/np.sqrt(q[ok]))

nc, nk = 2, 2
Jc = rng.normal(size=(5, nc)); Jk = rng.normal(size=(5, nk))       # J = (Jc, eps*Jk): a reduced observable
A = Jc.T @ Jc; C = Jk.T @ Jc; L = Jk.T @ Jk; Lp = L - C @ np.linalg.solve(A, C.T)
DgC = rng.normal(size=nc); DgK = rng.normal(size=nk)

print("== Case (i), eps = 0: J^T J = diag(A, 0) is singular; Lemma 1(b) used with M = A on the c-block")
M0 = np.block([[A, np.zeros((nc, nk))], [np.zeros((nk, nc)), np.zeros((nk, nk))]])
print("   D_ker g = 0 : brute %.5f, sqrt(DgC A^-1 DgC^T) %.5f" % (brute(np.concatenate([DgC, 0*DgK]), M0), np.sqrt(DgC @ np.linalg.solve(A, DgC))))
v = np.concatenate([np.zeros(nc), DgK]);  print("   D_ker g != 0: v in ker J with Dg v = %.3f, ||Jv||^2 = %.1e -> infinite" % (np.concatenate([DgC, DgK]) @ v, v @ M0 @ v))

print("== Case (ii), eps > 0, L_perp positive definite (eigs %s)" % np.round(np.linalg.eigvalsh(Lp), 4))
for eps in [0.5, 0.05]:
    M = np.block([[A, eps*C.T], [eps*C, eps**2*L]])
    Dg = np.concatenate([DgC, DgK]); w = DgK - eps*DgC @ np.linalg.solve(A, C.T)
    split = DgC @ np.linalg.solve(A, DgC) + w @ np.linalg.solve(Lp, w)/eps**2
    print("   eps=%.2f: brute^2 %.4f ; (split) %.4f ; Dg M^-1 Dg^T %.4f ; eps^2 kappa^2 %.4f -> limit %.4f"
          % (eps, brute(Dg, M)**2, split, Dg @ np.linalg.solve(M, Dg), eps**2*split, DgK @ np.linalg.solve(Lp, DgK)))
    Dg0 = np.concatenate([DgC, 0*DgK])
    print("            D_ker g = 0: Dg M^-1 Dg^T %.5f ; DgC (A - C^T L^-1 C)^-1 DgC^T %.5f ; value of (i) %.5f"
          % (Dg0 @ np.linalg.solve(M, Dg0), DgC @ np.linalg.solve(A - C.T @ np.linalg.solve(L, C), DgC), DgC @ np.linalg.solve(A, DgC)))

print("== information bound (leakrate): full Cramer-Rao Dg I_T^-1 Dg^T against (1/T) D_ker g Itilde^-1 D_ker g^T  (T=1)")
for eps in [0.3, 0.03, 0.003]:
    I = np.block([[A, eps*C.T], [eps*C, eps**2*L]]); It = eps**2*Lp
    Dg = np.concatenate([DgC, DgK])
    full = Dg @ np.linalg.solve(I, Dg); lead = DgK @ np.linalg.solve(It, DgK)
    print("   eps=%.3f: D_ker g != 0: full %.4e, display %.4e, ratio %.4f" % (eps, full, lead, full/lead))
Dg = np.concatenate([DgC, 0*DgK]); I = np.block([[A, 0.03*C.T], [0.03*C, 0.03**2*L]])
print("   D_ker g = 0 at the point (possible for g outside A_rho): full bound %.4f, display gives 0" % (Dg @ np.linalg.solve(I, Dg)))

print("== 'the leak reaches v': ||J v||^2 = eps^2 v^T L v for v along the kernel; L is a Gram block, so v^T L v = 0 iff L v = 0")
Jk2 = Jk.copy(); Jk2[:, 1] = 0.0                                    # the leak does not reach e_2
L2 = Jk2.T @ Jk2; e2 = np.array([0., 1.])
print("   L e_2 =", L2 @ e2, " ||J (0,e_2)|| =", np.linalg.norm(Jk2 @ e2))

print("== joint information: null space of sum_k Drho_k^T I_k Drho_k against the intersection of the kernels")
p = 5; D1 = rng.normal(size=(2, p)); D2 = rng.normal(size=(2, p)); I1 = spd(2); I2 = spd(2)
S = D1.T @ I1 @ D1 + D2.T @ I2 @ D2
print("   nullity of the sum:", p - np.linalg.matrix_rank(S), " dim of intersection of kernels:", p - np.linalg.matrix_rank(np.vstack([D1, D2])))
I2s = np.array([[1., 0.], [0., 0.]])                                 # a singular I_{C,2}
S = D1.T @ I1 @ D1 + D2.T @ I2s @ D2
print("   with a singular I_{C,2}: nullity", p - np.linalg.matrix_rank(S), "(larger than the intersection)")

print("== Limits: diameter of g over Theta_U(y) from (ii) to (i), phi(c,k) = (c, q c + eps k), |k| <= K, g = c, y = 0")
q, K, U = 0.8, 1.0, 0.1
cc = np.linspace(-0.2, 0.2, 2001); kk = np.linspace(-K, K, 2001); Cg, Kg = np.meshgrid(cc, kk, indexing='ij')
for eps in [1.0, 0.2, q*U/K, 0.05, 0.02, 0.0]:
    adm = Cg**2 + (q*Cg + eps*Kg)**2 <= U**2
    diam = Cg[adm].max() - Cg[adm].min()
    hand = 2*U if eps >= q*U/K else 2*(q*eps*K + np.sqrt((1+q*q)*U*U - eps*eps*K*K))/(1+q*q)
    print("   eps=%.3f: diam %.4f (hand %.4f) ; 2 kappa_(ii) U = %.4f ; 2 kappa_(i) U = %.4f" % (eps, diam, hand, 2*U, 2*U/np.sqrt(1+q*q)))
