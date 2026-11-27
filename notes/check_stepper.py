"""Check of the splitting stepper of estimator_run.py against Gate V (notes/condition_number.md): the increment-variance
slope at gamma = 30, Delta = 0.2 must come out near 0.951. Registered in estimator_plan.md before running."""
import numpy as np, importlib.util, os
sp = importlib.util.spec_from_file_location("er", os.path.join(os.path.dirname(os.path.abspath(__file__)), "estimator_run.py"))
er = importlib.util.module_from_spec(sp); sp.loader.exec_module(er)
gamma, Delta, dt = 30.0, 0.2, 1e-3
eps0 = a = b = 1.0; sigma = 0.45; p = 1.0; c = 0.5
n_paths = 2000; t_burn = 50.0; t_run = 320.0; n_d = int(round(Delta / dt)); n_s = int(round(t_run / Delta))
edges = np.linspace(0.3, 1.5, 11); rng = np.random.default_rng(23)
def start(n): return np.sign(rng.standard_normal(n)) * (1 + 0.2 * rng.standard_normal(n))
def full(s):
    step = er.full_stepper(gamma, dt, rng, n_paths, s_fast=s)
    x = start(n_paths); y = x * x; out = np.empty((n_s + 1, n_paths))
    for _ in range(int(t_burn / dt)): x, y = step(x, y)
    out[0] = x
    for k in range(n_s):
        for _ in range(n_d): x, y = step(x, y)
        out[k + 1] = x
    return out
def eff(cc, n, dte=2e-3):
    x = start(n); nd = int(round(Delta / dte)); out = np.empty((n_s + 1, n))
    def step(x):
        x2 = x * x; f = (eps0 * x - p * x * x2) * (1 + 2 * p * x2 / gamma) + (3 * p * sigma**2 + cc * cc) * x / gamma
        D = 0.5 * sigma**2 * (1 + 2 * p * x2 / gamma)**2 + cc * cc * x2 / gamma
        return x + f * dte + np.sqrt(2 * D * dte) * rng.standard_normal(n)
    for _ in range(int(t_burn / dte)): x = step(x)
    out[0] = x
    for k in range(n_s):
        for _ in range(nd): x = step(x)
        out[k + 1] = x
    return out
def stats(X):
    u = np.abs(X[:-1]).ravel(); d = (np.sign(X[:-1]) * (X[1:] - X[:-1])).ravel(); idx = np.digitize(u, edges) - 1
    n = np.array([np.sum(idx == k) for k in range(10)]); v = np.array([d[idx == k].var(ddof=1) for k in range(10)])
    return v, v * np.sqrt(2 / (n - 1))
vf, sf = stats(full(0.5)); v0, s0 = stats(full(0.0)); vi, si = stats(eff(c, 4 * n_paths)); vj, sj = stats(eff(0.0, 4 * n_paths))
z = vf - v0; sz = np.sqrt(sf**2 + s0**2); w = vi - vj
r = np.sum(z * w / sz**2) / np.sum(w * w / sz**2); se = 1 / np.sqrt(np.sum(w * w / sz**2))
print("new stepper, gamma=30, Delta=0.2, dt=1e-3: slope r = %.3f +- %.3f (Gate V with the Euler stepper: 0.951 +- 0.018)" % (r, se))
print("  full-system increment variance per bin, s=0.5:", np.array2string(vf, precision=5))
print("  registered check |r - 0.951| < 0.06 ->", "PASS" if abs(r - 0.951) < 0.06 else "FAIL")
