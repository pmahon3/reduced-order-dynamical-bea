"""The settled case: Euler's scheme on a linear oscillator, in the paper's terms.

Registered in doc/LOG.md (entry "plan: the paper reorganised as an explication") before this was run.

Model: dx/dt = A_theta x,  A_theta = [[t1, -t2], [t2, t1]]  (growth rate t1, frequency t2).
Intended model theta0 = (0, 1). Record: Euler's scheme with step TAU from (1, 0), every step recorded.
Statistic: the whole record. No reduction.

Run:  python3 -I notes/check_settled_case_oscillator.py
"""

import numpy as np

TAU = 0.1
X0 = np.array([1.0, 0.0])


def A(t1, t2):
    return np.array([[t1, -t2], [t2, t1]])


def exact_record(theta, n):
    """Exact solution at the times TAU, 2 TAU, ..., n TAU, as one vector of length 2n."""
    t1, t2 = theta
    out = []
    for k in range(1, n + 1):
        t = k * TAU
        c, s = np.cos(t2 * t), np.sin(t2 * t)
        out.append(np.exp(t1 * t) * np.array([[c, -s], [s, c]]) @ X0)
    return np.concatenate(out)


def euler_record(theta, n):
    M = np.eye(2) + TAU * A(*theta)
    x, out = X0.copy(), []
    for _ in range(n):
        x = M @ x
        out.append(x.copy())
    return np.concatenate(out)


def jacobian(theta, n, h=1e-6):
    cols = []
    for i in range(2):
        e = np.zeros(2); e[i] = h
        cols.append((exact_record(np.array(theta) + e, n) - exact_record(np.array(theta) - e, n)) / (2 * h))
    return np.stack(cols, 1)


if __name__ == "__main__":
    theta0 = np.array([0.0, 1.0])
    theta_hat = np.array([np.log(1 + TAU**2) / (2 * TAU), np.arctan(TAU) / TAU])
    print(f"theta_hat = ({theta_hat[0]:.6f}, {theta_hat[1]:.6f});  theta_hat - theta0 = ({theta_hat[0]:+.6f}, {theta_hat[1] - 1:+.6f})"
          f"  (frequency lower by {100 * (1 - theta_hat[1]):.3f}%)")
    for n in (20, 40, 80):
        y = euler_record(theta0, n)                       # the computed record
        mis_hat = np.linalg.norm(exact_record(theta_hat, n) - y)
        mis_0 = np.linalg.norm(exact_record(theta0, n) - y)
        J = jacobian(theta0, n)
        kappa = 1.0 / np.linalg.svd(J, compute_uv=False)[-1]
        d = np.linalg.norm(theta_hat - theta0)
        print(f"n = {n:3d} steps: misfit of theta_hat = {mis_hat:.1e};  misfit of theta0 = {mis_0:.4f};  "
              f"|theta_hat - theta0| = {d:.6f};  kappa = {kappa:.4f};  kappa x misfit of theta0 = {kappa * mis_0:.6f};  "
              f"ratio = {d / (kappa * mis_0):.3f}")
    # the frequency as the only statistic: the rotation per step of the exact flow, divided by the step
    def frequency(theta):
        x1 = exact_record(theta, 1)
        return np.arctan2(x1[1], x1[0]) / TAU
    h = 1e-6
    d1 = (frequency(theta0 + [h, 0]) - frequency(theta0 - [h, 0])) / (2 * h)
    d2 = (frequency(theta0 + [0, h]) - frequency(theta0 - [0, h])) / (2 * h)
    print(f"frequency as the only statistic: derivative in the growth rate = {d1:.1e}, in the frequency = {d2:.6f}")
