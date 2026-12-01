"""Example C: rank of D rho, the push condition, injectivity of Lambda, I_1 at a sampling.
Point (alpha, delta, mu, mu', sx, sz) = (1, 2, 1, 0.5, 1, 1), the point of notes/check_efficient_information.py."""
import numpy as np, sympy as sp
from scipy.linalg import solve_continuous_lyapunov as lyap, expm

al, de, mu, mp, sx, sz, u = sp.symbols('alpha delta mu mup sx sz u', real=True)
th = [al, de, mu, mp, sx, sz]
rho = sp.Matrix([al + de, al*de - mu*mp, sx**2, de**2*sx**2 + mu**2*sz**2])
Drho = rho.jacobian(th)
pt = {al: 1, de: 2, mu: 1, mp: sp.Rational(1, 2), sx: 1, sz: 1}
print("1. rank D rho at the point:", Drho.subs(pt).rank())
# where does rank drop? 4x4 minors
minors = [sp.factor(Drho.extract(list(range(4)), list(c)).det()) for c in __import__('itertools').combinations(range(6), 4)]
nz = [m for m in minors if m != 0]
print("   gcd of all 4x4 minors:", sp.factor(sp.gcd_list(nz)))
for name, sub in [("mu=0", {mu: 0}), ("sx=0", {sx: 0})]:
    print("   rank with", name, "generic else:", Drho.subs(sub).subs({k: v for k, v in pt.items() if k not in sub}).rank())

# 2. push condition: mean shift m = -mu u / p
mean = -mu*u/(al*de - mu*mp)
R = Drho.col_join(sp.Matrix([mean]).jacobian(th))
Rp = R.subs(pt).subs(u, 1)
print("2. rank R (4 spectral + mean) at the point, u=1:", Rp.rank())
for gname, g in [("mu", mu), ("mu'", mp), ("sz", sz), ("alpha", al), ("delta/p", de/(al*de - mu*mp))]:
    Dg = sp.Matrix([g]).jacobian(th).subs(pt)
    print(f"   g = {gname:8s}: rank [R;Dg] = {Rp.col_join(Dg).rank()}  ({'in' if Rp.col_join(Dg).rank()==Rp.rank() else 'NOT in'} row span)")
ns = Rp.nullspace()
print("   kernel of R:", [list(v.T) for v in ns])

# explicit pair: same rho and same mu, different mu', sz
def acov(a, d, m, mpr, s1, s2, taus):
    A = np.array([[a, m], [mpr, d]]); P = lyap(A, np.diag([s1**2, s2**2]))
    return np.array([(expm(-A*t) @ P)[0, 0] for t in taus]), np.linalg.inv(A)
taus = [0, .1, .5, 1, 2, 4]
c1, Ai1 = acov(1, 2, 1, .5, 1, 1, taus)
# trade at fixed mu=1: alpha=1.2, delta=1.8, p = 1.5 -> mu' = (1.2*1.8-1.5)/1 ; sz^2 = (5 - 1.8^2)/1
a2, d2 = 1.2, 1.8; mp2 = (a2*d2 - 1.5)/1; sz2 = np.sqrt(5 - d2**2)
c2, Ai2 = acov(a2, d2, 1, mp2, 1, sz2, taus)
print("   pair with mu = 1 in both: mu' =", 0.5, mp2, " sz =", 1, round(sz2, 4))
print("   acov 1:", np.round(c1, 8)); print("   acov 2:", np.round(c2, 8))
print("   mean shift per unit push on z: ", -Ai1[0, 1], -Ai2[0, 1])

# 3. Lambda injective? mu = 0: x autonomous OU with rate alpha
c3, _ = acov(1, 2, 0, .5, 1, 1, taus); c4, _ = acov(1, 3, 0, .5, 1, 1, taus)
print("3. mu=0, delta=2 vs delta=3: acov", np.round(c3, 8), np.round(c4, 8))
print("   rho differs:", [1+2, 1*2, 1, 4], [1+3, 1*3, 1, 9])
# cancellation set with mu != 0: alpha=3, delta=1, mu=1, mu'=-1, sz^2 = 3 sx^2 (double eigenvalue 2, q = 4)
c5, _ = acov(3, 1, 1, -1, 1, np.sqrt(3), taus)
print("   alpha=3,delta=1,mu=1,mu'=-1,sz=sqrt3: acov", np.round(c5, 8), " vs one-pole", np.round([np.exp(-2*t)*c5[0] for t in taus], 8))
# find a second rho with the same law at that point: one-pole OU with rate 2 and the same variance: e.g. mu=0, alpha=2, sx^2 = 2*2*var
var = c5[0]; c6, _ = acov(2, 5, 0, 0.3, np.sqrt(4*var), 1, taus)
print("   mu=0, alpha=2, sx^2=4 var:          acov", np.round(c6, 8))

# 4. I_1 at a sampling: exact Gaussian information of n samples at interval dt, per unit time
def info(t0, dt, n):
    def cov(t):
        a, d, m, mpr, s1, s2 = t; A = np.array([[a, m], [mpr, d]]); P = lyap(A, np.diag([s1**2, s2**2]))
        r = np.array([(expm(-A*dt*k) @ P)[0, 0] for k in range(n)])
        return r[np.abs(np.subtract.outer(np.arange(n), np.arange(n)))]
    S0 = cov(t0); Si = np.linalg.inv(S0); dS = []
    for i in range(6):
        h = 1e-6; tp = np.array(t0, float); tm = tp.copy(); tp[i] += h; tm[i] -= h
        dS.append((cov(tp) - cov(tm))/(2*h))
    I = np.array([[0.5*np.trace(Si @ dS[i] @ Si @ dS[j]) for j in range(6)] for i in range(6)])
    return I/(n*dt)
t0 = [1, 2, 1, .5, 1, 1]
print("4. exact information per unit time, x sampled at interval dt, n = 400 samples")
for dt in (0.2, 0.1, 0.05):
    I = info(t0, dt, 400); ev = np.linalg.eigvalsh(I)
    print(f"   dt={dt}: I_sx,sx per unit time = {I[4,4]:.3f}; eigenvalues {np.array2string(ev, precision=4)}; rank (rel 1e-8) = {np.sum(ev > 1e-8*ev.max())}")
# Whittle continuous, sx entry vs cutoff
for W in (50, 100, 200):
    om = np.linspace(-W, W, 400001)
    def S(t):
        a, d, m, mpr, s1, s2 = t
        return (s1**2*om**2 + d**2*s1**2 + m**2*s2**2)/((a*d - m*mpr - om**2)**2 + om**2*(a + d)**2)
    h = 1e-6; tp = np.array(t0, float); tm = tp.copy(); tp[4] += h; tm[4] -= h
    dl = (np.log(S(tp)) - np.log(S(tm)))/(2*h)
    print(f"   continuous Whittle, |omega|<={W}: I_sx,sx = {np.trapz(dl*dl, om)/(4*np.pi):.2f}")
