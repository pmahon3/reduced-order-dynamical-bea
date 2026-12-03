"""Example A of the paper, continuous record of x, noise sigma on x only:
  dx = (eps0 x - b x z) dt + sigma dW,   dz = -g (z - a x^2) dt.
z is a deterministic functional of the past of x, so the Girsanov score for g is
  int (b x d_g z)/sigma^2 (dx - drift dt), and the information rate is E[(b x d_g z)^2]/sigma^2,
with d(d_g z) = [-(z - a x^2) - g d_g z] dt. Monte Carlo over parallel runs.
Compared with the paper's smooth-expansion entry (line 799):
  g^-4 E[(2ab x^2 xdot0 + 3ab sigma^2 x)^2 / (sigma^2 (1+2ab x^2/g)^2)],
and with the rough-filter hand estimate a^2 b^2 E[x^4] / g^3.
"""
import sys
import numpy as np

eps0 = a = b = 1.0
sig = 0.45
rng = np.random.default_rng(12345)
N = 200            # parallel runs
Tburn, Trec = 5.0, 20.0
print(f'Example A, sigma={sig}, {N} runs x {Trec} slow times each (burn-in {Tburn})')
print(' gamma   I_gg (MC)   +-se        paper smooth   hand a2b2E[x4]/g^3   g^2*I_gg (per log g)')
res = []
for g in [float(x) for x in sys.argv[1].split(',')]:
    dt = 0.01 / g
    nb, nr = int(Tburn / dt), int(Trec / dt)
    x = rng.choice([-1.0, 1.0], N)
    z = a * x ** 2
    s = np.zeros(N)
    G = np.zeros((3, 3))
    acc = np.zeros(N); accp = np.zeros(N); acc4 = np.zeros(N)
    E = np.exp(-g * dt)
    for k in range(nb + nr):
        f = eps0 * x - b * x * z
        if k >= nb:
            acc += (b * x * s) ** 2
            V = np.stack([x, -x * z, b * x * s])
            G += V @ V.T
            xd0 = eps0 * x - a * b * x ** 3
            accp += (2 * a * b * x ** 2 * xd0 + 3 * a * b * sig ** 2 * x) ** 2 / (sig ** 2 * (1 + 2 * a * b * x ** 2 / g) ** 2)
            acc4 += x ** 4
        # exact exponential updates for the linear fast equations with x frozen over the step
        r = z - a * x ** 2
        # d/dt (s) = -r - g s, with r(t) = r e^{-g t}: s(t) = (s - r t) e^{-g t}
        s = (s - r * dt) * E
        z = a * x ** 2 + r * E
        x = x + f * dt + sig * np.sqrt(dt) * rng.standard_normal(N)
    per_run = acc / nr / sig ** 2
    I = per_run.mean(); se = per_run.std(ddof=1) / np.sqrt(N)
    Ip = (accp / nr).mean() / g ** 4
    Ih = a ** 2 * b ** 2 * (acc4 / nr).mean() / g ** 3
    G /= (N * nr * sig ** 2)
    Lp = G[2, 2] - G[2, :2] @ np.linalg.solve(G[:2, :2], G[:2, 2])
    res.append((g, I, Ip))
    print(f'        efficient (after eps0 and ab scores): Lperp = {Lp:.4e}, Lperp/L = {Lp/G[2,2]:.4f}')
    print(f'{g:6.0f} {I:11.4e} {se:9.2e}   {Ip:11.4e}    {Ih:11.4e}          {g*g*I:9.4e}', flush=True)
R = np.array(res)
if len(R) > 2:
    print('slope MC  vs gamma:', np.polyfit(np.log(R[:, 0]), np.log(R[:, 1]), 1)[0])
    print('slope paper formula:', np.polyfit(np.log(R[:, 0]), np.log(R[:, 2]), 1)[0])
