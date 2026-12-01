"""Extra: I_T/T at short T for alpha; I_T/T for the diffusion parameter sigma_x vs dt; Whittle integrand for sigma_x at large w;
Richardson a + b/T on the alpha rows."""
import numpy as np
import ou_partial as m
from scipy.linalg import expm, solve_continuous_lyapunov, cho_factor, cho_solve

for T in (1, 2):
    print(f"alpha, dt=0.05, T={T}: I_T/T = {m.info_exact(T, 0.05) / T:.5f}")

def acov_sx(sx, lags):
    Q = np.diag([sx**2, m.sz**2])
    A = m.Amat(m.al)
    P = solve_continuous_lyapunov(-A, -Q)
    return np.array([(expm(-A * h) @ P)[0, 0] for h in lags])

def info_sx(T, dt, h=1e-5):
    n = int(round(T / dt)) + 1
    lags = np.arange(n) * dt
    g0 = acov_sx(m.sx, lags); gd = (acov_sx(m.sx + h, lags) - acov_sx(m.sx - h, lags)) / (2 * h)
    idx = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    M = cho_solve(cho_factor(g0[idx]), gd[idx])
    return 0.5 * np.sum(M * M.T)

for dt in (0.2, 0.1, 0.05, 0.025):
    v = info_sx(20, dt) / 20
    print(f"sigma_x, T=20, dt={dt}: I_T/T = {v:.3f}, times dt = {v * dt:.3f}")

def dlogS_sx(w, h=1e-6):
    def S(sx):
        Q = np.diag([sx**2, m.sz**2]); H = np.linalg.inv(1j * w * np.eye(2) + m.Amat(m.al))
        return (H @ Q @ H.conj().T)[0, 0].real
    return (np.log(S(m.sx + h)) - np.log(S(m.sx - h))) / (2 * h)
print("sigma_x Whittle integrand (d log S)^2 at w=10,100,1000:", [round(dlogS_sx(w) ** 2, 4) for w in (10, 100, 1000)])

rows = {0.1: (0.59185, 0.58693), 0.05: (0.59284, 0.58792), 0.025: (0.60294, 0.59309)}
Ts = {0.1: (80, 160), 0.05: (80, 160), 0.025: (40, 80)}
for dt, (a1, a2) in rows.items():
    T1, T2 = Ts[dt]
    b = (a1 - a2) / (1 / T1 - 1 / T2); a = a2 - b / T2
    print(f"alpha, dt={dt}: fit a + b/T from T={T1},{T2}: a = {a:.5f}, b = {b:.3f}")
