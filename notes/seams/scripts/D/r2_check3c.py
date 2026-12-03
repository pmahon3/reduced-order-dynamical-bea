"""Exploratory follow-up to R2-3 (not pre-registered): the hand example with nuisance at one level only.
Theta = {th0, th1, th1'}, g = (0, 1, 1), Y = {0,1,2}. Psi(th0) = (0, 1/2, 1/2), Psi(th1) = (0, 0, 1), Psi(th1') = (.4, .3, .3).
Q_s = (1-s) Psi(th1) + s Psi(th1')."""
import numpy as np
from scipy.optimize import minimize_scalar
from r2lib import minimax_lp, maximin_lp, sq_bracket

P = np.array([[0, .5, .5], [0, 0, 1], [.4, .3, .3]]); gidx = np.array([0, 1, 1]); gval = gidx.astype(float)
Qs = lambda s: (1 - s) * P[1] + s * P[2]
S = np.linspace(0, 1, 7001)

def bt(s, t): return np.minimum(t * P[0], (1 - t) * Qs(s)).sum()
for t in [3 / 8, 1 / 2]:
    v = np.array([bt(s, t) for s in S]); am = S[v >= v.max() - 1e-12]
    print(f"b_t, t={t}: max {v.max():.6f}, argmax s in [{am.min():.4f}, {am.max():.4f}]")

def V01(s):  # minimax 0-1 of the pair (P0, Q_s), maximised over the law of g
    f = lambda l: -np.minimum(l * P[0], (1 - l) * Qs(s)).sum()
    return -minimize_scalar(f, bounds=(0, 1), method="bounded", options=dict(xatol=1e-12)).fun
def Vsq(s):
    def f(l):
        a, b = l * P[0], (1 - l) * Qs(s); m = a + b > 0
        return -np.sum(a[m] * b[m] / (a[m] + b[m]))
    return -minimize_scalar(f, bounds=(0, 1), method="bounded", options=dict(xatol=1e-12)).fun
for name, V in [("0-1", V01), ("sq", Vsq)]:
    v = np.array([V(s) for s in S]); am = S[v >= v.max() - 1e-9]
    print(f"minimax {name}: max over s {v.max():.6f}, least favourable s in [{am.min():.4f}, {am.max():.4f}]; "
          f"V at s=5/7 {V(5/7):.6f}, at s=1 {V(1.0):.6f}, at s=0 {V(0.0):.6f}")
L01 = np.array([[0., 1.], [1., 0.]])
v_up = minimax_lp(P, gidx, L01)[0]; v_lo, pi = maximin_lp(P, gidx, L01)
print(f"full-Theta LP 0-1: primal {v_up:.6f} dual {v_lo:.6f} prior {np.round(pi, 4)} -> s = {pi[2] / (pi[1] + pi[2]):.4f}")
lo, up, pis, d = sq_bracket(P, gval)
print(f"full-Theta sq: bracket [{lo:.6f}, {up:.6f}] prior {np.round(pis, 4)} -> s = {pis[2] / (pis[1] + pis[2]):.4f}")
