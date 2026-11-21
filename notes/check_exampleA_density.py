"""Monte Carlo check (a check, not a figure) of the O(1/gamma) effective generator for Example A with slow noise.
Full system:  dx = (eps0 x - b x z) dt + sigma dW,   dz = -gamma (z - a x^2) dt.
Candidate stationary densities of x, each pi ∝ (1/D(x)) exp(∫ f/D) for dx = f dt + sqrt(2 D(x)) dW (Ito):
  pi0    : f = x0dot,                                           D = sigma^2/2
  pi_old : f = x0dot (1 + 2abx^2/g) + ab sigma^2 x/g,           D = sigma^2/2                (fig_leak.pdf until now)
  pi_gen : f = x0dot (1 + 2abx^2/g) + 3ab sigma^2 x/g,          D = (sigma^2/2)(1 + 2abx^2/g)^2   (generator expansion)
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
rng = np.random.default_rng(1)
import sys
eps0 = a = b = 1.0; gamma = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0; sigma = 0.45
dt = 2e-3; n_paths = 400; t_burn = 50.0; t_run = 400.0; every = 25
x = 0.3*rng.standard_normal(n_paths) + np.sign(rng.standard_normal(n_paths)); z = a*x**2
sq = sigma*np.sqrt(dt)
def step(x, z):
    xn = x + (eps0*x - b*x*z)*dt + sq*rng.standard_normal(x.size)
    return xn, z - gamma*(z - a*x**2)*dt
for _ in range(int(t_burn/dt)): x, z = step(x, z)
samples = []
for i in range(int(t_run/dt)):
    x, z = step(x, z)
    if i % every == 0: samples.append(x.copy())
S = np.concatenate(samples)
xs = np.linspace(-1.7, 1.7, 2001); x0dot = eps0*xs - a*b*xs**3; D0 = sigma**2/2
def dens(f, Dx):
    pot = cumulative_trapezoid(f/Dx, xs, initial=0.0); p = np.exp(pot - pot.max())/Dx; return p/np.trapz(p, xs)
def cand(c, var):   # drift x0dot(1+2abx^2/g) + c ab sigma^2 x/g ; var 'const' or 'eff' diffusion
    f = x0dot*(1+2*a*b*xs**2/gamma) + c*a*b*sigma**2*xs/gamma
    Dx = D0*np.ones_like(xs) if var == 'const' else D0*(1+2*a*b*xs**2/gamma)**2
    return dens(f, Dx)
cands = {"pi0 no correction": dens(x0dot, D0*np.ones_like(xs)), "c=1, D const (old)": cand(1, 'const'),
         "c=3, D const": cand(3, 'const'), "c=1, D_eff": cand(1, 'eff'), "c=2, D_eff": cand(2, 'eff'),
         "c=3, D_eff (formula)": cand(3, 'eff')}
edges = np.linspace(-1.7, 1.7, 69); c = 0.5*(edges[1:]+edges[:-1]); hist, _ = np.histogram(S, bins=edges, density=True)
m2, m4 = np.mean(S**2), np.mean(S**4)
se2 = np.std([np.mean(s**2) for s in samples[::40]])/np.sqrt(len(samples[::40]))
print("gamma = %g" % gamma); print("MC: samples %d   <x^2> = %.4f (±%.4f rough)   <x^4> = %.4f" % (S.size, m2, se2, m4))
for k, p in cands.items():
    print("%-22s <x^2> = %.4f  <x^4> = %.4f  L1 to histogram = %.4f" % (k, np.trapz(xs**2*p, xs), np.trapz(xs**4*p, xs), np.trapz(np.abs(np.interp(c, xs, p)-hist), c)))
