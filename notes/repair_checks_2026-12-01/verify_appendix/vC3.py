import numpy as np
# Whittle information per unit time: (1/4pi) int dlogS dlogS^T dw, own finite differences of eq:sxx
def S(t,w):
    a,d,m,mp,sx,sz=t
    return (sx**2*w**2+d**2*sx**2+m**2*sz**2)/((a*d-m*mp-w**2)**2+w**2*(a+d)**2)
t0=np.array([1,2,1,0.5,1,1.0])
for W in (25,50,100,200):
    w=np.linspace(-W,W,400001); h=1e-6
    G=np.array([(np.log(S(t0+h*e,w))-np.log(S(t0-h*e,w)))/(2*h) for e in np.eye(6)])
    I=(G[:,None,:]*G[None,:,:]).sum(-1)*(w[1]-w[0])/(4*np.pi)
    ev=np.linalg.eigvalsh(I)
    print(f"|w|<={W}: I_sx,sx={I[4,4]:.2f}  eigenvalues {np.array2string(ev,precision=3)}  rank(rel 1e-9)={np.sum(ev>1e-9*ev.max())}")
# noisy escape at ab<0 (Euler-Maruyama on eq:small with noise sigma on x)
rng=np.random.default_rng(1)
for (a,b) in [(1,1),(-1,1)]:
    e0,g,s,dt=1.0,10.0,0.45,1e-3; n=200
    x=np.zeros(n); z=np.zeros(n); esc=np.zeros(n,bool)
    for k in range(int(50/dt)):
        live=~esc
        dx=(e0*x-b*x*z)*dt+s*np.sqrt(dt)*rng.normal(size=n); dz=-g*(z-a*x**2)*dt
        x=np.where(live,x+dx,x); z=np.where(live,z+dz,z)
        esc|= ~np.isfinite(x) | (np.abs(x)>1e3)
        x=np.where(esc,0,x); z=np.where(esc,0,z)
    print(f"ab={a*b}: paths with |x|>1e3 by t=50: {esc.sum()}/{n}")
