"""Example B: rank across temperatures; whether a path of m under Langevin dynamics sees (c, k)."""
import numpy as np, sympy as sp
a0, Tc, b, c, k, T1, T2 = sp.symbols('a0 Tc b c k T1 T2', real=True)
th = [a0, Tc, b, c, k]
rT = lambda T: sp.Matrix([a0*(T - Tc), b])
R = rT(T1).jacobian(th).col_join(rT(T2).jacobian(th))
print("1. stacked R over two temperatures:", R.tolist())
print("   3x3 minor on (a0,Tc,b):", sp.factor(R.extract([0, 1, 2], [0, 1, 2]).det()),
      "; rank generic:", R.subs({a0: 1, Tc: 1, T1: 0.5, T2: 2, b: 1}).rank(),
      "; a0=0:", R.subs({a0: 0, Tc: 1, T1: 0.5, T2: 2, b: 1}).rank(),
      "; T1=T2:", R.subs({a0: 1, Tc: 1, T1: 2, T2: 2, b: 1}).rank())
R1 = rT(T1).jacobian(th); print("   one temperature, rank on (a0,Tc,b):", R1.extract([0, 1], [0, 1, 2]).subs({a0: 1, Tc: 1, T1: 2}).rank())

# static marginal: z integral finite iff k > 0
mm = np.linspace(-4, 4, 4001)
def marg(a, bb, cc, kk, beta=1.0):
    zz = np.linspace(-40, 40, 8001); F = a/2*mm[:, None]**2 + bb/4*mm[:, None]**4 + kk/2*(zz[None, :] - cc*mm[:, None]**2)**2
    p = np.trapz(np.exp(-beta*F), zz, axis=1); return p/np.trapz(p, mm)
print("2. static marginal, (a,b)=(1,1): max |p(c=0,k=1) - p(c=1.5,k=4)| =", np.abs(marg(1, 1, 0, 1) - marg(1, 1, 1.5, 4)).max())

# Langevin path of m: dm = -dF/dm dt + sqrt(2/beta) dW, dz = -dF/dz dt + sqrt(2/beta) dW
def path_stats(a, bb, cc, kk, beta=1.0, n=4000, dt=2e-3, burn=5000, steps=20000, lag=250, seed=1):
    rng = np.random.default_rng(seed); m = rng.standard_normal(n)*0.7; z = cc*m**2 + rng.standard_normal(n)/np.sqrt(beta*kk)
    s = np.sqrt(2*dt/beta); buf = []
    for i in range(burn + steps):
        dFm = a*m + bb*m**3 - 2*kk*cc*m*(z - cc*m**2); dFz = kk*(z - cc*m**2)
        m, z = m - dFm*dt + s*rng.standard_normal(n), z - dFz*dt + s*rng.standard_normal(n)
        if i >= burn and (i - burn) % lag == 0: buf.append(m.copy())
    X = np.array(buf); v = X.var(); r1 = np.mean(X[1:]*X[:-1])/np.mean(X*X)
    q = X**2 - (X**2).mean(); r2 = np.mean(q[1:]*q[:-1])/np.mean(q*q)
    return v, r1, r2
print("3. Langevin path of m, a=b=1, beta=1, lag 0.5 time units; same fibre (a,b), different (c,k)")
for cc, kk in [(0.0, 1.0), (1.5, 1.0), (1.5, 4.0)]:
    v, r1, r2 = path_stats(1.0, 1.0, cc, kk)
    print(f"   c={cc}, k={kk}: var m = {v:.4f}; autocorr m at lag 0.5 = {r1:.4f}; autocorr m^2 at lag 0.5 = {r2:.4f}")
