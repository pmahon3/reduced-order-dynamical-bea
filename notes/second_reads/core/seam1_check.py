# Independent second read of seam 1 (R1-R3). Does not reuse proj/meet/opnorm from the note's scripts.
import numpy as np
from collections import deque

def classes_bfs(l1, l2, w):
    """meet classes on the support of w: bipartite graph on cells, edge iff cell pair has positive mass"""
    n=len(l1); sup=[i for i in range(n) if w[i]>0]
    adj={}
    for i in sup:
        a=('1',l1[i]); b=('2',l2[i]); adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    comp={}; k=0
    for v in adj:
        if v in comp: continue
        dq=deque([v]); comp[v]=k
        while dq:
            u=dq.popleft()
            for x in adj[u]:
                if x not in comp: comp[x]=k; dq.append(x)
        k+=1
    return k

def c_svd(l1,l2,w):
    """c = (k+1)-th singular value of normalised joint table, k = number of meet classes"""
    u1=np.unique(l1); u2=np.unique(l2)
    P=np.zeros((len(u1),len(u2)))
    for i in range(len(l1)): P[np.searchsorted(u1,l1[i]),np.searchsorted(u2,l2[i])]+=w[i]
    r=P.sum(1); s=P.sum(0); keep_r=r>0; keep_s=s>0
    P=P[keep_r][:,keep_s]; Q=P/np.sqrt(r[keep_r])[:,None]/np.sqrt(s[keep_s])[None,:]
    sv=np.linalg.svd(Q,compute_uv=False); k=classes_bfs(l1,l2,w)
    return (sv[k] if len(sv)>k else 0.0), sv, k

def sqdist_to_span(z,B,w):
    """L2(w) squared distance from z to column span of B (weighted least squares)"""
    D=np.sqrt(w); coef,*_=np.linalg.lstsq(D[:,None]*B, D*z, rcond=None); r=z-B@coef
    return float((w*r*r).sum())

def ind(l):
    u=np.unique(l); return (l[:,None]==u[None,:]).astype(float)

def inter_basis(B1,B2,tol=1e-10):
    """basis of span(B1) ∩ span(B2) (plain linear algebra, full-support weights assumed)"""
    A=np.hstack([B1,-B2]); _,S,Vt=np.linalg.svd(A); null=Vt[(np.r_[S,np.zeros(Vt.shape[0]-len(S))]<tol)]
    if null.shape[0]==0: return np.zeros((B1.shape[0],0))
    return B1@null[:, :B1.shape[1]].T

# 1. Random test, independent route; also record c and degeneracy at near-equality
rng=np.random.default_rng(11); worst=-1; near=[]; maxc=0; ntest=0
for t in range(600):
    n=int(rng.integers(3,25)); l1=rng.integers(0,int(rng.integers(1,n+1)),n); l2=rng.integers(0,int(rng.integers(1,n+1)),n)
    w=rng.uniform(0.2,1,n); w/=w.sum()
    c,sv,k=c_svd(l1,l2,w); maxc=max(maxc,c)
    BW=inter_basis(ind(l1),ind(l2))
    # cross-check: dim of M∩N equals number of meet classes (R2, full support)
    assert BW.shape[1]==k, (BW.shape,k)
    # top eigenvector of P_M+P_N on W^perp attains equality: build it
    for _ in range(20):
        z=rng.normal(size=n)
        dW=sqdist_to_span(z,BW,w) if BW.shape[1] else float((w*z*z).sum())
        dM=sqdist_to_span(z,ind(l1),w); dN=sqdist_to_span(z,ind(l2),w); ntest+=1
        b=(dM+dN)/(1-c)
        if dW>1e-12:
            worst=max(worst,dW/b)
            if dW/b>0.9999: near.append((round(c,4),dM<1e-12 or dN<1e-12))
print('random claims',ntest,'max ratio LHS/bound',round(worst,6),'largest c',round(maxc,4))
print('random draws with ratio>0.9999 (c, one of d1,d2 = 0):',near[:15],'count',len(near))

# 1b. replay the note's tight script draws (seed 3) to see where ratio 1.0000 came from
def replay():
    rng=np.random.default_rng(3); out=[]
    for t in range(400):
        n=rng.integers(4,25); l1=rng.integers(0,rng.integers(1,n+1),n); l2=rng.integers(0,rng.integers(1,n+1),n)
        w=rng.uniform(0.2,1,n); w/=w.sum(); c,_,k=c_svd(l1,l2,w); BW=inter_basis(ind(l1),ind(l2))
        for _ in range(30):
            z=rng.normal(size=n); dW=sqdist_to_span(z,BW,w) if BW.shape[1] else float((w*z*z).sum())
            dM=sqdist_to_span(z,ind(l1),w); dN=sqdist_to_span(z,ind(l2),w)
            if dW>1e-12 and dW/((dM+dN)/(1-c))>0.9999:
                out.append((round(c,4),round(dM,6),round(dN,6),len(np.unique(l1)),len(np.unique(l2)),int(n)))
    return out
r=replay(); print('note seed-3 draws with ratio>0.9999: count',len(r),' distinct (c,dM,dN,#cells1,#cells2,n) first 8:',r[:8])
print('  all have c==0 and one of d1,d2==0?', all(x[0]==0 and (x[1]==0 or x[2]==0) for x in r))

# 2. Smallest nontrivial equality: Theta={0,1,2}, uniform, rho1={0,1}|{2}, rho2={0}|{1,2}, g=(-1,0,1)
l1=np.array([0,0,1]); l2=np.array([0,1,1]); w=np.ones(3)/3; z=np.array([-1.,0,1])
c,_,k=c_svd(l1,l2,w); dW=float((w*(z-(w*z).sum())**2).sum()); dM=sqdist_to_span(z,ind(l1),w); dN=sqdist_to_span(z,ind(l2),w)
print('3-point zigzag: c=%.6f d1^2=%.6f d2^2=%.6f dmeet^2=%.6f bound=%.6f'%(c,dM,dN,dW,(dM+dN)/(1-c)))

# 3. c=0, product measure: Theta={0,1}^2 uniform, rho1=x, rho2=y; g=x+y (equality), g=xy (strict)
X=np.array([0,0,1,1]); Y=np.array([0,1,0,1]); w=np.ones(4)/4
c,_,_=c_svd(X,Y,w)
for name,z in (('x+y',X+Y+0.),('xy',(X*Y)+0.)):
    dW=float((w*(z-(w*z).sum())**2).sum()); dM=sqdist_to_span(z,ind(X),w); dN=sqdist_to_span(z,ind(Y),w)
    print('product, c=%.3g, g=%s: Var=%.4f  d1^2+d2^2=%.4f (Efron-Stein)'%(c,name,dW,dM+dN))

# 4. zero-weight point breaks the point-level meet (R2/R3 in L2) and R1 in L2
l1=np.array([0,0,1]); l2=np.array([0,1,1]); w=np.array([.5,0,.5]); z=np.array([-1.,0,1])
dM=sqdist_to_span(z,ind(l1),w); dN=sqdist_to_span(z,ind(l2),w); dconst=float((w*(z-(w*z).sum())**2).sum())
print('weights (1/2,0,1/2): d1^2=%.3g d2^2=%.3g, distance^2 to functions of point-level meet (constants)=%.3g, meet classes on support=%d'%(dM,dN,dconst,classes_bfs(l1,l2,w)))

# 5. zigzag in L2 (uniform) and sup norm; c(n) vs cos(pi/(n+1))
for n in (2,3,5,11,41):
    th=np.arange(n+1); a=th//2; b=(th+1)//2; w=np.ones(n+1)/(n+1); z=th+0.
    c,_,_=c_svd(a,b,w); dW=float((w*(z-z.mean())**2).sum()); dM=sqdist_to_span(z,ind(a),w); dN=sqdist_to_span(z,ind(b),w)
    print('zigzag n=%d: c=%.6f cos(pi/(n+1))=%.6f  L2: d1^2=%.4f d2^2=%.4f dmeet^2=%.3f bound=%.3f ratio=%.3f  1/(1-c)=%.1f'%(n,c,np.cos(np.pi/(n+1)),dM,dN,dW,(dM+dN)/(1-c),dW/((dM+dN)/(1-c)),1/(1-c)))

# 6. sup-norm path bound d_meet <= L*max(d1,d2), L = max graph distance (point graph) within a meet class
def supcheck(trials=3000):
    rng=np.random.default_rng(5); worst=0
    for t in range(trials):
        n=int(rng.integers(2,16)); l1=rng.integers(0,int(rng.integers(1,n+1)),n); l2=rng.integers(0,int(rng.integers(1,n+1)),n); g=rng.normal(size=n)
        adj=[[j for j in range(n) if j!=i and (l1[i]==l1[j] or l2[i]==l2[j])] for i in range(n)]
        dist=np.full((n,n),-1)
        for s in range(n):
            dist[s,s]=0; dq=deque([s])
            while dq:
                u=dq.popleft()
                for v in adj[u]:
                    if dist[s,v]<0: dist[s,v]=dist[s,u]+1; dq.append(v)
        L=dist.max()
        half=lambda lab: max(g[lab==u].max()-g[lab==u].min() for u in np.unique(lab))/2
        comp=np.array([min(j for j in range(n) if dist[i,j]>=0) for i in range(n)])
        dm=half(comp); bnd=L*max(half(l1),half(l2))
        if bnd>0: worst=max(worst,dm/bnd)
        elif dm>1e-12: return 'FAIL'
    return worst
print('sup-norm: max d_meet/(L*max(d1,d2)) over random cases:',supcheck())
