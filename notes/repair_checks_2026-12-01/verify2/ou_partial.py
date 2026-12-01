"""2-D OU, drift -A, record x only. Fisher information about alpha per unit length.

(a) exact: x sampled at step dt on [0,T], Gaussian vector, I = 1/2 tr(S^-1 S_a S^-1 S_a)
(b) T -> inf, continuous record: Whittle, (1/4pi) int (d_a log S_xx(w))^2 dw,
    S_xx computed from the matrix transfer function, not from the paper's eq:sxx
(c) whole state recorded: eq:pathdistance closed form, E[x^2]/sigma_x^2
Derivatives in alpha by central differences.
"""
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov, cho_factor, cho_solve
from scipy.integrate import quad

al, de, mu, mup, sx, sz = 1.0, 2.0, 0.5, 0.8, 1.0, 1.0
Q = np.diag([sx**2, sz**2])


def Amat(a):
    return np.array([[a, mu], [mup, de]])


def statcov(a):
    A = Amat(a)
    # drift -A: (-A) P + P (-A)^T + Q = 0
    return solve_continuous_lyapunov(-A, -Q)


def acov(a, lags):
    A = Amat(a)
    P = statcov(a)
    return np.array([(expm(-A * h) @ P)[0, 0] for h in lags])


def info_exact(T, dt, h=1e-5):
    n = int(round(T / dt)) + 1
    lags = np.arange(n) * dt
    g0 = acov(al, lags)
    gd = (acov(al + h, lags) - acov(al - h, lags)) / (2 * h)
    idx = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    S = g0[idx]
    Sa = gd[idx]
    c = cho_factor(S)
    M = cho_solve(c, Sa)
    return 0.5 * np.sum(M * M.T)


def Sxx(a, w):
    A = Amat(a)
    H = np.linalg.inv(1j * w * np.eye(2) + A)
    return (H @ Q @ H.conj().T)[0, 0].real


def dlogS(w, h=1e-6):
    return (np.log(Sxx(al + h, w)) - np.log(Sxx(al - h, w))) / (2 * h)


def info_whittle():
    f = lambda w: dlogS(w) ** 2
    v, _ = quad(f, 0, np.inf, limit=400)
    return 2 * v / (4 * np.pi)


def Sxx_paper(a, w):
    num = sx**2 * w**2 + (de**2 * sx**2 + mu**2 * sz**2)
    den = (a * de - mu * mup - w**2) ** 2 + w**2 * (a + de) ** 2
    return num / den


if __name__ == "__main__":
    P = statcov(al)
    full = P[0, 0] / sx**2
    wh = info_whittle()
    # side check: paper's eq:sxx against the transfer function (shape only)
    ws = np.array([0.0, 0.3, 1.0, 3.0, 10.0])
    ratio = np.array([Sxx(al, w) / Sxx_paper(al, w) for w in ws])
    print("eq:sxx / transfer-function ratio at", ws, ":", ratio)
    print(f"whole state, eq:pathdistance: I_1 = P_xx/sx^2 = {full:.5f}")
    print(f"x only, T->inf continuous (Whittle): I_1 = {wh:.5f}")
    print("x only, exact Gaussian, I_T/T:")
    print(" dt      T     n     I_T/T")
    for dt in (0.1, 0.05, 0.025):
        for T in (5, 10, 20, 40, 80, 160):
            n = int(round(T / dt)) + 1
            if n > 3300:
                continue
            print(f"{dt:5.3f} {T:5d} {n:5d}  {info_exact(T, dt) / T:.5f}")
