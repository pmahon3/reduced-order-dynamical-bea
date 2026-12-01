"""Example C, Markov reduction: variance and slow rate of x against alpha - mu mu'/delta and (sx^2 + mu^2 sz^2/delta^2)/(2 rate),
as delta grows with mu' = 0.5 delta and sz = delta (so mu mu'/delta and mu sz/delta stay fixed)."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
al, mu, sx = 1.0, 1.0, 1.0
for de in (10., 20., 40., 80.):
    mp, sz = 0.5*de, de
    A = np.array([[al, mu], [mp, de]]); P = lyap(A, np.diag([sx**2, sz**2]))
    r = al - mu*mp/de; vM = (sx**2 + mu**2*sz**2/de**2)/(2*r); slow = min(np.linalg.eigvals(A).real)
    print(f"delta={de:4.0f}: var x {P[0,0]:.5f} Markov {vM:.5f} gap*delta {(P[0,0]-vM)*de:.3f};  slow rate {slow:.5f} Markov {r:.5f} gap*delta {(slow-r)*de:.3f}")
