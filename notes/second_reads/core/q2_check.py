import numpy as np
from scipy import integrate
# Q2 case: Theta=[1,2]^2, rho=ab, g=a. Given c, conditional density of a is prop. to 1/a on [max(1,c/2),min(2,c)]
# under BOTH uniform-(a,b) and uniform-(log a,log b) (Jacobian computed by hand); marginals of c differ.
def cond(c):
    lo,hi=max(1,c/2),min(2,c); Z=np.log(hi/lo); m1=(hi-lo)/Z; m2=(hi**2-lo**2)/2/Z; return Z,m1,m2
def EV(marg):  # marg(c, Z) = marginal density of c
    num=integrate.quad(lambda c: marg(c,cond(c)[0])*(cond(c)[2]-cond(c)[1]**2),1,4,points=[2],limit=200)[0]
    tot=integrate.quad(lambda c: marg(c,cond(c)[0]),1,4,points=[2],limit=200)[0]
    return num/tot
# uniform (a,b): p(a,c)=1/a on region -> marginal of c = Z(c)
ev_u=EV(lambda c,Z: Z); var_u=1/12
# log-uniform: p(a,c)=1/(c a (ln2)^2) -> marginal of c = Z(c)/c
ev_l=EV(lambda c,Z: Z/c); m=1/np.log(2); var_l=(3/2)/np.log(2)-m**2
print('uniform:     L2=%.4f ratio=%.4f'%(np.sqrt(ev_u),ev_u/var_u))
print('log-uniform: L2=%.4f ratio=%.4f'%(np.sqrt(ev_l),ev_l/var_l))
# sup-norm: half max spread
c=np.linspace(1,4,30001); print('half max spread',(np.minimum(2,c)-np.maximum(1,c/2)).max()/2)
# lognormal: ratio for g=a with log a, log b iid N(0,s^2): claimed e^{s^2/2}/(1+e^{s^2/2})
rng=np.random.default_rng(0)
for s in (0.2,1.0):
    N=400000; X=rng.normal(0,s,N); Y=rng.normal(0,s,N); S=X+Y; a=np.exp(X)
    # E[a|S] = exp(S/2 + s^2/4) exactly (X|S ~ N(S/2, s^2/2))
    ratio_mc=1-np.var(np.exp(S/2+s*s/4))/np.var(a)
    print('lognormal s=%.1f: ratio MC %.4f formula %.4f'%(s,ratio_mc,np.exp(s*s/2)/(1+np.exp(s*s/2))))
# log a under iid non-Gaussian (uniform logs): ratio exactly 1/2 by E[X|X+Y]=(X+Y)/2
def binned_ratio(a,cc,bins=400):
    q=np.quantile(cc,np.linspace(0,1,bins+1)); idx=np.clip(np.searchsorted(q,cc,side='right')-1,0,bins-1)
    cnt=np.bincount(idx,minlength=bins); s1=np.bincount(idx,a,minlength=bins); s2=np.bincount(idx,a*a,minlength=bins)
    ev=(s2-s1**2/np.maximum(cnt,1)).sum()/len(a); return ev/a.var()
la=rng.uniform(0,np.log(2),N); lb=rng.uniform(0,np.log(2),N)
print('log a, logs iid uniform: ratio %.4f (claim: exactly 1/2)'%binned_ratio(la,la+lb))
# fourth measure as in the note, then wider b-noise, then a measure near one fibre with a a function of ab
for sd in (0.02,0.2):
    a=np.clip(np.sqrt(2)*np.exp(rng.normal(0,0.12,N)),1,2); b=np.clip(2/a*np.exp(rng.normal(0,sd,N)),1,2)
    print('note measure 4, b-noise sd %.2f: ratio %.3f, sd(ab)=%.3f, corr(a,ab)=%.3f'%(sd,binned_ratio(a,a*b),np.std(a*b),np.corrcoef(a,a*b)[0,1]))
Z=rng.normal(0,0.12,N); a=np.clip(np.sqrt(2)*np.exp(Z),1,2); b=np.clip(2/a*np.exp(Z/6),1,2)
print('near fibre ab=2 but a tied to ab: ratio %.3f, sd(ab)=%.3f'%(binned_ratio(a,a*b),np.std(a*b)))
# L2 duality: kappa^2 = a (J^T J)^+ a^T vs min-norm w and sup via generalized eigen
J=rng.normal(size=(5,3))@rng.normal(size=(3,6)); w0=rng.normal(size=5); av=J.T@w0
wmin=np.linalg.pinv(J.T)@av; k2=av@np.linalg.pinv(J.T@J)@av
v=np.linalg.pinv(J)@(wmin/np.linalg.norm(wmin))  # maximiser
print('kappa: min-norm %.6f, pinv formula %.6f, attained sup %.6f'%(np.linalg.norm(wmin),np.sqrt(k2),abs(av@v)/np.linalg.norm(J@v)))
