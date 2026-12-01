import sympy as sp, itertools
# ---- Example A
e0,a,b,g,x,z,lam,u = sp.symbols('epsilon0 a b gamma x z lambda u', real=True)
F = e0*x - b*x*z; G = -g*(z - a*x**2)
# rescaling (a,b,z) -> (lam a, b/lam, lam z): x-equation unchanged, z-equation maps to lam * itself
F2 = F.subs({b:b/lam, z:lam*z}, simultaneous=True); G2 = G.subs({a:lam*a, z:lam*z}, simultaneous=True)
print("A1. F' - F =", sp.simplify(F2-F), ";  G' - lam*G =", sp.simplify(G2-lam*G))
# so if (x,z) solves the system at (a,b), (x, lam z) solves it at (lam a, b/lam): d(lam z)/dt = lam G = G2
rho = sp.Matrix([e0, a*b]); th=[e0,a,b,g]
D = rho.jacobian(th)
print("A2. 2x2 minors of Drho:", [sp.factor(D.extract([0,1],list(c)).det()) for c in itertools.combinations(range(4),2)])
R = sp.Matrix([[1,0,0,0],[0,b,a,0],[1,0,-u,0],[0,b,a,0]])
print("A3. rank R generic / b=0 / u=0:", R.rank(), R.subs(b,0).rank(), R.subs(u,0).rank(), " ker:", [list(v.T) for v in R.nullspace()])
# Deterministic Lyapunov for y=x^2: ydot=2y(e0-bz), zdot=g(ay-z); V=c1(y - y* ln y)+c2 (z-z*)^2/2
y=sp.symbols('y',positive=True)
ys=e0/(a*b); zs=e0/b
c1=g*a/(2*b); c2=1   # c2*g*a = 2 b c1
V = c1*(y-ys*sp.log(y)) + c2*(z-zs)**2/2
Vdot = sp.diff(V,y)*2*y*(e0-b*z) + sp.diff(V,z)*g*(a*y-z)
print("A4. Vdot + g (z-z*)^2 =", sp.simplify(Vdot + g*(z-zs)**2), "(c1>0 needs a*b... sign of g*a/b = g*a*b/b^2: positive iff g>0, ab>0)")
# ---- Example B
a0,Tc,T1,T2,bb,c,k,m,beta = sp.symbols('a0 T_c T1 T2 b c k m beta', real=True)
r1 = sp.Matrix([a0*(T1-Tc), bb]); r2 = sp.Matrix([a0*(T2-Tc), bb]); thB=[a0,Tc,bb,c,k]
RB = r1.jacobian(thB).col_join(r2.jacobian(thB))
print("B1. 3x3 minor on (a0,Tc,b) of stacked R:", sp.factor(RB.extract([0,1,2],[0,1,2]).det()), " rank R:", RB.rank(), " single T rank on (a0,Tc,b):", r1.jacobian(thB).rank())
zz=sp.symbols('zz',real=True)
kp=sp.symbols('kp',positive=True); bp=sp.symbols('bp',positive=True)
Iz = sp.integrate(sp.exp(-bp*kp/2*(zz-c*m**2)**2),(zz,-sp.oo,sp.oo))
print("B2. z-integral with beta,k>0:", sp.simplify(Iz), "(independent of m and c)")
