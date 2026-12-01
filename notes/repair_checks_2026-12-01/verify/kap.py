import numpy as np
from scipy.optimize import minimize
def kappa(J,Dg,R):
    """sup |Dg v| s.t. ||Jv||<=1, ||v||<=R, by SLSQP from random starts (definition, no closed form)."""
    J=np.atleast_2d(J); Dg=np.asarray(Dg,float); n=J.shape[1]
    rng=np.random.default_rng(0); best=0.0
    cons=[{'type':'ineq','fun':lambda v:1-np.sum((J@v)**2)},{'type':'ineq','fun':lambda v:R**2-v@v}]
    for _ in range(20):
        v0=rng.normal(size=n)*0.1
        r=minimize(lambda v:-(Dg@v),v0,constraints=cons,method='SLSQP',options={'ftol':1e-12,'maxiter':500})
        if r.success or True:
            v=r.x
            if np.sum((J@v)**2)<=1+1e-6 and v@v<=R**2*(1+1e-6): best=max(best,abs(Dg@v))
    return best
