import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lib import minimax_primal, maxbayes

def binexp(p):
    p = np.array(p, float)
    return np.stack([1 - p, p], axis=1)

g4 = [0, 0, 1, 1]  # theta order (0,0),(0,1),(1,0),(1,1); g = theta1
L01 = np.array([[0., 1.], [1., 0.]])
Afin = np.array([0, .25, np.sqrt(2) - 1, .75, 1])
Agrid = np.linspace(0, 1, 2001)
def Lsq(A):
    return np.array([[(a - gm) ** 2 for a in A] for gm in (0, 1)])
def Labs(A):
    return np.array([[abs(a - gm) for a in A] for gm in (0, 1)])

print("== T4 on full Theta ==")
for name, p in [("E_Z", (0, 0, .5, .9)), ("E_B", (.1, .25, .75, .95)), ("E_O", (.2, .8, .4, .6))]:
    P = binexp(p)
    v01, _ = minimax_primal(P, g4, L01); b01, pr = maxbayes(P, g4, L01)
    vs, _ = minimax_primal(P, g4, Lsq(Afin)); bs, prs = maxbayes(P, g4, Lsq(Afin))
    vsg, _ = minimax_primal(P, g4, Lsq(Agrid))
    vab, _ = minimax_primal(P, g4, Labs(Agrid))
    print(name, "0-1 primal %.12f dual %.12f | sq(finite A) primal %.12f dual %.12f | sq(grid A) %.12f | abs(grid A) %.12f"
          % (v01, b01, vs, bs, vsg, vab))
    print("   dual prior 0-1", np.round(pr, 4), " dual prior sq", np.round(prs, 4))
print("3-2sqrt2 =", 3 - 2 * np.sqrt(2), " 3/16 =", 3 / 16)

print("== T5 ==")
P0 = np.array([0, .5, .5]); P1 = np.array([0, 0, 1.]); P1p = np.array([.4, .3, .3])
s = np.linspace(0, 1, 70001)
Q = np.outer(1 - s, P1) + np.outer(s, P1p)
for t in (3 / 8, 0.5):
    b = np.minimum(t * P0[None, :], (1 - t) * Q).sum(1)
    i = np.argmax(b)
    print("t=%.4f argmax s=%.5f max=%.6f (second-best gap at s=1: %.6f)" % (t, s[i], b[i], b[i] - b[-1]))
    if t == 3 / 8:
        print("   max |b - 0.1875(1+s)| =", np.abs(b - 0.1875 * (1 + s)).max())
    else:
        pw = np.where(s <= 5 / 7, .25 + .15 * s, .5 - .2 * s)
        print("   max |b - piecewise| =", np.abs(b - pw).max(), " 5/14 =", 5 / 14)
# minimax over (t, s) for 0-1 and squared error, by grid
tt = np.linspace(0, 1, 2001); ss = np.linspace(0, 1, 2001)
Qs = np.outer(1 - ss, P1) + np.outer(ss, P1p)
best01 = (-1, None); bestsq = (-1, None)
for t in tt:
    a = t * P0[None, :]; bq = (1 - t) * Qs
    b01 = np.minimum(a, bq).sum(1)
    den = a + bq
    bsq = np.where(den > 0, a * bq / np.where(den > 0, den, 1), 0).sum(1)
    i = np.argmax(b01); j = np.argmax(bsq)
    if b01[i] > best01[0]: best01 = (b01[i], (t, ss[i]))
    if bsq[j] > bestsq[0]: bestsq = (bsq[j], (t, ss[j]))
print("grid minimax 0-1:", best01, " sq:", bestsq)
# sq at s = 1 only
a = tt[:, None] * P0[None, :]; bq = (1 - tt[:, None]) * P1p[None, :]
den = a + bq
print("sq Bayes max at s=1:", np.where(den > 0, a * bq / np.where(den > 0, den, 1), 0).sum(1).max())
# full-Theta LP for 0-1 and sq (grid actions)
P = np.stack([P0, P1, P1p]); g3 = [0, 1, 1]
v, _ = minimax_primal(P, g3, L01); bb, pr = maxbayes(P, g3, L01)
print("T5 full LP 0-1: primal %.9f dual %.9f prior" % (v, bb), np.round(pr, 4))
v, _ = minimax_primal(P, g3, Lsq(Agrid)); bb, pr = maxbayes(P, g3, Lsq(Agrid))
print("T5 full LP sq(grid): primal %.9f dual %.9f prior" % (v, bb), np.round(pr, 4),
      " s =", pr[2] / (pr[1] + pr[2]))

print("== T7 window ==")
for eta in (0.5, 0.1, 0.03, 0.01, 0.003, 0.001):
    vz01 = eta / (1 + eta); vzsq = eta / (1 + np.sqrt(eta)) ** 2
    lo = (1 - np.sqrt(1 - 4 * vzsq)) / 2
    print("eta %.3g window eps (%.7g, %.7g) ratio (%.5g, %.5g) 1-2sqrt+4eta %.5g" %
          (eta, lo, vz01, lo / eta, vz01 / eta, 1 - 2 * np.sqrt(eta) + 4 * eta))
    eps = (lo + vz01) / 2
    PZ = binexp((0, 0, 1 - eta, 1 - eta)); PB = binexp((eps, eps, 1 - eps, 1 - eps))
    z01, _ = minimax_primal(PZ, g4, L01); B01, _ = minimax_primal(PB, g4, L01)
    A2 = np.array([0, np.sqrt(eta) / (1 + np.sqrt(eta)), eps, 1 - eps, 1])
    zsq, _ = minimax_primal(PZ, g4, Lsq(A2)); Bsq, _ = minimax_primal(PB, g4, Lsq(A2))
    zsqd, _ = maxbayes(PZ, g4, Lsq(A2)); Bsqd, _ = maxbayes(PB, g4, Lsq(A2))
    print("   LP: V01 Z %.3e (cf %.3e) B %.3e (cf %.3e); Vsq Z %.3e/%.3e (cf %.3e) B %.3e/%.3e (cf %.3e); flip %s" %
          (z01, vz01, B01, eps, zsq, zsqd, vzsq, Bsq, Bsqd, eps * (1 - eps), (z01 > B01) and (zsq < Bsq)))
# eta = 1: window
eta = 1.0
print("eta=1: V01_Z", eta / (1 + eta), " f(V01_Z) =", (eta/(1+eta))*(1-eta/(1+eta)), " Vsq_Z", eta / (1 + 1) ** 2)
