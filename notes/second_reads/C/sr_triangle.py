# Second read of R3.4d / K21b / K21c. Relations on T x T, T = hull{A,B,C} in barycentric coords.
# A point of hull(generators) is a convex combination; test membership/intersections by LP.
import itertools, numpy as np
from scipy.optimize import linprog
A, B, C = np.eye(3)  # barycentric
V = {"A": A, "B": B, "C": C}
def QX(X):
    g = [(V[Y], V[X]) for Y in "ABC"] + [(V[X], V[Y]) for Y in "ABC"]
    return g
Qrot = [(A, B), (B, C), (C, A)]
def feasible(rels, diag=False):
    # variables: u (3), v (3), and weights per relation
    nw = [len(r) for r in rels]; n = 6 + sum(nw)
    Aeq, beq = [], []
    off = 6
    for r in rels:
        row = np.zeros(n); row[off:off+len(r)] = 1; Aeq.append(row); beq.append(1)
        for i in range(3):
            row = np.zeros(n); row[i] = -1
            for j, (p, q) in enumerate(r): row[off+j] = p[i]
            Aeq.append(row); beq.append(0)
            row = np.zeros(n); row[3+i] = -1
            for j, (p, q) in enumerate(r): row[off+j] = q[i]
            Aeq.append(row); beq.append(0)
        off += len(r)
    if diag:
        for i in range(3):
            row = np.zeros(n); row[i] = 1; row[3+i] = -1; Aeq.append(row); beq.append(0)
    res = linprog(np.zeros(n), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)]*n, method="highs")
    return res.status == 0, (res.x[:6].round(4) if res.status == 0 else None)
Q = {X: QX(X) for X in "ABC"}
print("diag fixed points (u=v):")
for S in [("A","B"),("A","C"),("B","C"),("A","B","C")]:
    print(" ", S, feasible([Q[X] for X in S], diag=True))
print("Qrot & QB on diagonal:", feasible([Qrot, Q["B"]], diag=True))
print("Qrot alone on diagonal:", feasible([Qrot], diag=True))
print("off-diagonal (u_s, u_r free): three arcs Q_A, Q_B, Q_C without the identity arc:")
for S in [("A","B"),("A","C"),("B","C"),("A","B","C")]:
    print(" ", S, feasible([Q[X] for X in S], diag=False))
# Fix(Q_B) = {lam_B >= 1/2}: sample points
rng = np.random.default_rng(1); bad = 0
for _ in range(2000):
    w = rng.dirichlet([1,1,1]); inside = feasible_pt = None
    n = 6
    # membership of (w,w) in Q_B
    r = Q["B"]; Aeq = []; beq = []
    for i in range(3):
        Aeq.append([p[i] for p, q in r]); beq.append(w[i])
        Aeq.append([q[i] for p, q in r]); beq.append(w[i])
    Aeq.append([1]*len(r)); beq.append(1)
    res = linprog(np.zeros(len(r)), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0,None)]*len(r), method="highs")
    if (res.status == 0) != (w[1] >= 0.5): bad += 1
print("Fix(Q_B) == {lam_B >= 1/2} on 2000 random points, mismatches:", bad)
