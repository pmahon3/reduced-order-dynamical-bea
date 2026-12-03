import numpy as np
exec(open('seam1_check.py').read().split('# 1. Random test')[0])
for r in (0.5,0.9):
    print('r=',r,' predicted 2sqrt(r)/(1+r)=%.6f'%(2*np.sqrt(r)/(1+r)))
    for n in (5,11,41,101,201):
        th=np.arange(n+1); a=th//2; b=(th+1)//2; w=r**th; w/=w.sum(); z=th+0.
        c,_,_=c_svd(a,b,w); dW=float((w*(z-(w*z).sum())**2).sum()); dM=sqdist_to_span(z,ind(a),w); dN=sqdist_to_span(z,ind(b),w)
        print('  n=%d c=%.6f 1/(1-c)=%.2f  L2: dmeet^2=%.4f d1^2+d2^2=%.4f bound=%.4f | sup: d_meet=%.1f d1=d2=0.5'%(n,c,1/(1-c),dW,dM+dN,(dM+dN)/(1-c),n/2))
# uniform: eigenvalues of K=(PM+PN)/2 vs 1/2+1/2 cos(pi k/(n+1))
for n in (4,5):
    th=np.arange(n+1); a=th//2; b=(th+1)//2; w=np.ones(n+1)/(n+1)
    def P(l):
        u=np.unique(l); B=(l[:,None]==u[None,:]).astype(float); return B@np.linalg.inv(B.T@B)@B.T
    ev=np.sort(np.linalg.eigvalsh((P(a)+P(b))/2)); pred=np.sort(0.5+0.5*np.cos(np.pi*np.arange(n+1)/(n+1)))
    print('uniform n=%d max|eig - (1/2+1/2cos(pi k/(n+1)))|=%.2e'%(n,abs(ev-pred).max()))
