"""What a record says about a constant against what it says about a starting state.

Registered in doc/LOG.md, 2026-11-27 (late), before this was run.

A recorded variable x driven by a hidden one y:
    dx = -(alpha x + y) dt + dW1,     dy = -delta y dt + sqrt(2 delta) dW2,
started at x = 0, y = y0, recorded every 0.2 time units up to time T. The record is exactly Gaussian, so the Fisher
information is computed in closed form from its mean and covariance (no simulation):
    about a mean parameter:        m'^T S^-1 m'
    about a covariance parameter:  m'^T S^-1 m' + (1/2) tr(S^-1 S' S^-1 S')
(a) the hidden start y0 enters the mean only; (b) the rate constant alpha enters both.

Run:  python3 -I notes/check_parameter_against_state.py
"""

import numpy as np
from scipy.linalg import expm

DT = 0.2


def record_law(alpha, delta, y0, n, noise_y=1.0):
    """Mean and covariance of (x(DT), ..., x(n DT)) for the start (0, y0). noise_y scales the noise on y (1 = as registered)."""
    A = np.array([[alpha, 1.0], [0.0, delta]])
    Q = np.diag([1.0, 2.0 * delta * noise_y**2])
    # one-step transition and one-step noise covariance (Van Loan's block-exponential formula for dz = Ac z dt + noise,
    # here with Ac = -A; the first run had Ac = +A by mistake and overflowed)
    Ac = -A
    M = np.block([[-Ac, Q], [np.zeros((2, 2)), Ac.T]]) * DT
    E = expm(M)
    F = E[2:, 2:].T                      # exp(Ac DT) = exp(-A DT)
    Qd = F @ E[:2, 2:]                   # integral of exp(Ac s) Q exp(Ac^T s) over one step
    assert np.abs(F - expm(Ac * DT)).max() < 1e-12 and np.all(np.abs(np.linalg.eigvals(F)) < 1)
    z = np.array([0.0, y0])
    P = np.zeros((2, 2))                 # covariance of the state at the current time (deterministic start)
    means, Ps = [], []
    for _ in range(n):
        z = F @ z
        P = F @ P @ F.T + Qd
        means.append(z[0]); Ps.append(P.copy())
    # Cov(x_s, x_t) for s <= t is [P_s F^(t-s)^T]_{00}
    S = np.empty((n, n))
    for i in range(n):
        v = Ps[i][0].copy()              # row 0 of P_i
        S[i, i] = v[0]
        for j in range(i + 1, n):
            v = v @ F.T
            S[i, j] = S[j, i] = v[0]
    return np.array(means), S


def information(delta, T, h=1e-5):
    n = int(round(T / DT))
    m, S = record_law(1.0, delta, 1.0, n)
    Si = np.linalg.inv(S)
    # (a) the hidden start: the mean is linear in y0
    m1, _ = record_law(1.0, delta, 2.0, n)
    dm = m1 - m
    info_start = dm @ Si @ dm
    # (b) the rate constant alpha: central differences of mean and covariance
    mp, Sp = record_law(1.0 + h, delta, 1.0, n)
    mm, Sm = record_law(1.0 - h, delta, 1.0, n)
    dma, dS = (mp - mm) / (2 * h), (Sp - Sm) / (2 * h)
    B = Si @ dS
    info_rate = dma @ Si @ dma + 0.5 * np.trace(B @ B)
    return info_start, info_rate


if __name__ == "__main__":
    Ts = (5, 10, 20, 40, 80, 160, 320)
    for delta, name in ((2.0, "fast hidden variable (delta = 2, forgets in about 0.5)"),
                        (0.02, "slow hidden variable (delta = 0.02, forgets in about 50)")):
        print(name)
        print("      T   info about hidden start   info about the rate constant   rate info / T")
        for T in Ts:
            a, b = information(delta, T)
            print(f"  {T:5d}   {a:22.4f}   {b:28.3f}   {b / T:13.4f}")

    # ---- added after the registered run, to check the explanation of its one missed prediction (not registered):
    # is it the hidden variable's own noise that blurs its start before its relaxation does?
    def start_information(delta, T, noise_y):
        n = int(round(T / DT))
        m0, S = record_law(1.0, delta, 0.0, n, noise_y)
        m1, _ = record_law(1.0, delta, 1.0, n, noise_y)
        return (m1 - m0) @ np.linalg.solve(S, m1 - m0)

    print("explanation check, information about the slow hidden start (delta = 0.02) against the noise on y")
    for s, name in ((1.0, "as registered"), (0.1, "ten times smaller"), (0.0, "none")):
        print(f"  noise on y {name:17s}: " + "  ".join(f"T={T}: {start_information(0.02, T, s):.2f}" for T in Ts))
    print("explanation check, registered noise: where the information reaches 90% of its plateau")
    grid = (2, 5, 10, 20, 40, 80, 160)
    for d in (0.08, 0.02, 0.005):
        vals = [start_information(d, T, 1.0) for T in grid]
        first = next(T for T, v in zip(grid, vals) if v > 0.9 * vals[-1])
        print(f"  delta = {d}: plateau {vals[-1]:.2f}; first T above 90%: {first}; 1/sqrt(2 delta) = {1 / np.sqrt(2 * d):.1f}; 1/delta = {1 / d:.0f}")
