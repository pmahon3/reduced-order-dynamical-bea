"""Worked case for the tolerance: multiscale entropy on Example C of the paper.

Registered in doc/LOG.md (2026-11-29) before running. Two independent routes:

  theory   population sample entropy of the window means of a stationary Gaussian record, from the exact
           autocovariance (probability that the difference of two independent stretches falls in a box);
  praxis   the published algorithm (Richman and Moorman's sample entropy on non-overlapping window means, after
           Costa, Goldberger and Peng) run on simulated records. This is my own implementation of the published
           definition, checked here against a brute-force count. It is a hypothesis about any lab's actual code.

Example C: d(x, z) = -A (x, z) dt + diag(sx, sz) dW,  A = [[alpha, mu], [mu', delta]],  record x.
The fast hidden variable is parametrised so that the reduced model's coefficients stay fixed while delta moves:
  reduced rate   lam = alpha - mu*mu'/delta          (held fixed)
  reduced noise  D   = sx^2 + mu^2 sz^2 / delta^2     (held fixed, with sz = sz0 * delta)

Stages (run one at a time, smallest first):
  ring         hand value checked by enumeration: Fisher information about K' in one draw of five kept spins
  brute        the tree-based pair count against a brute-force count on a short series
  theory       population curves, both ways of setting r, and their sensitivity to the fast pole
  praxis       simulated records, both ways of setting r, several replicates

Run:  python3 -I notes/check_tolerance_multiscale_entropy.py STAGE [options]
"""
import argparse
import math
import sys

import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov
from scipy.spatial import cKDTree
from scipy.special import ndtr

# ---------------------------------------------------------------------------------------------------------
# Settings of praxis. Filled from the literature search before the run (see doc/LOG.md).
M_TEMPLATE = 2          # template length m
C_TOL = 0.5             # tolerance r as a fraction c of the spread (standard deviation)
# Model units: slow time 1, fast time 1/delta.
DT = 0.01
SCALES = [1, 2, 3, 4, 5, 8, 12, 16, 20, 32, 64, 128, 256, 512, 1024]   # 1-20 is the range used in praxis


# ---------------------------------------------------------------------------------------------------------
# Example C
def example_c(delta, lam=1.0, mu=2.0, sz0=0.5, sx=1.0):
    """Drift matrix and noise amplitudes with the reduced coefficients (lam, D) held fixed as delta moves."""
    alpha = lam + mu * mu / delta
    A = np.array([[alpha, mu], [mu, delta]])
    return A, sx, sz0 * delta


def stationary_cov(A, sx, sz):
    # A P + P A^T = Q
    return solve_continuous_lyapunov(A, np.diag([sx * sx, sz * sz]))


def autocov_x(A, P, taus):
    """c(tau) = [expm(-A |tau|) P]_00 for an array of lags."""
    w, V = np.linalg.eig(-A)
    Vinv_P = np.linalg.solve(V, P.astype(complex))
    taus = np.abs(np.asarray(taus, float))
    # [V diag(e^{w tau}) V^{-1} P]_00 = sum_k V[0,k] e^{w_k tau} (V^{-1}P)[k,0]
    return np.real(np.exp(np.outer(taus, w)) @ (V[0, :] * Vinv_P[:, 0]))


def window_autocov(A, P, s, dt, max_lag):
    """Autocovariance, at lags 0..max_lag windows, of means over s consecutive samples."""
    d = np.arange(-(s - 1), s)
    weight = (s - np.abs(d)) / float(s * s)
    return np.array([np.dot(weight, autocov_x(A, P, (lag * s + d) * dt)) for lag in range(max_lag + 1)])


# ---------------------------------------------------------------------------------------------------------
# Theory: population sample entropy of a stationary Gaussian sequence with autocovariance c[0..m]
_GL_X, _GL_W = np.polynomial.legendre.leggauss(96)


def _gl(a, b):
    return 0.5 * (b - a) * _GL_X + 0.5 * (b + a), 0.5 * (b - a) * _GL_W


def _box_prob(c, k, r):
    """P(|D_1|<r, ..., |D_k|<r) for D ~ N(0, 2*Toeplitz(c[0..k-1])), k in {1, 2, 3}.

    Integrates the outer coordinates by Gauss-Legendre on the part of [-r, r] where the conditional density lives,
    and the innermost coordinate in closed form. Stays accurate when neighbouring samples are nearly equal.
    """
    v1 = 2.0 * c[0]
    if k == 1:
        return math.erf(r / math.sqrt(2.0 * v1))
    rho = c[1] / c[0]
    sd2 = math.sqrt(max(v1 * (1.0 - rho * rho), 1e-300))
    if k == 2:
        x, w = _gl(-r, r)
        dens = np.exp(-0.5 * x * x / v1) / math.sqrt(2.0 * math.pi * v1)
        inner = ndtr((r - rho * x) / sd2) - ndtr((-r - rho * x) / sd2)
        return float(np.sum(w * dens * inner))
    if k == 3:
        S2 = 2.0 * np.array([[c[0], c[1]], [c[1], c[0]]])
        b = np.linalg.solve(S2, 2.0 * np.array([c[2], c[1]]))
        v3 = 2.0 * c[0] - float(np.dot(2.0 * np.array([c[2], c[1]]), b))
        sd3 = math.sqrt(max(v3, 1e-300))
        x1, w1 = _gl(-r, r)
        total = 0.0
        for a, wa in zip(x1, w1):
            lo, hi = max(-r, rho * a - 9.0 * sd2), min(r, rho * a + 9.0 * sd2)
            if hi <= lo:
                continue
            x2, w2 = _gl(lo, hi)
            dens2 = np.exp(-0.5 * ((x2 - rho * a) / sd2) ** 2) / (math.sqrt(2.0 * math.pi) * sd2)
            mean3 = b[0] * a + b[1] * x2
            inner = ndtr((r - mean3) / sd3) - ndtr((-r - mean3) / sd3)
            dens1 = math.exp(-0.5 * a * a / v1) / math.sqrt(2.0 * math.pi * v1)
            total += wa * dens1 * float(np.sum(w2 * dens2 * inner))
        return total
    raise ValueError("k must be 1, 2 or 3")


def population_sampen(c, m, r):
    """-ln [ P(m+1 consecutive differences within r) / P(m within r) ], two independent stretches."""
    return -math.log(_box_prob(c, m + 1, r) / _box_prob(c, m, r))


def theory_curves(delta, m=M_TEMPLATE, ctol=C_TOL, dt=DT, scales=SCALES):
    A, sx, sz = example_c(delta)
    P = stationary_cov(A, sx, sz)
    sd1 = math.sqrt(window_autocov(A, P, 1, dt, 0)[0])
    rows = []
    for s in scales:
        c = window_autocov(A, P, s, dt, m)
        sds = math.sqrt(c[0])
        fixed = population_sampen(c, m, ctol * sd1)
        reset = population_sampen(c, m, ctol * sds)
        rows.append((s, sds / sd1, fixed, reset))
    return rows


# ---------------------------------------------------------------------------------------------------------
# Praxis: the published algorithm
def coarse_grain(u, s):
    n = (len(u) // s) * s
    return u[:n].reshape(-1, s).mean(axis=1)


def _pairs_within(templates, r):
    """Number of unordered pairs of distinct rows within r in the maximum norm."""
    tree = cKDTree(templates)
    return (int(tree.count_neighbors(tree, r, p=np.inf)) - len(templates)) // 2


def sample_entropy(u, m, r):
    """Richman and Moorman: N-m templates of length m and of length m+1; -ln(A/B)."""
    n = len(u) - m
    tm = np.stack([u[i:i + n] for i in range(m)], axis=1)
    tm1 = np.stack([u[i:i + n] for i in range(m + 1)], axis=1)
    B = _pairs_within(tm, r)
    Acount = _pairs_within(tm1, r)
    return -math.log(Acount / B), Acount, B


def sample_entropy_brute(u, m, r):
    n = len(u) - m
    A = B = 0
    for i in range(n - 1):
        dm = np.max(np.abs(np.stack([u[i + 1 + k:n + k] - u[i + k] for k in range(m)], axis=1)), axis=1)
        ok = dm <= r
        B += int(ok.sum())
        dlast = np.abs(u[i + 1 + m:n + m] - u[i + m])
        A += int((ok & (dlast <= r)).sum())
    return -math.log(A / B), A, B


def simulate_x(delta, n_raw, dt, rng, chunk=1_000_000):
    """Exact sampling of the stationary two-variable process; returns the record x as float32."""
    A, sx, sz = example_c(delta)
    P = stationary_cov(A, sx, sz)
    F = expm(-A * dt)
    Qd = P - F @ P @ F.T
    L = np.linalg.cholesky(0.5 * (Qd + Qd.T))
    state = np.linalg.cholesky(P) @ rng.standard_normal(2)
    out = np.empty(n_raw, dtype=np.float32)
    f00, f01, f10, f11 = F.ravel()
    done = 0
    while done < n_raw:
        k = min(chunk, n_raw - done)
        e = rng.standard_normal((k, 2)) @ L.T
        x, z = state
        buf = np.empty(k)
        for i in range(k):
            x, z = f00 * x + f01 * z + e[i, 0], f10 * x + f11 * z + e[i, 1]
            buf[i] = x
        state = np.array([x, z])
        out[done:done + k] = buf
        done += k
    return out


def praxis_curves(delta, n_raw, max_points, rng, m=M_TEMPLATE, ctol=C_TOL, dt=DT, scales=SCALES):
    x = simulate_x(delta, n_raw, dt, rng).astype(np.float64)
    rows = []
    for s in scales:
        # The stretch of the record analysed at this window: at most max_points window means.
        # "r fixed" is taken from the spread of that same stretch before averaging, as the original
        # algorithm takes it from the record it is given.
        seg = x[:max_points * s]
        y = coarse_grain(seg, s)
        if len(y) < 2000:
            rows.append((s, len(y), float("nan"), float("nan"), float("nan")))
            continue
        sd1 = float(np.std(seg))
        sds = float(np.std(y))
        fixed = sample_entropy(y, m, ctol * sd1)[0]
        reset = sample_entropy(y, m, ctol * sds)[0]
        rows.append((s, len(y), sds / sd1, fixed, reset))
    return rows


# ---------------------------------------------------------------------------------------------------------
def stage_ring():
    # Ring of five spins with coupling K: Fisher information about K in one draw = Var(sum_i s_i s_{i+1}).
    K = math.atanh(math.tanh(0.8) * math.tanh(0.5))
    n = 5
    energies, weights = [], []
    for code in range(2 ** n):
        s = [1 if (code >> i) & 1 else -1 for i in range(n)]
        e = sum(s[i] * s[(i + 1) % n] for i in range(n))
        energies.append(e)
        weights.append(math.exp(K * e))
    w = np.array(weights) / sum(weights)
    e = np.array(energies, float)
    info = float(np.sum(w * e * e) - np.sum(w * e) ** 2)
    print(f"K' = {K:.6f}; Fisher information about K' in one draw of the five kept spins = {info:.4f}")
    for N in (100, 1000, 10000):
        se = 1.0 / math.sqrt(N * info)
        print(f"  {N:6d} draws: standard error of K' = {se:.4f}; two standard errors = {2 * se:.4f}")


def stage_brute(seed):
    rng = np.random.default_rng(seed)
    x = simulate_x(20.0, 60_000, DT, rng).astype(np.float64)
    for s in (1, 8, 32):
        y = coarse_grain(x, s)[:1500]
        r = C_TOL * float(np.std(y))
        fast = sample_entropy(y, M_TEMPLATE, r)
        slow = sample_entropy_brute(y, M_TEMPLATE, r)
        print(f"window {s:3d}, {len(y)} points: tree A,B = {fast[1]},{fast[2]}  brute A,B = {slow[1]},{slow[2]}  "
              f"entropy {fast[0]:.6f} / {slow[0]:.6f}")


def stage_theory(deltas, ddelta):
    print(f"m = {M_TEMPLATE}, r = {C_TOL} x spread, sampling interval {DT}; windows in samples; entropies in nats")
    limit = -math.log(math.erf(C_TOL / 2.0))
    print(f"hand value for independent window means with r reset: -ln erf(c/2) = {limit:.4f}")
    for delta in deltas:
        base = theory_curves(delta)
        up = theory_curves(delta * (1.0 + ddelta))
        print(f"\ndelta = {delta} (fast time {1.0 / delta:.3f}; slow time 1.0)")
        print(" window  time    spread    r fixed   r reset   gap      ln(spread)  | d/dln(delta): fixed    reset")
        for (s, ratio, fx, rs), (_, _, fx2, rs2) in zip(base, up):
            dfx = (fx2 - fx) / math.log(1.0 + ddelta)
            drs = (rs2 - rs) / math.log(1.0 + ddelta)
            print(f" {s:6d}  {s * DT:6.2f}  {ratio:7.4f}  {fx:8.4f}  {rs:8.4f}  {fx - rs:8.4f}  {math.log(ratio):9.4f}"
                  f"   |              {dfx:8.4f}  {drs:8.4f}")


def stage_praxis(deltas, n_raw, max_points, reps, seed):
    print(f"m = {M_TEMPLATE}, r = {C_TOL} x spread, sampling interval {DT}; {reps} runs of {n_raw} samples each; "
          f"at most {max_points} window means per window")
    for delta in deltas:
        th = theory_curves(delta)
        runs = [praxis_curves(delta, n_raw, max_points, np.random.default_rng(seed + 1000 * k + int(delta)))
                for k in range(reps)]
        print(f"\ndelta = {delta}")
        print(" window  points   r fixed: theory  runs mean  s.e.     r reset: theory  runs mean  s.e.")
        for i, (s, _, fx, rs) in enumerate(th):
            pts = runs[0][i][1]
            f = np.array([run[i][3] for run in runs])
            g = np.array([run[i][4] for run in runs])
            if np.any(np.isnan(f)):
                print(f" {s:6d}  {pts:6d}   (too few window means)")
                continue
            se = lambda a: float(np.std(a, ddof=1) / math.sqrt(len(a))) if len(a) > 1 else float("nan")
            print(f" {s:6d}  {pts:6d}            {fx:7.4f}   {f.mean():7.4f}  {se(f):6.4f}            "
                  f"{rs:7.4f}   {g.mean():7.4f}  {se(g):6.4f}")


def main(argv):
    p = argparse.ArgumentParser()
    p.add_argument("stage", choices=["ring", "brute", "theory", "praxis"])
    p.add_argument("--deltas", type=float, nargs="+", default=[20.0])
    p.add_argument("--ddelta", type=float, default=0.02)
    p.add_argument("--n-raw", type=int, default=200_000)
    p.add_argument("--max-points", type=int, default=20_000)
    p.add_argument("--reps", type=int, default=2)
    p.add_argument("--seed", type=int, default=20261129)
    p.add_argument("--scales", type=int, nargs="+", default=None, help="windows to use (default: all)")
    a = p.parse_args(argv)
    if a.scales:
        SCALES[:] = a.scales
    if a.stage == "ring":
        stage_ring()
    elif a.stage == "brute":
        stage_brute(a.seed)
    elif a.stage == "theory":
        stage_theory(a.deltas, a.ddelta)
    else:
        stage_praxis(a.deltas, a.n_raw, a.max_points, a.reps, a.seed)


if __name__ == "__main__":
    main(sys.argv[1:])
