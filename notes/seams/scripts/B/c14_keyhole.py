"""C14 (registered in SEAM_B Round 2 before the run).
Keyhole domain Omega' = R^2 minus (closed unit disc U channel {x>=0, |y|<=0.05}).
Records l_j(theta) = u_j . theta, jittered angles (no two parallel), data [-50, r_j].
Claim: for n = 3..12 all n records form a minimal failure.
Defeat: some n with no working radius, or a witness failing an exact check."""
import numpy as np, itertools
W = 0.05; LOW = -50.0
def in_E(p):  # closed removed set
    return (p[0]**2 + p[1]**2 <= 1.0) or (p[0] >= 0 and abs(p[1]) <= W)
def feasible_pt(p, U, r, idx):
    return all(LOW <= U[j] @ p <= r[j] for j in idx)
def vertices(U, r, idx):
    """vertices of {u_j.p <= r_j, u_j.p >= LOW, j in idx} (bounded part search)"""
    rows = [(U[j], r[j]) for j in idx] + [(-U[j], -LOW) for j in idx]
    V = []
    for (a, b), (c, d) in itertools.combinations(rows, 2):
        M = np.array([a, c]);
        if abs(np.linalg.det(M)) < 1e-12: continue
        p = np.linalg.solve(M, [b, d])
        if all(row @ p <= rhs + 1e-9 for row, rhs in rows): V.append(p)
    return V
rng = np.random.default_rng(14)
ok_all = True
for n in range(3, 13):
    found = False
    for trial in range(50):
        ang = 2*np.pi*np.arange(n)/n + rng.uniform(-0.15, 0.15, n)*(2*np.pi/n) + rng.uniform(0, 2*np.pi)
        U = np.c_[np.cos(ang), np.sin(ang)]
        # no two parallel
        cr = min(abs(U[i,0]*U[j,1]-U[i,1]*U[j,0]) for i in range(n) for j in range(i+1,n))
        if cr < 1e-3: continue
        # full polygon {u_j.p <= rho}: choose rho so that its farthest vertex has |v| = 0.999
        V1 = vertices(U, np.ones(n), range(n))
        if not V1: continue
        rho = 0.999 / max(np.linalg.norm(v) for v in V1)
        r = rho*np.ones(n)
        Vfull = vertices(U, r, range(n))
        full_in_disc = len(Vfull) >= 3 and max(np.linalg.norm(v) for v in Vfull) <= 1.0
        # bounded polygon? check: positive spanning (all angular gaps < pi)
        a_sorted = np.sort(np.mod(ang, 2*np.pi)); gaps = np.diff(np.r_[a_sorted, a_sorted[0]+2*np.pi])
        if gaps.max() >= np.pi or not full_in_disc: continue
        wit_ok = True; witnesses = []
        for j in range(n):
            idx = [k for k in range(n) if k != j]
            Vs = vertices(U, r, idx)
            cand = [v for v in Vs if not in_E(v) and feasible_pt(v, U, r, idx)]
            # also points slightly inside from each vertex, towards the polygon's centroid
            if not cand and Vs:
                cen = np.mean(Vs, axis=0)
                for v in Vs:
                    for s in (1e-3, 1e-2, 0.05):
                        p = v + s*(cen - v)
                        if not in_E(p) and feasible_pt(p, U, r, idx): cand.append(p)
            if not cand: wit_ok = False; break
            witnesses.append(max(cand, key=lambda v: np.linalg.norm(v)))
        if wit_ok:
            found = True
            print(f"n={n:2d} trial={trial} rho={rho:.4f} full max|v|={max(np.linalg.norm(v) for v in Vfull):.4f} "
                  f"min witness |p|={min(np.linalg.norm(p) for p in witnesses):.4f} min cross={cr:.3f}")
            break
    if not found:
        ok_all = False; print(f"n={n}: NOT FOUND")
print("all n work:", ok_all)
