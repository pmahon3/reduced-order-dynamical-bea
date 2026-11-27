"""Example A, structural identifiability by elimination (no data, no simulation).
Full model: x' = e0 x - b x y,  y' = -g (y - a x^2); record x. Eliminate y and read off the coefficients."""
import sympy as sp
t = sp.symbols('t'); e0, a, b, g = sp.symbols('epsilon0 a b gamma', positive=True)
x = sp.Function('x')(t)
y = (e0 * x - x.diff(t)) / (b * x)                      # from the x-equation (x != 0)
res = y.diff(t) + g * (y - a * x**2)                    # the y-equation, now in x alone
io = x * x.diff(t, 2) - x.diff(t)**2 + g * x * x.diff(t) - g * e0 * x**2 + g * a * b * x**4
print("y-equation == -(I/O polynomial)/(b x^2):", sp.simplify(res + io / (b * x**2)) == 0)
print("I/O equation:  x x'' - x'^2 + gamma x x' - gamma eps0 x^2 + gamma a b x^4 = 0")
print("coefficients (monic in x x''):", [g, g * e0, g * a * b], "-> identifiable: gamma, eps0, a*b")
x0, y0 = sp.symbols('x0 y0')
print("extra information in the start: x'(0)/x0 =", sp.expand((e0 * x0 - b * x0 * y0) / x0), "-> the combination b*y0")
