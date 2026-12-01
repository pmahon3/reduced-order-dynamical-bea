import numpy as np
from scipy.linalg import expm
tau=0.1; n=20; x0=np.array([1.0,0.0])
def A(t1,t2): return np.array([[t1,-t2],[t2,t1]])
th0=np.array([0.,1.]); thh=np.array([np.log(1+tau**2)/(2*tau), np.arctan(tau)/tau])
# record: Euler's scheme at th0
rec=[x0]; 
for _ in range(n): rec.append((np.eye(2)+tau*A(*th0))@rec[-1])
rec=np.array(rec)
def traj(th): return np.array([expm(k*tau*A(*th))@x0 for k in range(n+1)])
print("record reproduced at theta_hat:", np.abs(traj(thh)-rec).max())
fe = traj(th0)-rec
print("|theta_hat-theta0| Euclidean:", np.linalg.norm(thh-th0))
print("stacked forward error (states 1..20, Euclidean):", np.linalg.norm(fe[1:]), " error at t=2 alone:", np.linalg.norm(fe[-1]))
def J(th,h=1e-6):
    cols=[]
    for i in range(2):
        e=np.zeros(2); e[i]=h
        cols.append(((traj(th+e)-traj(th-e))/(2*h))[1:].ravel())
    return np.array(cols).T
for name,th in [("theta0",th0),("theta_hat",thh)]:
    k=1/np.linalg.svd(J(th),compute_uv=False).min()
    print(f"kappa at {name}: {k:.4f}; kappa*stacked misfit = {k*np.linalg.norm(fe[1:]):.4f}")
# what if the norm were RMS or max-over-steps?
k0=1/np.linalg.svd(J(th0),compute_uv=False).min()
print("other norms -- max-step:", np.abs(fe[1:]).max(), " RMS-scaled LHS/RHS would differ:", k0*np.sqrt(n)*np.linalg.norm(fe[1:])/np.sqrt(n))
