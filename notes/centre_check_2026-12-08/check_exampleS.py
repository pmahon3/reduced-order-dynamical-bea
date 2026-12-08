# Example S: the two sides of (settled) with pi = theta, U = 0, twenty recorded states, Euclidean norms.
import numpy as np
tau = 0.1; N = 20
R = np.array([[0., -1.], [1., 0.]])
def expA(th, t):
    c, s = np.cos(th[1]*t), np.sin(th[1]*t)
    return np.exp(th[0]*t)*np.array([[c, -s], [s, c]])
th0 = np.array([0., 1.])
thhat = np.array([np.log(1+tau**2)/(2*tau), np.arctan(tau)/tau])
print("theta_hat =", thhat, " growth rate %.4f, frequency lower by %.3f%%" % (thhat[0], 100*(1-thhat[1])))
E = np.eye(2) + tau*(th0[0]*np.eye(2) + th0[1]*R)
print("Euler step equals exp(tau A_thetahat):", np.allclose(E, expA(thhat, tau)))
for x0 in [np.array([1., 0.]), np.array([0.6, -1.3])]:
    for times in [np.arange(1, N+1)*tau, np.arange(0, N)*tau]:
        rec = np.concatenate([np.linalg.matrix_power(E, int(round(t/tau))) @ x0 for t in times])   # the record (Euler)
        mod = np.concatenate([expA(th0, t) @ x0 for t in times])                                     # model theta_0
        dphi = mod - rec
        # J = d x_theta / d theta at theta_0, stacked: columns t*x(t) and t*R x(t); also by finite differences
        Jcols = []
        for k in range(2):
            e = np.zeros(2); e[k] = 1e-6
            Jcols.append((np.concatenate([expA(th0+e, t) @ x0 for t in times]) - np.concatenate([expA(th0-e, t) @ x0 for t in times]))/2e-6)
        J = np.stack(Jcols, axis=1)
        Jan = np.stack([np.concatenate([t*expA(th0, t) @ x0 for t in times]), np.concatenate([t*R @ expA(th0, t) @ x0 for t in times])], axis=1)
        smin = np.linalg.svd(J, compute_uv=False).min()
        print("x0=%s times %.1f..%.1f : ||dpi|| = %.4f ; kappa*||dphi(theta0)|| = %.4f  (sigma_min=%.4f, ||dphi||=%.4f, J analytic ok: %s)"
              % (x0, times[0], times[-1], np.linalg.norm(thhat-th0), np.linalg.norm(dphi)/smin, smin, np.linalg.norm(dphi), np.allclose(J, Jan, atol=1e-6)))
x0 = np.array([1., 0.]); t = 2.0
fe = np.linalg.matrix_power(E, 20) @ x0 - expA(th0, t) @ x0
lin = t*((thhat-th0)[0]*expA(th0, t) @ x0 + (thhat-th0)[1]*R @ expA(th0, t) @ x0)
print("t=2: forward error %.4f, first-order %.4f" % (np.linalg.norm(fe), np.linalg.norm(lin)))
