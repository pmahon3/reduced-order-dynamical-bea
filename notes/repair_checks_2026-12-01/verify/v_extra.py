import numpy as np
print("== P4-R6: singular Lperp; kernel block of pinv(I_T) vs Lperp^+/(T eps^2) ==")
rng=np.random.default_rng(3); e=0.1; T=2.0
A=np.array([[2.0]]); C=np.array([[0.7],[0.3],[0.0]])     # dim c=1, dim k=3
n=rng.normal(size=(3,1)); Lp=np.eye(3)-n@n.T/(n.T@n)    # rank 2
L=Lp+C@np.linalg.inv(A)@C.T
I=T*np.block([[A,e*C.T],[e*C,e**2*L]])
P=np.linalg.pinv(I)[1:,1:]; Q=np.linalg.pinv(Lp)/(T*e**2)
print(" max|P-Q| as matrices:",np.abs(P-Q).max().round(4))
for _ in range(3):
    d=Lp@rng.normal(size=3)   # in range of Lperp
    h=np.concatenate([[0],d]); print("  d in range: h pinv(I) h =",h@np.linalg.pinv(I)@h," d Lp^+ d/(T e^2) =",d@Q@d)
d=n[:,0]; h=np.concatenate([[0],d]); print("  d in ker Lperp: h pinv(I) h =",h@np.linalg.pinv(I)@h,", but sup (h.v)^2/v'Iv is infinite since (0,d) not in range(I)")
print("== P4-R14: binding (cos t1, sin t1) on (-pi/2,pi/2)xR, g=t1, kappa=1, phi(y)=(1,0) ==")
for tol in (0.2,0.05,0.01,0.002):
    a=2*np.arcsin(tol/2); print(f"  tol={tol}: diam g/(2 kappa tol) = {2*a/(2*tol):.6f}")
print("== P4-R8: OU dX=-th X dt + dW, stationary start: Fisher info of record, with and without X(0) ==")
th=1.0
for T in (1,10,100):
    Icond=T/(2*th); Iinit=1/(2*th**2)   # d/dth log N(0,1/(2th)) score var = 1/(2 th^2)
    print(f"  T={T}: I_T given X(0) = {Icond:.4f} (=T I_1); I_T unconditional = {Icond+Iinit:.4f}")
