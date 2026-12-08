# (forwardrho), Lemma 1(c): diam g(Theta_U(y)) against 2 sup_V kappa_g U.
# Each case declares Theta and V, grids ALL of Theta, and reports whether Theta_U(y) lies in V
# before any diameter is compared.  One parameter throughout (no kernel), g = theta.  numpy only.
import numpy as np

def case(f, df, Theta, V, y, U, n=4_000_001):
    lo, hi = Theta
    t = np.linspace(lo, hi, n)[1:-1]                      # open interval Theta
    vals = np.stack(f(t), axis=1)
    adm = np.linalg.norm(vals - np.asarray(y), axis=1) <= U
    if not adm.any():
        return dict(empty=True)
    ta = t[adm]
    inV = bool((ta > V[0]).all() and (ta < V[1]).all())
    tv = t[(t > V[0]) & (t < V[1])]
    ksup = (1/np.linalg.norm(np.stack(df(tv), axis=1), axis=1)).max()   # kappa_g = 1/|f'| for g = theta
    return dict(empty=False, inV=inV, diam=ta.max()-ta.min(), bound=2*ksup*U, tmin=ta.min(), tmax=ta.max())

def show(tag, r):
    if r['empty']: print("   %s : Theta_U(y) is empty" % tag); return
    if not r['inV']: print("   %s : Theta_U(y) = [%.3f..%.3f] is NOT inside V; hypothesis fails, no comparison" % (tag, r['tmin'], r['tmax'])); return
    print("   %s : Theta_U(y) in V; diam g = %.5f, 2 sup kappa U = %.5f, ratio = %.3f" % (tag, r['diam'], r['bound'], r['diam']/r['bound']))

circ  = (lambda t: (np.cos(t), np.sin(t)), lambda t: (-np.sin(t), np.cos(t)))
parab = (lambda t: (t, t**2),              lambda t: (np.ones_like(t), 2*t))
spir  = (lambda t: ((1+0.01*t)*np.cos(t), (1+0.01*t)*np.sin(t)),
         lambda t: (0.01*np.cos(t)-(1+0.01*t)*np.sin(t), 0.01*np.sin(t)+(1+0.01*t)*np.cos(t)))

print("== A. arc of the unit circle. Theta = (-3.1, 3.1), V = (-3, 3) (closure of V inside Theta); phi(y) = (1-h, 0)")
for h, U in [(0.0, 1.0), (0.5, 1.0), (0.0, 0.3), (0.2, 0.3), (0.0, 0.03), (0.02, 0.03), (0.029, 0.03)]:
    show("h=%.3f U=%.3f" % (h, U), case(*circ, (-3.1, 3.1), (-3.0, 3.0), (1.0-h, 0.0), U))

print("== B. parabola (t, t^2). Theta = (-0.6, 0.6), V = (-0.5, 0.5)")
for y, U in [((0.0, -0.02), 0.03), ((0.0, 0.02), 0.03), ((0.1, 0.03), 0.03), ((0.0, 0.0), 0.3)]:
    show("y=%s U=%.2f" % (y, U), case(*parab, (-0.6, 0.6), (-0.5, 0.5), y, U))

print("== C1. the statement as printed. Theta = V = (-pi, pi), unit circle less one point, phi(y) = (-1, 0)")
print("      V is an interval in coordinates in which the binding function is linear (polar chart on the slit plane);")
print("      every level set is one point; J has rank 1; ker J = 0; kappa_g = 1. Its closure is not inside the chart.")
for U in [0.5, 0.05, 0.005, 0.0005]:
    show("U=%.4f" % U, case(*circ, (-np.pi, np.pi), (-np.pi, np.pi), (-1.0, 0.0), U, n=8_000_001))

print("== C2. closure of V inside the chart, U small, bound still far off: spiral (1+0.01 t)(cos t, sin t)")
print("      Theta = (-50, 50), V = (-4, 4), phi(y) = (-1, 0); the turns at t = +-pi pass at distance 0.0314, those at +-3pi at 0.094")
for U in [0.2, 0.09, 0.05, 0.04, 0.032, 0.031, 0.02]:
    show("U=%.3f" % U, case(*spir, (-50.0, 50.0), (-4.0, 4.0), (-1.0, 0.0), U, n=8_000_001))
print("      same spiral, phi(y) on the curve at t = 0, i.e. (1, 0):")
for U in [0.05, 0.02]:
    show("U=%.3f" % U, case(*spir, (-50.0, 50.0), (-4.0, 4.0), (1.0, 0.0), U, n=8_000_001))

print("== C'. kappa at an admitted theta against its supremum: Theta = R, binding t, g = t^2/2, kappa_g = |t|, y = 1 (closed form)")
for U in [0.3, 0.1, 0.03]:
    lo, hi = 1-U, 1+U
    print("   U=%.2f : diam g = %.4f ; 2 kappa(theta=1-U) U = %.4f ; 2 kappa(theta=1) U = %.4f ; 2 sup kappa U = %.4f"
          % (U, (hi**2-lo**2)/2, 2*lo*U, 2*U, 2*hi*U))
