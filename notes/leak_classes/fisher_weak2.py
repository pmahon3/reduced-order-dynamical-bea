# Normalised version: p=phi(y-c)(1+t sin(y/k^-1))/Z, Z=1+t*exp(-k^2/2)*sin(k c), k=1/e^2. Score in t includes -dlogZ/dt.
import numpy as np
from scipy.integrate import quad
phi=lambda y: np.exp(-y*y/2)/np.sqrt(2*np.pi)
for e in [0.5,0.3,0.2]:
    k=1/e**2
    for c in [0.0,0.37]:
        t=0.2; Z=1+t*np.exp(-k*k/2)*np.sin(k*c); dZ=np.exp(-k*k/2)*np.sin(k*c)
        p=lambda y: phi(y-c)*(1+t*np.sin(k*y))/Z
        st=lambda y: np.sin(k*y)/(1+t*np.sin(k*y))-dZ/Z
        Itt=quad(lambda y: p(y)*st(y)**2,-12+c,12+c,limit=20000)[0]
        ys=np.linspace(-12,12,1_000_001)+c; dy=ys[1]-ys[0]
        lk=p(ys)-phi(ys-c)
        dc=(-phi(ys-c)*(-(ys-c))*0)  # placeholder
        # d/dc of leak, by central difference
        h=1e-5
        pc=lambda cc: phi(ys-cc)*(1+t*np.sin(k*ys))/(1+t*np.exp(-k*k/2)*np.sin(k*cc))-phi(ys-cc)
        dlc=(pc(c+h)-pc(c-h))/(2*h)
        W1=lambda f: np.sum(np.abs(np.cumsum(f)*dy))*dy
        print('eps=%.1f c=%.2f Z-1=%.1e I_tt=%.4f W1(leak)=%.2e W1(d_c leak)=%.2e W1(d_t leak)=%.2e'%(e,c,Z-1,Itt,W1(lk),W1(dlc),W1(lk)/t))
