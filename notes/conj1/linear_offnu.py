# Same linear pair, start z0 = a x0 + d (fixed, off nu). KY outer term: E x_t ~ e^{tL_eff}x0 + eps*Phi(x0,z0)*d/dx(e^{tLbar}x)(x0)
# with Phi = b(z - a x); layer v1 ~ e^{-t/eps} negligible at t=1.
import numpy as np
from scipy.linalg import expm
k,a,b,D,s,x0,d,t=2.0,1.0,1.0,0.5,1.0,1.0,1.0,1.0
lam0=k-a*b
for eps in [0.02,0.01,0.005,0.0025]:
    M=np.array([[-k,b],[a/eps,-1/eps]])
    me=(expm(M*t)@np.array([x0,a*x0+d]))[0]
    lam=lam0*(1-eps*a*b)
    p_conj=x0*np.exp(-lam*t)
    p_ky=p_conj+eps*b*d*np.exp(-lam0*t)
    print(f"{eps:.4f}  err conj-only {p_conj-me:+.2e}   err conj+eps*Phi term {p_ky-me:+.2e}")
