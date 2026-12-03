import sys, numpy as np
sys.path.insert(0, "/Users/pmahon/Research/Statistics/identification-through-reduction/notes/exampleA_coarse/check")
from fp_fisher import generator, dgenerator, stationary
from scipy.linalg import expm_frechet
th, s, D, N, L = 2.0, 0.45, 1.0, 301, 2.4
x = np.linspace(-L/2, L/2, N)
Q = generator(x, -th*x, s**2+0*x); pi = stationary(Q)
P, dP = expm_frechet(Q*D, dgenerator(x, -x, 0*x)*D, compute_expm=True)
mask = P > 1e-13; Pm = np.where(mask, P, 1.0)
cond_start = np.sum(np.where(mask, dP**2/Pm, 0), axis=1)          # E[U^2 | start = x_i]
cond_end = np.sum(np.where(mask, pi[:,None]*dP**2/Pm, 0), axis=0)/pi  # E[U^2 | end = x_j]
phi = np.exp(-th*D); v = s**2*(1-phi**2)/(2*th); dphi = -D*phi
dv = s**2*(D*phi**2/th - (1-phi**2)/(2*th**2))
exact = (dphi*x)**2/v + dv**2/(2*v**2)
m = np.abs(x) < 0.5     # sd 0.225: within ~2.2 sd
print("start vs exact: max rel err on |x|<0.5", np.max(np.abs(cond_start[m]/exact[m]-1)))
print("end   vs exact: max rel err on |x|<0.5", np.max(np.abs(cond_end[m]/exact[m]-1)))
print("pi-weighted rel L1 start:", np.sum(pi*np.abs(cond_start-exact))/np.sum(pi*exact),
      " end:", np.sum(pi*np.abs(cond_end-exact))/np.sum(pi*exact))
