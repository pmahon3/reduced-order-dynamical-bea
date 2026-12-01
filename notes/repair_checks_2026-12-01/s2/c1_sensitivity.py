"""Gap 1: the start term of eq:sensitivity.
x' = -th1 x + th2 x^2, x(0) = th3.  theta = (th1, th2, th3); th3 sets the start only.
Compare d x_theta(t)/d theta (central finite differences, tight ODE solve) with
  int_0^t U(t,s) dF/dtheta(x(s)) ds  +  U(t,0) dx(0)/dtheta,
U(t,s) = exp(int_s^t F'(x(u)) du) along x_theta.
"""
import numpy as np
from scipy.integrate import solve_ivp

th = np.array([1.0, 0.5, 0.4]); t_end = 2.0

def F(x, th): return -th[0]*x + th[1]*x**2
def sol(th, t_eval=None):
    return solve_ivp(lambda t, x: F(x, th), (0, t_end), [th[2]], rtol=1e-12, atol=1e-14,
                     t_eval=t_eval, dense_output=True)

# finite differences
fd = np.zeros(3)
for i in range(3):
    e = np.zeros(3); e[i] = 1e-6
    fd[i] = (sol(th+e).y[0, -1] - sol(th-e).y[0, -1]) / 2e-6

# formula
s = np.linspace(0, t_end, 20001)
x = sol(th).sol(s)[0]
Fp = -th[0] + 2*th[1]*x
cum = np.concatenate([[0], np.cumsum((Fp[1:]+Fp[:-1])/2*np.diff(s))])  # int_0^s F'
U_ts = np.exp(cum[-1] - cum)                                           # U(t,s)
dFdth = np.vstack([-x, x**2, 0*x])
integral = np.trapz(U_ts*dFdth, s, axis=1)
start = U_ts[0]*np.array([0, 0, 1.0])
print("finite differences      :", fd)
print("integral term           :", integral)
print("start term U(t,0)dx0    :", start)
print("integral + start        :", integral+start)
print("max |fd - (int+start)|  :", np.abs(fd-(integral+start)).max())
print("max |fd - int| (no start):", np.abs(fd-integral).max())

# eq:carried with xhat = x_{theta'} where theta' changes only the start (th3): the residual is 0,
# so eq:carried (if applied ignoring xhat(0)=x_theta(0)) would give 0; true difference:
d = 1e-3
thp = th + np.array([0, 0, d])
print("start-only change d=1e-3: residual r_theta = 0; true x_theta'(t)-x_theta(t) =",
      sol(thp).y[0, -1]-sol(th).y[0, -1], " U(t,0)*d =", U_ts[0]*d)
