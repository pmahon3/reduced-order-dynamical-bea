# Check of one hand formula: in dx/dt = e0 x - b x z, dz/dt = -g (z - a x^2),
# a start off the manifold (z0 != a x0^2) acts, after the fast transient, like a start on the
# manifold with x shifted by about -b x0 (z0 - a x0^2)/g.
import numpy as np

def rhs(u, e0, a, b, g):
    x, z = u
    return np.array([e0 * x - b * x * z, -g * (z - a * x * x)])

def run(u0, e0, a, b, g, t_end, dt):
    u = np.array(u0, float)
    for _ in range(int(round(t_end / dt))):
        k1 = rhs(u, e0, a, b, g); k2 = rhs(u + 0.5 * dt * k1, e0, a, b, g)
        k3 = rhs(u + 0.5 * dt * k2, e0, a, b, g); k4 = rhs(u + dt * k3, e0, a, b, g)
        u = u + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return u

e0, a, b = 0.1, 1.0, 1.0
x0, dz = 1.0, 1.0            # start off the manifold by dz in z
for g in (50.0, 100.0, 200.0, 400.0):
    dt = 0.02 / g
    t_end = 0.5
    off = run([x0, a * x0 * x0 + dz], e0, a, b, g, t_end, dt)[0]     # off-manifold start
    on = run([x0, a * x0 * x0], e0, a, b, g, t_end, dt)[0]           # on-manifold start, same x0
    shift = -b * x0 * dz / g
    on_shift = run([x0 + shift, a * (x0 + shift) ** 2], e0, a, b, g, t_end, dt)[0]  # on-manifold, shifted x0
    print(f"gamma={g:5.0f}: x_off - x_on = {off - on:+.6f};  x_off - x_on_shifted = {off - on_shift:+.2e};"
          f"  predicted shift at t=0: {shift:+.6f}")
