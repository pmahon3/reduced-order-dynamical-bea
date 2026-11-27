"""Gate K of notes/condition_number.md. Effective model of Example A with a noisy fast sector, in the invariants
theta = (eps0, p = ab, c = bs, gamma, sigma):
  f = x0dot (1 + 2 p x^2/g) + (3 p sigma^2 + c^2) x/g,   D = (sigma^2/2)(1 + 2 p x^2/g)^2 + c^2 x^2/g,  dx = f dt + sqrt(2D) dW.
Fisher information per unit time: drift E[(df)(df)^T/(2D)]; diffusion at sampling interval Delta: E[(dlogD)(dlogD)^T]/(2 Delta).
Target chi = -c (leading reduced effect of the covariant push on y); chi3 = -2 p c/gamma (its O(1/gamma) coefficient)."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
xs = np.linspace(-2.6, 2.6, 8001)
def model(th):
    e0, p, c, g, sg = th; x0 = e0*xs - p*xs**3
    return x0*(1 + 2*p*xs**2/g) + (3*p*sg**2 + c**2)*xs/g, (sg**2/2)*(1 + 2*p*xs**2/g)**2 + c**2*xs**2/g
def info(th, Delta=None, drift=True):
    f, D = model(th); pot = cumulative_trapezoid(f/D, xs, initial=0.0); pi = np.exp(pot - pot.max())/D; pi /= np.trapz(pi, xs)
    dF, dL = [], []
    for i in range(5):
        h = 1e-5*max(1.0, abs(th[i])); tp = np.array(th, float); tm = tp.copy(); tp[i] += h; tm[i] -= h
        fp, Dp = model(tp); fm, Dm = model(tm); dF.append((fp - fm)/(2*h)); dL.append((np.log(Dp) - np.log(Dm))/(2*h))
    I = np.zeros((5, 5))
    for i in range(5):
        for j in range(5):
            if drift: I[i, j] += np.trapz(dF[i]*dF[j]/(2*D)*pi, xs)
            if Delta: I[i, j] += np.trapz(dL[i]*dL[j]*pi, xs)/(2*Delta)
    return I
e0, p, c, sg = 1.0, 1.0, 0.5, 0.45
print("  gamma   kappa_chi   kappa_chi/gamma   kappa_chi3   I_cc*g^2   I_c,eps0*g   | drift only, sigma known: smallest eigenvalue of I (4x4), kappa_chi")
for g in (10., 20., 40., 80., 160.):
    th = (e0, p, c, g, sg)
    Ib = info(th, Delta=0.5); Iinv = np.linalg.inv(Ib)
    k = np.sqrt(Iinv[2, 2]); d3 = np.array([0, -2*c/g, -2*p/g, 2*p*c/g**2, 0]); k3 = np.sqrt(d3 @ Iinv @ d3)
    Ia = info(th, Delta=None)[:4, :4]; ev = np.linalg.eigvalsh(Ia)[0]
    ka = np.sqrt(np.linalg.pinv(Ia, rcond=1e-14)[2, 2]) if ev > 1e-13 else float('inf')
    print("  %5.0f   %9.3f   %15.4f   %10.4f   %8.3f   %10.4f   | %.2e   %s" % (g, k, k/g, k3, Ib[2, 2]*g**2, Ib[2, 0]*g, ev, ("%.1f" % ka) if np.isfinite(ka) else "inf"))
