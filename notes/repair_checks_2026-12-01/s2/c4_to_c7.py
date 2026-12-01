import numpy as np
rng = np.random.default_rng(0)

print("### c4: whole-record display after Lemma 1 (x' = th x, no noise)")
th, thh, x0, t = 0.5, 0.6, 1.0, 2.0
s = np.linspace(0, t, 200001)
for xh0 in [x0, 1.1]:
    xhat = xh0*np.exp(thh*s)                 # record curve
    r = (thh - th)*xhat                      # residual in model th
    rhs = -np.trapz(np.exp(th*(t-s))*r, s)   # -int U r
    lhs = x0*np.exp(th*t) - xh0*np.exp(thh*t)  # Delta phi(th) = x_th(t) - xhat(t)
    print(f"xhat(0)={xh0}: Delta phi {lhs:+.6f}   -int U r {rhs:+.6f}   diff {lhs-rhs:+.2e}")
# J = d x_th(t)/d th via eq:sensitivity vs finite difference
fdJ = (x0*np.exp((th+1e-6)*t) - x0*np.exp((th-1e-6)*t))/2e-6
print(f"J: sensitivity t x0 e^(th t) = {t*x0*np.exp(th*t):.6f}, finite difference {fdJ:.6f}")

print("\n### c5: Lemma 1 proof, eta, J = 0, and the norm on the parameters")
worst = 0.0
for trial in range(2000):
    m, n, q = 3, 5, 2
    J = rng.normal(size=(m, 2)) @ rng.normal(size=(2, n))      # rank 2
    Dg = rng.normal(size=(q, m)) @ J                           # vanishes on ker J
    kg = np.linalg.norm(Dg @ np.linalg.pinv(J), 2)             # sup ||Dg v|| over ||Jv||<=1
    sv = np.linalg.svd(J, compute_uv=False); eta = sv[sv > 1e-10].min()
    bound = np.linalg.norm(Dg, 2)/eta
    worst = max(worst, kg/bound)
    if trial == 0:
        V = rng.normal(size=(n, 200000)); V /= np.linalg.norm(J @ V, axis=0)
        print(f"one case: kappa_g {kg:.5f} (sampled sup {np.linalg.norm(Dg@V,axis=0).max():.5f}), ||Dg||/eta {bound:.5f}")
print(f"2000 random rank-2 J: max kappa_g / (||Dg||/eta) = {worst:.4f}  (<= 1 expected)")
J0 = np.zeros((3, 5)); Dg0 = np.zeros((2, 5))
print("J = 0: nonzero singular values:", np.linalg.svd(J0, compute_uv=False)[np.linalg.svd(J0, compute_uv=False) > 0],
      "; Dg must be 0; kappa_g = sup ||0 v|| = 0")
# norm dependence
J1 = rng.normal(size=(4, 2)); J2 = rng.normal(size=(4, 1)); Dg = rng.normal(size=(1, 3))
def kappa(J1, J2):
    P = J2 @ np.linalg.pinv(J2); Jp = (np.eye(4)-P) @ J1
    return 1/np.linalg.svd(Jp, compute_uv=False).min()
def kappa_g(J, Dg): return np.linalg.norm(Dg @ np.linalg.pinv(J), 2) if np.linalg.matrix_rank(J) == J.shape[1] else np.nan
S = np.diag([1.0, 1000.0])       # pi_2 measured in a unit 1000 times smaller
print(f"kappa with Euclidean norm on Pi: {kappa(J1, J2):.4f};  after rescaling pi_2 by 1000: {kappa(J1 @ S, J2):.4f}")
L = np.diag([1.0, 1000.0, 1.0]); J = np.hstack([J1, J2])
print(f"kappa_g before: {kappa_g(J, Dg):.6f};  after the same change of parameter coordinates: {kappa_g(J @ L, Dg @ L):.6f}")
# random inner product on Theta via linear change of coordinates
Lr = rng.normal(size=(3, 3))
print(f"kappa_g after a random linear change of parameter coordinates: {kappa_g(J @ Lr, Dg @ Lr):.6f}")

print("\n### c6a: 'the same across them' (binding theta1, g = theta2^2, at 0)")
for s_ in [1e-1, 1e-2, 1e-3]:
    print(f"on Theta_0: g(0,{s_}) - g(0,0) = {s_**2:.1e};  ratio to |dtheta| = {s_:.1e}")
print("Dg(0) e2 = 0 at 0, g varies on Theta_0 at second order; at theta2=1, Dg e2 = 2.")

print("\n### c6b: the 'Every backward error' display")
# (i) binding theta1 on Theta=(-1,1)^2, g=theta2^2, hat theta = 0, y: phi(y)=0, tol=0.01
tol = 0.01
th2 = np.linspace(-1, 1, 2001)
print(f"(i) kappa_g at hat theta=0: 0, so 2 kappa_g tol = 0; sup over Theta_tol of |g - g'| = {th2.max()**2 - 0:.3f}")
# (ii) binding theta^2 on Theta = R\{0}, g = theta, phi(y)=1
y = 1.0
both = np.array([np.sqrt(y+tol), np.sqrt(y-tol), -np.sqrt(y-tol), -np.sqrt(y+tol)])
kmax = 1/(2*np.sqrt(y-tol))
print(f"(ii) Theta=R\\0: diameter {both.max()-both.min():.5f}, 2 kappa_g tol (kappa_g max on Theta_tol) {2*kmax*tol:.5f}")
print(f"     Theta=(0,inf): diameter {np.sqrt(y+tol)-np.sqrt(y-tol):.7f} <= {2*kmax*tol:.7f}")
# (iii) confidence: y ~ N(theta*, 1/n), tol = 1.96/sqrt(n)
n = 100; ts = 0.3; reps = 200000
ybar = ts + rng.normal(0, 1/np.sqrt(n), reps)
print(f"(iii) P(theta* in Theta_tol(y)) at tol 1.96/sqrt(n): {np.mean(np.abs(ybar-ts) <= 1.96/np.sqrt(n)):.4f}")

print("\n### c7: the system outside the model class")
# model N(theta,1), Theta = (-inf, 0) open; system N(1,1); n = 100, tol = 0.196
ybar = 1.0 + rng.normal(0, 0.1, reps)
empty = np.mean(ybar - 0.196 >= 0)
print(f"Theta_tol(y) empty in {empty:.4f} of {reps} replicates; no theta* exists, so 'theta* in Theta_tol(y)' is not a statement")
