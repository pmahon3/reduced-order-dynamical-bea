"""Gap 2: eq:carried path by path with the same additive noise (Hudde et al. Thm 1.1, f = id, B = sigma).
dX = F(X) dt + sigma dW.  Computed trajectory: Euler-Maruyama with coarse step tau, as an Ito process
Y_t = Y_{k tau} + F(Y_{k tau})(t - k tau) + sigma (W_t - W_{k tau})   (drift A_r = F(Y_{k tau})).
Check: Y_T - X^{Y_0}_{0,T}  =  int_0^T U(T,r) (A_r - F(Y_r)) dr
with U(T,r) = d/dx X^{x}_{r,T} at x = Y_r, for (a) the noisy flow on this path, (b) the noiseless flow.
Exact flows: Z = X - sigma W solves Z' = F(Z + sigma W(t)); RK4 on the fine grid, W linear between fine nodes.
Fine grid refined (M fine steps per coarse step) to show convergence.
"""
import sys
import numpy as np

def run(Ffun, Fp, sigma, x0, T, ncoarse, M, dW_finest, Mfinest):
    agg = Mfinest // M
    dW = dW_finest.reshape(-1, agg).sum(1)          # increments on this fine grid
    N = ncoarse*M; h = T/N; tau = T/ncoarse
    W = np.concatenate([[0], np.cumsum(dW)])
    t = np.arange(N+1)*h
    # computed trajectory Y on the fine grid
    Y = np.empty(N+1); A = np.empty(N)
    Y[0] = x0
    for k in range(ncoarse):
        yk = Y[k*M]; a = Ffun(yk)
        for j in range(1, M+1):
            i = k*M + j
            Y[i] = yk + a*(t[i]-t[k*M]) + sigma*(W[i]-W[k*M])
        A[k*M:(k+1)*M] = a
    def flows(noisy):
        s = sigma if noisy else 0.0
        Z = np.empty(N+1); U = np.empty(N+1)   # entry j: flow started at (t_j, Y_j)
        for k in range(N+1):
            Z[k] = Y[k] - s*W[k]; U[k] = 1.0
            if k == N: break
            z = Z[:k+1]; u = U[:k+1]
            w0, dw = W[k], W[k+1]-W[k]
            def f(z, u, c):
                xx = z + s*(w0 + c*dw)
                return Ffun(xx), Fp(xx)*u
            k1 = f(z, u, 0.0)
            k2 = f(z+h/2*k1[0], u+h/2*k1[1], 0.5)
            k3 = f(z+h/2*k2[0], u+h/2*k2[1], 0.5)
            k4 = f(z+h*k3[0], u+h*k3[1], 1.0)
            Z[:k+1] = z + h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0])
            U[:k+1] = u + h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        X_T = Z[0] + s*W[N]     # flow from (0, Y_0)
        return X_T, U
    X_T, Un = flows(True)
    _, U0 = flows(False)
    # integrand on each fine interval [t_i, t_{i+1}]: A is constant there; trapezoid
    g_left = A - Ffun(Y[:-1]); g_right = A - Ffun(Y[1:])
    rhs_noisy = np.sum(h/2*(Un[:-1]*g_left + Un[1:]*g_right))
    rhs_noiseless = np.sum(h/2*(U0[:-1]*g_left + U0[1:]*g_right))
    return Y[N]-X_T, rhs_noisy, rhs_noiseless

if __name__ == "__main__":
    sigma, x0, T, ncoarse = 0.5, 0.3, 2.0, 20
    cases = {
        "nonlinear F=x-x^3": (lambda x: x - x**3, lambda x: 1 - 3*x**2),
        "OU F=-x":           (lambda x: -1.0*x,   lambda x: -1.0 + 0*x),
    }
    Mfinest = 400
    for name, (Ffun, Fp) in cases.items():
        print("==", name, " sigma", sigma, " x0", x0, " T", T, " Euler-Maruyama step", T/ncoarse)
        for seed in [1, 2, 3]:
            rng = np.random.default_rng(seed)
            dWf = rng.normal(0, np.sqrt(T/(ncoarse*Mfinest)), ncoarse*Mfinest)
            for M in [25, 100, 400]:
                lhs, rn, r0 = run(Ffun, Fp, sigma, x0, T, ncoarse, M, dWf, Mfinest)
                print(f"seed {seed} M {M:4d}: Y_T-X_T {lhs:+.6e}  noisy-U rhs {rn:+.6e} (err {abs(lhs-rn):.1e})"
                      f"  noiseless-U rhs {r0:+.6e} (err {abs(lhs-r0):.1e})")
        sys.stdout.flush()
