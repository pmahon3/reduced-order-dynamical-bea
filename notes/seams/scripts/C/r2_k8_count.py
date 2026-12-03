# K8 step 1: count no-disturbance families of subsets of {0,1}^3 on the tetrahedron design,
# and how many have no 0/1 joint point (strongly contextual).
import itertools, collections
pts = list(itertools.product((0,1), repeat=3))
def proj(S, r, s):
    m = 0
    for t, p in enumerate(pts):
        if S >> t & 1: m |= 1 << (2*p[r] + p[s])
    return m
P = {S: (proj(S,0,1), proj(S,0,2), proj(S,1,2)) for S in range(1, 256)}
by01 = collections.defaultdict(list); by0102 = collections.defaultdict(list); byall = collections.defaultdict(list)
for S, (m01, m02, m12) in P.items():
    by01[m01].append(S); by0102[(m01, m02)].append(S); byall[(m01, m02, m12)].append(S)
faces = [(0,1,2), (0,1,3), (0,2,3), (1,2,3)]
def inrec(S, x, f):
    t = 4*x[f[0]] + 2*x[f[1]] + x[f[2]]
    return S >> t & 1
X = list(itertools.product((0,1), repeat=4))
tot = 0; strong = 0
for S0 in range(1, 256):
    a01, a02, a12 = P[S0]
    for S1 in by01[a01]:
        b01, b02, b12 = P[S1]
        for S2 in by0102[(a02, b02)]:
            c12 = P[S2][2]
            for S3 in byall[(a12, b12, c12)]:
                tot += 1
                fam = (S0, S1, S2, S3)
                if not any(all(inrec(fam[i], x, faces[i]) for i in range(4)) for x in X):
                    strong += 1
print("families", tot, "no 0/1 joint", strong)
