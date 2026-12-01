"""Independent check of Example C (written from eq:ou, not from the drafter's scripts)."""
import numpy as np, sympy as sp
from scipy.linalg import solve_continuous_lyapunov, expm

# 1. symbolic spectrum from eq:ou: (i w I + M) X = noise
a,d,m,mp,sx,sz,w = sp.symbols('alpha delta mu muprime sigma_x sigma_z omega', real=True)
M = sp.Matrix([[a,m],[mp,d]])
H = (sp.I*w*sp.eye(2)+M).inv()
row = H[0,:]
S = sp.simplify((row*sp.diag(sx**2,sz**2)*row.H)[0,0])
paper = (sx**2*w**2+(d**2*sx**2+m**2*sz**2))/((a*d-m*mp-w**2)**2+w**2*(a+d)**2)
print("1. spectrum minus eq:sxx simplifies to:", sp.simplify(S-paper))

# Push u on z: stationary mean solves M mean = (0,u)
u = sp.symbols('u')
mean = M.inv()*sp.Matrix([0,u])
print("   mean shift of x under push u on z:", sp.simplify(mean[0]))

# 2. rho and stacked R with the push
th = [a,d,m,mp,sx,sz]
rho = sp.Matrix([a+d, a*d-m*mp, sx**2, d**2*sx**2+m**2*sz**2])
Drho = rho.jacobian(th)
minors = [Drho.extract([0,1,2,3],list(c)).det() for c in __import__('itertools').combinations(range(6),4)]
g = sp.factor(sp.gcd_list([sp.expand(x) for x in minors if x!=0]))
print("2. gcd of 4x4 minors of Drho:", g)
pt = {a:1,d:2,m:1,mp:sp.Rational(1,2),sx:1,sz:1}
R = Drho.col_join(sp.Matrix([mean[0]]).subs(u,1).jacobian(th))
Rn = R.subs(pt)
print("   rank R at (1,2,1,.5,1,1), u=1:", Rn.rank(), " kernel:", [list(v.T) for v in Rn.nullspace()])
for name,idx in [('mu',2),("mu'",3),('sigma_z',5)]:
    Dg = sp.zeros(1,6); Dg[idx]=1
    print(f"   rank [R;D{name}] =", Rn.col_join(Dg).rank())

# 3. numerical pair: same x-autocovariance and same mean shift
def acov(al,de,mu,mup,s1,s2,taus):
    A = np.array([[al,mu],[mup,de]],float)
    P = solve_continuous_lyapunov(-A, -np.diag([s1**2,s2**2]))
    return np.array([(expm(-A*t)@P)[0,0] for t in taus])
def shift(al,de,mu,mup): return -mu/(al*de-mu*mup)
taus = np.linspace(0,10,201)
# own construction of the second point: keep mu=1, s=3, p=1.5, q=5 ; pick alpha=1.2
al2=1.2; de2=3-al2; mup2=(al2*de2-1.5)/1.0; sz2=np.sqrt(5-de2**2)
p1=(1,2,1,0.5,1,1); p2=(al2,de2,1,mup2,1,sz2)
print("3. second point:", np.round(p2,6))
c1,c2=acov(*p1,taus),acov(*p2,taus)
print("   max |acov1-acov2| over tau in [0,10]:", np.abs(c1-c2).max(), " acov1(0)=",c1[0])
print("   mean shifts:", shift(*p1[:4]), shift(*p2[:4]))
print("   eigenvalues of M at both:", np.linalg.eigvals(np.array([[1,1],[.5,2]])), np.linalg.eigvals(np.array([[al2,1],[mup2,de2]])))
# also the drafter's reported 0.66 and 1.327
p3=(1.2,1.8,1,0.66,1,1.327)
print("   drafter's rounded pair: max acov gap", np.abs(acov(*p3,taus)-c1).max(), "shift", shift(*p3[:4]))

# 4. cancellation set: mu=0, delta=2 vs 3
q1=(1,2,0,0.5,1,1); q2=(1,3,0,0.5,1,1)
print("4. mu=0, delta 2 vs 3: max acov gap", np.abs(acov(*q1,taus)-acov(*q2,taus)).max())
# cancellation with mu != 0: double eigenvalue 2: alpha=3, delta=1, mu=1, mu'=-1, sz^2=3
r1=(3,1,1,-1,1,np.sqrt(3)); r2=(2,5,0,0,1,1)   # one-pole OU with rate 2 (alpha=2, mu=0, any delta)
print("   (3,1,1,-1,1,sqrt3) vs one-pole rate 2: max acov gap", np.abs(acov(*r1,taus)-acov(*r2,taus)).max())
# off the set: injectivity sample check -- different rho, does acov differ? (just one illustration)
# common-root condition: q = sigma_x^2 lambda^2 for an eigenvalue lambda of M
lam = sp.symbols('lam')
cp = sp.expand((M - lam*sp.eye(2)).det())
res = sp.factor(sp.resultant(cp, sp.expand(d**2*sx**2+m**2*sz**2 - sx**2*lam**2), lam))
print("   resultant (common root) =", res)

# 5. stability: trace>0 and det>0 <=> both eigenvalues of -M in left half plane (random check)
rng=np.random.default_rng(0); bad=0
for _ in range(20000):
    A=rng.normal(size=(2,2))*2
    hur = np.all(np.linalg.eigvals(-A).real<0)
    cond = (np.trace(A)>0) and (np.linalg.det(A)>0)
    bad += hur!=cond
print("5. trace/det vs Hurwitz mismatches in 20000 random 2x2:", bad)
