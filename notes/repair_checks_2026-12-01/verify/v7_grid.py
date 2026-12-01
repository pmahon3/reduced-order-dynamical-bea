import numpy as np
from kap import kappa
print("== P4-R17 grid. rho=theta1 (c=theta1,k=theta2), theta=0. eps=0: observable theta1. eps>0: observables (theta1+eps*theta2, 2*eps*theta2) ==")
def J(e): return np.array([[1.,0.]]) if e==0 else np.array([[1.,e],[0.,2*e]])
# J^T J = [[1,e],[e,5e^2]] -> A=1, C=1, L=5, Lperp=4
claims={'theta1 (in A_rho)':np.array([1.,0.]),'theta2 (Dker!=0)':np.array([0.,1.]),
        'theta1+theta2^2 at 0 (not in A_rho, Dker=0)':np.array([1.,0.]),'theta1+theta2^2 at theta2=0.1 (Dker!=0)':np.array([1.,0.2])}
for name,Dg in claims.items():
    row=[]
    for e in (0,0.1,0.01):
        ks=[kappa(J(e),Dg,R) for R in (1e2,1e3,1e4)]
        row.append(("inf" if ks[-1]>5*ks[0]+1e-9 else f"{ks[-1]:.4f}"))
    e=0.1; w=Dg[1]-e*Dg[0]*1*1; cf=np.sqrt(Dg[0]**2+w**2/(e**2*4))
    print(f" {name:45s} eps=0:{row[0]:>8s}  eps=.1:{row[1]:>8s}  eps=.01:{row[2]:>8s}  (closed form eps=.1: {cf:.4f})")
print(" theta2: eps*kappa at eps=0.01 ->", 0.01*kappa(J(0.01),np.array([0.,1.]),1e5), " c_g = Lperp^-1/2 =",0.5)
print("== 'Every differentiable g in A_rho has D_ker g=0' without D rho onto: rho=theta1^3 on R^2, g=theta1=rho^(1/3) ==")
Drho0=np.array([0.,0.]); Dg=np.array([1.,0.]); print(" Drho(0)=",Drho0," ker = R^2; Dg(0) e1 =",Dg@np.array([1,0]))
print(" with phi'=id: J(0)=Drho(0)=0; kappa_g(0) for R=10,100:",[kappa(np.zeros((1,2)),Dg,R) for R in (10,100)])
