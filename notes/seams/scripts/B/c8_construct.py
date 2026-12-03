"""C8: hand construction of large missing faces for parabola bands |b - P_k(a)| <= U_k.
Lift s = a^2. T(s,a) = s/2 - a^2/2 - eps s^2 (concave), B = a^2/2 - s/2 + g + eps s^2 (convex).
Index k: a top plane tangent to T and a parallel bottom plane tangent to B (or vice versa), one of the two
tangent near the arc where {T = B} hugs the parabola s = a^2 from inside.  P_k from the mid-plane, U_k half the gap.
Feasibility of T exactly: min over a of the envelope max_{k != l} (P_k - P_l - U_k - U_l)  <= 0."""
import itertools, sys, numpy as np

eps = 0.01
def T(s, a): return s / 2 - a * a / 2 - eps * s * s
def gT(s, a): return np.array([0.5 - 2 * eps * s, -a])
def Bf(s, a, g): return a * a / 2 - s / 2 + g + eps * s * s
def gB(s, a): return np.array([-0.5 + 2 * eps * s, a])
def near_s(a, g):  # smaller root of 2 eps s^2 - s + (a^2 + g) = 0
    return (1 - np.sqrt(1 - 8 * eps * (a * a + g))) / (4 * eps)

def family(n, A, g):
    avals = np.linspace(-A, A, n)
    P, U = [], []
    for i, a0 in enumerate(avals):
        s0 = near_s(a0, g)
        if i % 2 == 0:   # near top, far bottom
            zt = (s0, a0); zb = (1 / (2 * eps) - s0, -a0)
        else:            # near bottom, far top
            zb = (s0, a0); zt = (1 / (2 * eps) - s0, -a0)
        nt = gT(*zt); nb = gB(*zb)
        assert np.allclose(nt, nb)
        # plane: value(z) = c0 + n . z
        ct = T(*zt) - nt @ np.array(zt); cb = Bf(*zb, g) - nb @ np.array(zb)
        mid = (ct + cb) / 2; half = (ct - cb) / 2
        assert half > 0
        # L(s,a) = nt[0] s + nt[1] a + mid  ->  P(a) = nt[0] a^2 + nt[1] a + mid
        P.append(np.array([nt[0], nt[1], mid])); U.append(half)
    return np.array(P), np.array(U)

def env_min(P, U, T_):
    fs = [P[k] - P[l] - np.array([0, 0, U[k] + U[l]]) for k, l in itertools.permutations(T_, 2)]
    cands = [-f[1] / (2 * f[0]) for f in fs if abs(f[0]) > 1e-14]
    for f, h in itertools.combinations(fs, 2):
        d = f - h
        if np.any(np.abs(d) > 1e-14):
            cands += [r.real for r in np.roots(np.trim_zeros(d, 'f')) if abs(r.imag) < 1e-9]
    env = lambda a: max(np.polyval(f, a) for f in fs)
    lead = max(f[0] for f in fs)
    return min(env(a) for a in cands), lead

GRID = np.linspace(-3, 3, 6001)
def grid_min(P, U, T_):
    T_ = list(T_)
    V = np.array([np.polyval(P[k], GRID) for k in T_])
    lo = (V - U[T_, None]).max(0); hi = (V + U[T_, None]).min(0)
    return (lo - hi).min()

for n in [int(x) for x in sys.argv[1].split(",")]:
    found = None
    for A in (0.3, 0.5, 0.8, 1.2):
        for g in np.geomspace(1e-5, 0.2, 120):
            P, U = family(n, A, g)
            if grid_min(P, U, range(n)) <= 1e-9:
                continue
            if max(grid_min(P, U, Tt) for Tt in itertools.combinations(range(n), n - 1)) >= -1e-9:
                continue
            full, lead = env_min(P, U, range(n))
            subs = [env_min(P, U, Tt)[0] for Tt in itertools.combinations(range(n), n - 1)]
            if full > 1e-12 and lead > 0 and max(subs) < -1e-12:
                found = (A, g, full, max(subs)); break
        if found: break
    if found:
        A, g, full, ms = found
        print(f"n={n}: missing face of size {n} at arc half-width {A}, gap g={g:.3e}: "
              f"full-family envelope min {full:+.2e} (>0: empty), worst (n-1)-subfamily {ms:+.2e} (<0: meets)", flush=True)
    else:
        print(f"n={n}: no window found on this grid", flush=True)
