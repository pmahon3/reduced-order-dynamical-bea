"""Example A with a noisy fast sector (paper §4.6), JAX, pathwise derivatives with common random numbers.
Registered in ../README.md (2026-11-23). Run: ../.venv_jax/bin/python -I exampleA_noisy_jax.py"""
import sys
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np

DT, T, BURN, NP, SIG, SUB = 1e-3, 200.0, 20.0, 64, 0.2, 10
NB, NT = int(BURN / DT), int(T / DT)
LAGS_X = [int(0.1 / (DT * SUB)), int(0.5 / (DT * SUB)), int(2.0 / (DT * SUB))]; LAG_X2 = int(0.5 / (DT * SUB))
KEY = jax.random.PRNGKey(20261123)


def simulate(theta, h=0.0):
    e0, a, b, g, s = theta
    def step(z, i):
        x, y = z
        w = jax.random.normal(jax.random.fold_in(KEY, i), (2, NP)) * jnp.sqrt(DT)
        x2 = x + (e0 * x - b * x * y) * DT + SIG * w[0]
        y2 = y + (-g * (y - a * x ** 2 - h * s)) * DT + s * jnp.sqrt(2 * g) * w[1]
        return (x2, y2), x2
    z0 = (jnp.ones(NP), a * jnp.ones(NP) + h * s)
    z, _ = jax.lax.scan(step, z0, jnp.arange(NB))
    _, xs = jax.lax.scan(step, z, jnp.arange(NB, NB + NT))
    return xs[::SUB]                                             # (n, NP)


def acov(u, lag):
    u = u - u.mean(0); return (u[lag:] * u[:-lag]).mean(0)


def stats(theta, h=0.0):
    x = simulate(theta, h)
    return jnp.stack([x.mean(0), (x ** 2).mean(0), (x ** 4).mean(0), (x ** 6).mean(0),
                      acov(x, LAGS_X[0]), acov(x, LAGS_X[1]), acov(x, LAGS_X[2]), acov(x ** 2, LAG_X2)])   # (8, NP)


def mean_stats(theta, h=0.0):
    return stats(theta, h).mean(1)


def slope(xs, ys):
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


if __name__ == "__main__":
    gammas = [10.0, 30.0, 100.0]
    th = lambda g: jnp.array([1.0, 1.0, 1.0, g, 1.0])
    v_chart = jnp.array([0.0, -1.0, 1.0, 0.0, -1.0]); v_c = jnp.array([0.0, 0.0, 0.0, 0.0, 1.0])
    wsens = []
    for g in gammas:
        S = np.asarray(stats(th(g))); Sig = np.cov(S); W = np.linalg.inv(np.linalg.cholesky(Sig))
        J = np.asarray(jax.jacfwd(mean_stats)(th(g)))            # (8, 5)
        r1 = np.abs(J @ np.asarray(v_chart)).max() / np.abs(J).max()
        dc = J @ np.asarray(v_c); wsens.append(float(np.linalg.norm(W @ dc)))
        print(f"gamma={g:5.0f}  R1 |J v_chart|/max|J| = {r1:.1e}   R2 whitened |dE[phi]/ds| = {wsens[-1]:.4e}   "
              f"(raw |dE[phi]/ds| = {np.linalg.norm(dc):.3e})", flush=True)
    print(f"R2 slope in gamma: {slope(gammas, wsens):+.3f}  (statistic-level information about c ∝ gamma^{2 * slope(gammas, wsens):+.2f})")
    g = 30.0
    R = lambda t: jax.grad(lambda hh: mean_stats(t, hh)[0])(0.0)    # response of E[x] to the covariant push
    r0 = float(R(th(g)))
    dlog_c = float(jax.jvp(R, (th(g),), (v_c,))[1]) / r0              # d ln R / d ln s at s = 1
    dch = float(jax.jvp(R, (th(g),), (v_chart,))[1]) / abs(r0)
    print(f"R3 gamma={g:.0f}: response of E[x] to covariant push {r0:+.5f}; d ln R / d ln s = {dlog_c:+.4f}; "
          f"relative change along v_chart {dch:+.1e}")
    J = np.asarray(jax.jacfwd(mean_stats)(th(g))); t0 = np.asarray(th(g)); Jf = []
    for i in range(5):
        e = np.zeros(5); e[i] = 1e-5 * max(1.0, abs(t0[i]))
        Jf.append((np.asarray(mean_stats(jnp.asarray(t0 + e))) - np.asarray(mean_stats(jnp.asarray(t0 - e)))) / (2 * e[i]))
    Jf = np.stack(Jf, -1)
    print(f"R4 gamma={g:.0f}: max |J_ad - J_fd| / max |J_ad| = {np.abs(J - Jf).max() / np.abs(J).max():.2e}")
