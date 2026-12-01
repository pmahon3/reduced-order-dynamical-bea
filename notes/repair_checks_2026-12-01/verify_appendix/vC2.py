import sympy as sp, itertools, numpy as np
a,d,m,mp,sx,sz=sp.symbols('alpha delta mu muprime sigma_x sigma_z', real=True)
th=[a,d,m,mp,sx,sz]
rho=sp.Matrix([a+d,a*d-m*mp,sx**2,d**2*sx**2+m**2*sz**2]); D=rho.jacobian(th)
for pt in [(1,2,0,0,1,1),(1,0,1,-1,1,0),(1,2,0,0.5,1,1),(1,2,1,0.5,1,1)]:
    print("rank Drho at",pt,"=",D.subs(dict(zip(th,pt))).rank(), " q =", rho[3].subs(dict(zip(th,pt))))
mins=[sp.factor(D.extract([0,1,2,3],list(c)).det()) for c in itertools.combinations(range(6),4)]
mins=[x for x in mins if x!=0]
print("nonzero 4x4 minors:"); [print("  ",x) for x in mins]
# rank-drop set with sx != 0: divide out sx and solve
red=[sp.factor(sp.cancel(x/sx)) for x in mins]
sol=sp.solve(red,[a,d,m,mp,sz],dict=True)
print("solutions of all minors=0 (sx != 0):",sol)
