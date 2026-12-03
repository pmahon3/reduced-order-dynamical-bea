import numpy as np, importlib.util, sys
spec=importlib.util.spec_from_file_location('s','seam1_check.py')
src=open('seam1_check.py').read().split('# 1. Random test')[0]; exec(src)
rng=np.random.default_rng(3); rows=[]
for t in range(400):
    n=rng.integers(4,25); l1=rng.integers(0,rng.integers(1,n+1),n); l2=rng.integers(0,rng.integers(1,n+1),n)
    w=rng.uniform(0.2,1,n); w/=w.sum(); c,_,k=c_svd(l1,l2,w); BW=inter_basis(ind(l1),ind(l2))
    for _ in range(30):
        z=rng.normal(size=n); dW=sqdist_to_span(z,BW,w) if BW.shape[1] else float((w*z*z).sum())
        dM=sqdist_to_span(z,ind(l1),w); dN=sqdist_to_span(z,ind(l2),w)
        if dW>1e-12: rows.append((dW/((dM+dN)/(1-c)),c,min(dM,dN)/dW))
r=np.array(rows); hi=r[r[:,0]>0.9999]
print('ratio>0.9999:',len(hi),' max c among them',hi[:,1].max(),' max min(d1^2,d2^2)/dmeet^2',hi[:,2].max())
nt=r[r[:,1]>0.05]; print('cases with c>0.05:',len(nt),' max ratio',nt[:,0].max(),' median',np.median(nt[:,0]))
