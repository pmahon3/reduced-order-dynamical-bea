# Generic 1-D slow variable: KY (3.41) integrand L2(u1t) vs the conjecture's operator, before averaging.
# u1t solves (3.34): L1 u1t = (L2bar - L2) u0. If D = D(x): (L2 - L2bar)u0 = (F - Fbar) u0', so u1t = Phi u0'.
# If D = D(x,z): u1t = Phi u0' + Psi u0'' with Psi = (-L1)^{-1}(D - Dbar).
import sympy as sp
x,z=sp.symbols('x z'); u=sp.Function('u')(x)
F=sp.Function('F')(x,z); Phi=sp.Function('Phi')(x,z); Psi=sp.Function('Psi')(x,z)
Dx=sp.Function('D')(x); Dxz=sp.Function('Dz')(x,z)
L2=lambda g,D: F*sp.diff(g,x)+D*sp.diff(g,x,2)
e=sp.expand(L2(Phi*sp.diff(u,x),Dx))
for n in (1,2,3): print(f"D=D(x): coefficient of u^({n}):", sp.factor(e.coeff(sp.diff(u,x,n))))
e2=sp.expand(L2(Phi*sp.diff(u,x)+Psi*sp.diff(u,x,2),Dxz))
for n in (3,4): print(f"D=D(x,z): coefficient of u^({n}):", sp.factor(e2.coeff(sp.diff(u,x,n))))
