"""Gates E and C of notes/condition_number.md.
E: Example A (deterministic fast sector): diagonal vs efficient drift information about gamma.
C: Example C: Whittle information of S_xx, its null space, and the differential of the static response to a push on x."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
xs = np.linspace(-2.6, 2.6, 8001)
def model(th, sg):
    e0, p, g = th; x0 = e0*xs - p*xs**3
    return x0*(1 + 2*p*xs**2/g) + 3*p*sg**2*xs/g, (sg**2/2)*(1 + 2*p*xs**2/g)**2
def gateE(g, e0=1.0, p=1.0, sg=0.45):
    th = np.array([e0, p, g]); f, D = model(th, sg)
    pot = cumulative_trapezoid(f/D, xs, initial=0.0); pi = np.exp(pot - pot.max())/D; pi /= np.trapz(pi, xs)
    dF = []
    for i in range(3):
        h = 1e-5*max(1.0, abs(th[i])); tp = th.copy(); tm = th.copy(); tp[i] += h; tm[i] -= h
        dF.append((model(tp, sg)[0] - model(tm, sg)[0])/(2*h))
    w = pi/(2*D); I = np.array([[np.trapz(dF[i]*dF[j]*w, xs) for j in range(3)] for i in range(3)])
    diag = I[2, 2]; eff = 1/np.linalg.inv(I)[2, 2]
    coef = np.linalg.solve(I[:2, :2], I[:2, 2]); resid = dF[2] - coef[0]*dF[0] - coef[1]*dF[1]
    eff2 = np.trapz(resid**2*w, xs)                       # same number, by regression
    dens_d = dF[2]**2*w; dens_e = resid**2*w
    def mass_near(d, lo, hi):                             # share of the density with lo < |x| < hi (mask applied inside the integrand)
        m = (np.abs(xs) > lo) & (np.abs(xs) < hi); return np.trapz(d*m, xs)/np.trapz(d, xs)
    shares = [(mass_near(dens_d, lo, hi), mass_near(dens_e, lo, hi)) for lo, hi in ((0.0, 0.7), (0.7, 1.3), (1.3, 9.0))]
    if g == 10.: np.savez('/Users/pmahon/.claude/jobs/fd06d8ab/tmp/gateE_densities.npz', xs=xs, pi=pi, dd=dens_d/np.trapz(dens_d, xs), de=dens_e/np.trapz(dens_e, xs), resid=resid, coef=coef)
    return diag, eff, eff2, shares, np.sqrt(1/eff)
print("Gate E. Example A, eps0 = p = 1, sigma = 0.45; drift information about gamma, sigma known")
print("  gamma   diagonal I_gg    efficient     ratio   shares (diagonal, efficient) for |x|<0.7 ; 0.7<|x|<1.3 ; |x|>1.3          kappa_gamma/gamma^2")
for g in (10., 20., 40., 80.):
    d, e, e2, sh, k = gateE(g); assert abs(e - e2) < 1e-6*e
    print("  %5.0f   %.4e      %.4e   %.3f     %s     %.3f" % (g, d, e, e/d, " ; ".join("%.2f, %.2f" % t for t in sh), k/g**2))

print("\nGate C. Example C at (alpha,delta,kappa,kappa',sx,sy) = (1,2,1,0.5,1,1); Whittle information on |omega| <= 50")
om = np.linspace(-50, 50, 200001)
def S(t):
    al, de, ka, kp, sx, sy = t
    return (sx**2*om**2 + de**2*sx**2 + ka**2*sy**2)/((al*de - ka*kp - om**2)**2 + om**2*(al + de)**2)
t0 = np.array([1., 2., 1., .5, 1., 1.]); dl = []
for i in range(6):
    h = 1e-6; tp = t0.copy(); tm = t0.copy(); tp[i] += h; tm[i] -= h; dl.append((np.log(S(tp)) - np.log(S(tm)))/(2*h))
I = np.array([[np.trapz(dl[i]*dl[j], om)/(4*np.pi) for j in range(6)] for i in range(6)])
ev, V = np.linalg.eigh(I); print("  eigenvalues of the information:", np.array2string(ev, precision=3))
N = V[:, :2]                                             # null space
al, de, ka, kp, sx, sy = t0; det = al*de - ka*kp
Dg = np.array([-de*de/det**2, 1/det - de*al/det**2, de*kp/det**2, de*ka/det**2, 0., 0.])      # g = delta/det
scal = np.array([0., 0., ka, -kp, 0., -sy])              # hidden rescaling direction d/d(lambda) at lambda = 1
print("  rescaling direction in the null space: |I v| = %.1e;  Dg.v = %.1e" % (np.linalg.norm(I @ scal), Dg @ scal))
P = N @ N.T; trade = P @ Dg                               # component of Dg in the null space
print("  norm of the null-space component of Dg = %.4f  (bound for g infinite iff this is nonzero)" % np.linalg.norm(trade))
Pr = np.eye(6) - P; print("  for comparison, the bound for an identified target, det A: %.4f" % np.sqrt((Pr @ np.array([de, al, -kp, -ka, 0, 0])) @ np.linalg.pinv(I, rcond=1e-9) @ (Pr @ np.array([de, al, -kp, -ka, 0, 0]))))
