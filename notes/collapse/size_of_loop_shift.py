"""Pre-registered in notes/COLLAPSE_2026-12-07.md section 7 (1), before this was run.

For the four points of curvature_linear_pair.py: the efficient information for log gamma with the reduced
coefficients unknown, the base form's determinant, and
  T_res = 1 / I_k_eff            record length at which log gamma is resolved to +-1 (one standard error)
  T_F   = F^2 I_k_eff / det S    record length at which the first-order loop shift over the one-standard-error
                                 cell of (kappa, Dx) equals the resolution of log gamma
  r     = T_F / T_res
Run: python3 -I size_of_loop_shift.py   (from this folder)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
from curvature_linear_pair import run, blocks

if __name__ == "__main__":
    mp.mp.dps = 120
    print("gamma  interval   I_k_eff       det S         F          T_res        T_F          r = T_F/T_res")
    for gam in (10, 40):
        for D in (1, mp.mpf("0.01")):
            r = run(1, 1, gam, D)
            a, S, M = blocks(mp.mpf(1), mp.mpf(1), mp.log(gam), D)
            Mcc = mp.matrix([[M[0, 0], M[0, 1]], [M[1, 0], M[1, 1]]])
            Mkc = mp.matrix([[M[2, 0], M[2, 1]]])
            Ik = M[2, 2] - (Mkc*mp.inverse(Mcc)*Mkc.T)[0, 0]
            detS = S[0, 0]*S[1, 1] - S[0, 1]*S[1, 0]
            Tres = 1/Ik; TF = r["F"]**2*Ik/detS
            print("%5s  %8s   %s  %s  %s  %s  %s  %s" % (gam, mp.nstr(D, 3), mp.nstr(Ik, 5), mp.nstr(detS, 5),
                  mp.nstr(r["F"], 5), mp.nstr(Tres, 5), mp.nstr(TF, 5), mp.nstr(TF/Tres, 5)))
            sys.stdout.flush()
