import sympy as sp
m,z,a,b,c,k,be,c2,k2=sp.symbols('m z a b c k beta c2 k2',real=True)
kp=sp.symbols('kp',positive=True); bp=sp.symbols('bp',positive=True)
F=a*m**2/2+b*m**4/4+kp/2*(z-c*m**2)**2
I=sp.integrate(sp.exp(-bp*kp/2*(z-c*m**2)**2),(z,-sp.oo,sp.oo))
print('integral over z of the slaved factor:', sp.simplify(I), '; depends on m:', sp.simplify(sp.diff(I,m))!=0)
