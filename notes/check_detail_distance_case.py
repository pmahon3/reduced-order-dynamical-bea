import numpy as np
# Theta=[1,2]^2, rho=ab, claim g=a.  Fibre c in [1,4]: a in [max(1,c/2), min(2,c)].
c=np.linspace(1,4,300001); diam=np.minimum(2,c)-np.maximum(1,c/2)
print('sup-norm distance to A_rho = half max fibre spread =', diam.max()/2, 'at c=', c[diam.argmax()])
rng=np.random.default_rng(1); N=4_000_000
def l2(a,b,bins=2000):
    cc=a*b; idx=np.minimum((np.digitize(cc,np.linspace(1,4,bins+1))-1),bins-1)
    cnt=np.bincount(idx,minlength=bins); s=np.bincount(idx,a,minlength=bins); s2=np.bincount(idx,a*a,minlength=bins)
    ok=cnt>0; condvar=np.zeros(bins); condvar[ok]=s2[ok]/cnt[ok]-(s[ok]/cnt[ok])**2
    EV=(cnt*condvar).sum()/cnt.sum(); return EV, a.var()
# measure 1: uniform in (a,b)
a=rng.uniform(1,2,N); b=rng.uniform(1,2,N); EV,V=l2(a,b)
print('uniform in (a,b):     E[Var(a|ab)]=%.5f  Var(a)=%.5f  ratio=%.3f  L2 distance=%.4f'%(EV,V,EV/V,np.sqrt(EV)))
# measure 2: uniform in (log a, log b): same models, other measure
a=np.exp(rng.uniform(0,np.log(2),N)); b=np.exp(rng.uniform(0,np.log(2),N)); EV,V=l2(a,b)
print('uniform in (log a,log b): E[Var(a|ab)]=%.5f  Var(a)=%.5f  ratio=%.3f  L2 distance=%.4f'%(EV,V,EV/V,np.sqrt(EV)))
# measure 3: most weight near (1,1), where fibres are short
a=1+rng.beta(1,8,N); b=1+rng.beta(1,8,N); EV,V=l2(a,b)
print('weight near (1,1):    E[Var(a|ab)]=%.5f  Var(a)=%.5f  ratio=%.3f  L2 distance=%.4f'%(EV,V,EV/V,np.sqrt(EV)))
# measure 4: most weight near the fibre c=2 (the longest)
a=np.clip(np.sqrt(2)*np.exp(rng.normal(0,0.12,N)),1,2); b=np.clip(2/a*np.exp(rng.normal(0,0.02,N)),1,2); EV,V=l2(a,b)
print('weight near ab=2:     E[Var(a|ab)]=%.5f  Var(a)=%.5f  ratio=%.3f  L2 distance=%.4f'%(EV,V,EV/V,np.sqrt(EV)))
