import numpy as np
rng=np.random.default_rng(1); N=600000
def binned(a,cc,bins=600):
    q=np.quantile(cc,np.linspace(0,1,bins+1)); idx=np.clip(np.searchsorted(q,cc,side='right')-1,0,bins-1)
    cnt=np.bincount(idx,minlength=bins); s1=np.bincount(idx,a,minlength=bins); s2=np.bincount(idx,a*a,minlength=bins)
    ev=(s2-s1**2/np.maximum(cnt,1)).sum()/len(a); return np.sqrt(ev), ev/a.var()
a=1+rng.beta(1,8,N); b=1+rng.beta(1,8,N); print('row3 near (1,1): L2 %.4f ratio %.3f'%binned(a,a*b))
a=np.clip(np.sqrt(2)*np.exp(rng.normal(0,0.12,N)),1,2); b=np.clip(2/a*np.exp(rng.normal(0,0.02,N)),1,2); print('row4 near ab=2: L2 %.4f ratio %.3f'%binned(a,a*b))
