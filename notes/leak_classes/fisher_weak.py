# Leak small with first derivatives in a weak (bounded-Lipschitz / W1) metric, Fisher kernel block O(1).
# p_{c,t}(y)=phi(y-c)(1+t sin(y/e^2)), rho=c, Lambda(c)=N(c,1). Kernel coordinate t.
import numpy as np
from scipy.integrate import quad
phi=lambda y: np.exp(-y*y/2)/np.sqrt(2*np.pi)
for e in [0.5,0.3,0.2]:
    k=1/e**2; t=0.2; c=0.0
    Itt=quad(lambda y: phi(y-c)*np.sin(k*y)**2/(1+t*np.sin(k*y)),-12,12,limit=20000)[0]
    # W1 distance between p_{c,t} and phi(.-c): integral of |CDF difference|
    ys=np.linspace(-12,12,2_000_001); dy=ys[1]-ys[0]
    diff=phi(ys-c)*t*np.sin(k*ys); F=np.cumsum(diff)*dy
    W1=np.sum(np.abs(F))*dy
    # derivative in t of the leak, W1: same with t->1
    W1t=W1/t
    print('eps=%.2f  I_tt=%.4f  W1(leak)=%.2e  W1(d_t leak)=%.2e  (eps^2=%.2e)'%(e,Itt,W1,W1t,e**2))
