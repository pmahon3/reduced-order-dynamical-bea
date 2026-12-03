"""Check 2, follow-up: does the endpoint gap shrink with a finer theta1 grid? (tanh, k*=1.5, shift 0.3, U/eps=0.1)"""
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("c2", "check2_shadow.py")
src = open("check2_shadow.py").read().split("for (name, h, dh, W, ks) in cases:")[0]
ns = {}; exec(src, ns)
eps = ns['eps']; h = np.tanh; ks = 1.5; W = 8.0
kc = np.linspace(-W, W, int(2*W/1e-3)+1)
for UoE, shift in [(0.1, 0.3), (0.06, 0.0)]:
    U = UoE*eps
    y = np.array([0.0, eps*np.tanh(ks)]) + np.array([shift*U, -shift*U])
    P = ns['refine'](ns['profile_member'](h, y, U), kc, ns['profile_member'](h, y, U)(kc))
    for N1 in (101, 401, 1601):
        t1 = np.linspace(y[0]-U, y[0]+U, N1)
        sm = ns['shadow_member'](h, y, U, t1)
        S = ns['refine'](sm, kc, sm(kc))
        print(f"U/eps={UoE} shift={shift} N1={N1:5d} shadow={S} profile={P} gaps=({S[0][0]-P[0][0]:+.2e},{S[0][1]-P[0][1]:+.2e})")
