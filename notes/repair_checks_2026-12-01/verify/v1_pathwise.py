# Independent check of S2-R2: eq:carried with noise, noisy-flow U vs noiseless-flow U.
# dX = F(X)dt + s dW, F(x)=sin(2x)-0.5x. Euler-Maruyama Y with coarse step; exact X from Y_0, same W.
# U(T,r) by central finite differences of the flow (not the variational equation).
import numpy as np
F=lambda x: np.sin(2*x)-0.5*x
s=0.7; T=1.5; x0=0.2; K=30
def run(N, seed):
    rng=np.random.default_rng(seed)
    # Brownian path on finest grid 4*N_max then subsample for consistency across N
    Nmax=24000
    dWf=rng.normal(0,np.sqrt(T/Nmax),Nmax); Wf=np.concatenate([[0],np.cumsum(dWf)])
    W=Wf[::Nmax//N]; dt=T/N; t=np.linspace(0,T,N+1)
    m=N//K  # fine steps per EM step
    # EM path Y on fine grid (Ito process with A_r=F(Y_{t_k}))
    Y=np.empty(N+1); A=np.empty(N+1); Y[0]=x0
    for k in range(K):
        i0=k*m; yk=Y[i0]
        for j in range(1,m+1):
            Y[i0+j]=yk+F(yk)*(t[i0+j]-t[i0])+s*(W[i0+j]-W[i0])
        A[i0:i0+m]=F(yk)
    A[N]=A[N-1]
    Wmid=lambda i: 0.5*(W[i]+W[i+1])
    def flow(z0, i_start, noisy):
        # integrate Z'=F(Z+sW) (noisy) or x'=F(x) from fine index i_start, vectorised over starts
        z=z0.copy(); act=np.zeros_like(z,dtype=bool)
        for i in range(N):
            act|=(i_start==i)
            if noisy:
                w0,w1,w2=s*W[i],s*Wmid(i),s*W[i+1]
            else: w0=w1=w2=0.0
            k1=F(z+w0);k2=F(z+0.5*dt*k1+w1);k3=F(z+0.5*dt*k2+w1);k4=F(z+dt*k3+w2)
            z=np.where(act,z+dt/6*(k1+2*k2+2*k3+k4),z)
        return z+ (s*W[N] if noisy else 0.0)
    # exact X from Y0 (noisy): Z0 = Y0 - s W0 = Y0
    XT=flow(np.array([x0]),np.array([0]),True)[0]
    lhs=Y[N]-XT
    idx=np.arange(0,N,1); res=A[idx]-F(Y[idx])
    d=1e-5
    out={}
    for noisy in (True,False):
        st=Y[idx]-(s*W[idx] if noisy else 0.0)
        zp=flow(st+d,idx,noisy); zm=flow(st-d,idx,noisy)
        U=(zp-zm)/(2*d)
        out[noisy]=np.sum(U*res)*dt   # left-point rule on fine grid
    return lhs,out[True],out[False]
for seed in (11,12,13):
    for N in (1500,3000,6000):
        l,rn,r0=run(N,seed)
        print(f"seed {seed} N {N}: Y_T-X_T={l:+.6e}  noisyU={rn:+.6e} (err {abs(rn-l):.1e})  noiselessU={r0:+.6e} (err {abs(r0-l):.1e})")
