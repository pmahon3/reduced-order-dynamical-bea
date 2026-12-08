"""Example C: of what order is the leak of the Markov reduction, with its first derivatives, for a sampled record?

Registered in doc/LOG.md (entry "2026-12-08 (night): registered before running") before this was run.

Full model:  d(x, z) = -[[alpha, mu], [mu', delta]] (x, z) dt + (sigma_x dW1, sigma_z dW2),  record x.
Markov reduction: dx = -r x dt + sqrt(q) dW,  r = alpha - mu mu'/delta,  q = sigma_x^2 + mu^2 sigma_z^2 / delta^2.
Leak: autocovariance of x at lags 0..5 (unit sampling) minus the Markov model's, a vector of 6 numbers.

Scaling (i):  theta = (alpha, log delta, mu, mu', sigma_x, sigma_z), delta grows, the rest fixed.
Scaling (ii): theta = (a, b, c, Dx, Dz, log gamma) with alpha = a, mu = -b, mu' = -gamma c, delta = gamma,
              sigma_x^2 = 2 Dx, sigma_z^2 = 2 gamma Dz  (the linear pair of section 4.2).

Run:  python3 -I notes/check_exampleC_class.py
"""
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov

LAGS = np.arange(6.0)

def acov_full(al, de, mu, mup, sx, sz):
    A = np.array([[al, mu], [mup, de]])
    Q = np.diag([sx**2, sz**2])
    S = solve_continuous_lyapunov(A, Q)          # A S + S A^T = Q
    return np.array([(expm(-A * t) @ S)[0, 0] for t in LAGS])

def acov_markov(al, de, mu, mup, sx, sz):
    r = al - mu * mup / de
    q = sx**2 + mu**2 * sz**2 / de**2
    return q / (2 * r) * np.exp(-r * LAGS)

def leak_i(th):
    al, lde, mu, mup, sx, sz = th
    p = (al, np.exp(lde), mu, mup, sx, sz)
    return acov_full(*p) - acov_markov(*p)

def leak_ii(th):
    a, b, c, Dx, Dz, lg = th
    g = np.exp(lg)
    p = (a, g, -b, -g * c, np.sqrt(2 * Dx), np.sqrt(2 * g * Dz))
    return acov_full(*p) - acov_markov(*p)

def jac(f, th, h=1e-4):
    th = np.array(th, float); J = np.zeros((len(LAGS), len(th)))
    for j in range(len(th)):
        e = np.zeros_like(th); e[j] = h * max(1.0, abs(th[j]))
        J[:, j] = (f(th + e) - f(th - e)) / (2 * e[j])
    return J

def run(name, f, base, idx, power, names):
    print(f"== {name}")
    deltas = [20.0, 40.0, 80.0, 160.0, 320.0, 640.0]
    rows = []
    for d in deltas:
        th = list(base); th[idx] = np.log(d)
        L = f(np.array(th)); J = jac(f, th)
        rows.append((d, L, J))
    print("   delta   |leak| lag0   |leak| lags1-5   " + "  ".join(f"|d/d {n}|" for n in names))
    for d, L, J in rows:
        print(f"  {d:6.0f}   {abs(L[0]):.3e}   {np.abs(L[1:]).max():.3e}   " + "  ".join(f"{np.abs(J[:, j]).max():.3e}" for j in range(J.shape[1])))
    print("   slopes between successive delta (log2 of the ratio; registered: %d):" % (-power))
    for (d0, L0, J0), (d1, L1, J1) in zip(rows[:-1], rows[1:]):
        s0 = np.log2(abs(L1[0]) / abs(L0[0])); s1 = np.log2(np.abs(L1[1:]).max() / np.abs(L0[1:]).max())
        sj = [np.log2(np.abs(J1[:, j]).max() / np.abs(J0[:, j]).max()) for j in range(J0.shape[1])]
        print(f"  {d0:4.0f}->{d1:4.0f}   lag0 {s0:+.3f}   lags1-5 {s1:+.3f}   " + "  ".join(f"{x:+.3f}" for x in sj))
    (d0, L0, J0), (d1, L1, J1) = rows[-2], rows[-1]
    lead0 = d0**power * L0; lead1 = d1**power * L1
    print(f"   leading term, delta^{power} x leak at the two largest delta:")
    print("    ", np.array2string(lead0, precision=5)); print("    ", np.array2string(lead1, precision=5))
    print(f"   largest relative change of delta^{power} x leak between them: {np.abs(lead1 / lead0 - 1).max():.3e}")
    Jl0 = d0**power * J0; Jl1 = d1**power * J1
    big = np.abs(Jl0) > 1e-3 * np.abs(Jl0).max()
    print(f"   same for the Jacobian (entries above 1e-3 of the largest): {np.abs(Jl1[big] / Jl0[big] - 1).max():.3e}")

names_i = ["alpha", "log delta", "mu", "mu'", "sigma_x", "sigma_z"]
names_ii = ["a", "b", "c", "Dx", "Dz", "log gamma"]
run("(i) the other parameters fixed, point 1: alpha=1, mu=0.5, mu'=0.7, sigma_x=1, sigma_z=1",
    leak_i, [1.0, 0.0, 0.5, 0.7, 1.0, 1.0], 1, 2, names_i)
run("(i) point 2 (mu mu' < 0): alpha=0.6, mu=0.8, mu'=-0.5, sigma_x=0.7, sigma_z=1.5",
    leak_i, [0.6, 0.0, 0.8, -0.5, 0.7, 1.5], 1, 2, names_i)
run("(ii) the scaling of section 4.2, point 1: a=2, b=1, c=1, Dx=1, Dz=1",
    leak_ii, [2.0, 1.0, 1.0, 1.0, 1.0, 0.0], 5, 1, names_ii)
run("(ii) point 2: a=1, b=0.8, c=-0.5, Dx=0.5, Dz=2",
    leak_ii, [1.0, 0.8, -0.5, 0.5, 2.0, 0.0], 5, 1, names_ii)


# ---- Added after the first run (2026-12-08); not registered. Which entries do not settle, and how large are they?
def unsettled(name, f, base, idx, power):
    d0, d1 = 320.0, 640.0
    out = []
    for d in (d0, d1):
        th = list(base); th[idx] = np.log(d)
        out.append((d**power * f(np.array(th)), d**power * jac(f, th)))
    (L0, J0), (L1, J1) = out
    print(f"== {name}: entries of delta^{power} x (leak, Jacobian) that change by more than 10% from delta=320 to 640")
    for k in range(len(LAGS)):
        if abs(L1[k] / L0[k] - 1) > 0.1:
            print(f"   leak, lag {k}: {L0[k]:+.3e} -> {L1[k]:+.3e}   (largest leak entry {np.abs(L1).max():.3e})")
    worst = 0.0
    for j in range(J0.shape[1]):
        col_big = np.abs(J1[:, j]).max()
        for k in range(len(LAGS)):
            ch = abs(J1[k, j] / J0[k, j] - 1)
            if ch > 0.1:
                print(f"   Jacobian, lag {k}, column {j}: {J0[k, j]:+.3e} -> {J1[k, j]:+.3e}   (largest in column {col_big:.3e}, in Jacobian {np.abs(J1).max():.3e})")
            else:
                worst = max(worst, ch)
    print(f"   largest change among the entries that settle: {worst:.3e}")

unsettled("(i) point 1", leak_i, [1.0, 0.0, 0.5, 0.7, 1.0, 1.0], 1, 2)
unsettled("(i) point 2", leak_i, [0.6, 0.0, 0.8, -0.5, 0.7, 1.5], 1, 2)
unsettled("(ii) point 1", leak_ii, [2.0, 1.0, 1.0, 1.0, 1.0, 0.0], 5, 1)
unsettled("(ii) point 2", leak_ii, [1.0, 0.8, -0.5, 0.5, 2.0, 0.0], 5, 1)
