"""Example A of the note in JAX: defect, record Jacobian, and intervention responses, with exact derivatives.
Registered in ../README.md (2026-11-23, "Example A in a differentiable language"). Run: ../.venv_jax/bin/python exampleA_jax.py

Full model (paper eq:small):  x' = eps0 x - b x y + hx,   y' = -gamma (y - a x^2) + hy
Reduced (gamma -> inf):       x' = eps0 x - ab x^3 (+ hx)
Record: x at 100 equally spaced times in (0, T]. theta = (eps0, a, b, gamma).
"""
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np

DT, T, X0, EVERY = 1e-3, 10.0, 0.1, 100
NSTEP = int(round(T / DT))


def rk4(f, z, dt):
    k1 = f(z); k2 = f(z + 0.5 * dt * k1); k3 = f(z + 0.5 * dt * k2); k4 = f(z + dt * k3)
    return z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def full_field(theta, hx=0.0, hy=0.0):
    e0, a, b, g = theta
    return lambda z: jnp.array([e0 * z[0] - b * z[0] * z[1] + hx, -g * (z[1] - a * z[0] ** 2) + hy])


def simulate_full(theta, y0_mode="manifold", hx=0.0, hy=0.0):
    e0, a, b, g = theta
    y0 = a * X0 ** 2 if y0_mode == "manifold" else 0.0 * a      # 'fixed': y0 = 0, not rescaled with a
    f = full_field(theta, hx, hy)
    def step(z, _):
        z = rk4(f, z, DT); return z, z[0]
    _, xs = jax.lax.scan(step, jnp.array([X0, y0]), None, length=NSTEP)
    return xs


def record(theta, y0_mode="manifold"):
    return simulate_full(theta, y0_mode)[EVERY - 1::EVERY]


def simulate_reduced(theta):
    e0, a, b, g = theta
    f = lambda x: e0 * x - a * b * x ** 3
    def step(x, _):
        x = rk4(f, x, DT); return x, x
    _, xs = jax.lax.scan(step, jnp.array(X0), None, length=NSTEP)
    return xs


def fd_jac(fun, theta, h=1e-5):
    cols = []
    for i in range(len(theta)):
        e = np.zeros(len(theta)); e[i] = h * max(1.0, abs(float(theta[i])))
        cols.append((np.asarray(fun(theta + e)) - np.asarray(fun(theta - e))) / (2 * e[i]))
    return np.stack(cols, -1)


def slope(xs, ys):
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


gammas = [10.0, 30.0, 100.0, 300.0]
base = lambda g: jnp.array([1.0, 1.0, 1.0, g])
u = jnp.array([0.0, 1.0, -1.0, 0.0]) / jnp.sqrt(2.0)          # unit fibre direction (0, a, -b, 0) at a = b = 1

print("P1  defect of the lifted reduced solution and forward error")
th = base(100.0); xr = simulate_reduced(th); e0, a, b, g = th
xdot_red = e0 * xr - a * b * xr ** 3
res_x = xdot_red - (e0 * xr - b * xr * (a * xr ** 2))          # x-equation residual of (x_red, a x_red^2)
res_y = 2 * a * xr * xdot_red - (-g * (a * xr ** 2 - a * xr ** 2))  # d/dt(a x^2) minus the y-field there
print(f"    max |x-residual| = {float(jnp.abs(res_x).max()):.1e};  max |y-residual - 2a x xdot| = "
      f"{float(jnp.abs(res_y - 2 * a * xr * xdot_red).max()):.1e};  max |y-residual| = {float(jnp.abs(res_y).max()):.3f}")
fe = [float(jnp.abs(simulate_full(base(gg)) - simulate_reduced(base(gg))).max()) for gg in gammas]
print(f"    forward error max|x - x_red| over gamma {gammas}: {np.round(fe, 6).tolist()}  slope {slope(gammas, fe):+.3f}")

print("P2  record Jacobian, on-manifold start (y0 = a x0^2)")
s2, lk = [], []
for gg in gammas:
    J = np.asarray(jax.jacfwd(record)(base(gg)))
    U, S, Vt = np.linalg.svd(J, full_matrices=False)
    v = Vt[-1]; cos = abs(v @ np.asarray(u))
    s2.append(S[-2]); lk.append(Vt[-2])
    print(f"    gamma={gg:5.0f}: singular values {np.array2string(S, precision=3)}; smallest/largest {S[-1] / S[0]:.1e}; "
          f"|cos(v_min, fibre)| = {cos:.6f}; v_2nd-smallest = {np.round(Vt[-2], 3).tolist()}")
print(f"    second-smallest singular value vs gamma: slope {slope(gammas, s2):+.3f}")

print("P2b record Jacobian, fixed off-manifold start (y0 = 0)")
nf = []
for gg in gammas:
    J = np.asarray(jax.jacfwd(lambda t: record(t, 'fixed'))(base(gg)))
    nf.append(float(np.linalg.norm(J @ np.asarray(u))))
print(f"    |J u| along the fibre direction: {np.array2string(np.array(nf), precision=6)}  slope {slope(gammas, nf):+.3f}")

print("P3  interventions: static response of x(T) to a constant push, and its change along the fibre")
for gg in [100.0]:
    Ry = lambda t: jax.grad(lambda h: simulate_full(t, hy=h)[-1])(0.0)
    Rx = lambda t: jax.grad(lambda h: simulate_full(t, hx=h)[-1])(0.0)
    th = base(gg)
    for name, R in [("push on y (hidden, y units)", Ry), ("push on x (recorded)", Rx)]:
        r0 = float(R(th)); dr = float(jax.jvp(R, (th,), (u,))[1])
        print(f"    gamma={gg:.0f}, {name}: response {r0:+.6f}; derivative along unit fibre direction {dr:+.3e}; "
              f"relative {abs(dr) / abs(r0):.3e}")

print("P4  automatic vs finite-difference derivatives")
for gg in [10.0, 100.0]:
    Ja = np.asarray(jax.jacfwd(record)(base(gg))); Jf = fd_jac(lambda t: record(jnp.asarray(t)), np.asarray(base(gg)))
    rel = np.abs(Ja - Jf).max() / np.abs(Ja).max()
    print(f"    gamma={gg:.0f}: max |J_ad - J_fd| / max |J_ad| = {rel:.2e}")
