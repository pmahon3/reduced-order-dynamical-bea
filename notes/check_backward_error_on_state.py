"""The settled backward error on the state, and the parameter backward error as its structured case (Section 2.3).

For a model dx/dt = F_theta(x) and a differentiable curve xhat through a record, the residual in the model theta is
r_theta(t) = d xhat/dt - F_theta(xhat(t)). A model theta' reproduces the curve exactly iff
r_theta(t) = F_theta'(xhat(t)) - F_theta(xhat(t)) for all t.

(1) Oscillator solved by Euler's scheme: the residual is (A_thetahat - A_theta0) xhat(t), a change of parameters.
(2) Logistic equation dx/dt = theta x (1 - x) solved by Euler's scheme: to first order in the step the record
    follows dx/dt = theta x(1-x) - (tau/2) theta^2 x(1-x)(1-2x), and no change of theta makes the added term.

Run:  python3 -I notes/check_backward_error_on_state.py
"""
import math
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar

tau = 0.1

# (1) the oscillator
def A(th):
    return np.array([[th[0], -th[1]], [th[1], th[0]]])
th0 = (0.0, 1.0)
thhat = (math.log(1 + tau * tau) / (2 * tau), math.atan(tau) / tau)
x0 = np.array([1.0, 0.0])
worst = 0.0
h = 1e-5
for t in np.linspace(0.0, 2.0, 21):
    xh = expm(t * A(thhat)) @ x0
    dxh = (expm((t + h) * A(thhat)) @ x0 - expm((t - h) * A(thhat)) @ x0) / (2 * h)
    worst = max(worst, np.linalg.norm((dxh - A(th0) @ xh) - (A(thhat) - A(th0)) @ xh))
step_gap = np.linalg.norm(expm(tau * A(thhat)) - (np.eye(2) + tau * A(th0)))
print(f"(1) oscillator: the curve is the Euler record at the step times (gap {step_gap:.1e});")
print(f"    residual in theta0 against (A_thetahat - A_theta0) xhat, largest difference over 21 times: {worst:.1e}")

# (2) the logistic equation
theta, xstart, n = 1.0, 0.1, 100
rec = [xstart]
for _ in range(n):
    rec.append(rec[-1] + tau * theta * rec[-1] * (1 - rec[-1]))
rec = np.array(rec)
times = tau * np.arange(n + 1)

def exact(th):
    e = np.exp(th * times)
    return xstart * e / (1 + xstart * (e - 1))

def rms(a):
    return float(np.sqrt(np.mean(a * a)))

fit = minimize_scalar(lambda th: rms(exact(th) - rec), bounds=(0.5, 1.5), method="bounded", options={"xatol": 1e-12})

def rk4(f, x, t_end, m=20):
    out = [x]
    hh = tau / m
    for _ in range(n):
        for _ in range(m):
            k1 = f(x); k2 = f(x + 0.5 * hh * k1); k3 = f(x + 0.5 * hh * k2); k4 = f(x + hh * k3)
            x = x + hh * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        out.append(x)
    return np.array(out)

modified = rk4(lambda x: theta * x * (1 - x) - 0.5 * tau * theta ** 2 * x * (1 - x) * (1 - 2 * x), xstart, n * tau)
m_theta, m_best, m_mod = rms(exact(theta) - rec), fit.fun, rms(modified - rec)
print(f"(2) logistic, theta = {theta}, start {xstart}, step {tau}, {n} steps; root-mean-square misfit to the Euler record:")
print(f"    the intended model theta:                 {m_theta:.2e}")
print(f"    the best model in the family, theta' = {fit.x:.5f}: {m_best:.2e}  ({100 * m_best / m_theta:.0f}% of the first)")
print(f"    the modified equation, outside the family: {m_mod:.2e}  ({m_best / m_mod:.0f} times better than the best theta')")
