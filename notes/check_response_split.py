"""Check, on Example C, that the velocity-form split of the static response reproduces the linear-class proposition.
Linear diffusion dX = -A X dt + B dW, S = B Bᵀ, stationary covariance P (A P + P Aᵀ = S), Q = A P - P Aᵀ.
Claims (written before running):
 (i)  local mean velocity  ν_s(x) = -(A - ½ S P⁻¹) x = -(½ Q P⁻¹) x            [matrix identity]
 (ii) A⁻¹ = 2 P S⁻¹ - A⁻¹ Q S⁻¹                                                  [from A⁻¹ = 2P(S+Q)⁻¹]
 (iii) with β₁ = 2/σ₁² (unit mobility on coordinate 1), the static response of <x₁> to a unit push on x₁ equals
       β₁ [ Var(x₁) - ∫₀^∞ <x₁(t) ν_{s,1}(x₀)> dt ],  and the integral term equals (A⁻¹ Q)₁₁ / 2.
"""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap, expm
from scipy.integrate import quad
for name, (alpha, delta, kappa, kprime, sx, sy) in {"base": (1, 2, 1, 0.5, 1, 1), "fibre mate": (1.5, 1.5, 1, 0.75, 1, np.sqrt(2.75))}.items():
    A = np.array([[alpha, kappa], [kprime, delta]], float); S = np.diag([sx**2, sy**2]); P = lyap(A, S)
    Q = A @ P - P @ A.T; Ai = np.linalg.inv(A); Pi = np.linalg.inv(P); Si = np.linalg.inv(S)
    M_direct = -(A - 0.5 * S @ Pi); M_Q = -0.5 * Q @ Pi
    split = 2 * P @ Si - Ai @ Q @ Si
    beta1 = 2 / sx**2
    # ∫₀^∞ <x₁(t) ν_{s,1}(x₀)> dt = ∫ [e^{-At} P Mᵀ]₁₁ dt = [A⁻¹ P Mᵀ]₁₁
    integral = (Ai @ P @ M_direct.T)[0, 0]
    integral_num = quad(lambda t: (expm(-A * t) @ P @ M_direct.T)[0, 0], 0, 60)[0]
    resp_split = beta1 * (P[0, 0] - integral)
    print(f"{name}: (i) max|ν_s direct - Q form| = {np.abs(M_direct - M_Q).max():.2e}")
    print(f"       (ii) max|A⁻¹ - (2PS⁻¹ - A⁻¹QS⁻¹)| = {np.abs(Ai - split).max():.2e}")
    print(f"       (iii) (A⁻¹)₁₁ = {Ai[0,0]:.4f};  β₁[Var x₁ - ∫<x₁(t)ν_s,1(0)>dt] = {resp_split:.4f};  integral = {integral:.4f} (quad {integral_num:.4f}),  (A⁻¹Q)₁₁/2 = {(Ai @ Q)[0,0]/2:.4f};  reversible value 2P₁₁/σ₁² = {2*P[0,0]/sx**2:.4f}")

# ---- Gate S: scaling mate (hidden coordinate rescaled, lambda = 2) and Gate N: correlated noise ---------------
print("\nGate S (lambda = 2 scaling mate of the base point) and Gate N (correlated noise):")
def summary(tag, A, S):
    P = lyap(A, S); Q = A @ P - P @ A.T; Ai = np.linalg.inv(A); Pi = np.linalg.inv(P); Si = np.linalg.inv(S)
    M = -(A - 0.5 * S @ Pi); integral = (Ai @ P @ M.T)[0, 0]; beta1 = 2 / S[0, 0]
    acov = [(expm(-A * t) @ P)[0, 0] for t in (0.0, 1.0, 2.0)]
    print(f"  {tag}: acov(0,1,2) = {np.round(acov,4)}  P11 = {P[0,0]:.4f}  P12 = {P[0,1]:.4f}  Q12 = {Q[0,1]:.4f}  (A^-1)11 = {Ai[0,0]:.4f}"
          f"  (A^-1 Q)11/2 = {(Ai@Q)[0,0]/2:.4f}  split(iii) = {beta1*(P[0,0]-integral):.4f}  (2P S^-1)11 = {(2*P@Si)[0,0]:.4f}  2P11/s1^2 = {2*P[0,0]/S[0,0]:.4f}"
          f"  id(i) {np.abs(M + 0.5*Q@Pi).max():.0e}  id(ii) {np.abs(Ai - (2*P@Si - Ai@Q@Si)).max():.0e}")
summary("base          ", np.array([[1., 1.], [0.5, 2.]]), np.diag([1., 1.]))
summary("scaling mate  ", np.array([[1., 2.], [0.25, 2.]]), np.diag([1., 0.25]))
summary("correlated Σ  ", np.array([[1., 1.], [0.5, 2.]]), np.array([[1., 0.5], [0.5, 1.]]))

# ---- inverse-free (1,1) identity, including the degenerate case sigma_2 = 0 (no hidden noise) -------------------
print("\nInverse-free identity 2 P11 = s1^2 (A^-1)11 + (A^-1 Q)11, needing only Sigma e1 = s1^2 e1:")
for tag, A, S in [("base, s2=1  ", np.array([[1., 1.], [0.5, 2.]]), np.diag([1., 1.])),
                  ("base, s2=0  ", np.array([[1., 1.], [0.5, 2.]]), np.diag([1., 0.])),
                  ("mate, s2=0  ", np.array([[1.5, 1.], [0.75, 1.5]]), np.diag([1., 0.]))]:
    P = lyap(A, S); Q = A @ P - P @ A.T; Ai = np.linalg.inv(A)
    print(f"  {tag}: 2P11 = {2*P[0,0]:.4f}   s1^2 (A^-1)11 + (A^-1 Q)11 = {S[0,0]*Ai[0,0] + (Ai@Q)[0,0]:.4f}   P11 = {P[0,0]:.4f}  (A^-1)11 = {Ai[0,0]:.4f}")
print("  with s2 = 0 the base and the former mate no longer share P11: the fourth recorded invariant delta^2 s1^2 pins delta, the trade is blocked")
