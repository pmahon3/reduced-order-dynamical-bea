# Independent numeric checks for Definition 2 (kappa = kappa_pi), the reading of J^T,
# and Lemma 1(b).  numpy only.  Brute force = direct maximisation over sampled directions,
# an independent route from the closed forms.
import numpy as np
rng = np.random.default_rng(20261208)

def spd(n):
    B = rng.normal(size=(n, n)); return B @ B.T + 0.5*np.eye(n)

def brute_sup(Dg, J, Gphi, Gout, n=400000):
    """sup{ ||Dg v||_Gout : ||J v||_Gphi <= 1 } by sampling directions (lower bound, tight in low dim)."""
    p = J.shape[1]
    V = rng.normal(size=(n, p))
    JV = V @ J.T
    nJ = np.sqrt(np.einsum('ij,jk,ik->i', JV, Gphi, JV))
    GV = V @ Dg.T
    nG = np.sqrt(np.einsum('ij,jk,ik->i', GV, Gout, GV))
    ok = nJ > 1e-12
    return np.max(nG[ok]/nJ[ok])

print("== 1. kappa_pi = 1/sigma_min(J_pi), non-Euclidean norms on Pi and on the values of phi")
dpi, dt, d = 2, 2, 5
J1 = rng.normal(size=(d, dpi)); J2 = rng.normal(size=(d, dt))
Gphi = spd(d); Gpi = spd(dpi)
# orthogonal projection onto range(J2) in the Gphi inner product
P = J2 @ np.linalg.solve(J2.T @ Gphi @ J2, J2.T @ Gphi)
Jpi = (np.eye(d) - P) @ J1
# sigma_min(J_pi) = min ||J_pi dpi||_Gphi over ||dpi||_Gpi = 1  -> generalised eigenproblem
A = Jpi.T @ Gphi @ Jpi
w = np.linalg.eigvals(np.linalg.solve(Gpi, A)).real
smin = np.sqrt(w.min())
J = np.hstack([J1, J2]); Dpi = np.hstack([np.eye(dpi), np.zeros((dpi, dt))])
print("   closed form 1/sigma_min      :", 1/smin)
print("   brute sup over (dpi,dt)       :", brute_sup(Dpi, J, Gphi, Gpi))
# the 'least over dt' sentence
dp = rng.normal(size=dpi)
dt_star = -np.linalg.solve(J2.T @ Gphi @ J2, J2.T @ Gphi @ J1 @ dp)
r = J1 @ dp + J2 @ dt_star
print("   min_dt ||J1 dpi + J2 dt||     :", np.sqrt(r @ Gphi @ r), " ||J_pi dpi|| :", np.sqrt((Jpi@dp) @ Gphi @ (Jpi@dp)))

print("== 2. sigma_min(J_pi) = 0: a pi-direction that retuning undoes")
J1b = J1.copy(); J1b[:, 0] = J2 @ np.array([0.3, -1.2])      # first pi column in range(J2)
Jpib = (np.eye(d) - P) @ J1b
wb = np.linalg.eigvals(np.linalg.solve(Gpi, Jpib.T @ Gphi @ Jpib)).real
print("   sigma_min^2 =", wb.min(), " -> 1/sigma_min = inf")
v = np.concatenate([[1.0, 0.0], -np.array([0.3, -1.2])])
Jb = np.hstack([J1b, J2])
print("   v=(dpi,dt) with ||Jv|| =", np.linalg.norm(Jb @ v), " and ||dpi|| =", np.sqrt(v[:2] @ Gpi @ v[:2]), " -> sup is +inf")

print("== 3. reading of J^T: scalar g, Gram G_Theta on Theta, Gram Gphi on values")
p = 3; d = 4
J = rng.normal(size=(d, p)); Dg = rng.normal(size=(1, p))
Gth = spd(p); Gphi = spd(d)
truth = brute_sup(Dg, J, Gphi, np.eye(1))**2
M_form = J.T @ Gphi @ J                         # matrix of the form v -> ||Jv||^2
Jadj = np.linalg.solve(Gth, J.T @ Gphi)         # adjoint of J in (G_Theta, Gphi)
M_adj = Jadj @ J
Dg_adj = np.linalg.solve(Gth, Dg.T)             # adjoint (Riesz) of Dg
print("   brute kappa_g^2                                   :", truth)
print("   Dg (J^T Gphi J)^-1 Dg^T      [form matrix]        :", (Dg @ np.linalg.solve(M_form, Dg.T)).item())
print("   Dg (J*J)^-1 Dg^T   [J* adjoint, Dg^T transpose]   :", (Dg @ np.linalg.solve(M_adj, Dg.T)).item())
print("   Dg (J*J)^-1 Dg*    [all adjoints]                 :", (Dg @ np.linalg.solve(M_adj, Dg_adj)).item())
print("   J*J symmetric as a matrix? ", np.allclose(M_adj, M_adj.T))
vv = rng.normal(size=p)
print("   ||Jv||^2 =", (J@vv) @ Gphi @ (J@vv), "  v^T (J*J) v =", vv @ M_adj @ vv, "  v^T (J^T Gphi J) v =", vv @ M_form @ vv)

print("== 4. Lemma 1(b): sup{|d v| : v^T M v <= 1} = (d M^-1 d^T)^(1/2)")
M = spd(3); dd = rng.normal(size=(1, 3))
L = np.linalg.cholesky(M)
print("   closed form:", np.sqrt((dd @ np.linalg.solve(M, dd.T)).item()),
      "  brute:", brute_sup(dd, L.T, np.eye(3), np.eye(1)))

print("== 5. Lemma 1(b): finite iff Dg vanishes on ker J (rank-deficient J)")
J = rng.normal(size=(4, 2)) @ rng.normal(size=(2, 3))     # rank 2 in R^3
U_, s_, Vt = np.linalg.svd(J); n = Vt[-1]                 # ker J
Dg_ok = (rng.normal(size=(1, 3)) @ (np.eye(3) - np.outer(n, n)))
Dg_bad = Dg_ok + 0.1*n
eta = s_[1]
b_ok = brute_sup(Dg_ok, J, np.eye(4), np.eye(1), n=200000)
print("   Dg n = 0: brute sup =", b_ok, " <= ||Dg||/eta =", np.linalg.norm(Dg_ok)/eta,
      "  pinv form:", np.sqrt((Dg_ok @ np.linalg.pinv(J.T@J) @ Dg_ok.T).item()))
for s in [1e2, 1e4, 1e6]:
    v = Vt[0] + s*n
    print("   Dg n != 0: v = v0 + s n, s=%g: |Dg v|/||Jv|| = %g" % (s, abs((Dg_bad@v).item())/np.linalg.norm(J@v)))
