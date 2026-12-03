# Linear slow-fast pair, averaging scaling, finite horizon.
# dx = (-k x + b z) dt + sqrt(2D) dW ; dz = -(1/eps)(z - a x) dt + sqrt(s/eps) dW'
# Start x0 fixed, z0 ~ nu_{x0} = N(a x0, s/2). Compare exact one-time law of x_t
# with OU predictions: (i) averaging, (ii) Conjecture 1 L_eff, (iii) P-S 11.1 transcription.
import numpy as np
from scipy.linalg import expm
k,a,b,D,s,x0=2.0,1.0,1.0,0.5,1.0,1.0
def exact(eps,t):
    M=np.array([[-k,b],[a/eps,-1/eps]]); Q=np.diag([2*D,s/eps])
    # stable route: P(t) = Pinf + e^{Mt}(P0 - Pinf)e^{M^T t}, with M Pinf + Pinf M^T + Q = 0
    from scipy.linalg import solve_continuous_lyapunov
    Pinf=solve_continuous_lyapunov(M,-Q); Phi=expm(M*t)
    m0=np.array([x0,a*x0]); P0=np.diag([0.0,s/2])
    m=Phi@m0; P=Pinf+Phi@(P0-Pinf)@Phi.T
    return m[0],P[0,0]
def ou(lam,c,t):
    return x0*np.exp(-lam*t), c/lam*(1-np.exp(-2*lam*t))
t=1.0
print("eps   | err_mean avg  conj  PS   | err_var avg  conj  PS")
for eps in [0.04,0.02,0.01,0.005,0.0025]:
    me,ve=exact(eps,t)
    lam0=k-a*b
    preds={'avg':(lam0,D),
           'conj':(lam0*(1-eps*a*b), D*(1-2*eps*a*b)+eps*b*b*s/2),
           # P-S 11.1 transcription: drift eps<(F-Fbar).grad Phi> = 0 here (Phi=b(z-ax), (F-Fbar)=b(z-ax), grad_x Phi=-ab -> <b(z-ax)>(-ab)=0),
           # diffusion eps<(F-Fbar) x Phi> = eps b^2 s/2; no F̄<∇Φ>, no D terms
           'PS':(lam0, D+eps*b*b*s/2)}
    row=[]
    for key in ['avg','conj','PS']:
        mp,vp=ou(*preds[key],t); row.append((mp-me,vp-ve))
    print(f"{eps:7.4f} | "+"  ".join(f"{r[0]:+.2e}" for r in row)+" | "+"  ".join(f"{r[1]:+.2e}" for r in row))
