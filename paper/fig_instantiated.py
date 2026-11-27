"""Computed figures of core.tex (no simulation). Supersedes fig_examples.py.
fig_instantiated.pdf : the reduction schematic of the paper instantiated for Examples A, B, C, one row each.
   left   : a slice of Theta with the fibre, the tolerance band and five points of the fibre, shaded light to dark along it;
   middle : the record at those five points (the five curves coincide: the fibre is invisible in the record);
   right  : a statistic of the record under an intervention, against the intervention's amplitude, at the same five
            points (the five curves separate: the fibre is visible under the intervention).
fig_leak.pdf : Example A's leak and where the information about gamma sits.
Run:  python3 fig_instantiated.py
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.linalg import solve_continuous_lyapunov as lyap, expm
from scipy.integrate import quad, cumulative_trapezoid
from scipy.optimize import brentq

plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.linewidth": 0.6,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.labelsize": 8})
C1, C2, GREY, BAND = "#1f4e79", "#b2182b", "#7a7a7a", "#dfe7f3"
SHADES = ["#9ecae1", "#6baed6", "#4292c6", "#2171b5", "#08306b"]      # light -> dark along the fibre

def tidy(a):
    a.spines[["top", "right"]].set_visible(False); a.tick_params(width=0.5)

def dot(a, x, y, col, lab=None, dx=4, dy=4):
    a.plot(x, y, "o", color=col, mec="k", mew=0.5, ms=4.2, zorder=5)
    if lab: a.annotate(lab, (x, y), (dx, dy), textcoords="offset points", fontsize=7)

fig, ax = plt.subplots(3, 3, figsize=(6.8, 6.6))
fig.subplots_adjust(hspace=0.62, wspace=0.48)

# ---------------- row A: slow-fast pitchfork; record = reduced drift; intervention = input u on the fast variable
eps0, tol_A = 1.0, 0.15
a_pts = [0.5, 0.7, 1.0, 1.8, 2.5]; lab_A = {0.7: r"$\hat\theta$", 1.8: r"$\theta^*$"}
aa = np.linspace(0.3, 3.0, 300)
lo, hi = 1 / (1 + tol_A), 1 / (1 - tol_A)            # |x_*^2 - 1| <= tol  <=>  ab in [lo, hi]
a = ax[0, 0]
a.fill_between(aa, lo / aa, hi / aa, color=BAND, lw=0)
a.plot(aa, 1 / aa, color=C1, lw=1.3)
for pa, col in zip(a_pts, SHADES): dot(a, pa, 1 / pa, col, lab_A.get(pa))
a.set_xlim(0.3, 3.0); a.set_ylim(0.2, 3.0); a.set_xlabel(r"$a$"); a.set_ylabel(r"$b$")
a.set_title(r"A: fibre $ab=1$ and band in $(a,b)$", loc="left", fontsize=7)

xs = np.linspace(-1.5, 1.5, 400)
a = ax[0, 1]
a.fill_between(xs, eps0 * xs - hi * xs**3, eps0 * xs - lo * xs**3, color=BAND, lw=0)
for col in SHADES: a.plot(xs, eps0 * xs - 1.0 * xs**3, color=col, lw=1.0)
a.axhline(0, color=GREY, lw=0.5)
a.set_xlabel(r"$x$"); a.set_ylabel(r"reduced drift $\dot x_0$")
a.set_title("A: record at the five points", loc="left", fontsize=7)

a = ax[0, 2]
us = np.linspace(0, 0.4, 50)
for pa, col in zip(a_pts, SHADES): a.plot(us, eps0 - us / pa, color=col, lw=1.0)   # x_*^2 = (eps0 - b u)/(ab), b = 1/a
a.set_xlabel(r"input $u$ on $y$"); a.set_ylabel(r"fixed point $x_*^2$")
a.set_title("A: record under the input", loc="left", fontsize=7)

# ---------------- row B: Landau free energy; record = law of m; intervention = field on the hidden y
beta, aL, bL = 1.0, -1.0, 1.0
c_pts = [0.3, 0.5, 0.8, 1.4, 2.0]; k_pts = [0.6, 1.0, 1.4, 1.8, 2.0]; lab_B = {0.5: r"$\hat\theta$", 2.0: r"$\theta^*$"}
def Ueff(m, aa_): return aa_ / 2 * m**2 + bL / 4 * m**4
def moment(k, aa_):
    Z = quad(lambda m: np.exp(-beta * Ueff(m, aa_)), -6, 6)[0]
    return quad(lambda m: m**k * np.exp(-beta * Ueff(m, aa_)), -6, 6)[0] / Z
a = ax[1, 0]
a.fill_between([0, 3], [0.2, 0.2], [3, 3], color=BAND, lw=0)
for pc, pk, col in zip(c_pts, k_pts, SHADES): dot(a, pc, pk, col, lab_B.get(pc))
a.set_xlim(0, 3); a.set_ylim(0.2, 3); a.set_xlabel(r"$c$"); a.set_ylabel(r"$k$")
a.set_title(r"B: one fibre, the $(c,k)$ plane", loc="left", fontsize=7)

ms = np.linspace(-2.2, 2.2, 400)
a = ax[1, 1]
def law(aa_):
    Z = quad(lambda m: np.exp(-beta * Ueff(m, aa_)), -6, 6)[0]
    return np.exp(-beta * Ueff(ms, aa_)) / Z
a.fill_between(ms, law(aL - 0.1), law(aL + 0.1), color=BAND, lw=0)
for col in SHADES: a.plot(ms, law(aL), color=col, lw=1.0)
a.set_xlabel(r"$m$"); a.set_ylabel(r"record law of $m$")
a.set_title("B: record at the five points", loc="left", fontsize=7)

a = ax[1, 2]
hs = np.linspace(-0.25, 0.25, 21)
for pc, col in zip(c_pts, SHADES): a.plot(hs, [moment(2, aL - 2 * h * pc) for h in hs], color=col, lw=1.0)
a.plot(hs, [moment(2, aL - 2 * h) for h in hs], color=C2, lw=1.1, ls="--")
a.legend(handles=[Line2D([], [], color=SHADES[2], lw=1.0, label=r"field on $y$ (hidden)"),
                  Line2D([], [], color=C2, lw=1.1, ls="--", label=r"same field on $m^2$ (recorded)")],
         frameon=False, fontsize=6.5, loc="upper left")
a.set_xlabel(r"field $h$"); a.set_ylabel(r"$\langle m^2\rangle_h$")
a.set_title("B: record under a field", loc="left", fontsize=7)

# ---------------- row C: two-dimensional OU; record = x-path; intervention = constant push on the recorded x
p, q, s_, N, kappa, tol_C = 3.0, 1.5, 1.0, 5.0, 1.0, 0.02
taus = np.linspace(0, 4, 60)
def model_C(delta, kprime):
    alpha = p - delta; sy = np.sqrt(N - delta**2 * s_) / kappa
    A = np.array([[alpha, kappa], [kprime, delta]]); S = np.diag([s_, sy**2]); P = lyap(A, S)
    return A, S, P
def acov(A, P): return np.array([(expm(-A * t) @ P)[0, 0] for t in taus])
def fibre_kp(delta): return ((p - delta) * delta - q) / kappa
def Q12(delta):
    A, S, P = model_C(delta, fibre_kp(delta)); return (A @ P - P @ A.T)[0, 1]
d_rev = brentq(Q12, 1.5, 2.2)
d_pts = [0.6, 1.0, 1.5, 2.0, d_rev]; lab_C = {1.5: r"$\theta^*$", 2.0: r"$\hat\theta$"}
A0, S0, P0 = model_C(2.0, fibre_kp(2.0)); C0 = acov(A0, P0)
dg = np.linspace(0.4, 2.2, 61); kg = np.linspace(-0.6, 1.6, 61)
D = np.full((len(kg), len(dg)), np.nan)
for i, kp in enumerate(kg):
    for j, d in enumerate(dg):
        A, S, P = model_C(d, kp)
        if np.all(np.linalg.eigvals(A).real > 0):
            D[i, j] = np.max(np.abs(acov(A, P) - C0))
a = ax[2, 0]
a.contourf(dg, kg, D, levels=[0, tol_C], colors=[BAND])
a.plot(dg, fibre_kp(dg), color=C1, lw=1.3)
for d, col in zip(d_pts, SHADES): dot(a, d, fibre_kp(d), col, lab_C.get(d))
a.plot(d_rev, fibre_kp(d_rev), "o", color=C2, mfc="none", ms=8, mew=0.9, zorder=6)
a.annotate(r"$Q=0$", (d_rev, fibre_kp(d_rev)), (-6, -14), textcoords="offset points", fontsize=7, color=C2)
a.set_xlabel(r"$\delta$"); a.set_ylabel(r"$\kappa'$")
a.set_title(r"C: fibre and band in $(\delta,\kappa')$", loc="left", fontsize=7)

a = ax[2, 1]
a.fill_between(taus, C0 - tol_C, C0 + tol_C, color=BAND, lw=0)
for d, col in zip(d_pts, SHADES):
    A, S, P = model_C(d, fibre_kp(d)); a.plot(taus, acov(A, P), color=col, lw=1.0)
a.set_xlabel(r"lag $\tau$"); a.set_ylabel(r"$C_{xx}(\tau)$")
a.set_title("C: record at the five points", loc="left", fontsize=7)

a = ax[2, 2]
hh = np.linspace(0, 1, 20)
for d, col in zip(d_pts, SHADES):
    A, S, P = model_C(d, fibre_kp(d)); a.plot(hh, np.linalg.inv(A)[0, 0] * hh, color=col, lw=1.0)
a.plot(hh, 2 * P0[0, 0] / s_ * hh, color=C2, lw=1.1, ls="--")
a.legend(handles=[Line2D([], [], color=SHADES[2], lw=1.0, label=r"$\langle x\rangle_h=(A^{-1})_{11}h$"),
                  Line2D([], [], color=C2, lw=1.1, ls="--", label=r"reversible value $2P_{11}h/\sigma_x^2$")],
         frameon=False, fontsize=6.5, loc="upper left")
a.set_xlabel(r"push $h$ on $x$"); a.set_ylabel(r"stationary mean of $x$")
a.set_title("C: record under the push", loc="left", fontsize=7)
for row in ax:
    for axx in row: tidy(axx)
fig.savefig("fig_instantiated.pdf", bbox_inches="tight", pad_inches=0.02)

# ---------------- the leak (Example A)
aA, bA, sig = 1.0, 1.0, 0.45
xs = np.linspace(-1.6, 1.6, 600); x0dot = eps0 * xs - aA * bA * xs**3
fig, ax = plt.subplots(1, 2, figsize=(5.2, 2.0)); fig.subplots_adjust(wspace=0.45)
a = ax[0]
a.plot(xs, x0dot, color="k", lw=1.2, label=r"$\dot x_0$")
for g, col in zip([5.0, 20.0], [C2, C1]):
    a.plot(xs, x0dot * (1 + 2 * aA * bA * xs**2 / g), color=col, lw=1.0, label=rf"$\gamma={g:g}$")
a.axhline(0, color=GREY, lw=0.5)
for xf in [-1, 0, 1]: a.plot(xf, 0, "o", color="k", ms=3)
a.set_xlabel(r"$x$"); a.set_ylabel("slow drift"); a.set_title("(a) the leak", loc="left"); a.legend(frameon=False, fontsize=6.5)
a = ax[1]
g = 10.0; pA = aA * bA
xb = np.linspace(-2.0, 2.0, 2001); xb0 = eps0 * xb - pA * xb**3                    # wider grid: both densities shown whole
lagf = 1 + 2 * pA * xb**2 / g
f = xb0 * lagf + 3 * pA * sig**2 * xb / g                                         # O(1/gamma) effective drift (verified by MC)
Dx = (sig**2 / 2) * lagf**2                                                       # O(1/gamma) effective diffusion
pot = cumulative_trapezoid(f / Dx, xb, initial=0.0)
pi = np.exp(pot - pot.max()) / Dx; pi /= np.trapz(pi, xb)                        # pi ∝ (1/D) exp(∫ f/D)
dfdg = -(2 * pA * xb**2 * xb0 + 3 * pA * sig**2 * xb) / g**2                      # d f / d gamma
dfde = xb * lagf                                                                  # d f / d eps0
dfdp = -xb**3 * lagf + xb0 * 2 * xb**2 / g + 3 * sig**2 * xb / g                  # d f / d (ab)
w = pi / (2 * Dx)                                                                 # weight of the drift information
ip = lambda u, v: np.trapz(u * v * w, xb)
G = np.array([[ip(dfde, dfde), ip(dfde, dfdp)], [ip(dfdp, dfde), ip(dfdp, dfdp)]])
coef = np.linalg.solve(G, np.array([ip(dfde, dfdg), ip(dfdp, dfdg)]))
res = dfdg - coef[0] * dfde - coef[1] * dfdp                                      # d f / d gamma off the reduced scores
ratio = ip(res, res) / ip(dfdg, dfdg)
assert 0.070 < ratio < 0.080, ratio                                               # the 7.5% quoted in Section 3.3
inner = lambda d: np.trapz(d * (np.abs(xb) < 0.7), xb) / np.trapz(d, xb)
info = dfdg**2 * w; eff = res**2 * w
print("A: efficient/diagonal drift information about gamma = %.3f; share at |x|<0.7: diagonal %.2f, efficient %.2f"
      % (ratio, inner(info), inner(eff)))
info = info / np.trapz(info, xb); eff = eff / np.trapz(eff, xb)
a.plot(xb, pi, color="k", lw=1.2, label=r"$\pi(x)$")
a.plot(xb, info, color=C2, lw=1.0, ls=(0, (4, 2)), label=r"$\propto(\partial_\gamma f)^2\,\pi/D$")
a.plot(xb, eff, color=C1, lw=1.2, label=r"$\propto r^2\,\pi/D$")
a.set_ylim(-0.03, 1.62); a.set_xlim(-2.05, 2.05)
a.set_xlabel(r"$x$"); a.set_title(r"(b) information about $\gamma$", loc="left")
a.legend(frameon=False, fontsize=6.5, loc="upper center", handlelength=1.8, borderaxespad=0.2, labelspacing=0.25)
for axx in ax: tidy(axx)
fig.savefig("fig_leak.pdf", bbox_inches="tight", pad_inches=0.02)
print("C: reversible point delta=%.4f; slopes (A^-1)_11 at the five points:" % d_rev,
      [round(float(np.linalg.inv(model_C(d, fibre_kp(d))[0])[0, 0]), 3) for d in d_pts], "reversible value %.3f" % (2 * P0[0, 0] / s_))
print("B: d<m^2>/dh slopes 0.956c at c =", c_pts, "; recorded-field slope beta Var(m^2) = %.3f" % (moment(4, aL) - moment(2, aL)**2))
