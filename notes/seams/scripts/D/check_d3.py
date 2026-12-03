"""Seam D: Check 3 (two Gaussian records), Check 4 (redundant records), Check 5 (box/ball volume)."""
import numpy as np
from scipy.stats import norm, chi2
from scipy.integrate import quad
from scipy.special import gammaln

rng = np.random.default_rng(31122026)
q975 = norm.ppf(0.975)
z = norm.ppf(1 - (1 - np.sqrt(0.95)) / 2)
c1, c2 = chi2.ppf(0.95, 1), chi2.ppf(0.95, 2)
N = 200_000


def se(p, n=N):
    return np.sqrt(p * (1 - p) / n)


print("=== Check 3, beta = 0 (same reduction twice) ===")
e = rng.normal(size=(N, 2))
D = e[:, 0] - e[:, 1]
# intersection
cov_I = np.mean(np.all(np.abs(e) <= z, axis=1))
emp_I = np.mean(np.abs(D) > 2 * z)
len_I = np.mean(np.clip(2 * z - np.abs(D), 0, None))
# joint ball (AR)
cov_AR = np.mean((e**2).sum(1) <= c2)
emp_AR = np.mean(D**2 / 2 > c2)
len_AR = np.mean(2 * np.sqrt(np.clip(c2 - D**2 / 2, 0, None) / 2))
# LR (df 1)
cov_LR = np.mean(2 * e.mean(1) ** 2 <= c1)
# closed forms
emp_I_cf = 2 * norm.sf(np.sqrt(2) * z)
emp_AR_cf = chi2.sf(c2, 1)
sd = np.sqrt(2)
len_I_cf = quad(lambda d: (2 * z - abs(d)) * norm.pdf(d, scale=sd), -2 * z, 2 * z)[0]
len_AR_cf = quad(lambda x: 2 * np.sqrt((c2 - x) / 2) * chi2.pdf(x, 1), 0, c2)[0]
print(f"  coverage   I {cov_I:.4f}  AR {cov_AR:.4f}  LR {cov_LR:.4f}   (closed form 0.95; 4se = {4*se(0.95):.4f})")
print(f"  P(empty)   I {emp_I:.5f} (cf {emp_I_cf:.5f}, 4se {4*se(emp_I_cf):.5f})   "
      f"AR {emp_AR:.5f} (cf {emp_AR_cf:.5f}, 4se {4*se(emp_AR_cf):.5f})   LR 0")
print(f"  E length   I {len_I:.4f} (cf {len_I_cf:.4f})   AR {len_AR:.4f} (cf {len_AR_cf:.4f})   LR {2*q975/np.sqrt(2):.4f}")

print("\n=== Check 3, beta > 0 ===")
claims = {"a": np.array([1.0, 0.0]), "b": np.array([0.0, 1.0]), "(a+b)/sqrt2": np.array([1.0, 1.0]) / np.sqrt(2)}
print("  beta | coverage I, LR | claim: half-width I (formula / vertices), LR (formula / boundary), dedicated, ratio I/LR")
for bdeg in [30, 60, 84, 90]:
    b = np.deg2rad(bdeg)
    R = np.array([[1.0, 0.0], [np.cos(b), np.sin(b)]])
    Ri = np.linalg.inv(R)
    cov_I = np.mean(np.all(np.abs(e) <= z, axis=1))
    cov_LR = np.mean((e**2).sum(1) <= c2)
    # one simulated data set: theta0 = 0, y = R theta0 + e
    y = rng.normal(size=2)
    th_hat = Ri @ y
    verts = np.array([th_hat + Ri @ np.array([s1 * z, s2 * z]) for s1 in (-1, 1) for s2 in (-1, 1)])
    t = np.linspace(0, 2 * np.pi, 200_001)
    bnd = th_hat[None, :] + (np.sqrt(c2) * np.stack([np.cos(t), np.sin(t)], 1)) @ Ri.T
    line = f"  {bdeg:3d}  | {cov_I:.4f}, {cov_LR:.4f} |"
    worst = 0.0
    for name, g in claims.items():
        v = Ri.T @ g
        hI = z * np.abs(v).sum()
        hI_v = (verts @ g).ptp() / 2
        hL = np.sqrt(c2) * np.linalg.norm(v)
        hL_b = (bnd @ g).ptp() / 2
        hD = q975 * np.linalg.norm(v)
        worst = max(worst, abs(hI - hI_v))
        line += f" {name}: {hI:.3f}/{hI_v:.3f}, {hL:.3f}/{hL_b:.3f}, {hD:.3f}, {hI/hL:.3f};"
    print(line, f" max|vertex err| {worst:.1e}")
    area_I = (2 * z) ** 2 / np.sin(b)
    area_L = np.pi * c2 / np.sin(b)
    print(f"        area I {area_I:.3f}, LR {area_L:.3f}, ratio {area_I/area_L:.4f}")

print("\n=== Check 4, K redundant records ===")
print("   K   z_K     P(empty)   E[W_K]   E[W_K]*z_K   LR width   ratio   Gumbel 6.17/z_K")
mu_gumbel = np.log(-0.5 * np.log(0.95)) + np.euler_gamma
for K in [2, 4, 16, 64, 256, 1024, 4096]:
    aK = 1 - 0.95 ** (1 / K)
    zK = norm.isf(aK / 2)
    n = 4000 if K <= 1024 else 2000
    chunk = max(1, 2_000_000 // K)
    W, emp = [], 0
    done = 0
    while done < n:
        m = min(chunk, n - done)
        x = rng.normal(size=(m, K))
        w = 2 * zK - (x.max(1) - x.min(1))
        W.append(np.clip(w, 0, None))
        emp += np.sum(w < 0)
        done += m
    W = np.concatenate(W)
    EW = W.mean()
    lr = 2 * q975 / np.sqrt(K)
    print(f"{K:5d}  {zK:.3f}  {emp/n:.4f}    {EW:.4f}   {EW*zK:.3f}       {lr:.4f}    {EW/lr:6.2f}   {-2*mu_gumbel/zK:.4f}"
          f"   (se of E[W] {W.std()/np.sqrt(n):.4f}, n={n})")

print("\n=== Check 5, box / ball volume at joint level 0.95, K non-redundant records ===")
for K in range(1, 11):
    zK = norm.isf((1 - 0.95 ** (1 / K)) / 2)
    logbox = K * np.log(2 * zK)
    r = np.sqrt(chi2.ppf(0.95, K))
    logball = (K / 2) * np.log(np.pi) - gammaln(K / 2 + 1) + K * np.log(r)
    print(f"  K={K:2d}: z_K={zK:.3f}, r={r:.3f}, volume ratio {np.exp(logbox-logball):.3f}")
