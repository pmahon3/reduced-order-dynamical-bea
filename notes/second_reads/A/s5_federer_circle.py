"""Smallest case for Federer 4.8(8): A = circle of radius q (reach q). Points x, y at distance r from A,
inside (radius q - r) and outside (radius q + r). Ratio |xi(x) - xi(y)| / |x - y| against q/(q - r)."""
import numpy as np
q = 0.5
for r in (0.1, 0.3, 0.45):
    for rad, lab in ((q - r, 'inside'), (q + r, 'outside')):
        t = np.linspace(0.001, 1.0, 50)
        x = rad * np.array([1.0, 0.0]); ys = rad * np.stack([np.cos(t), np.sin(t)], 1)
        xi_x = q * x / rad; xi_y = q * ys / rad
        ratio = np.linalg.norm(xi_y - xi_x, axis=1) / np.linalg.norm(ys - x, axis=1)
        print(f"r={r} {lab}: max ratio={ratio.max():.6f}  bound q/(q-r)={q / (q - r):.6f}")
