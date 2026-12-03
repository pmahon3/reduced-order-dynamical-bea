import numpy as np
exec(open(__file__.replace('tight','angle')).read().split('worst=-1e9')[0])
rng=np.random.default_rng(3); ratios=[]; nontriv=0; tot=0
for t in range(400):
    n=rng.integers(4,25); l1=rng.integers(0,rng.integers(1,n+1),n); l2=rng.integers(0,rng.integers(1,n+1),n)
    w=rng.uniform(0.2,1,n); w/=w.sum(); PM,PN=proj(l1,w),proj(l2,w); PW=proj(meet(l1,l2),w)
    c=opnorm(PM@PN-PW,w)
    if c>1-1e-9: continue
    for _ in range(30):
        z=rng.normal(size=n); dW=nrm(z-PW@z,w)**2; b=(nrm(z-PM@z,w)**2+nrm(z-PN@z,w)**2)/(1-c); tot+=1
        if dW>1e-12: nontriv+=1; ratios.append(dW/b)
r=np.array(ratios); print('non-trivial',nontriv,'of',tot,'  ratio dist_W^2/bound: max %.4f  median %.3f'%(r.max(),np.median(r)))
