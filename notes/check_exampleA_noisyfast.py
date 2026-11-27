"""Gate A of notes/condition_number.md: Example A with a NOISY fast sector.
Full system: dx = (eps0 x - b x y) dt + sigma dW1,  dy = -gamma (y - a x^2) dt + s sqrt(2 gamma) dW2.
Expansion of Conjecture 1 to O(1/gamma):
  f = x0dot (1 + 2abx^2/g) + (3 ab sigma^2 + b^2 s^2) x / g,   D = (sigma^2/2)(1 + 2abx^2/g)^2 + b^2 s^2 x^2 / g."""
import numpy as np, sys
from scipy.integrate import cumulative_trapezoid
rng = np.random.default_rng(3)
eps0 = a = b = 1.0; gamma = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0; sigma = 0.45; s = 0.5
dt = 2e-3; n_paths = 400; t_burn = 50.0; t_run = 400.0; every = 25
x = 0.3*rng.standard_normal(n_paths) + np.sign(rng.standard_normal(n_paths)); y = a*x**2
sq = sigma*np.sqrt(dt); sqy = s*np.sqrt(2*gamma*dt)
def step(x, y):
    xn = x + (eps0*x - b*x*y)*dt + sq*rng.standard_normal(x.size)
    yn = y - gamma*(y - a*x**2)*dt + sqy*rng.standard_normal(x.size)
    return xn, yn
for _ in range(int(t_burn/dt)): x, y = step(x, y)
samples = []
for i in range(int(t_run/dt)):
    x, y = step(x, y)
    if i % every == 0: samples.append(x.copy())
S = np.concatenate(samples)
xs = np.linspace(-2.0, 2.0, 2401); x0dot = eps0*xs - a*b*xs**3; D0 = sigma**2/2
def dens(f, Dx):
    pot = cumulative_trapezoid(f/Dx, xs, initial=0.0); p = np.exp(pot - pot.max())/Dx; return p/np.trapz(p, xs)
f0 = x0dot*(1 + 2*a*b*xs**2/gamma) + 3*a*b*sigma**2*xs/gamma; Dd = D0*(1 + 2*a*b*xs**2/gamma)**2
fs = b**2*s**2*xs/gamma; Ds = b**2*s**2*xs**2/gamma
cands = {"(v)   no correction": dens(x0dot, D0*np.ones_like(xs)), "(ii)  deterministic-fast formula": dens(f0, Dd),
         "(iii) s^2 in diffusion only": dens(f0, Dd + Ds), "(iv)  s^2 in drift only": dens(f0 + fs, Dd), "(i)   formula": dens(f0 + fs, Dd + Ds)}
edges = np.linspace(-2.0, 2.0, 81); c = 0.5*(edges[1:] + edges[:-1]); hist, _ = np.histogram(S, bins=edges, density=True)
print("gamma = %g   MC: <x^2> = %.4f  <x^4> = %.4f  (%d samples)" % (gamma, np.mean(S**2), np.mean(S**4), S.size))
for k, p in cands.items():
    print("  %-34s <x^2> = %.4f  <x^4> = %.4f  L1 to histogram = %.4f" % (k, np.trapz(xs**2*p, xs), np.trapz(xs**4*p, xs), np.trapz(np.abs(np.interp(c, xs, p) - hist), c)))
