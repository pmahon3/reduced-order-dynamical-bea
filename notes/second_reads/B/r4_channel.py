"""Second read of R4: does the cap argument survive the channel for large n?
Omega' = R^2 minus (closed unit disc U {x>=0,|y|<=W}). Records u_j.theta, data [-50, r_j].
For an (n-1)-subfamily P_j (a convex polygon), P_j meets Omega' iff one of the convex pieces
P_j∩{x<=0}, P_j∩{y>=W}, P_j∩{y<=-W} has a vertex of norm > 1 (max of a convex function over a polytope is at a vertex;
strictness at the boundary ignored, margins reported).
Case A: regular inscribed n-gon, circumradius R, rotated so one side faces angle 0 (the channel).
Case B: repaired: inscribed polygon with vertices at +-30 deg and the remaining n-2 vertices spread on the arc from 30 to 330 deg."""
import numpy as np, itertools, sys
W=0.05; LOW=-50.0
from scipy.spatial import HalfspaceIntersection
from scipy.optimize import linprog
def verts(rows):
    A=np.array([a for a,b in rows]); b=np.array([b for a,b in rows])
    # Chebyshev centre for an interior point
    nr=np.linalg.norm(A,axis=1)
    res=linprog([0,0,-1],A_ub=np.c_[A,nr],b_ub=b,bounds=[(None,None),(None,None),(0,None)])
    if res.status!=0 or res.x[2]<1e-12: return []
    hs=HalfspaceIntersection(np.c_[A,-b],res.x[:2])
    return list(hs.intersections)
def polygon_from_vertices(phis,R):
    P=R*np.c_[np.cos(phis),np.sin(phis)]; n=len(P); U=[];r=[]
    for i in range(n):
        p,q=P[i],P[(i+1)%n]; mid=(p+q)/2; nrm=mid/np.linalg.norm(mid)
        U.append(nrm); r.append(nrm@p)
    return np.array(U),np.array(r)
def best_margin(U,r,idx):
    base=[(U[k],r[k]) for k in idx]+[(-U[k],-LOW) for k in idx]
    best=-1
    for extra in [(np.array([1.,0.]),0.0),(np.array([0.,-1.]),-W),(np.array([0.,1.]),-W)]:
        V=verts(base+[extra])
        if V: best=max(best,max(np.linalg.norm(v) for v in V)-1)
    return best
def check(U,r):
    n=len(U)
    full=verts([(U[k],r[k]) for k in range(n)]+[(-U[k],-LOW) for k in range(n)])
    fullmax=max(np.linalg.norm(v) for v in full)
    worst=min(best_margin(U,r,[k for k in range(n) if k!=j]) for j in range(n))
    return fullmax,worst
for n in [int(a) for a in sys.argv[1:]]:
    R=1-1e-7
    phis=2*np.pi*(np.arange(n)+0.5)/n  # side 0 between -pi/n and pi/n: faces angle 0
    U,r=polygon_from_vertices(phis,R); fm,w=check(U,r)
    print(f"A regular n={n}: full max|v|={fm:.7f}; worst (n-1)-subfamily margin (>0 means a witness in Omega') = {w:+.5f}")
    phis=np.linspace(np.deg2rad(30),np.deg2rad(330),n)
    phis=np.mod(phis,2*np.pi); phis=np.sort(phis)
    U,r=polygon_from_vertices(phis,R); fm,w=check(U,r)
    rots=[]
    for off in np.linspace(0,2*np.pi/n,9)[:-1]:
        U2,r2=polygon_from_vertices(2*np.pi*np.arange(n)/n+off,R); rots.append(check(U2,r2)[1])
    print(f"A' regular n={n}, best over 8 rotations: worst margin = {max(rots):+.5f}")
    print(f"B repaired n={n}: full max|v|={fm:.7f}; worst margin = {w:+.5f}")
