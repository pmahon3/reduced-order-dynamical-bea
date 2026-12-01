import numpy as np
from kap import kappa
print("== S2-R7: binding theta1, g=theta1+theta2^2, at 0 ==")
J=np.array([[1.,0.]]); Dg0=np.array([1.,0.])
print(" Dg(0) on kerJ=e2:", Dg0@np.array([0,1.]), "; g(0,s)-g(0,0) at s=0.1,0.01,0.001:",[s**2 for s in (0.1,0.01,0.001)])

print("== S2 Every-backward display, case (a): binding theta1 on (-2,2)^2, g=sin(theta2)^2, hat theta=0, tol=0.01 ==")
Dg=lambda th: np.array([0., 2*np.sin(th[1])*np.cos(th[1])])
print(" kappa_g(0) for R=10,100,1000:",[round(kappa(J,Dg(np.zeros(2)),R),6) for R in (10,100,1000)])
t2=np.linspace(-2,2,40001); print(" diam g over Theta_tol (theta1 in [-0.01,0.01], theta2 free):", (np.sin(t2)**2).max()-(np.sin(t2)**2).min())
print(" kappa_g at theta2=0.5 (R=10,100,1000):",[round(kappa(J,Dg(np.array([0,0.5])),R),2) for R in (10,100,1000)])

print("== case (b), and 'neighbourhood of constant rank': binding cos(theta) on (0.3,3.0)u(3.3,6.0), g=theta, phi(y)=0, tol=0.01 ==")
th=np.concatenate([np.linspace(0.3,3.0,300001),np.linspace(3.3,6.0,300001)])
inT=np.abs(np.cos(th))<=0.01
kap_pt=1/np.abs(np.sin(th))
print(" rank of J=-sin: min |sin| on set =",np.abs(np.sin(th)).min().round(4)," (constant rank 1)")
print(" diam g over Theta_tol =",th[inT].max()-th[inT].min()," ; 2*sup_set kappa*tol =",2*kap_pt.max()*0.01," ; 2*sup_{Theta_tol} kappa*tol =",2*kap_pt[inT].max()*0.01)
th1=th[(th>0.3)&(th<3.0)]; i1=np.abs(np.cos(th1))<=0.01
print(" on the connected piece (0.3,3.0): diam =",th1[i1].max()-th1[i1].min()," vs 2 sup kappa tol over Theta_tol =",2*(1/np.abs(np.sin(th1[i1]))).max()*0.01)

print("== confidence of the first step: y~N(theta*,1/n), n=100, tol=1.96/sqrt(n) ==")
rng=np.random.default_rng(5); y=rng.normal(0.3,0.1,400000); print(" P(theta* in Theta_tol)=",np.mean(np.abs(y-0.3)<=0.196))

print("== P4-R3: rho=theta1+theta2^2, phi'=id, Lambda injective, eps=0, v=e2 in ker Drho(0) ==")
for t in (0.1,0.5,1,3,10): print("  t=",t," |phi(Psi(0+t e2))-phi(Psi(0))| =",t**2)
print("  Example A: a=b=1, v=(0,a,-b,0): ab along line =",[(1+t)*(1-t) for t in (0.25,0.5,0.9)])

print("== P4-R12: binding theta on (-1,1), g=theta^3/3: kappa=theta^2 ==")
g=np.linspace(-1,1,200001)[1:-1]; print(" max over interior grid:",(g**2).max()," attained? no point of (-1,1) has kappa=1")
# bound with supremum: phi(y)=0.985, tol=0.01 => Theta_tol=[0.975,0.995]
a,b=0.975,0.995; print(" diam g over [0.975,0.995] =",(b**3-a**3)/3," <= 2*sup*tol =",2*1*0.01)
x=np.array([1e-1,3e-2,1e-2,3e-3]); gp=2*x*np.sin(1/x**2)-2/x*np.cos(1/x**2); print(" g=x^2 sin(1/x^2): |g'| samples",np.abs(gp).round(1))
