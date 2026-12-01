"""Checks for the Prop 4 / Conclusion repairs. Each kappa_g is computed from its definition
sup{|Dg v| : ||Jv|| <= 1}, not from the closed form, unless stated."""
import numpy as np
from scipy.optimize import minimize
np.set_printoptions(precision=4, suppress=True)
rng = np.random.default_rng(1)

def kappa_def(J, Dg, R=(1e1, 1e2, 1e3, 1e4), n=200001):
    """sup |Dg v| over ||Jv|| <= 1, with ||v|| <= R: v = particular solution on the sphere + kernel part.
    Returns the value for each R; growth with R means infinite."""
    J = np.atleast_2d(J); Dg = np.asarray(Dg, float)
    d = J.shape[1]
    U, S, Vt = np.linalg.svd(J)
    r = int((S > 1e-12 * S.max()).sum()) if S.size else 0
    Vr, N = Vt[:r].T, Vt[r:].T           # row space, kernel
    out = []
    for Rr in R:
        best = 0.0
        # v = Vr diag(1/S) z with |z| = 1 (||Jv|| = 1), plus kernel part t*N with |t| <= R
        z = rng.normal(size=(n, r)); z /= np.linalg.norm(z, axis=1, keepdims=True)
        vr = z @ (Vr / S[:r]).T
        val = np.abs(vr @ Dg)
        if N.shape[1]:
            kn = np.abs(Dg @ N)          # best kernel push is |Dg N| * R along the kernel
            val = val + Rr * np.linalg.norm(kn)
        out.append(val.max())
    return out

print("== Coordinates (R9, R4): rho = theta1^3 is not a chart at 0; rho = theta1 is")
for name, Drho in (("theta1^3", np.array([0.0, 0.0])), ("theta1", np.array([1.0, 0.0]))):
    chart = np.vstack([Drho, [0.0, 1.0]])   # d(c, k)/d(theta) at 0 with k = theta2
    print(f"  rho = {name}: det d(c,k)/d(theta) at 0 = {np.linalg.det(chart):.3f}")

print("== 'largest value' (R12): binding = theta (J = 1), g = theta^2 on (-1/2, 1/2): kappa_g = |g'| = 2|theta|")
th = np.linspace(-0.5, 0.5, 100001)[1:-1]
print(f"  sup kappa_g on the open interval = {2*np.abs(th).max():.6f} -> 1, attained at no point of it")
xs = 1 / np.sqrt(2 * np.pi * np.arange(1, 6) * 50)
gp = lambda x: 2 * x * np.sin(x**-2) - 2 / x * np.cos(x**-2)
print(f"  g = x^2 sin(1/x^2), differentiable on R: |g'| at x -> 0: {np.abs(gp(xs))}  (unbounded, so no largest value)")

print("== mean-value step (R14): binding phi(theta) = (theta1, theta1^2), ker J = e2; g = sin(3 theta1) + theta1")
h = lambda t: np.sin(3 * t) + t
hp = lambda t: 3 * np.cos(3 * t) + 1
for tol in (1e-1, 1e-2, 1e-3, 1e-4):
    t0 = 0.3
    nrm = np.array([-2 * t0, 1.0]); nrm /= np.linalg.norm(nrm)
    for off in (0.5, 0.0):
        py = np.array([t0, t0**2]) + off * tol * nrm          # the data, off the image at distance off*tol
        t = np.linspace(t0 - 3 * tol, t0 + 3 * tol, 400001)
        inside = np.hypot(t - py[0], t**2 - py[1]) <= tol
        ti = t[inside]
        diam = h(ti).max() - h(ti).min()
        kap = (np.abs(hp(ti)) / np.hypot(1, 2 * ti)).max()      # kappa_g(theta) = |h'| / |(1, 2 theta1)|, sup over the set
        print(f"  data off the image by {off}*tol, tol {tol:.0e}: diam g(Theta_tol) / (2 sup kappa_g tol) = {diam / (2 * kap * tol):.5f}")

print("== Grid (R17). Theta = R^2, rho = theta1, c = theta1, k = theta2. kappa from the definition, kernel push up to R")
print("   eps = 0: observable phi = theta1, J = (1, 0), A = 1.  eps > 0: phi = (theta1 + eps*theta2, eps*theta2), A=1, C=1, L=2, L_perp=1")
claims = {"g = 3 theta1         (in A_rho, D_ker g = 0)": (lambda t: np.array([3.0, 0.0])),
          "g = theta2           (not in A_rho, D_ker g != 0)": (lambda t: np.array([0.0, 1.0])),
          "g = theta2^2 at 0    (not in A_rho, D_ker g = 0)": (lambda t: np.array([0.0, 2 * t[1]])),
          "g = theta1+theta2^2 at 0 (not in A_rho, D_ker g = 0)": (lambda t: np.array([1.0, 2 * t[1]]))}
th0 = np.array([0.0, 0.0])
for name, Dg in claims.items():
    k0 = kappa_def(np.array([[1.0, 0.0]]), Dg(th0))
    row = f"  {name}: eps=0 kappa (R=1e1..1e4) {np.round(k0, 3)}"
    for eps in (0.1, 0.01):
        J = np.array([[1.0, eps], [0.0, eps]])
        ke = kappa_def(J, Dg(th0), R=(1e1,))[0]
        row += f"; eps={eps}: {ke:.3f} (eps*kappa {eps*ke:.3f})"
    print(row)
print("  closed forms: reduced model's own for 3 theta1 = 3; (ii) with D_ker g=0: |D_C g| sqrt(L/(A L - C^2)) = 3 sqrt2 = 4.243;"
      " theta1+theta2^2: sqrt2 = 1.414; theta2: c_g = (L_perp)^(-1/2) = 1")
print("  off the point: theta2^2 at theta2 = 0.1, eps = 0:", np.round(kappa_def(np.array([[1.0, 0.0]]), np.array([0.0, 0.2])), 1), "(infinite)")

print("== Opening (R1). Observables that do not fix c: rho = (theta1, theta2) on R^3, phi = theta1, g = theta2 (constant on fibres)")
print("  kappa_g (R=1e1..1e4):", np.round(kappa_def(np.array([[1.0, 0.0, 0.0]]), np.array([0.0, 1.0, 0.0])), 1))
print("  Leak imitating c: one observable phi = theta1 + eps*theta2 (A=1, C=1, L=1, L_perp=0), g = theta1 in A_rho, eps=0.1:",
      np.round(kappa_def(np.array([[1.0, 0.1]]), np.array([1.0, 0.0])), 1))
print("  With the hypotheses (A=1, L_perp=1, eps=0.1), g = theta1:", round(kappa_def(np.array([[1.0, 0.1], [0.0, 0.1]]), np.array([1.0, 0.0]), R=(1e1,))[0], 3))

print("== Conclusion S1 (R16). Lambda(c) = N(c^2, 1) not injective, rho = theta1, g = theta1 in A_rho:")
print("  theta=(1,0) and (-1,0): means", 1.0**2, (-1.0)**2, "-> same law; g =", 1.0, -1.0, "-> g not identified")

print("== (i) gloss: at eps = 0 every observable is reduced. rho = theta1 + theta2^2, phi = phi'(rho), phi'(c) = (c, c^3)")
t = np.array([0.4, 0.7]); c = t[0] + t[1]**2
Drho = np.array([1.0, 2 * t[1]]); Dphip = np.array([[1.0], [3 * c**2]])
J = Dphip @ Drho[None, :]                                   # Jacobian in theta
P = np.linalg.inv(np.array([[1.0, 2 * t[1]], [0.0, 1.0]]))  # d theta / d(c, k), k = theta2
Jck = J @ P
print("  J in (c,k):", Jck.ravel(), " A =", (Jck[:, :1].T @ Jck[:, :1]).item(), " Dphi'^T Dphi' =", (Dphip.T @ Dphip).item())
Dg = np.cos(c) * Drho                                       # g = sin(rho)
print(f"  kappa_g from the definition {kappa_def(J, Dg, R=(1e1,))[0]:.5f}; in the reduced model |cos c|/|Dphi'| = {abs(np.cos(c))/np.linalg.norm(Dphip):.5f}")

print("== Whole-record setting (R8). OU dX = -a X dt + dW, a = 1: I_T/T from a fixed start X0 = 0 against I_1 = 1/(2a)")
a = 1.0
for T in (1.0, 10.0, 100.0):
    closed = (1 / (2 * a)) * (1 - (1 - np.exp(-2 * a * T)) / (2 * a * T))
    # independent route: Monte Carlo of E int X^2 dt (Fisher information of a, sigma = 1), Euler-Maruyama
    dt, npath = 0.01, 2000 if T < 50 else 300
    X = np.zeros(npath); acc = np.zeros(npath)
    for _ in range(int(T / dt)):
        acc += X**2 * dt
        X = X - a * X * dt + np.sqrt(dt) * rng.normal(size=npath)
    print(f"  T={T:5.0f}: I_T/T closed {closed:.4f}, Monte Carlo {acc.mean()/T:.4f}, stationary I_1 = 0.5")
print("  tolerance at 95%: tol = 1.96 T^-1/2, so (kappa tol)^2 = 3.84 c_g^2/(eps^2 T), not equal")

print("== gather* counterexample (R8): A = 1, C = 0, L = diag(1, 0), eps = 0.1, g = k2")
eps = 0.1
J = np.array([[1.0, 0.0, 0.0], [0.0, eps, 0.0]])            # J^T J = diag(1, eps^2, 0)
Lp = np.diag([1.0, 0.0]); Dk = np.array([0.0, 1.0])
print("  kappa_g (R=1e1..1e4):", np.round(kappa_def(J, np.array([0.0, 0.0, 1.0])), 1),
      "; c_g^2 with the inverse on the range:", Dk @ np.linalg.pinv(Lp) @ Dk)
print("  D_ker g = 0 case, g = c: c_g = 0 but kappa_g =", round(kappa_def(J, np.array([1.0, 0.0, 0.0]))[0], 3))

print("== s and l (R4). Unit record y ~ N(c + eps k, 1 + eps k) at k = 0: s = z, l = z + (z^2-1)/2, z = y - c")
z = rng.normal(size=2_000_000)
s, l = z, z + (z**2 - 1) / 2
for eps in (0.1, 0.01):
    I_exact = np.array([[1.0, eps], [eps, eps**2 + eps**2 / 2]])   # Fisher of N(mu, v), mu = c + eps k, v = 1 + eps k
    blocks = np.array([[np.mean(s*s), eps*np.mean(l*s)], [eps*np.mean(l*s), eps**2*np.mean(l*l)]])
    print(f"  eps={eps}: exact Fisher {I_exact.ravel()} ; blocks from E[s s], eps E[l s], eps^2 E[l l] {blocks.ravel()}")
print(f"  C = {np.mean(l*s):.3f}, L = {np.mean(l*l):.3f}, L_perp = {np.mean(l*l)-np.mean(l*s)**2:.3f}  (exact 1, 1.5, 0.5)")
T, eps = 50, 0.1
IT = T * np.array([[1.0, eps], [eps, 1.5 * eps**2]])
print(f"  eq:efficient: kernel block of I_T^-1 = {np.linalg.inv(IT)[1,1]:.4f}, 1/(T eps^2 L_perp) = {1/(T*eps**2*0.5):.4f}")

print("== eq:efficient with L_perp singular (R5, R6). c 1-dim, k 2-dim")
A = np.array([[2.0]]); C = np.array([[1.0], [0.5]]); eps, T = 0.1, 1.0
Lp_target = np.array([[1.0, 0.0], [0.0, 0.0]])
R = np.array([[1.0, 0.0], [1.0, 1.0]]) / np.sqrt(2)          # rotate so L_perp is not diagonal in k
Lp_target = R @ Lp_target @ R.T
L = Lp_target + C @ np.linalg.solve(A, C.T)
IT = T * np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
Lp = L - C @ np.linalg.solve(A, C.T)
print("  eigenvalues of L_perp:", np.linalg.eigvalsh(Lp), "; I_T invertible?", abs(np.linalg.det(IT)) > 1e-12)
print("  kernel block of pinv(I_T):\n", np.linalg.pinv(IT)[1:, 1:], "\n  pinv(L_perp)/(T eps^2):\n", np.linalg.pinv(Lp) / (T * eps**2))
d = Lp @ np.array([0.3, -1.2])                               # a vector in the range of L_perp
h = np.concatenate([[0.0], d])
f = lambda v: -(h @ v)**2 / (v @ IT @ v)
best = max(-minimize(f, rng.normal(size=3), method='Nelder-Mead', options={'xatol':1e-12,'fatol':1e-14,'maxiter':20000}).fun for _ in range(20))
print(f"  quadratic form on the range: sup (h.v)^2/(v I_T v) by search {best:.6f}; d pinv(L_perp) d/(T eps^2) {d @ np.linalg.pinv(Lp) @ d/(T*eps**2):.6f}")

print("== Proof (ii), L invertible (R13): 1000 random blocks, min eig(L) >= min eig(L_perp) > 0")
worst = np.inf
for _ in range(1000):
    r, k = rng.integers(1, 4), rng.integers(1, 4)
    B = rng.normal(size=(r + k + 2, r + k)); G = B.T @ B
    A, C, L = G[:r, :r], G[r:, :r], G[r:, r:]
    Lp = L - C @ np.linalg.solve(A, C.T)
    worst = min(worst, np.linalg.eigvalsh(L).min() - np.linalg.eigvalsh(Lp).min())
print(f"  min over cases of [min eig L - min eig L_perp] = {worst:.2e} (>= 0)")

print("== Limits item 1 (R15): linear model, fibre |k| <= K = 1, phi = (u + eps k, eps k) about 0, tol = 0.01, g = u")
tol, K = 0.01, 1.0
ks = np.linspace(-K, K, 400001)
for eps in (0.0, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 1.0):
    disc = tol**2 - (eps * ks)**2
    ok = disc >= 0
    hi = (-eps * ks[ok] + np.sqrt(disc[ok])).max(); lo = (-eps * ks[ok] - np.sqrt(disc[ok])).min()
    print(f"  eps={eps:7.4f}: diam g / tol = {(hi - lo)/tol:.4f}")
print("  (i) value 2*1 = 2; (ii) value 2*sqrt(L/(A L - C^2)) = 2*sqrt2 = 2.8284")

print("== Limits item 1, G5 not repaired: dim c = 2, dim k = 2, L_perp singular; equality iff D_C g A^-1 C^T = 0 (g in A_rho)")
agree = 0; N = 300
for i in range(N):
    eps = 0.05
    A = (lambda B: B.T @ B + 0.1*np.eye(2))(rng.normal(size=(3, 2)))
    C = rng.normal(size=(2, 2))
    n = rng.normal(size=2); n /= np.linalg.norm(n)
    Lp = np.outer(n, n)                                      # rank 1, null direction orthogonal to n
    L = Lp + C @ np.linalg.solve(A, C.T)
    M = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
    a = rng.normal(size=2)
    if i % 3 == 0:                                           # make D_C g A^-1 C^T = 0: a A^-1 C^T = 0 needs a=0 when C invertible
        C = np.zeros((2, 2)); L = Lp; M = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
    Dg = np.concatenate([a, [0.0, 0.0]])
    # kappa from the definition: J with J^T J = M
    ev, U = np.linalg.eigh(M); Jm = (U * np.sqrt(np.clip(ev, 0, None))).T
    kap = kappa_def(Jm, Dg, R=(1e3,), n=20001)[0]
    kap_i = np.sqrt(a @ np.linalg.solve(A, a))
    zero = np.abs(a @ np.linalg.solve(A, C.T)).max() < 1e-12
    strict = kap > kap_i * (1 + 1e-6)
    agree += (zero != strict)
print(f"  equality <-> D_C g A^-1 C^T = 0 held in {agree}/{N} cases (rank-1 L_perp, kappa from the definition)")

print("== §5.1 (R3): Example A, eps=0, eps0=a=b=1, v=(0,a,-b,0) in ker Drho; phi = x*^2 = eps0/(ab)")
for t in (0.25, 0.5, 0.9, 0.99):
    print(f"  t={t}: |Delta phi| = {abs(1/((1+t)*(1-t)) - 1):.3f}")
print("  along v = e_gamma (stays in the fibre): Delta phi = 0 for every t")

print("== §3.7 (R2) and §2.4 (not repaired): rho = theta1, phi = theta1, g = theta2^2, theta = 0, phi(y) = 0")
for Rr in (1.0, 10.0, 100.0):
    print(f"  fibre segment |theta2| <= {Rr}: diam g = {Rr**2:.0f}; 2 kappa_g(theta) tol = 0 (Dg(0) = 0)")

print("== G5 rerun, non-degenerate: L_perp = n n^T, C = n r^T (C != 0, w in range L_perp), dim c = dim k = 2, eps = 0.05")
eq_ok = st_ok = n_eq = n_st = 0; finite_all = True
for i in range(300):
    eps = 0.05
    A = (lambda B: B.T @ B + 0.1*np.eye(2))(rng.normal(size=(3, 2)))
    n = rng.normal(size=2); n /= np.linalg.norm(n); r = rng.normal(size=2)
    C = np.outer(n, r); L = np.outer(n, n) + C @ np.linalg.solve(A, C.T)
    M = np.block([[A, eps * C.T], [eps * C, eps**2 * L]])
    a = rng.normal(size=2)
    if i % 2 == 0:                               # a A^-1 r = 0
        q = np.linalg.solve(A, r); a = a - (a @ q) / (q @ q) * q
    Dg = np.concatenate([a, [0.0, 0.0]])
    ev, U = np.linalg.eigh(M); N = U[:, ev < 1e-10 * ev.max()]      # ker J = ker M
    finite_all &= np.abs(Dg @ N).max() < 1e-8 * np.abs(Dg).max()    # Dg vanishes on ker J: kappa finite
    k1 = np.sqrt(Dg @ np.linalg.pinv(M, rcond=1e-10) @ Dg)         # sup over the complement of ker J (Cauchy-Schwarz in M)
    kap_i = np.sqrt(a @ np.linalg.solve(A, a))
    if i % 2 == 0: n_eq += 1; eq_ok += abs(k1 - kap_i) < 1e-6 * kap_i
    else:          n_st += 1; st_ok += k1 > kap_i * (1 + 1e-6)
print(f"  kappa finite in every case: {finite_all}; equality cases (C != 0, D_C g A^-1 C^T = 0) equal to (i): {eq_ok}/{n_eq} (rel. 1e-6); other cases strictly larger: {st_ok}/{n_st}")

print("== R16 S2: rho = theta1^2 on theta1 != 0, g = theta1: Dg in rowspan Drho at theta1 = 1 (local), but global?")
print(f"  Drho(1) = {2*1.0}, Dg = 1 -> rank [Drho; Dg] = {np.linalg.matrix_rank(np.array([[2.0],[1.0]]))} = rank Drho; rho(1) = rho(-1) = 1, g = 1 vs -1 -> g not in A_rho")

print("== R7: unit-record toy at eps = 0.1: I_1 =", np.array([[1.0, 0.1], [0.1, 0.015]]).ravel(), "; data metric I_0 = Drho^T I_C Drho =", np.diag([1.0, 0.0]).ravel())
