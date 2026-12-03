"""Check 2 (seam A): shadow of the admitted set on the fibre coordinate, record F = (th1, th1 + eps*h(th2)), Euclidean.
Membership from the definition ||F(theta) - y|| <= U, union over a theta1 grid; coarse-to-fine in theta2.
The profile prediction p(k) = |eps*h(k) - (y2 - y1)|/sqrt2 is computed separately and compared."""
import numpy as np

eps = 0.1
UoE_list = [3, 1, 0.3, 0.1, 0.09, 0.07, 0.06, 0.03, 0.01]
cases = [
    ("lin", lambda k: k, lambda k: np.ones_like(k), 1.0, 0.3),
    ("tanh0", np.tanh, lambda k: 1/np.cosh(k)**2, 8.0, 0.0),
    ("tanh1.5", np.tanh, lambda k: 1/np.cosh(k)**2, 8.0, 1.5),
    ("sin0.5", np.sin, np.cos, 8.0, 0.5),
    ("sinpi/2", np.sin, np.cos, 8.0, np.pi/2),
]
N1 = 401

def F(t1, t2, h):
    return t1, t1 + eps*h(t2)

def runs(mask, k):
    """endpoints of runs of True"""
    m = np.concatenate([[False], mask, [False]]).astype(int)
    d = np.diff(m)
    st = np.flatnonzero(d == 1); en = np.flatnonzero(d == -1) - 1
    return [(k[a], k[b]) for a, b in zip(st, en)], list(zip(st, en))

def refine(member, kc, mask):
    """coarse-to-fine boundaries for a membership function member(k_array)->bool array"""
    dk = kc[1]-kc[0]
    _, idx = runs(mask, kc)
    out = []
    for a, b in idx:
        # left end
        if a == 0:
            lo = kc[0]
        else:
            kf = np.linspace(kc[a-1], kc[a], 2001); mf = member(kf); lo = kf[np.argmax(mf)]
        if b == len(kc)-1:
            hi = kc[-1]
        else:
            kf = np.linspace(kc[b], kc[b+1], 2001); mf = member(kf); hi = kf[len(mf)-1-np.argmax(mf[::-1])]
        out.append((lo, hi))
    return out

def shadow_member(h, y, U, t1grid):
    def member(k):
        m = np.zeros(k.shape, bool)
        for t1 in t1grid:
            a, b = F(t1, k, h)
            m |= (a-y[0])**2 + (b-y[1])**2 <= U*U      # the definition
        return m
    return member

def fibre_member(h, y, U, c):
    def member(k):
        a, b = F(c, k, h)
        return (a-y[0])**2 + (b-y[1])**2 <= U*U
    return member

def profile_member(h, y, U):
    def member(k):
        return np.abs(eps*h(k) - (y[1]-y[0]))/np.sqrt(2) <= U
    return member

def piece_through(pieces, x):
    for lo, hi in pieces:
        if lo - 1e-9 <= x <= hi + 1e-9:
            return lo, hi
    return None

for (name, h, dh, W, ks) in cases:
    kc = np.linspace(-W, W, int(2*W/1e-3)+1)
    for shift in (0.0, 0.3):
        for UoE in UoE_list:
            U = UoE*eps
            y0 = np.array([0.0, eps*float(h(np.array([ks]))[0])])
            y = y0 + np.array([shift*U, -shift*U])
            t1grid = np.linspace(y[0]-U, y[0]+U, N1)
            sm = shadow_member(h, y, U, t1grid)
            S = refine(sm, kc, sm(kc))
            pm = profile_member(h, y, U)
            P = refine(pm, kc, pm(kc))
            # compare endpoint lists
            if len(S) != len(P):
                diff = float('inf')
            else:
                diff = max(max(abs(s[0]-p[0]), abs(s[1]-p[1])) for s, p in zip(S, P)) if S else 0.0
            sp = piece_through(S, ks)
            fm = fibre_member(h, y, U, 0.0)
            Fp = refine(fm, kc, fm(kc))
            fp = piece_through(Fp, ks)
            slen = (sp[1]-sp[0]) if sp else float('nan')
            flen = (fp[1]-fp[0]) if fp else float('nan')
            reach = 2*np.sqrt(2)*U/(eps*abs(dh(np.array([ks]))[0])) if abs(dh(np.array([ks]))[0]) > 1e-12 else float('inf')
            edge = bool(S and (abs(S[0][0]+W) < 1e-12 or abs(S[-1][1]-W) < 1e-12))
            print(f"{name:8s} shift={shift:.1f} U/eps={UoE:5.2f} npieces={len(S):3d} (pred {len(P):3d}) maxEndDiff={diff:.2e} "
                  f"edge={edge!s:5s} shadowPiece={slen:9.5f} reach={reach:9.5f} sh/reach={slen/reach if reach<np.inf else float('nan'):7.4f} "
                  f"fibrePiece={flen:9.5f} sh/fib={slen/flen if flen>0 else float('nan'):7.4f}")
