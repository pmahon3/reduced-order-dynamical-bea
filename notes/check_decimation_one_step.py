"""One step of decimation on an Ising ring with two alternating couplings.

Registered in doc/LOG.md (entry "what theta should mean: a look at the renormalisation group") before this was run.

Ring of 10 spins s_0..s_9 in {-1, +1}. Bond (2j, 2j+1) has coupling K1; bond (2j+1, 2j+2) has coupling K2.
Weight of a configuration: exp(sum over bonds of K * s_i s_j). Record: the even spins. Statistic: drop the odd spins.
Claim under check: the distribution of the even spins is that of a 5-spin ring with coupling K' = artanh(tanh K1 tanh K2).

Run:  python3 -I notes/check_decimation_one_step.py
"""

import itertools
import numpy as np

N = 10


def full_distribution_of_even_spins(K1, K2):
    p = {}
    for s in itertools.product((-1, 1), repeat=N):
        e = 0.0
        for j in range(N // 2):
            e += K1 * s[2 * j] * s[2 * j + 1] + K2 * s[2 * j + 1] * s[(2 * j + 2) % N]
        key = s[0::2]
        p[key] = p.get(key, 0.0) + np.exp(e)
    z = sum(p.values())
    return np.array([p[k] / z for k in sorted(p)])


def reduced_distribution(Kp):
    p = {}
    for s in itertools.product((-1, 1), repeat=N // 2):
        e = sum(Kp * s[j] * s[(j + 1) % (N // 2)] for j in range(N // 2))
        p[s] = np.exp(e)
    z = sum(p.values())
    return np.array([p[k] / z for k in sorted(p)])


def rho(K1, K2):
    return np.arctanh(np.tanh(K1) * np.tanh(K2))


if __name__ == "__main__":
    K1, K2 = 0.8, 0.5
    Kp = rho(K1, K2)
    a, b = full_distribution_of_even_spins(K1, K2), reduced_distribution(Kp)
    print(f"(i)  K1 = {K1}, K2 = {K2}: K' = {Kp:.6f}; largest difference between the two distributions of the kept spins = {np.abs(a - b).max():.1e}")
    # (ii) along the curve tanh K1 tanh K2 = const, and across it
    K1b = 1.2; K2b = np.arctanh(np.tanh(K1) * np.tanh(K2) / np.tanh(K1b))
    c = full_distribution_of_even_spins(K1b, K2b)
    d = full_distribution_of_even_spins(K1 + 0.2, K2)
    print(f"(ii) along the curve to (K1, K2) = ({K1b}, {K2b:.6f}): largest change = {np.abs(c - a).max():.1e};  across it to ({K1 + 0.2}, {K2}): largest change = {np.abs(d - a).max():.3f}")
    # (iii) rank of the Jacobian of the kept spins' distribution in (K1, K2)
    h = 1e-5
    J = np.stack([(full_distribution_of_even_spins(K1 + h, K2) - full_distribution_of_even_spins(K1 - h, K2)) / (2 * h),
                  (full_distribution_of_even_spins(K1, K2 + h) - full_distribution_of_even_spins(K1, K2 - h)) / (2 * h)], 1)
    sv = np.linalg.svd(J, compute_uv=False)
    print(f"(iii) singular values of the Jacobian in (K1, K2): {sv[0]:.4f}, {sv[1]:.1e}")
    g = np.array([(rho(K1 + h, K2) - rho(K1 - h, K2)) / (2 * h), (rho(K1, K2 + h) - rho(K1, K2 - h)) / (2 * h)])
    v = np.array([-g[1], g[0]]) / np.linalg.norm(g)
    print(f"      forgotten direction (tangent to the curve): ({v[0]:+.4f}, {v[1]:+.4f}); |J v| = {np.linalg.norm(J @ v):.1e}")
