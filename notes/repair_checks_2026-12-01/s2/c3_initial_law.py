"""Gap 3: eq:pathdistance and the initial law.
Stationary OU dX = -theta X dt + sigma dW, X(0) ~ N(0, sigma^2/(2 theta)).
Exact relative entropy of the sampled path (X(0), X(h), ..., X(T)) under theta from theta':
  KL(init) + n * E_{pi_theta} KL(transition_theta(x) || transition_theta'(x)),  Gaussian closed forms.
Compare with the paper's (T/2) E|sigma^{-1}(F'-F)|^2 = T dth^2 /(4 theta), with and without KL(init).
This is an independent route (Gaussian Markov chain), not the Girsanov formula.
"""
import numpy as np

def chain_kl(th, thp, sigma, T, h):
    n = round(T/h)
    v, vp = sigma**2/(2*th), sigma**2/(2*thp)
    kl0 = 0.5*(v/vp - 1 - np.log(v/vp))
    a, ap = np.exp(-th*h), np.exp(-thp*h)
    s2 = sigma**2*(1-a**2)/(2*th); s2p = sigma**2*(1-ap**2)/(2*thp)
    step = 0.5*np.log(s2p/s2) + (s2 + (a-ap)**2*v)/(2*s2p) - 0.5
    return kl0, n*step

th, thp, sigma = 1.0, 1.3, 0.5
for T in [1.0, 10.0, 50.0]:
    paper = T*(thp-th)**2/(4*th)
    for h in [1e-3, 1e-4]:
        kl0, klc = chain_kl(th, thp, sigma, T, h)
        print(f"T {T:5.1f} h {h:.0e}: exact sampled-path KL {kl0+klc:.6f} = init {kl0:.6f} + conditional {klc:.6f};"
              f" paper's display {paper:.6f}; display + init {paper+kl0:.6f}")
