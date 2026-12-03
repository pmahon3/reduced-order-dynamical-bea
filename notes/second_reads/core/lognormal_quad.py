import numpy as np
from scipy import integrate
for s in (0.2,1.0):
    # joint density of X,Y iid N(0,s^2); compute E[Var(e^X | X+Y)] by integrating over S and over X|S
    phi=lambda x,sd: np.exp(-x*x/(2*sd*sd))/np.sqrt(2*np.pi)/sd
    def condvar(S):
        m=S/2; sd=s/np.sqrt(2)
        e1=integrate.quad(lambda x: np.exp(x)*phi(x-m,sd),m-12*sd,m+12*sd)[0]
        e2=integrate.quad(lambda x: np.exp(2*x)*phi(x-m,sd),m-12*sd,m+12*sd)[0]
        return e2-e1*e1
    EV=integrate.quad(lambda S: condvar(S)*phi(S,s*np.sqrt(2)),-12*s*np.sqrt(2),12*s*np.sqrt(2),limit=200)[0]
    V=np.exp(s*s)*(np.exp(s*s)-1)
    print('s=%.1f quadrature ratio %.5f  formula %.5f'%(s,EV/V,np.exp(s*s/2)/(1+np.exp(s*s/2))))
