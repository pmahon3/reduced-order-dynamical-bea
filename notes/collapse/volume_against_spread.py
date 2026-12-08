"""Pre-registered in notes/COLLAPSE_2026-12-07.md section 9, before this was run.

Seam A's family F = (c1 + e k1, c2 + e k2, c1^2 + c2^2 + alpha c1^4 - e^2 (k1^2 + 3 k2^2)), e = 0.1, data y = 0.
For alpha = -1 and +1: the area of the coefficient shadow {c : min_k ||F(c, k)|| <= U} in the box |c| <= 0.1, and the
largest |c1| in it, for U from 1e-6 to 1e-10. The profile over k is by Gauss-Newton from k = -c/e, as in seam A's
check 9. Grid: c1 on 1601 points; for each c1, c2 on a fine grid around the places where |N(c)| can be below U.
Run: python3 -I volume_against_spread.py
"""
import numpy as np
eps = 0.1

def profile(c1, c2, alpha, steps=25):
    k1 = -c1/eps*np.ones_like(c2); k2 = -c2/eps
    for _ in range(steps):
        r0 = c1 + eps*k1; r1 = c2 + eps*k2
        r2 = c1**2 + c2**2 + alpha*c1**4 - eps**2*(k1**2 + 3*k2**2)
        J31 = -2*eps**2*k1; J32 = -6*eps**2*k2
        a11 = eps**2 + J31**2; a22 = eps**2 + J32**2; a12 = J31*J32
        b1 = -(eps*r0 + J31*r2); b2 = -(eps*r1 + J32*r2)
        det = a11*a22 - a12**2
        k1 = k1 + (a22*b1 - a12*b2)/det; k2 = k2 + (a11*b2 - a12*b1)/det
    r0 = c1 + eps*k1; r1 = c2 + eps*k2
    r2 = c1**2 + c2**2 + alpha*c1**4 - eps**2*(k1**2 + 3*k2**2)
    return np.sqrt(r0**2 + r1**2 + r2**2)

def shadow(alpha, U, n1=1601, n2=4001):
    c1s = np.linspace(-0.1, 0.1, n1); dc1 = c1s[1] - c1s[0]
    area = 0.0; ext = 0.0
    for c1 in c1s:
        centres = [0.0] if alpha < 0 else [c1**2/np.sqrt(2), -c1**2/np.sqrt(2)]
        half = 4*max(np.sqrt(U), U/max(c1**2, np.sqrt(U)))            # covers the band or the central piece
        segs = []
        for z in centres:
            segs.append((z - half, z + half))
        segs.sort(); merged = [list(segs[0])]
        for a, b in segs[1:]:
            if a <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], b)
            else: merged.append([a, b])
        got = 0.0
        for a, b in merged:
            c2 = np.linspace(a, b, n2); d = c2[1] - c2[0]
            kept = profile(c1, c2, alpha) <= U
            got += kept.sum()*d
        area += got*dc1
        if got > 0: ext = max(ext, abs(c1))
    return area, ext

if __name__ == "__main__":
    Us = [1e-6, 1e-7, 1e-8, 1e-9, 1e-10]
    for alpha in (-1.0, 1.0):
        res = [shadow(alpha, U) for U in Us]
        print("alpha = %+.0f" % alpha)
        for i, (U, (A, e)) in enumerate(zip(Us, res)):
            slope = "" if i == 0 else "  log-slope from previous: %.3f" % (np.log(A/res[i-1][0])/np.log(U/Us[i-1]))
            print("  U = %.0e: area %.4e, max|c1| %.4f, U^(1/4) = %.4f%s" % (U, A, e, U**0.25, slope))
