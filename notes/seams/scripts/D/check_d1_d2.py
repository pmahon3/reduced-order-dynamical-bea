"""Seam D: concrete case numbers, Check 1 (P6b random reduction), Check 2 (G2 linear Gaussian)."""
import numpy as np
from scipy.stats import norm, chi2
from scipy.optimize import brentq

rng = np.random.default_rng(20261203)
q975 = norm.ppf(0.975)

print("=== Concrete case ===")
sig = 0.1
z = norm.ppf(1 - (1 - np.sqrt(0.95)) / 2)
c2 = chi2.ppf(0.95, 2)
print(f"z = {z:.5f}, z*sig = {z*sig:.5f}, chi2_2(.95) = {c2:.5f}")
for y1, y2 in [(1.00, 1.15), (1.00, 1.50)]:
    lo, hi = max(y1, y2) - z * sig, min(y1, y2) + z * sig
    inter = (lo, hi) if lo <= hi else None
    yb = (y1 + y2) / 2
    lr = (yb - q975 * sig / np.sqrt(2), yb + q975 * sig / np.sqrt(2))
    rem = c2 * sig**2 - (y1 - y2) ** 2 / 2
    ar = (yb - np.sqrt(rem / 2), yb + np.sqrt(rem / 2)) if rem >= 0 else None
    print(f"y=({y1},{y2}): intersection {inter} width {None if inter is None else hi-lo:}")
    print(f"   LR {lr} width {lr[1]-lr[0]:.4f};  joint ball {ar} width {None if ar is None else ar[1]-ar[0]}")
# monotonicity in records (LR)
print("one record y1=0: |ab| <=", q975 * sig, "; with y2=0.4: ", (0.2 - q975 * sig / np.sqrt(2), 0.2 + q975 * sig / np.sqrt(2)))
print("prior-decided interval for a at y=1:", np.exp(-q975 * np.sqrt(0.5)), np.exp(q975 * np.sqrt(0.5)))

print("\n=== Check 1: pulling a confidence set back through a random reduction ===")
N = 200_000
# Gaussian random reduction: c ~ N(theta, 1), y ~ N(c, 1). theta = 0 wlog.
f = lambda d: norm.cdf(d + q975) - norm.cdf(d - q975)  # rho~(theta', C_Lambda(y)) with d = y - theta'
print("max of rho~(theta', C_Lambda(y)) over theta' =", f(0.0))
y = rng.normal(0, 1, N) + rng.normal(0, 1, N)
for beta in [0.05, 0.10, 0.20, 0.50]:
    if f(0.0) < 1 - beta - 1e-15:
        h = None
    elif abs(f(0.0) - (1 - beta)) < 1e-12:
        h = 0.0
    else:
        h = brentq(lambda d: f(d) - (1 - beta), 0, 20)
    cov_an = 0.0 if h is None else 2 * norm.cdf(h / np.sqrt(2)) - 1
    cov_mc = 0.0 if h is None else np.mean(np.abs(y) <= h)
    print(f"  Gaussian s=1, beta={beta}: half-width {h}, coverage analytic {cov_an:.4f}, MC {cov_mc:.4f}, "
          f"(1-a)(1-b)={(0.95)*(1-beta):.4f}")
cov_comp = np.mean(np.abs(y) <= q975 * np.sqrt(2))
print(f"  composite inversion |y-theta|<=1.96*sqrt2: MC coverage {cov_comp:.4f}")
# two-point random reduction
L = 5.0
cpt = np.where(rng.random(N) < 0.5, -L, L)
y = cpt + rng.normal(0, 1, N)
# rho~(theta', C(y)) = 0.5*1{|y-theta'+L|<=q} + 0.5*1{|y-theta'-L|<=q}; evaluate at theta'=0 (truth)
val = 0.5 * (np.abs(y + L) <= q975) + 0.5 * (np.abs(y - L) <= q975)
print("  two-point: max over draws of rho~(theta0, C(y)) =", val.max())
for beta in [0.05, 0.25, 0.49, 0.50]:
    print(f"  two-point L=5, beta={beta}: MC coverage {np.mean(val >= 1 - beta):.4f}")
# max over theta' (is region ever nonempty for beta<1/2?): intervals for theta' centred y+L and y-L, half-width q<L, disjoint
print("  the two theta'-intervals are disjoint since 1.96 < 5, so rho~ <= 1/2 everywhere")
# lax composition two-point example
print("  lax composition: Psi(theta,S) =", 0.5 * 1 + 0.5 * 0.9, ">= (1-a)(1-b) =", 0.95 * 0.95)

print("\n=== Check 2: linear Gaussian, kappa_g vs Loewner vs garbling ===")
p = 4
tol = 1e-9


def kappa2(I, g):
    Ip = np.linalg.pinv(I, rcond=1e-10)
    P = I @ Ip
    if np.linalg.norm(g - P @ g) > 1e-7 * max(1.0, np.linalg.norm(g)):
        return np.inf
    return float(g @ Ip @ g)


def rand_psd(r):
    D = rng.normal(size=(r, p))  # a linear reduction D rho, rank r
    A = rng.normal(size=(r, r)); A = A @ A.T + 0.1 * np.eye(r)  # reduced information I_C
    return D.T @ A @ D


def psd_sqrt(M):
    w, V = np.linalg.eigh((M + M.T) / 2)
    return V @ np.diag(np.sqrt(np.clip(w, 0, None))) @ V.T


n_ord = n_unord = 0
fail_a = fail_b = fail_c = 0
min_eig_noise = np.inf
max_fact_err = 0.0
n_g = 0
n_inf = 0
for trial in range(2000):
    r2 = rng.integers(1, p + 1)
    I2 = rand_psd(r2)
    # ordered: I1 = S X S with S = I2^{1/2}, 0<=X<=I
    S = psd_sqrt(I2)
    Q, _ = np.linalg.qr(rng.normal(size=(p, p)))
    lam = rng.random(p) * (rng.random(p) < 0.7)  # some zero eigenvalues
    X = Q @ np.diag(lam) @ Q.T
    I1 = S @ X @ S
    n_ord += 1
    # (a)
    gs = [I1 @ rng.normal(size=p), I2 @ rng.normal(size=p), rng.normal(size=p)]
    for g in gs:
        k1, k2 = kappa2(I1, g), kappa2(I2, g)
        n_g += 1
        n_inf += np.isinf(k1)
        if k2 > k1 * (1 + tol) + 1e-12:
            fail_a += 1
    # (c)
    I2p = np.linalg.pinv(I2, rcond=1e-10)
    max_fact_err = max(max_fact_err, np.abs(I1 @ I2p @ I2 - I1).max() / max(1, np.abs(I1).max()))
    Sig = I1 - I1 @ I2p @ I1
    min_eig_noise = min(min_eig_noise, np.linalg.eigvalsh((Sig + Sig.T) / 2).min() / max(1, np.abs(I1).max()))
    # (b) unordered pair
    I1u = rand_psd(rng.integers(1, p + 1))
    w, V = np.linalg.eigh(I2 - I1u)
    if w.min() < -1e-8:
        n_unord += 1
        v = V[:, 0]
        g = I1u @ v
        if not (kappa2(I2, g) > kappa2(I1u, g) * (1 + 1e-9)):
            fail_b += 1
print(f"  ordered pairs {n_ord}, claims tested {n_g} (kappa1 infinite in {n_inf}); failures (a): {fail_a}")
print(f"  max |I1 I2+ I2 - I1| (rel) = {max_fact_err:.2e}; min eigenvalue of I1 - I1 I2+ I1 (rel) = {min_eig_noise:.2e}")
print(f"  unordered pairs {n_unord}; witness failures (b): {fail_b}")
# (c) simulate the garbling for one ordered pair of ranks (3 on rank 4? use reduction ranks 2 and 3)
I2 = rand_psd(3)
S = psd_sqrt(I2)
Q, _ = np.linalg.qr(rng.normal(size=(p, p)))
I1 = S @ Q @ np.diag([0.9, 0.5, 0.0, 0.0]) @ Q.T @ S
I2p = np.linalg.pinv(I2, rcond=1e-10)
Sig = I1 - I1 @ I2p @ I1
theta = rng.normal(size=p)
M = 200_000
t2 = (I2 @ theta)[None, :] + rng.normal(size=(M, p)) @ psd_sqrt(I2)
t1 = t2 @ (I1 @ I2p).T + rng.normal(size=(M, p)) @ psd_sqrt(Sig)
mean_err = (t1.mean(0) - I1 @ theta) / np.sqrt(np.clip(np.diag(I1), 1e-300, None) / M)
C = np.cov(t1.T)
se = np.sqrt((np.outer(np.diag(I1), np.diag(I1)) + I1**2) / M)
cov_err = (C - I1) / np.where(se > 0, se, 1)
print(f"  garbling sim (ranks I1=2, I2=3): max |mean err|/se = {np.abs(mean_err).max():.2f}, "
      f"max |cov err|/se = {np.abs(cov_err).max():.2f}")
