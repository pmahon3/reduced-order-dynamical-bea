"""Exact checks of the first averaging correction on a linear slow-fast system (sympy).
slow  dx = (-kappa x + b z) dt + sqrt(2 D) dW_x
fast  dz = -gamma (z - a x - u) dt + sqrt(sigma2) dW_z
Generator expansion (L = L0/eps + L1, L1 = F d_x + D d_x^2, -L0 Phi = F - Fbar):
  L_eff = [Fbar + <F d_x Phi> + D <d_x^2 Phi>] d_x + [D + <F Phi> + 2 D <d_x Phi>] d_x^2      (eps absorbed in 1/gamma)
Here F - Fbar = b zeta, zeta = z - a x - u, Phi = b zeta/gamma, d_x Phi = -a b/gamma, d_x^2 Phi = 0, <zeta^2> = sigma2/(2 gamma).
Test 1 (D > 0, sigma2 = 0): stationary variance to relative O(1/gamma) tests the drift correction AND the cross term.
Test 2 (D = 0): the leading variance b^2 sigma2/(2 gamma^2 (kappa - ab)) tests M = <F Phi>; the relative O(1/gamma)
        term is NOT claimed (it needs the O(eps^2) diffusion), and is printed only to show it differs.
"""
import sympy as sp
k, b, a, g, s2, D, u, x = sp.symbols('kappa b a gamma sigma2 D u x', positive=True)
eps = sp.symbols('epsilon', positive=True)
def Pxx_exact(Dval, s2val):
    A = sp.Matrix([[k, -b], [-a*g, g]]); Sig = sp.Matrix([[2*Dval, 0], [0, s2val]])
    p11, p12, p22 = sp.symbols('p11 p12 p22'); P = sp.Matrix([[p11, p12], [p12, p22]])
    E = A*P + P*A.T - Sig
    return sp.simplify(sp.solve([E[0, 0], E[0, 1], E[1, 1]], [p11, p12, p22], dict=True)[0][p11])
Fbar = (a*b - k)*x + b*u
drift = Fbar*(1 - a*b/g)                       # Fbar + <F d_x Phi>, since <F d_x Phi> = -(ab/g) Fbar and d_x^2 Phi = 0
Deff = D + b**2*(s2/(2*g))/g + 2*D*(-a*b/g)     # D + M + 2 D <d_x Phi>
rate = (k - a*b)*(1 - a*b/g)
def ser(e, n=4): return sp.expand(sp.series(e.subs(g, 1/eps), eps, 0, n).removeO())
# Test 1
ex1 = ser(Pxx_exact(D, 0)); ef1 = ser((Deff/rate).subs(s2, 0))
print("Test 1 (slow noise only)  exact :", sp.factor(ex1)); print("                          formula:", sp.factor(ef1))
print("                          difference through eps^1:", sp.simplify(sp.series((ex1-ef1), eps, 0, 2).removeO()))
# Test 2
ex2 = ser(Pxx_exact(0, s2)); ef2 = ser((Deff/rate).subs(D, 0))
print("Test 2 (fast noise only)  exact :", sp.factor(ex2)); print("                          formula:", sp.factor(ef2))
print("                          leading eps^2 terms equal:", sp.simplify(ex2.coeff(eps, 2) - ef2.coeff(eps, 2)) == 0,
      "; relative O(eps) differs (not claimed):", sp.simplify(ex2.coeff(eps, 3) - ef2.coeff(eps, 3)))
A = sp.Matrix([[k, -b], [-a*g, g]])
print("mean under the push: exact", sp.simplify((A.inv()*sp.Matrix([0, g*u]))[0]), " effective", sp.simplify(sp.solve(sp.Eq(drift, 0), x)[0]))
