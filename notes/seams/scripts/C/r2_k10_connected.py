# K10: triangle of connected records. (i) polyominoes of closed cells in an n x n grid touching all four sides;
# joint decided exactly on cells. (ii) K10b: polygonal curves through one point per side; joint decided exactly by
# 3x3 linear systems over segment triples. Defeat: one triangle with no joint point. (iii) K15 check.
import itertools, sys
import numpy as np
rng = np.random.default_rng(10)
def lattice_path(p, q):
    cells = [p]; x, y = p
    while (x, y) != q:
        if rng.random() < 0.15:  # wiggle
            dx, dy = rng.choice([(-1,0),(1,0),(0,-1),(0,1)])
        else:
            opts = []
            if x != q[0]: opts.append((np.sign(q[0]-x), 0))
            if y != q[1]: opts.append((0, np.sign(q[1]-y)))
            dx, dy = opts[rng.integers(len(opts))]
        nx, ny = x + dx, y + dy
        if 0 <= nx < N and 0 <= ny < N: x, y = nx, ny; cells.append((x, y))
    return cells
def polyomino():
    sides = [(0, rng.integers(N)), (N-1, rng.integers(N)), (rng.integers(N), 0), (rng.integers(N), N-1)]
    order = rng.permutation(4); S = set()
    for t in range(3): S |= set(lattice_path(tuple(sides[order[t]]), tuple(sides[order[t+1]])))
    return S
def joint_cells(AB, BC, CA):
    bc_by_b = {}
    for (j, k) in BC: bc_by_b.setdefault(j, []).append(k)
    ca_set = set(CA)
    for (i, j) in AB:
        for jj in (j-1, j, j+1):
            for k in bc_by_b.get(jj, []):
                for kk in (k-1, k, k+1):
                    for ii in (i-1, i, i+1):
                        if (kk, ii) in ca_set: return True
    return False
N = 12; bad = 0; trials = 3000
for _ in range(trials):
    if not joint_cells(polyomino(), polyomino(), polyomino()): bad += 1
print(f"K10 polyominoes {N}x{N}: {trials} triangles, without joint point: {bad}")
def curve():
    pts = [np.array([0, rng.random()]), np.array([1, rng.random()]), np.array([rng.random(), 0]), np.array([rng.random(), 1])]
    pts += [rng.random(2) for _ in range(rng.integers(0, 9))]
    order = rng.permutation(len(pts)); return np.array([pts[i] for i in order])
def joint_curves(g1, g2, g3):
    # g1: (a,b), g2: (b,c), g3: (c,a); unknowns t1,t2,t3 per segment triple
    for s1 in range(len(g1)-1):
        p1, d1 = g1[s1], g1[s1+1] - g1[s1]
        for s2 in range(len(g2)-1):
            p2, d2 = g2[s2], g2[s2+1] - g2[s2]
            for s3 in range(len(g3)-1):
                p3, d3 = g3[s3], g3[s3+1] - g3[s3]
                # a: p1[0]+t1 d1[0] = p3[1]+t3 d3[1]; b: p1[1]+t1 d1[1] = p2[0]+t2 d2[0]; c: p2[1]+t2 d2[1] = p3[0]+t3 d3[0]
                M = np.array([[d1[0], 0, -d3[1]], [d1[1], -d2[0], 0], [0, d2[1], -d3[0]]])
                r = np.array([p3[1]-p1[0], p2[0]-p1[1], p3[0]-p2[1]])
                if abs(np.linalg.det(M)) < 1e-12: continue
                t = np.linalg.solve(M, r)
                if np.all(t >= -1e-12) and np.all(t <= 1 + 1e-12): return True
    return False
bad = 0; trials = 1500; maxseg = 0
for _ in range(trials):
    g = [curve() for _ in range(3)]; maxseg = max(maxseg, max(len(x) for x in g) - 1)
    if not joint_curves(*g): bad += 1
print(f"K10b polygonal curves (up to {maxseg} segments): {trials} triangles, without joint point: {bad}")
# K15: AB: b = 1-a; BC: c = 1-b; CA: a = 1-c; AD: d = a; DB: b = 1 - d^2.
a = np.linspace(0, 1, 1_000_001)
b = 1 - a; c = 1 - b; ok_ca = np.abs(a - (1 - c)) < 1e-12; d = a; ok_db = np.abs(b - (1 - d**2)) < 1e-9
print("K15: grid values of a meeting the triangle:", a[ok_ca][[0, -1]] if ok_ca.any() else None,
      "; meeting all five records:", int((ok_ca & ok_db).sum()))
print("K15 by hand: the triangle forces a = b = c = 1/2, AD gives d = 1/2, DB needs b = 3/4.")
print("K15 images: DB has d-image [0,1] and b-image", [float(np.min(1 - a**2)), float(np.max(1 - a**2))])
