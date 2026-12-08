# The linear slow-fast pair of sec. 4.2 against Example C, by matching coefficients, and Example C's (sxx).
# Spectral density of x computed directly from the SDE (transfer matrix), independent of the paper's formula.
import numpy as np
rng = np.random.default_rng(7)

def S_direct(B, Sig, om):
    """x-x entry of (i om + B)^-1 Sig (−i om + B^T)^-1 for dX = −B X dt + Sig^{1/2} dW."""
    out = []
    for w in om:
        H = np.linalg.inv(1j*w*np.eye(2) + B)
        out.append((H @ Sig @ H.conj().T)[0, 0].real)
    return np.array(out)

def S_paper(al, de, mu, mup, sx, sz, om):          # eq. (sxx)
    return (sx**2*om**2 + de**2*sx**2 + mu**2*sz**2)/((al*de - mu*mup - om**2)**2 + om**2*(al+de)**2)

om = np.linspace(0, 60, 2001)
print("== 1. (sxx) against the direct spectral density, random stable Example C parameters")
for _ in range(3):
    al, de = rng.uniform(0.2, 2), rng.uniform(1, 9); mu, mup = rng.normal(), rng.normal()*0.3
    if al*de - mu*mup <= 0: mup = -mup
    sx, sz = rng.uniform(0.3, 1.5), rng.uniform(0.3, 1.5)
    B = np.array([[al, mu], [mup, de]]); Sig = np.diag([sx**2, sz**2])
    print("   max rel diff:", np.max(np.abs(S_direct(B, Sig, om)/S_paper(al, de, mu, mup, sx, sz, om) - 1)))

print("== 2. the pair dx=(-a x + b z)dt + sqrt(2Dx)dW1, dz=-gamma(z - c x)dt + sqrt(2 gamma Dz)dW2")
a, b, c, Dx, Dz = 1.3, 0.7, 0.9, 0.4, 0.25
for gam in [5.0, 50.0]:
    B = np.array([[a, -b], [-gam*c, gam]]); Sig = np.diag([2*Dx, 2*gam*Dz])
    al, de, mu, mup, sx, sz = a, gam, -b, -gam*c, np.sqrt(2*Dx), np.sqrt(2*gam*Dz)
    print("   gamma=%g: max rel diff direct vs (sxx) with alpha=a, delta=gamma, mu=-b, mu'=-gamma c, sx^2=2Dx, sz^2=2 gamma Dz: %.2e"
          % (gam, np.max(np.abs(S_direct(B, Sig, om)/S_paper(al, de, mu, mup, sx, sz, om) - 1))))
    print("      Example C inequalities: alpha+delta=%.3f>0, alpha*delta-mu*mu'=gamma(a-bc)=%.3f>0 (needs a>bc: a-bc=%.3f)" % (al+de, al*de-mu*mup, a-b*c))
    print("      Markov reduction of Example C: rate alpha-mu mu'/delta = %.4f (= a-bc), noise sx^2+mu^2 sz^2/delta^2 = %.4f (= 2Dx + 2 b^2 Dz/gamma)"
          % (al-mu*mup/de, sx**2+mu**2*sz**2/de**2))

print("== 3. first order in 1/gamma at frequencies of order one: the leak as a shift of (rate, noise level)")
omL = np.linspace(0, 3, 301)
for gam in [50.0, 200.0, 800.0]:
    B = np.array([[a, -b], [-gam*c, gam]]); Sig = np.diag([2*Dx, 2*gam*Dz])
    S = S_direct(B, Sig, omL)
    r0, n0 = a-b*c, 2*Dx                                   # epsilon = 0 reduced model
    S0 = n0/(r0**2 + omL**2)
    r1 = r0*(1 - b*c/gam); n1 = 2*(Dx + (b*b*Dz - 2*b*c*Dx)/gam)   # hand: shifted rate and noise level
    S1 = n1/(r1**2 + omL**2)
    print("   gamma=%4g: max rel |S-S0| = %.3e (order 1/gamma) ; max rel |S-S1| = %.3e (order 1/gamma^2) ; gamma*, gamma^2* : %.3f, %.3f"
          % (gam, np.max(np.abs(S/S0-1)), np.max(np.abs(S/S1-1)), gam*np.max(np.abs(S/S0-1)), gam**2*np.max(np.abs(S/S1-1))))
print("   noise-level shift b^2 Dz - 2 b c Dx =", b*b*Dz - 2*b*c*Dx, "(nonzero: with the noise level known the shift cannot be imitated by the rate alone)")

print("== 4. count: six symbols (a,b,c,gamma,Dx,Dz); Example C's exact reduction has four coefficients")
def rho4(p):
    a, b, c, lg, Dx, Dz = p; g = np.exp(lg)
    return np.array([a+g, g*(a-b*c), 2*Dx, g*g*2*Dx + b*b*2*g*Dz])
def rho2(p):                                               # epsilon=0 Markov coefficients
    a, b, c, lg, Dx, Dz = p
    return np.array([a-b*c, Dx])
p0 = np.array([a, b, c, np.log(50.0), Dx, Dz])
def jac(f, p):
    return np.stack([(f(p+1e-6*e)-f(p-1e-6*e))/2e-6 for e in np.eye(len(p))], axis=1)
print("   rank D(rho4) =", np.linalg.matrix_rank(jac(rho4, p0), tol=1e-6), " -> exact fibre of dimension", 6-np.linalg.matrix_rank(jac(rho4, p0), tol=1e-6))
print("   rank D(rho2) =", np.linalg.matrix_rank(jac(rho2, p0), tol=1e-6), " -> kernel of the Markov reduction of dimension", 6-np.linalg.matrix_rank(jac(rho2, p0), tol=1e-6), "with all six free")
