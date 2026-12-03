"""Second read: R5 witnesses and minimax non-attainment; R7 K3 minimax point; B3b mirror pairs (used by R6).
Defeats: a stated witness failing; R5 inf attained at finite c; K3 minimiser differing from (0,t,2-t,0);
B3b: whole family meeting on the grid, or a (2m-1)-subfamily empty at a = z_i."""
import numpy as np
from scipy.optimize import minimize
e=np.exp
# R5 plane
print("R5 plane: e^1 =",e(1),"> 1.1, so A1∩A2 empty")
# R5 space witnesses (open intervals (1,2),(1,2),(-0.1,5))
r3=lambda a,b,c: e(a)+e(b)+e(c)
print("R5 {1,3} witness rho3 =",r3(1.2,-10,-10)," {2,3}:",r3(-10,1.2,-10)," {1,2}: a=b=1.5 ok; triple lower bound 2e =",2*e(1))
# minimax value with closed data: F = max(d(a,[1,2]), d(b,[1,2]), max(0, rho3-5)); profile over c
def F(x):
    a,b,c=x; d=lambda s,lo,hi: max(lo-s,0,s-hi)
    return max(d(a,1,2),d(b,1,2),d(r3(a,b,c),-0.1,5))
for c in [0,-2,-5,-10,-20]:
    best=min(minimize(lambda z: F([z[0],z[1],c]),x0,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12}).fun for x0 in ([0.9,0.9],[1,1],[0.5,0.5]))
    print(f"  R5 min over (a,b) at c={c}: {best:.8f}")
# limit: solve 1-a = 2e^a - 5
from scipy.optimize import brentq
a=brentq(lambda a:1-a-(2*e(a)-5),0,1); print("  limit c->-inf value t* =",1-a,"at a=b=",a)
# K3
def G(x):
    a,b,c,d=x
    return max(np.hypot(a,b),np.hypot(b-2,c),np.hypot(c-2,d))
best=None
for s in range(20):
    x0=np.random.default_rng(s).normal(size=4)*2
    r=minimize(G,x0,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12,'maxiter':20000})
    if best is None or r.fun<best.fun: best=r
t=4-2*np.sqrt(2); print("K3 min",best.fun,"at",np.round(best.x,5),"; predicted",t,"at (0,",t,",",2-t,",0)")
# B3b mirror pairs, sigma=0.8, r=1 (delta=r^2), c in middle of window D^2<=2c<D^2+2Dr
sig=0.8; r=1.0
for m in [2,3,4,5]:
    z=2*sig*r*np.arange(1,m+1); D=z[-1]-z[0]; c=(D**2+ (D**2+2*D*r))/4 if m>1 else 1
    delta=r**2; q=lambda i,a:(a-z[i])**2-c-delta
    U=c/2
    def meet(a,drop=None):
        lo=[];hi=[]
        for i in range(m):
            for sgn,k in ((-1,2*i),(1,2*i+1)):
                if k==drop: continue
                ctr=-sgn*q(i,a)/2  # rho=b - q/2 -> b in q/2 +- U ; rho=b+q/2 -> b in -q/2 +- U
                ctr= q(i,a)/2 if sgn==-1 else -q(i,a)/2
                lo.append(ctr-U); hi.append(ctr+U)
        return max(lo)-min(hi)  # <=0 means meet
    A=np.linspace(z[0]-D-10,z[-1]+D+10,2_000_001)
    full=min(meet(a) for a in [0]) # placeholder
    # vectorised full-family spread
    Q=np.array([q(i,A) for i in range(m)]); spread=np.max(np.abs(Q),axis=0)-c  # meet iff max|q|<=c
    sub=max(min(meet(z[i],drop=k) for i in range(m)) for k in range(2*m))
    print(f"B3b m={m}: full family min over grid of (max|q_i|-c) = {spread.min():+.4f} (>0 empty); worst drop, best named witness a=z_i: {sub:+.4f} (<=0 meets)")
