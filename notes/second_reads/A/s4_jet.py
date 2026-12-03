"""Second read, seam A, item 3: check 9, the hand closure (9b), the conjecture beta^2 + 8 alpha < 0, and a cubic term.
F(c,k) = (c1 + eps k1, c2 + eps k2, P(c) - eps^2 (k1^2 + 3 k2^2)), K = [-1,1]^2, y = F(0) = 0."""
import numpy as np
import sympy as sp

c1, c2, d1, d2, al, be, ga, e = sp.symbols('c1 c2 d1 d2 alpha beta gamma epsilon', real=True)
P = c1**2 + c2**2 + be * c1**2 * c2 + al * c1**4 + ga * c1**3
k1 = (-c1 + d1) / e; k2 = (-c2 + d2) / e
third = sp.expand(P - e**2 * (k1**2 + 3 * k2**2))
N = sp.expand(third.subs({d1: 0, d2: 0}))
print("N(c) =", N)
print("third - N =", sp.expand(third - N))
# (9b) closure in the paper's family: beta = gamma = 0
print("(9b) remainder with beta=gamma=0:", sp.expand((third - N).subs({be: 0, ga: 0})))

# Conjecture: principal part c1^4 (-2 s^2 + beta s + alpha), s = c2/c1^2
s = sp.symbols('s', real=True)
print("discriminant of -2s^2+beta s+alpha:", sp.expand(sp.discriminant(-2 * s**2 + be * s + al, s)))

eps = 0.1


def Fnum(c, k, alpha, beta, gamma):
    return np.array([c[0] + eps * k[0], c[1] + eps * k[1],
                     c[0]**2 + c[1]**2 + beta * c[0]**2 * c[1] + alpha * c[0]**4 + gamma * c[0]**3
                     - eps**2 * (k[0]**2 + 3 * k[1]**2)])


# beta^2 + 8 alpha > 0: zero curve c2 = s0 c1^2 at k = -c/eps
for (alpha, beta) in ((-0.1, 1.0), (1.0, 0.0)):
    disc = beta**2 + 8 * alpha
    roots = np.roots([-2, beta, alpha])
    worst = 0.0
    for s0 in roots.real:
        for x in np.linspace(-eps, eps, 201):
            c = np.array([x, s0 * x**2])
            if np.all(np.abs(c) <= eps):
                worst = max(worst, np.linalg.norm(Fnum(c, -c / eps, alpha, beta, 0.0)))
    print(f"alpha={alpha}, beta={beta}, disc={disc:+.2f}: roots s={roots.real}, max ||F|| on curves |c1|<=eps: {worst:.1e}")

# cubic term with the same second fundamental form diag(0,-4): N = -2 c2^2 + gamma c1^3
gamma = 1.0
worst = 0.0
for x in np.linspace(0, eps, 201):
    for sg in (1, -1):
        c = np.array([x, sg * np.sqrt((gamma * x**3 - x**4) / 2)])
        worst = max(worst, np.linalg.norm(Fnum(c, -c / eps, -1.0, 0.0, gamma)))
print(f"cubic gamma=1 (alpha=-1, beta=0): max ||F|| on c2 = +-sqrt((gamma c1^3 - c1^4)/2), 0<=c1<=eps: {worst:.1e}")

# beta^2 + 8 alpha < 0: lower bound |principal part| >= mu (c1^4 + c2^2)
for (alpha, beta) in ((-0.2, 1.0), (-1.0, 0.0)):
    ss = np.linspace(-200, 200, 400001)
    mu = np.min(np.abs(-2 * ss**2 + beta * ss + alpha) / (1 + ss**2))
    print(f"alpha={alpha}, beta={beta}: min |p(s)|/(1+s^2) = {mu:.4f}  (>0 means c1^4 <= U(1+..)/mu)")
