# Two parameters, rank 2 (level sets are points): r = n = 2.
#  S1: image a piece of the unit sphere in R^3 (r = 2 < d = 3). Theta = (pi/2-0.9, pi/2+0.9) x (-0.9, 0.9),
#      V = (pi/2-0.6, pi/2+0.6) x (-0.6, 0.6). b = (sin t1 cos t2, sin t1 sin t2, cos t1).
#  S3: image an annular sector in the plane that nearly closes (r = n = d = 2).
# Two-level grid: a grid over all of Theta finds every admitted point (containment, far components);
# a second grid of the same size over the bounding box of the admitted points in V, enlarged by 25%, gives the diameter.
# kappa_g = sqrt(Dg M^-1 Dg^T), M = J^T W J (2x2, explicit inverse). For the vector claim g = identity (Euclidean norm on
# its values) kappa = 1/sqrt(smallest eigenvalue of M).
import sys
import functools
import numpy as np

print = functools.partial(print, flush=True)

SEL = sys.argv[1] if len(sys.argv) > 1 else "13"
NG = 801


def grid(lo1, hi1, lo2, hi2, n=NG, n2=None):
    n2 = n if n2 is None else n2
    a, b = np.meshgrid(np.linspace(lo1, hi1, n + 2)[1:-1], np.linspace(lo2, hi2, n2 + 2)[1:-1], indexing="ij")
    return a.ravel(), b.ravel()


def wdist(b, z, W):
    diff = b - np.asarray(z)[None, :]
    return np.sqrt(np.einsum("nk,kl,nl->n", diff, W, diff))


def Mmat(J, W):
    M = np.einsum("nki,kl,nlj->nij", J, W, J)
    return M[:, 0, 0], M[:, 0, 1], M[:, 1, 1]


def kap_scalar(J, Dg, W):
    m11, m12, m22 = Mmat(J, W)
    det = m11 * m22 - m12 ** 2
    return np.sqrt((Dg[:, 0] ** 2 * m22 - 2 * Dg[:, 0] * Dg[:, 1] * m12 + Dg[:, 1] ** 2 * m11) / det)


def kap_identity(J, W):
    m11, m12, m22 = Mmat(J, W)
    lmin = (m11 + m22) / 2 - np.sqrt(((m11 - m22) / 2) ** 2 + m12 ** 2)
    return 1 / np.sqrt(lmin)


def brute(Jp, Dgp, W, m=20001):
    a = np.linspace(0, np.pi, m, endpoint=False)
    v = np.stack([np.cos(a), np.sin(a)])
    Jv = Jp @ v
    return np.max(np.linalg.norm(np.atleast_2d(Dgp @ v), axis=0) / np.sqrt(np.einsum("ki,kl,li->i", Jv, W, Jv)))


def diam2(P):
    # diameter of a planar point set: farthest pair among the points extreme in 720 directions (8 directions at a time)
    a = np.linspace(0, np.pi, 720, endpoint=False)
    idx = []
    for k in range(0, 720, 8):
        proj = P @ np.stack([np.cos(a[k:k + 8]), np.sin(a[k:k + 8])])
        idx.append(proj.argmax(axis=0)); idx.append(proj.argmin(axis=0))
    H = P[np.unique(np.concatenate(idx))]
    D = np.linalg.norm(H[:, None, :] - H[None, :, :], axis=2)
    return D.max()


# ------------------------------------------------------------------ S1 sphere
def sphere(t1, t2):
    b = np.stack([np.sin(t1) * np.cos(t2), np.sin(t1) * np.sin(t2), np.cos(t1)], axis=1)
    J = np.zeros((t1.size, 3, 2))
    J[:, 0, 0] = np.cos(t1) * np.cos(t2); J[:, 0, 1] = -np.sin(t1) * np.sin(t2)
    J[:, 1, 0] = np.cos(t1) * np.sin(t2); J[:, 1, 1] = np.sin(t1) * np.cos(t2)
    J[:, 2, 0] = -np.sin(t1)
    return b, J


claims = {
    "g=t1 (colatitude; kappa=1 in the Euclidean norm)": (lambda t1, t2: t1, lambda t1, t2: np.stack([np.ones_like(t1), np.zeros_like(t1)], axis=1)),
    "g=sin(3 t1)*cos(2 t2)+t2^2": (lambda t1, t2: np.sin(3 * t1) * np.cos(2 * t2) + t2 ** 2,
                                   lambda t1, t2: np.stack([3 * np.cos(3 * t1) * np.cos(2 * t2), -2 * np.sin(3 * t1) * np.sin(2 * t2) + 2 * t2], axis=1)),
    "g=identity (values in R^2)": None,
}

if "1" in SEL:
    c1, hw, hv = np.pi / 2, 0.9, 0.6
    T1, T2 = grid(c1 - hw, c1 + hw, -hw, hw)
    inVg = (np.abs(T1 - c1) < hv) & (np.abs(T2) < hv)
    bG, JG = sphere(T1, T2)
    hG = 2 * hw / (NG + 1)
    Ws = [(np.eye(3), "Euclidean"), (np.array([[1.0, 0.3, 0.0], [0.3, 0.5, 0.2], [0.0, 0.2, 2.0]]), "weighted W=[[1,.3,0],[.3,.5,.2],[0,.2,2]]")]
    Ws = [w for w in Ws if w[1][0].upper() in SEL]  # 'E' and/or 'W' in the argument
    for W, wl in Ws:
        for ci, (cname, cl) in enumerate(claims.items()):
            if "abc"[ci] not in SEL:
                continue
            if cl is None:
                kG = kap_identity(JG, W)
            else:
                kG = kap_scalar(JG, cl[1](T1, T2), W)
            KV = kG[inVg].max()
            i = T1.size // 2 + 12345
            bk = brute(JG[i], np.eye(2) if cl is None else cl[1](T1[i:i + 1], T2[i:i + 1])[0], W)
            print(f"\n## S1 sphere, {wl}, {cname} | sup_V kappa = {KV:.5f} | global spacing {hG:.1e} | kappa check at one point: formula {kG[i]:.6f}, direction scan {bk:.6f}")
            recs = [((1.0, 0.0, 0.0), "record on the image at (pi/2, 0)"),
                    ((np.sin(c1 + 0.3) * np.cos(0.4), np.sin(c1 + 0.3) * np.sin(0.4), np.cos(c1 + 0.3)), "record on the image at (pi/2+0.3, 0.4)")]
            for z0, label in recs:
                print(f"# {label}; third column: record moved towards the centre of the sphere by U^2/2")
                print("U, out, nV(global), diam, rV, rU, | inward: diam, rV")
                for U in [0.4, 0.2, 0.1, 0.05, 0.025]:
                    row = []
                    for shrink in [1.0, 1.0 - U * U / 2]:
                        z = tuple(shrink * np.array(z0))
                        a = wdist(bG, z, W) <= U
                        out = int((a & ~inVg).sum())
                        aV = a & inVg
                        nV = int(aV.sum())
                        if nV == 0:
                            row.append((out, 0, np.nan, np.nan, np.nan)); continue
                        lo1, hi1, lo2, hi2 = T1[aV].min(), T1[aV].max(), T2[aV].min(), T2[aV].max()
                        m1, m2 = 0.125 * (hi1 - lo1) + 2 * hG, 0.125 * (hi2 - lo2) + 2 * hG
                        if ci == 0:  # claim depends on t1 only: fine in t1, coarse in t2
                            F1, F2 = grid(lo1 - m1, hi1 + m1, lo2 - m2, hi2 + m2, n=6401, n2=101)
                        else:
                            F1, F2 = grid(lo1 - m1, hi1 + m1, lo2 - m2, hi2 + m2)
                        inVf = (np.abs(F1 - c1) < hv) & (np.abs(F2) < hv)
                        bF, JF = sphere(F1, F2)
                        af = (wdist(bF, z, W) <= U) & inVf
                        if cl is None:
                            d = diam2(np.stack([F1[af], F2[af]], axis=1)); kF = kap_identity(JF[af], W)
                        else:
                            gg = cl[0](F1[af], F2[af]); d = gg.max() - gg.min(); kF = kap_scalar(JF[af], cl[1](F1[af], F2[af]), W)
                        row.append((out, nV, d, d / (2 * U * KV), d / (2 * U * kF.max())))
                    r0, r1 = row
                    print(f"{U:.5f}, {r0[0]}, {r0[1]}, {r0[2]:.6f}, {r0[3]:.5f}, {r0[4]:.5f}, | {r1[2]:.6f}, {r1[3]:.5f}")

# ------------------------------------------------------------------ S3 annular sector that nearly closes
if "3" in SEL:
    T1, T2 = grid(0.4, 1.1, 0.05, 2 * np.pi - 0.05, n=1601)
    inV = (T1 > 0.5) & (T1 < 1.0) & (T2 > 0.1) & (T2 < 2 * np.pi - 0.1)
    b = np.stack([T1 * np.cos(T2), T1 * np.sin(T2)], axis=1)
    # g = t2 (angle): Dg = (0,1), J^T J = diag(1, t1^2): kappa = 1/t1
    g = T2
    kap = 1 / T1
    KV = kap[inV].max()
    print(f"\n## S3 annular sector b=(t1 cos t2, t1 sin t2), V=(0.5,1)x(0.1,2pi-0.1), Theta=(0.4,1.1)x(0.05,2pi-0.05), g=t2 | sup_V kappa = {KV:.4f}")
    for z, label in [((0.75, 0.0), "record in the gap"), ((0.75 * np.cos(0.2), 0.75 * np.sin(0.2)), "record on the image, 0.1 rad inside one edge of V")]:
        print(f"# {label}")
        print("U, out, nV, diam, rV, rU")
        for U in [0.4, 0.2, 0.16, 0.14, 0.1, 0.08, 0.074, 0.05, 0.025, 0.0125]:
            a = np.hypot(b[:, 0] - z[0], b[:, 1] - z[1]) <= U
            out = int((a & ~inV).sum())
            aV = a & inV
            if aV.sum() == 0:
                print(f"{U:.5f}, {out}, 0, -, -, -"); continue
            d = g[aV].max() - g[aV].min()
            print(f"{U:.5f}, {out}, {int(aV.sum())}, {d:.5f}, {d/(2*U*KV):.4f}, {d/(2*U*kap[aV].max()):.4f}")
