"""Gate V of notes/condition_number.md: the statistic that carries c = b s, in the FULL system.
Full system: dx = (eps0 x - b x y) dt + sigma dW1,  dy = -gamma (y - a x^2) dt + s sqrt(2 gamma) dW2  (s = 0.5 and s = 0).
Effective equations (i) with and (ii) without the s^2 terms of the O(1/gamma) expansion.
Statistic: variance of the increment of x over a lag Delta, binned by |x|. Regress
  z = v_full(s=0.5) - v_full(s=0)   on   w = v_eff(i) - v_eff(ii)   through the origin; slope r.
Pre-registered: r = 1 - (1 - exp(-gamma Delta))/(gamma Delta)  (0.83 at gamma = 30, 0.92 at gamma = 60, Delta = 0.2)."""
import numpy as np, sys
gamma = float(sys.argv[1]); dt = float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 11
eps0 = a = b = 1.0; sigma = 0.45; s_on = 0.5; Delta = float(sys.argv[4]) if len(sys.argv) > 4 else 0.2; p = a*b
n_paths = 2000; t_burn = 50.0; t_run = 320.0; n_d = int(round(Delta/dt)); n_s = int(round(t_run/Delta))
edges = np.linspace(0.3, 1.5, 11); rng = np.random.default_rng(seed)
def start(n): return np.sign(rng.standard_normal(n))*(1 + 0.2*rng.standard_normal(n))
def full(s, n):
    x = start(n); y = a*x**2; e = np.exp(-gamma*dt); q = s*np.sqrt(1 - e*e); sq = sigma*np.sqrt(dt); out = np.empty((n_s + 1, n))
    def step(x, y):
        xn = x + (eps0*x - b*x*y)*dt + sq*rng.standard_normal(n)
        m = a*x*x; yn = m + (y - m)*e + (q*rng.standard_normal(n) if s > 0 else 0.0)     # exact OU step at frozen x
        return xn, yn
    for _ in range(int(t_burn/dt)): x, y = step(x, y)
    out[0] = x
    for k in range(n_s):
        for _ in range(n_d): x, y = step(x, y)
        out[k + 1] = x
    return out
def eff(c, n):
    x = start(n); out = np.empty((n_s + 1, n))
    def step(x):
        x2 = x*x; f = (eps0*x - p*x*x2)*(1 + 2*p*x2/gamma) + (3*p*sigma**2 + c*c)*x/gamma
        D = 0.5*sigma**2*(1 + 2*p*x2/gamma)**2 + c*c*x2/gamma
        return x + f*dt + np.sqrt(2*D*dt)*rng.standard_normal(n)
    for _ in range(int(t_burn/dt)): x = step(x)
    out[0] = x
    for k in range(n_s):
        for _ in range(n_d): x = step(x)
        out[k + 1] = x
    return out
def stats(X):
    u = np.abs(X[:-1]).ravel(); d = (np.sign(X[:-1])*(X[1:] - X[:-1])).ravel(); idx = np.digitize(u, edges) - 1
    n = np.array([np.sum(idx == k) for k in range(10)]); m = np.array([d[idx == k].mean() for k in range(10)])
    v = np.array([d[idx == k].var(ddof=1) for k in range(10)]); return n, m, v, v*np.sqrt(2/(n - 1))
c = b*s_on
nf, mf, vf, sf = stats(full(s_on, n_paths)); n0, m0, v0, s0 = stats(full(0.0, n_paths))
ni, mi, vi, si = stats(eff(c, 4*n_paths)); nj, mj, vj, sj = stats(eff(0.0, 4*n_paths))
z = vf - v0; sz = np.sqrt(sf**2 + s0**2); w = vi - vj; sw = np.sqrt(si**2 + sj**2)
r = np.sum(z*w/sz**2)/np.sum(w*w/sz**2); se = 1/np.sqrt(np.sum(w*w/sz**2)); pred = 1 - (1 - np.exp(-gamma*Delta))/(gamma*Delta)
print("gamma = %g, Delta = %g, dt = %g, pairs per full run = %d" % (gamma, Delta, dt, nf.sum()))
print("  bin centre   v_full(s=.5)   v_full(s=0)   z = difference (se)      w = eff(i) - eff(ii) (se)   mean diff full, eff")
cen = 0.5*(edges[1:] + edges[:-1])
for k in range(10):
    print("    %.2f       %.5f       %.5f      %+.5f (%.5f)      %+.5f (%.5f)        %+.5f, %+.5f" % (cen[k], vf[k], v0[k], z[k], sz[k], w[k], sw[k], mf[k] - m0[k], mi[k] - mj[k]))
print("  slope r = %.3f +- %.3f   predicted %.3f   (white-noise value 1; term absent 0)" % (r, se, pred))
print("  size of the effect at |x| near 1: z/v = %.1f%%" % (100*z[5]/vf[5]))
