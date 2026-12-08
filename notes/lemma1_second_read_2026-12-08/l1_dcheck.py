# One record of case D where the local-supremum ratio printed inf: show the diameter and the local supremum.
import numpy as np
t = np.linspace(-2.0, 2.0, 200_001)
bx, by = t, (t * t - 1) ** 2
def step(t):
    s = np.clip((t + 0.5), 0.0, 1.0)
    f = lambda x: np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)
    return f(s) / (f(s) + f(1 - s))
g = step(t)
dg = (step(t + 1e-6) - step(t - 1e-6)) / 2e-6
t0 = 0.5
x0, y0 = t0, (t0 * t0 - 1) ** 2
dx, dy = 1.0, 4 * t0 * (t0 * t0 - 1)
nn = np.hypot(dx, dy); nx, ny = -dy / nn, dx / nn
z = (x0 - 0.015 * nx, y0 - 0.015 * ny)
a = (bx - z[0]) ** 2 + (by - z[1]) ** 2 <= 0.05 ** 2
print("admitted t from", t[a].min(), "to", t[a].max(), "points", a.sum())
print("diam g =", g[a].max() - g[a].min(), " sup |g'| over admitted =", dg[a].max())
