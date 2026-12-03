import numpy as np
exec(open('seam1_check.py').read().split('# 1. Random test')[0])
def Pproj(B,w):  # L2(w)-orthogonal projection matrix onto span B (columns)
    G=B.T@(w[:,None]*B); return B@np.linalg.pinv(G)@(B.T*w[None,:])
def opn(A,w): D=np.sqrt(w); return np.linalg.norm((D[:,None]*A)/D[None,:],2)
rng=np.random.default_rng(7); md=0; mdc=0
for t in range(300):
    n=int(rng.integers(3,20)); l1=rng.integers(0,int(rng.integers(1,n+1)),n); l2=rng.integers(0,int(rng.integers(1,n+1)),n)
    w=rng.uniform(0.2,1,n); w/=w.sum(); c,_,k=c_svd(l1,l2,w)
    PM=Pproj(ind(l1),w); PN=Pproj(ind(l2),w); BW=inter_basis(ind(l1),ind(l2)); PW=Pproj(BW,w)
    md=max(md,abs(opn(PM@PN-PW,w)-c))
    # per-class maximal correlation: second singular value within each meet class
    lab=np.array([None]*n)
    # classes via BW columns: points in same class have identical rows in an indicator basis of W
    Wn=Pproj(BW,w); keys=[tuple(np.round(Wn[i],8)) for i in range(n)]
    cls={};[cls.setdefault(kk,[]).append(i) for i,kk in enumerate(keys)]
    best=0
    for idx in cls.values():
        idx=np.array(idx); ww=w[idx]/w[idx].sum(); cc,sv,kk=c_svd(l1[idx],l2[idx],ww); best=max(best,sv[1] if len(sv)>1 else 0)
    mdc=max(mdc,abs(best-c))
print('max |c_svd - ||P_M P_N - P_W|| | =',md,'   max |c - max per-class maximal correlation| =',mdc)
