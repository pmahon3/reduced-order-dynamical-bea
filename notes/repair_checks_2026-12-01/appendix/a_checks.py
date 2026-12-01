"""Example A: rank of D rho and of R; the z-rescaling as an exact symmetry; the 7.5%, 14%, 40% and 6% of the text.
The information part is notes/check_efficient_information.py (gate E) with np.trapz kept (numpy 1.26) and the save removed."""
import numpy as np, sympy as sp
from scipy.integrate import cumulative_trapezoid

e0, a, b, g, u, x, z, lam, t = sp.symbols('eps0 a b gamma u x z lambda t', real=True)
th = [e0, a, b, g]
rho = sp.Matrix([e0, a*b]); D = rho.jacobian(th)
print("1. D rho =", D.tolist(), "; 2x2 minors:", [sp.factor(D.extract([0, 1], list(c)).det()) for c in __import__('itertools').combinations(range(4), 2)])
print("   rank at a=b=0:", D.subs({a: 0, b: 0}).rank(), "; at a=0,b=1:", D.subs({a: 0, b: 1}).rank(), "; at a=b=1:", D.subs({a: 1, b: 1}).rank())
R = sp.Matrix([[1, 0, 0, 0], [0, b, a, 0], [1, 0, -u, 0], [0, b, a, 0]])
print("2. rank R: u=1,b=1:", R.subs({u: 1, b: 1, a: 1}).rank(), "; u=1,b=0,a=1:", R.subs({u: 1, b: 0, a: 1}).rank(), "; u=0:", R.subs({u: 0, b: 1, a: 1}).rank())
for name, gg in [("a", a), ("b", b), ("gamma", g)]:
    Dg = sp.Matrix([[sp.diff(gg, v) for v in th]]).subs({u: 1, a: 1, b: 1})
    Rn = R.subs({u: 1, a: 1, b: 1}); print(f"   g={name}: rank [R;Dg]={Rn.col_join(Dg).rank()} vs rank R={Rn.rank()}")
# 3. exact symmetry: w = z/lambda with (a,b) -> (lambda a, b/lambda): x-equation and z-equation
fx = e0*x - b*x*z; fz = -g*(z - a*x**2)
fx2 = (e0*x - (b/lam)*x*(lam*z)); fz2 = (-g*(lam*z - lam*a*x**2))/lam
print("3. rescaled system minus original: dx:", sp.simplify(fx2 - fx), " dz:", sp.simplify(fz2 - fz),
      " (z -> lambda z, a -> lambda a, b -> b/lambda leaves the x-path law unchanged, start z(0) rescaled too)")

xs = np.linspace(-2.6, 2.6, 8001)
def model(th, sg):
    E0, p, G = th; x0 = E0*xs - p*xs**3
    return x0*(1 + 2*p*xs**2/G) + 3*p*sg**2*xs/G, (sg**2/2)*(1 + 2*p*xs**2/G)**2
def gateE(G, E0=1.0, p=1.0, sg=0.45):
    thv = np.array([E0, p, G]); f, Dd = model(thv, sg)
    pot = cumulative_trapezoid(f/Dd, xs, initial=0.0); pi = np.exp(pot - pot.max())/Dd; pi /= np.trapz(pi, xs)
    dF = []
    for i in range(3):
        h = 1e-5*max(1.0, abs(thv[i])); tp = thv.copy(); tm = thv.copy(); tp[i] += h; tm[i] -= h
        dF.append((model(tp, sg)[0] - model(tm, sg)[0])/(2*h))
    w = pi/(2*Dd); I = np.array([[np.trapz(dF[i]*dF[j]*w, xs) for j in range(3)] for i in range(3)])
    diag = I[2, 2]; eff = 1/np.linalg.inv(I)[2, 2]
    coef = np.linalg.solve(I[:2, :2], I[:2, 2]); resid = dF[2] - coef[0]*dF[0] - coef[1]*dF[1]
    dd = dF[2]**2*w; de = resid**2*w
    m = np.abs(xs) < 0.7
    return diag, eff, eff/diag, np.trapz(dd*m, xs)/np.trapz(dd, xs), np.trapz(de*m, xs)/np.trapz(de, xs), np.linalg.eigvalsh(I)
print("4. drift information, eps0=a=b=1, sigma=0.45 (eq:leakynoise, x continuously recorded, sigma known, drift only)")
for G in (10., 20., 40., 80.):
    d, e, r, sd, se, ev = gateE(G)
    print(f"   gamma={G:4.0f}: I_gg={d:.4e} L_perp={e:.4e} ratio={r:.3f}; share |x|<0.7: diagonal {sd:.2f}, efficient {se:.2f}; eigenvalues of 3x3 I: {np.array2string(ev, precision=3)}")
