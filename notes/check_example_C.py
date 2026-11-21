"""Example C check (2026-11-20): two parameter sets of the 2-D OU with equal x-autocovariance and different static response
to a push on x; and the reversible identity A^{-1} = 2 P Sigma^{-1}. Run: python3 -I check_example_C.py"""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap, expm
def model(al,de,ka,kp,sx,sy):
    A=np.array([[al,ka],[kp,de]]); S=np.diag([sx**2,sy**2]); return A,S,lyap(A,S)
def acov_x(A,P,taus): return [(expm(-A*t)@P)[0,0] for t in taus]
taus=[0,0.1,0.5,1,2,4]
A1,S1,P1=model(1.0,2.0,1.0,0.5,1.0,1.0)
al2,de2,ka2=1.5,1.5,1.0; kp2=(al2*de2-1.5)/ka2; sy2=np.sqrt(5-de2**2)/ka2
A2,S2,P2=model(al2,de2,ka2,kp2,1.0,sy2)
print("acov x 1",np.round(acov_x(A1,P1,taus),6)); print("acov x 2",np.round(acov_x(A2,P2,taus),6))
print("push on x:",np.linalg.inv(A1)[0,0],np.linalg.inv(A2)[0,0]); print("push on y:",np.linalg.inv(A1)[0,1],np.linalg.inv(A2)[0,1])
P=np.array([[1.0,0.3],[0.3,0.5]]); S=np.diag([1.0,2.0]); A=S@np.linalg.inv(P)/2
print("reversible: A^-1[0,0]=",np.linalg.inv(A)[0,0]," 2P11/sx^2=",2*P[0,0]/S[0,0])
