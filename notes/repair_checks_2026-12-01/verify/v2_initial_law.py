# S2-R4: relative entropy of stationary OU record laws, computed as KL of the full Gaussian vector
# of samples (dense covariances, logdet+trace), no chain rule, no Girsanov.
import numpy as np
s=0.8; th=1.0; thp=1.5
def cov(theta,n,h):
    v=s**2/(2*theta); i=np.arange(n)
    return v*np.exp(-theta*h*np.abs(i[:,None]-i[None,:]))
def kl(S0,S1):
    n=len(S0); L1=np.linalg.cholesky(S1)
    _,ld0=np.linalg.slogdet(S0); _,ld1=np.linalg.slogdet(S1)
    tr=np.trace(np.linalg.solve(S1,S0))
    return 0.5*(tr-n+ld1-ld0)
d=thp-th
pi_kl=0.5*(s**2/(2*th)/(s**2/(2*thp))-1-np.log((s**2/(2*th))/(s**2/(2*thp))))
for T,h in ((1,0.002),(2,0.002),(4,0.004)):
    n=int(round(T/h))+1
    k=kl(cov(th,n,h),cov(thp,n,h))
    disp=T*d**2/(4*th)   # (T/2) E_theta |s^-1 (F_th' - F_th)|^2 = (T/2) d^2 Var/s^2
    print(f"T={T} h={h}: full KL={k:.5f}  display={disp:.5f}  diff={k-disp:.5f}  KL(pi_th||pi_th')={pi_kl:.5f}")
