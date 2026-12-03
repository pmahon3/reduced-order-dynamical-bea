"""Independent check runs (2026-12-03). Usage: python3 -I run_check.py {ou|main|limit} [N] [L]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fp_fisher import (sampled_fisher, exA_coeffs, display, eff_share, drift_only_cont,
                       generator, stationary)

mode = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 401
L = float(sys.argv[3]) if len(sys.argv) > 3 else 2.4
sig = 0.45
e0 = ab = 1.0


def ou_exact(th, s, Delta):
    phi = np.exp(-th * Delta)
    v = s**2 * (1 - phi**2) / (2 * th)
    varx = s**2 / (2 * th)
    dphi = -Delta * phi
    dv = s**2 * (Delta * phi**2 / th - (1 - phi**2) / (2 * th**2))
    return (dphi**2 * varx / v + dv**2 / (2 * v**2)) / Delta


if mode == "ou":
    th, s = 2.0, 0.45
    x = np.linspace(-L / 2, L / 2, N)  # OU sd = 0.225
    for Delta in (0.1, 0.5, 1.0, 2.0):
        J, pi, lost = sampled_fisher(x, -th * x, s**2 + 0 * x, [-x], [0 * x], Delta)
        ex = ou_exact(th, s, Delta)
        print(f"OU th={th} s={s} Delta={Delta}: grid {J[0,0]:.6f} exact {ex:.6f} rel {J[0,0]/ex-1:+.2e} lost {lost:.1e}")

elif mode == "main":
    x = np.linspace(-L, L, N)
    for gam in (10.0, 20.0):
        f, g2, dfs, dg2s = exA_coeffs(x, e0, ab, gam, sig)
        Q = generator(x, f, g2)
        pi = stationary(Q)
        disp = display(x, pi, e0, ab, gam, sig)
        Jc = drift_only_cont(x, pi, f, g2, dfs)
        print(f"gamma={gam} N={N} L={L}: display {disp:.4e}  disp*g^4 {disp*gam**4:.4f}  "
              f"drift-only cont eff share {eff_share(Jc):.4f}  pi(|x|>L-0.2)={pi[np.abs(x)>L-0.2].sum():.1e}")
        for Delta in (1.0, 2.0):
            J, pi, lost = sampled_fisher(x, f, g2, dfs, dg2s, Delta)
            # drift-only scores (diffusion held fixed) and diffusion-only
            Jd, _, _ = sampled_fisher(x, f, g2, dfs, [0 * x] * 3, Delta)
            effI = J[2, 2] * eff_share(J)
            print(f"  Delta={Delta}: Igg {J[2,2]:.4e}  Igg/disp {J[2,2]/disp:.4f}  eff share {eff_share(J):.4f}  "
                  f"eff/disp {effI/disp:.4f}  | drift-only-sampled Igg/disp {Jd[2,2]/disp:.4f} share {eff_share(Jd):.4f}  lost {lost:.1e}")
            np.set_printoptions(precision=5)
            print("    J (e0,ab,gam) =\n", J)

elif mode == "limit":
    x = np.linspace(-L, L, N)
    for gam in (10.0, 20.0):
        f, g2, dfs, dg2s = exA_coeffs(x, e0, ab, gam, sig)
        pi = stationary(generator(x, f, g2))
        disp = display(x, pi, e0, ab, gam, sig)
        for Delta in (0.2, 0.1, 0.05, 0.02):
            Jd, _, lost = sampled_fisher(x, f, g2, [dfs[2]], [0 * x], Delta)
            print(f"gamma={gam} Delta={Delta}: drift-only sampled Igg/display {Jd[0,0]/disp:.5f} lost {lost:.1e}")

elif mode == "scan":
    x = np.linspace(-L, L, N)
    gam = float(sys.argv[4])
    f, g2, dfs, dg2s = exA_coeffs(x, e0, ab, gam, sig)
    pi = stationary(generator(x, f, g2))
    disp = display(x, pi, e0, ab, gam, sig)
    for Delta in [float(d) for d in sys.argv[5].split(",")]:
        J, _, lost = sampled_fisher(x, f, g2, dfs, dg2s, Delta)
        print(f"gamma={gam} Delta={Delta}: Igg*g^4 {J[2,2]*gam**4:.4f} Igg/disp {J[2,2]/disp:.4f} "
              f"eff share {eff_share(J):.4f} eff/disp {J[2,2]*eff_share(J)/disp:.4f} lost {lost:.1e}")

if mode == "ou_sigma":
    # score wrt the noise amplitude s of OU: exact per-unit-time info 2/(s^2 Delta)
    th, s = 2.0, 0.45
    x = np.linspace(-L / 2, L / 2, N)
    for Delta in (0.5, 1.0, 2.0):
        J, pi, lost = sampled_fisher(x, -th * x, s**2 + 0 * x, [0 * x], [2 * s + 0 * x], Delta)
        ex = 2 / (s**2 * Delta)
        print(f"OU sigma-score Delta={Delta}: grid {J[0,0]:.6f} exact {ex:.6f} rel {J[0,0]/ex-1:+.2e}")
