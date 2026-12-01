"""The forward error on the state against J = Dphi . DPsi (registered in doc/LOG.md, 2026-11-30 19:02).

Claim, by hand. For dx/dt = F_theta(x) write Phi(t, s, xi) for the derivative, with respect to xi, of the solution
at time t that passes through xi at time s. For a curve xhat with residual r = d xhat/dt - F_theta(xhat) and the
model's start,
    xhat(t) - x_theta(t) = int_0^t Phi(t, s, xhat(s)) r(s) ds          (Groebner-Alexeev; Corless 2025, eq. 4),
and to first order DPsi(theta) dtheta = S(t) dtheta with S(t) = int_0^t Phi(t, s) d_theta F(x_theta(s)) ds, so that
J = Dphi . S. With additive noise the same holds path by path, J = E[Dphi(X) . S] (pathwise form), and where the
noise is invertible J = Cov(phi(X), score), score = int (d_theta F / sigma) dW (score form). With a hidden variable
that has no noise the record's score uses the hidden variable's sensitivity along the recorded path held fixed.

Checks 1-3 are without noise, 4-5 with it. Checks 4 and 5 compare three estimates of the derivative of the
discretised chain's own mean, so they differ by sampling error only.

Run:  python3 -I notes/check_forward_error_chain_rule.py
"""
import math

import numpy as np

R = np.array([[0.0, -1.0], [1.0, 0.0]])
I2 = np.eye(2)


def expA(th, t):
    """exp(t A_theta) for A_theta = theta1 I + theta2 R."""
    c, s = math.cos(th[1] * t), math.sin(th[1] * t)
    return math.exp(th[0] * t) * np.array([[c, -s], [s, c]])


# ---------------------------------------------------------------- 1. oscillator, Euler: the formula and its first order
tau = 0.1
th0 = (0.0, 1.0)
thhat = (math.log(1 + tau * tau) / (2 * tau), math.atan(tau) / tau)
dth = (thhat[0] - th0[0], thhat[1] - th0[1])
dA = dth[0] * I2 + dth[1] * R
x0 = np.array([1.0, 0.0])
nodes, weights = np.polynomial.legendre.leggauss(40)
worst_exact, first_order_gap_at_2 = 0.0, None
for n in range(1, 21):
    t = n * tau
    lhs = expA(thhat, t) @ x0 - expA(th0, t) @ x0                      # record minus intended model
    s_pts = 0.5 * t * (nodes + 1)
    integral = sum(0.5 * t * w * (expA(th0, t - s) @ dA @ expA(thhat, s) @ x0) for s, w in zip(s_pts, weights))
    worst_exact = max(worst_exact, np.linalg.norm(lhs - integral))
    first = t * dA @ expA(th0, t) @ x0
    if n == 20:
        first_order_gap_at_2 = np.linalg.norm(lhs - first) / np.linalg.norm(lhs)
        size_at_2, pred_at_2 = np.linalg.norm(lhs), t * math.hypot(*dth) * np.linalg.norm(expA(th0, t) @ x0)
print("1. oscillator, Euler, step 0.1, 20 steps")
print(f"   record minus model against the integral of Phi r, largest gap over the steps: {worst_exact:.1e}")
print(f"   at t = 2: forward error {size_at_2:.4f}; first order t |dtheta| |x| = {pred_at_2:.4f}; "
      f"relative gap of the first-order vector {100 * first_order_gap_at_2:.1f}%")

# ---------------------------------------------------------------- 2. the frequency as a statistic
times = tau * np.arange(21)


def traj(th):
    return np.array([expA(th, t) @ x0 for t in times])


def freq(path):
    ang = np.unwrap(np.arctan2(path[:, 1], path[:, 0]))
    return (ang[-1] - ang[0]) / (times[-1] - times[0])


base = traj(th0)
h = 1e-6
radial = np.array([t * (base[i]) for i, t in enumerate(times)])          # S(t) applied to (1, 0)
tangential = np.array([t * (R @ base[i]) for i, t in enumerate(times)])  # S(t) applied to (0, 1)
d_rad = (freq(base + h * radial) - freq(base - h * radial)) / (2 * h)
d_tan = (freq(base + h * tangential) - freq(base - h * tangential)) / (2 * h)
J1 = (freq(traj((th0[0] + h, th0[1]))) - freq(traj((th0[0] - h, th0[1])))) / (2 * h)
J2 = (freq(traj((th0[0], th0[1] + h))) - freq(traj((th0[0], th0[1] - h)))) / (2 * h)
print("2. the frequency (advance of the phase angle over the record, per unit time)")
print(f"   its derivative applied to the radial error: {d_rad:+.2e}; to the tangential error: {d_tan:.6f}")
print(f"   J by differences in theta: ({J1:+.2e}, {J2:.6f})")

# ---------------------------------------------------------------- 3. logistic, Euler: the exact formula, nonlinear
theta, xstart, n_steps = 1.0, 0.1, 100
rec = [xstart]
for _ in range(n_steps):
    rec.append(rec[-1] + tau * theta * rec[-1] * (1 - rec[-1]))
rec = np.array(rec)
tt = tau * np.arange(n_steps + 1)
exact = xstart * np.exp(theta * tt) / (1 - xstart + xstart * np.exp(theta * tt))
g_nodes, g_weights = np.polynomial.legendre.leggauss(12)


def Phi(t, s, xi):
    E = np.exp(theta * (t - s))
    return E / (1 - xi + xi * E) ** 2


worst_logistic, largest_error = 0.0, 0.0
for N in range(1, n_steps + 1):
    total = 0.0
    for n in range(N):
        s = tt[n] + 0.5 * tau * (g_nodes + 1)
        slope = theta * rec[n] * (1 - rec[n])                           # d xhat/ds on this step
        xh = rec[n] + (s - tt[n]) * slope
        r = slope - theta * xh * (1 - xh)
        total += 0.5 * tau * np.sum(g_weights * Phi(tt[N], s, xh) * r)
    err = rec[N] - exact[N]
    worst_logistic = max(worst_logistic, abs(err - total))
    largest_error = max(largest_error, abs(err))
print("3. logistic, Euler, step 0.1, 100 steps, piecewise-linear curve through the record")
print(f"   largest forward error {largest_error:.3e}; largest gap between it and the integral of Phi r: "
      f"{worst_logistic:.1e}")


def report(name, fd, pw, sc):
    m_fd, m_pw, m_sc = fd.mean(), pw.mean(), sc.mean()
    se_pw, se_sc = pw.std(ddof=1) / math.sqrt(len(pw)), sc.std(ddof=1) / math.sqrt(len(sc))
    d = pw - fd
    print(f"   {name}: difference {m_fd:+.5f}; pathwise {m_pw:+.5f} (s.e. {se_pw:.5f}); "
          f"score {m_sc:+.5f} (s.e. {se_sc:.5f})")
    print(f"      pathwise minus difference, relative: {abs(d.mean()) / abs(m_fd):.1e}; "
          f"score minus pathwise in standard errors of the score: {(m_sc - m_pw) / se_sc:+.2f}")


# ---------------------------------------------------------------- 4. with noise, whole state recorded
rng = np.random.default_rng(11)
th, sig, T, dt, npaths = 1.0, 0.5, 1.0, 0.005, 400_000
steps = int(round(T / dt))
hh = 1e-3
X = np.full(npaths, 0.5)
Xp, Xm = X.copy(), X.copy()
S = np.zeros(npaths)
ell = np.zeros(npaths)
avg = np.zeros(npaths); avg_p = np.zeros(npaths); avg_m = np.zeros(npaths); avg_S = np.zeros(npaths)
for _ in range(steps):
    xi = rng.standard_normal(npaths)
    dW = math.sqrt(dt) * xi
    ell += X * dW / sig                                                 # d_theta F = X, in units of the noise
    S = S + ((th - 3 * X ** 2) * S + X) * dt                            # sensitivity along the same noise
    X = X + (th * X - X ** 3) * dt + sig * dW
    Xp = Xp + ((th + hh) * Xp - Xp ** 3) * dt + sig * dW
    Xm = Xm + ((th - hh) * Xm - Xm ** 3) * dt + sig * dW
    avg += X ** 2; avg_p += Xp ** 2; avg_m += Xm ** 2; avg_S += 2 * X * S
avg /= steps; avg_p /= steps; avg_m /= steps; avg_S /= steps
print(f"4. dX = (theta X - X^3) dt + sigma dW, theta = 1, sigma = 0.5, {npaths} paths, {steps} steps")
report("X_T^2            ", (Xp ** 2 - Xm ** 2) / (2 * hh), 2 * X * S, (X ** 2 - (X ** 2).mean()) * ell)
report("time average X^2 ", (avg_p - avg_m) / (2 * hh), avg_S, (avg - avg.mean()) * ell)

# ---------------------------------------------------------------- 5. noise on the recorded variable only (Example A)
rng = np.random.default_rng(12)
eps0, a, b, gam, sig, T, dt, npaths = 1.0, 1.0, 1.0, 10.0, 0.3, 2.0, 0.002, 200_000
steps = int(round(T / dt))
hg = 1e-2


def step(x, z, g, dW):
    return x + (eps0 * x - b * x * z) * dt + sig * dW, z - g * (z - a * x ** 2) * dt


x = np.full(npaths, 0.5); z = a * x ** 2
xp, zp, xm, zm = x.copy(), z.copy(), x.copy(), z.copy()
Sx = np.zeros(npaths); Sz = np.zeros(npaths)                            # sensitivity of (x, z) to gamma, same noise
dZ = np.zeros(npaths)                                                   # hidden sensitivity, recorded path held fixed
ell = np.zeros(npaths)
avg = np.zeros(npaths); avg_p = np.zeros(npaths); avg_m = np.zeros(npaths); avg_S = np.zeros(npaths)
for _ in range(steps):
    dW = math.sqrt(dt) * rng.standard_normal(npaths)
    ell += (-b * x * dZ) * dW / sig                                     # d_gamma F1 = 0; D_z F1 = -b x
    Sx_new = Sx + ((eps0 - b * z) * Sx - b * x * Sz) * dt
    Sz_new = Sz + (-gam * (Sz - 2 * a * x * Sx) - (z - a * x ** 2)) * dt
    dZ = dZ + (-gam * dZ - (z - a * x ** 2)) * dt
    Sx, Sz = Sx_new, Sz_new
    x, z = step(x, z, gam, dW)
    xp, zp = step(xp, zp, gam + hg, dW)
    xm, zm = step(xm, zm, gam - hg, dW)
    avg += x ** 2; avg_p += xp ** 2; avg_m += xm ** 2; avg_S += 2 * x * Sx
avg /= steps; avg_p /= steps; avg_m /= steps; avg_S /= steps
print(f"5. Example A, noise on x only, gamma = 10, sigma = 0.3, {npaths} paths, {steps} steps; the parameter gamma")
report("time average x^2 ", (avg_p - avg_m) / (2 * hg), avg_S, (avg - avg.mean()) * ell)
