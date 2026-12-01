"""Example A, eq:leakynoise: does the stationary density of x change with gamma at fixed (eps0, ab)?
1-D Ito diffusion dx = f dt + s dW: pi(x) ∝ s(x)^-2 exp(int 2 f/s^2). Compared on a fibre: (a,b)=(1,1) and (2,0.5)."""
import numpy as np
from scipy.integrate import cumulative_trapezoid

e0, sig = 1.0, 0.45
x = np.linspace(-2.2, 2.2, 40001)


def dens(ab, gam):
    x0 = e0 * x - ab * x**3
    sf = 1 + 2 * ab * x**2 / gam if np.isfinite(gam) else np.ones_like(x)
    lk = 3 * ab * sig**2 * x / gam if np.isfinite(gam) else 0 * x
    f = x0 * sf + lk
    s = sig * sf
    lp = -2 * np.log(s) + cumulative_trapezoid(2 * f / s**2, x, initial=0)
    p = np.exp(lp - lp.max())
    return p / np.trapz(p, x)


pinf = dens(1.0, np.inf)
for g in (10, 30, 100):
    p = dens(1.0, g)
    tv = 0.5 * np.trapz(np.abs(p - pinf), x)
    print(f"gamma={g:4d}: TV(pi_gamma, pi_inf) = {tv:.4f}, gamma*TV = {g * tv:.3f}")
