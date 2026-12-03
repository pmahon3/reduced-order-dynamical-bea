"""C13 (registered in SEAM_B Round 2 before the run).
Records x, y, x+y, x-y on a planar domain (union of convex pieces). Search for a size-4 minimal failure.
J = min(m_full, -max_{|T|=3} m_T), m_T = min_{theta in Omega} max_{k in T} (|l_k.theta - c_k| - U_k).
Defeat for R2 on domain (a): J > 1e-6 surviving exact re-evaluation by linprog.
Usage: python3 c13_band_search.py <domain a|b|c> <seed>"""
import sys, itertools, numpy as np
from scipy.optimize import differential_evolution, linprog
L = np.array([[1., 0.], [0., 1.], [1., 1.], [1., -1.]])
def zigzag(deg1, deg2, nseg=6, dx=1.0, w=0.6):
    s = [np.tan(np.radians(deg1 if i % 2 == 0 else deg2)) for i in range(nseg)]
    xs = np.arange(nseg+1)*dx; f = [0.0]
    for i in range(nseg): f.append(f[-1] + s[i]*dx)
    pieces = []
    for i in range(nseg):
        q = f[i] - s[i]*xs[i]
        A = np.array([[-1, 0], [1, 0], [s[i], -1], [-s[i], 1]], float)
        b = np.array([-xs[i], xs[i+1], -q, q + w])
        pieces.append((A, b))
    return pieces
def box(x0, x1, y0, y1):
    return (np.array([[-1, 0], [1, 0], [0, -1], [0, 1]], float), np.array([-x0, x1, -y0, y1]))
def horseshoe():
    return [box(-3, 3, 1, 3), box(-3, 3, -3, -1), box(-3, -1, -1, 1), box(1, 3, 0.2, 1), box(1, 3, -1, -0.2)]
dom = sys.argv[1]; seed = int(sys.argv[2])
def cone_piece(a0, a1, R=5.0):
    # convex cone of directions [a0, a1] (degrees, a1 - a0 < 180) at the origin, cut by the box [-R, R]^2
    n0 = np.array([np.sin(np.radians(a0)), -np.cos(np.radians(a0))])   # left normal of ray a0, pointing outside
    n1 = np.array([-np.sin(np.radians(a1)), np.cos(np.radians(a1))])
    A, b = box(-R, R, -R, R)
    return (np.vstack([A, n0, n1]), np.r_[b, 0., 0.])
P = {'a': zigzag(10, 35), 'b': zigzag(10, 60), 'c': horseshoe(),
     'd': [cone_piece(-175, -45), cone_piece(-45, 85)]}[dom]
# --- section scan: max number of pieces of line ∩ Omega, per direction of the records' fibres
def line_pieces(p0, d, pieces, tmax=50, N=40001):
    ts = np.linspace(-tmax, tmax, N); pts = p0[None, :] + ts[:, None]*d[None, :]
    inside = np.zeros(N, bool)
    for A, b in pieces: inside |= np.all(pts @ A.T <= b + 1e-12, axis=1)
    return int(np.sum(np.diff(inside.astype(int)) == 1) + inside[0])
allpts = []
for A, b in P:
    for i, j in itertools.combinations(range(len(b)), 2):
        M = A[[i, j]]
        if abs(np.linalg.det(M)) > 1e-12:
            v = np.linalg.solve(M, b[[i, j]])
            if np.all(A @ v <= b + 1e-9): allpts.append(v)
allpts = np.array(allpts); lo, hi = allpts.min(0), allpts.max(0)
scan = {}
for k, l in enumerate(L):
    d = np.array([-l[1], l[0]]) / np.linalg.norm(l)    # fibre direction of record k
    vals = allpts @ l; cs = np.linspace(vals.min(), vals.max(), 400)
    scan[k] = max(line_pieces(c*l/(l @ l), d, P) for c in cs)
print(f"domain {dom}: max pieces of a fibre of records x, y, x+y, x-y: {[scan[k] for k in range(4)]}")
# --- exact m_T by vertex enumeration of min t s.t. |l.th - c| - U <= t, th in piece
TRI = {}
def mT(T, c, U):
    best = np.inf
    for A, b in P:
        G = [np.r_[L[k], -1.] for k in T] + [np.r_[-L[k], -1.] for k in T] + [np.r_[a, 0.] for a in A]
        h = [c[k] + U[k] for k in T] + [-c[k] + U[k] for k in T] + list(b)
        G = np.array(G); h = np.array(h); m = len(h)
        if m not in TRI: TRI[m] = np.array(list(itertools.combinations(range(m), 3)))
        tr = TRI[m]; Gs = G[tr]; hs = h[tr]
        det = np.linalg.det(Gs); ok = np.abs(det) > 1e-10
        if not ok.any(): continue
        z = np.linalg.solve(Gs[ok], hs[ok][..., None])[..., 0]
        feas = np.all(z @ G.T <= h + 1e-9, axis=1)
        if feas.any(): best = min(best, z[feas, 2].min())
    return best
SUBS = [list(s) for s in itertools.combinations(range(4), 3)]
def J(v):
    c, U = v[:4], v[4:]
    mf = mT([0, 1, 2, 3], c, U)
    m3 = max(mT(s, c, U) for s in SUBS)
    return -min(mf, -m3)
vals = allpts @ L.T
bounds = [(vals[:, k].min() - 1, vals[:, k].max() + 1) for k in range(4)] + \
         [(0.01, (vals[:, k].max() - vals[:, k].min())/2 + 1) for k in range(4)]
if dom == 'c':
    hand = np.array([4.15, 4.15, -4.2, 0.0, 4.85, 4.85, 4.8, 1.0])  # x in [-0.7,9], y in [-0.7,9], x+y in [-9,0.6], x-y in [-1,1]
    print("hand configuration J =", round(-J(hand), 4))
res = differential_evolution(J, bounds, seed=seed, popsize=15, maxiter=120, tol=1e-10, polish=False)
best = -res.fun; c, U = res.x[:4], res.x[4:]
print(f"seed {seed}: best J = {best:.6f} (evals {res.nfev})")
# exact re-evaluation with linprog
def mT_lp(T):
    best = np.inf
    for A, b in P:
        G = [np.r_[L[k], -1.] for k in T] + [np.r_[-L[k], -1.] for k in T] + [np.r_[a, 0.] for a in A]
        h = [c[k] + U[k] for k in T] + [-c[k] + U[k] for k in T] + list(b)
        r = linprog([0, 0, 1], A_ub=np.array(G), b_ub=np.array(h), bounds=[(None, None)]*3, method='highs')
        if r.status == 0: best = min(best, r.fun)
    return best
mf = mT_lp([0, 1, 2, 3]); m3 = [mT_lp(s) for s in SUBS]
print(f"linprog: m_full = {mf:.6f}, m_T for 3-subsets = {[round(x, 6) for x in m3]}, J = {min(mf, -max(m3)):.6f}")
print("data intervals:", [(round(c[k]-U[k], 3), round(c[k]+U[k], 3)) for k in range(4)])
