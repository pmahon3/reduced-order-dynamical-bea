import numpy as np
rng=np.random.default_rng(2)
def proj(labels,w):
    # orthogonal projection in L2(w) onto functions constant on the cells of `labels`
    n=len(labels); P=np.zeros((n,n))
    for c in np.unique(labels):
        idx=np.where(labels==c)[0]; P[np.ix_(idx,idx)]=w[idx][None,:]/w[idx].sum()
    return P
def meet(l1,l2):
    # connected components of the graph joining points that share a cell of either partition
    n=len(l1); parent=list(range(n))
    def f(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for L in (l1,l2):
        for c in np.unique(L):
            idx=np.where(L==c)[0]
            for j in idx[1:]: parent[f(j)]=f(idx[0])
    return np.array([f(i) for i in range(n)])
def opnorm(A,w):
    # operator norm in L2(w): conjugate by D^{1/2}
    D=np.sqrt(w); B=(D[:,None]*A)/D[None,:]; return np.linalg.norm(B,2)
def nrm(z,w): return np.sqrt((w*z*z).sum())
worst=-1e9; worst_id=-1e9; cases=0; maxc=0
for t in range(400):
    n=rng.integers(4,25); k1=rng.integers(1,n+1); k2=rng.integers(1,n+1)
    l1=rng.integers(0,k1,n); l2=rng.integers(0,k2,n)
    w=rng.uniform(0.2,1,n); w/=w.sum()
    PM,PN=proj(l1,w),proj(l2,w); PW=proj(meet(l1,l2),w)
    c=opnorm(PM@PN-PW,w); maxc=max(maxc,c)
    # identity ||P'_M + P'_N|| = 1 + c on the complement of W
    I=np.eye(n); Q=I-PW
    lhs=opnorm(Q@(PM+PN)@Q,w); worst_id=max(worst_id,abs(lhs-(1+c)) if c>1e-12 or lhs>1e-12 else 0)
    if c>1-1e-9: continue
    for _ in range(30):
        z=rng.normal(size=n)
        dW=nrm(z-PW@z,w)**2; dM=nrm(z-PM@z,w)**2; dN=nrm(z-PN@z,w)**2
        worst=max(worst, dW-(dM+dN)/(1-c)); cases+=1
print('claims tested',cases,'  max of dist_W^2 - (dist_M^2+dist_N^2)/(1-c):',worst,'  (must be <= 0)')
print('max |  ||P_M+P_N|| on complement of W  -  (1+c) |:',worst_id,'  largest c seen',maxc)
# sup-norm zigzag: Theta={0..n}, rho1 pairs (2k,2k+1), rho2 pairs (2k+1,2k+2), g(i)=i
for n in (5,11,41):
    th=np.arange(n+1); l1=th//2; l2=(th+1)//2; m=meet(l1,l2)
    half=lambda L: max((th[L==c].max()-th[L==c].min()) for c in np.unique(L))/2
    print('n=%d: sup-norm distance under rho1 %.1f, rho2 %.1f, both (meet) %.1f, meet classes %d'%(n,half(l1),half(l2),half(m),len(np.unique(m))))
