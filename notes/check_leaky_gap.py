"""C as a fast sector: the O(eps) record sees only b^2 tau1, tau1 = ∫₀^∞ <z1(t) z1(0)> dt = (Γ⁻¹P)₁₁ = S₁₁(0)/2.
Gate (pre-registered in conjecture1_leaky_correction.md): tau1 equal at C's base point and its α–δ mate (10/9);
d tau1 / d delta differs (−16/27 vs −14/9); finite differences agree with the closed form."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
def fast(alpha, delta, kappa, kprime, s1, s2):
    G = np.array([[alpha, kappa], [kprime, delta]], float); S = np.diag([s1**2, s2**2]); P = lyap(G, S); Gi = np.linalg.inv(G)
    return (Gi @ P)[0, 0], (Gi @ S @ Gi.T)[0, 0]
for name, p in {"base": (1, 2, 1, 0.5, 1, 1), "mate": (1.5, 1.5, 1, 0.75, 1, np.sqrt(2.75))}.items():
    tau, S0 = fast(*p); h = 1e-6
    d = ((fast(p[0], p[1] + h, *p[2:])[0] - fast(p[0], p[1] - h, *p[2:])[0]) / (2 * h))
    a, dl, k, kp, s1, s2 = p; det = a * dl - k * kp
    closed = (2 * dl * s1**2 * det - 2 * a * (dl**2 * s1**2 + k**2 * s2**2)) / det**3 / 2
    print(f"{name}: tau1 = {tau:.4f}   S11(0)/2 = {S0/2:.4f}   d tau1/d delta = {d:.4f} (closed form {closed:.4f})")
print("predicted: tau1 = 1.1111 both; derivatives -0.5926 and -1.5556")
