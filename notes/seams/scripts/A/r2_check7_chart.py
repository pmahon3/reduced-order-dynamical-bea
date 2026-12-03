"""Round 2, check 7: eq:split's first term against the first-order rho~-drift, in two charts, at B = (0.05, 0.3)."""
import numpy as np
eps, cs = 0.1, 0.05
tau = np.array([1.0, 2 * cs]); tau /= np.linalg.norm(tau)          # unit tangent of M at phi'(c*)
# chart 1: (c, k) = (t1, t2);  chart 2: (c, k') = (t1, t1 + t2), so t2 = k' - c
charts = {
    'chart 1 (t1, t2)':      (np.array([1.0, 2 * cs]), np.array([1.0, 0.0]), lambda a, b: (a, b)),
    'chart 2 (t1, t1 + t2)': (np.array([1.0 - eps, 2 * cs]), np.array([1.0, 0.0]), lambda a, b: (a - b, b)),
}
# claims as (a, b) in chart 1: g = a t1 + b t2
claims = {'t1': (1.0, 0.0), 't2': (0.0, 1.0), 't1+t2': (1.0, 1.0)}
for cname, (Jc, Jk, conv) in charts.items():
    J = np.c_[Jc, eps * Jk]
    A = Jc @ Jc; C = Jk @ Jc; L = Jk @ Jk
    Lperp = L - C * C / A
    print(f"{cname}: A={A:.6f}, C={C:.6f}, L={L:.6f}, L_perp={Lperp:.6f}, range J_c = T M? "
          f"{abs(abs(Jc @ tau) - np.linalg.norm(Jc)) < 1e-14}")
    for g, (a1, b1) in claims.items():
        a, b = conv(a1, b1)                       # D_C g and D_ker g in this chart
        Dg = np.array([a, b])
        gamma = np.linalg.solve(J.T, Dg)          # gamma = J^{-T} Dg^T
        tilt_drift = abs(gamma @ tau)
        tau0 = abs(a) / np.sqrt(A)
        w = b - eps * a * C / A
        second = abs(w) / (eps * np.sqrt(Lperp))
        kappa = np.sqrt(Dg @ np.linalg.solve(J.T @ J, Dg))
        print(f"   {g:6s}: tau0 = {tau0:.6f}, |gamma.tau| = {tilt_drift:.6f}, diff = {abs(tau0 - tilt_drift):.2e};"
              f" check tau0^2 + second^2 - kappa^2 = {tau0**2 + second**2 - kappa**2:.1e}")
