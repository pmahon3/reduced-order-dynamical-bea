# Two parameters, rank of the binding function 1 (level sets are curves): r = 1 < n = 2.
# Grid over Theta, wider than V. b, g, J, Dg are computed from theta, not from the straightening coordinates.
# kappa_g(theta) = sup{|Dg v| : ||J v||_W <= 1}, from the eigen-decomposition of J^T W J:
#   kappa^2 = sum over eigenvalues lam_i > tol of (Dg q_i)^2 / lam_i ;  infinite if |Dg q_i| > tol2 for some lam_i <= tol.
# out  = admitted grid points outside V;  nV = admitted grid points in V
# diam = max g - min g over admitted points in V;  rV = diam/(2 U sup_V kappa);  rU = diam/(2 U sup over admitted in V)
import sys
import numpy as np

SEL = sys.argv[1] if len(sys.argv) > 1 else "12345"


def kappa(J, Dg, W):
    # J: (N, d, n), Dg: (N, n), W: (d, d)
    M = np.einsum("nki,kl,nlj->nij", J, W, J)
    lam, Q = np.linalg.eigh(M)
    proj = np.einsum("ni,nij->nj", Dg, Q)  # Dg q_j
    tol = 1e-10 * np.maximum(lam.max(axis=1, keepdims=True), 1e-300)
    pos = lam > tol
    k2 = np.sum(np.where(pos, proj ** 2 / np.where(pos, lam, 1.0), 0.0), axis=1)
    leak = np.max(np.where(pos, 0.0, np.abs(proj)), axis=1)  # size of Dg on ker J
    k = np.sqrt(k2)
    k[leak > 1e-9] = np.inf
    return k, leak


def brute_kappa(J, Dg, W, m=20001):
    # independent of the eigen-route: maximise |Dg v| / ||J v||_W over directions (n = 2), skipping directions with J v = 0
    a = np.linspace(0, np.pi, m, endpoint=False)
    v = np.stack([np.cos(a), np.sin(a)])
    Jv = J @ v
    nrm = np.sqrt(np.einsum("ki,kl,li->i", Jv, W, Jv))
    ok = nrm > 1e-6
    return np.max(np.abs(Dg @ v)[ok] / nrm[ok])


def report(name, th1, th2, inV, b, g, kap, W, zs_Us):
    KV = kap[inV].max()
    print(f"\n## {name} | sup_V kappa = {KV:.5f} | grid points in Theta = {th1.size}, in V = {int(inV.sum())}")
    for z, Us, label in zs_Us:
        print(f"# {label}, z = {np.round(z, 5)}")
        print("U, out, nV, diam, rV, rU")
        for U in Us:
            diff = b - np.asarray(z)[None, :]
            a = np.sqrt(np.einsum("nk,kl,nl->n", diff, W, diff)) <= U
            out = int(np.count_nonzero(a & ~inV))
            aV = a & inV
            nV = int(aV.sum())
            if nV == 0:
                print(f"{U:.5f}, {out}, 0, -, -, -")
                continue
            d = g[aV].max() - g[aV].min()
            KU = kap[aV].max()
            rV = d / (2 * U * KV)
            rU = 0.0 if d < 1e-12 else (d / (2 * U * KU) if KU > 0 else np.inf)
            print(f"{U:.5f}, {out}, {nV}, {d:.6f}, {rV:.5f}, {rU:.5f}")


Us = [0.4, 0.2, 0.1, 0.05, 0.025, 0.0125]
E2 = np.eye(2)

# ------------------------------------------------------------ 1. curved fibres, curved image
if "1" in SEL:
    # straightening coordinates (u, w) = (th1 + th2^2, th2); Theta = image of (-1.5,1.5)^2, V = image of (-1,1)^2
    u, w = np.meshgrid(np.linspace(-1.5, 1.5, 30001)[1:-1], np.linspace(-1.5, 1.5, 43)[1:-1], indexing="ij")
    th1, th2 = (u - w * w).ravel(), w.ravel()
    inV = (np.abs(th1 + th2 ** 2) < 1.0) & (np.abs(th2) < 1.0)
    rho = th1 + th2 ** 2
    b = np.stack([rho, rho ** 2], axis=1)  # b = c(rho), c(u) = (u, u^2): image a parabola in the plane
    Drho = np.stack([np.ones_like(th1), 2 * th2], axis=1)
    J = np.stack([Drho, 2 * rho[:, None] * Drho], axis=1)  # (N, 2, 2)
    g = np.sin(3 * rho) + rho  # in the identified algebra of rho
    Dg = (3 * np.cos(3 * rho) + 1)[:, None] * Drho
    for W, wl in [(E2, "Euclidean norm"), (np.array([[0.3, 0.1], [0.1, 0.5]]), "weighted norm W=[[0.3,0.1],[0.1,0.5]]")]:
        kap, leak = kappa(J, Dg, W)
        print(f"\nF1 {wl}: largest |Dg| on ker J over the grid = {leak.max():.2e}; kappa finite at every grid point: {bool(np.isfinite(kap).all())}")
        for i in [0, 123457, 654321, th1.size - 1]:
            print(f"  kappa check at theta=({th1[i]:.4f},{th2[i]:.4f}): eigen-route {kap[i]:.6f}, direction scan {brute_kappa(J[i], Dg[i], W):.6f}")
        report(f"F1 b=c(th1+th2^2), c(u)=(u,u^2), g=sin(3rho)+rho, {wl}", th1, th2, inV, b, g, kap, W,
               [((0.0, 0.0), Us, "record on the image at the vertex (kappa largest)"),
                ((0.3, 0.09), Us, "record on the image"),
                ((0.3, 0.11), Us, "record off the image by 0.02")])
    # g = Euclidean arclength of the image as a function of rho: kappa = 1
    s_of = lambda x: (2 * x * np.sqrt(1 + 4 * x * x) + np.arcsinh(2 * x)) / 4
    g2 = s_of(rho)
    Dg2 = np.sqrt(1 + 4 * rho * rho)[:, None] * Drho
    kap2, leak2 = kappa(J, Dg2, E2)
    print(f"\nF1 arclength claim: kappa min {kap2.min():.6f} max {kap2.max():.6f}")
    report("F1 g = arclength of the image, Euclidean norm", th1, th2, inV, b, g2, kap2, E2,
           [((0.0, U * U), [U], f"record inward by U^2 at the vertex, U={U}") for U in [0.2, 0.1, 0.05, 0.025]])

# ------------------------------------------------------------ 2. the remark after the lemma: b = th1, g = th2^2
if "2" in SEL:
    x, y = np.meshgrid(np.linspace(-1.5, 1.5, 1203)[1:-1], np.linspace(-1.5, 1.5, 1203)[1:-1], indexing="ij")
    th1, th2 = x.ravel(), y.ravel()
    inV = (np.abs(th1) < 1) & (np.abs(th2) < 1)
    b = th1[:, None]
    J = np.zeros((th1.size, 1, 2)); J[:, 0, 0] = 1.0
    g = th2 ** 2
    Dg = np.stack([np.zeros_like(th1), 2 * th2], axis=1)
    kap, leak = kappa(J, Dg, np.eye(1))
    i0 = np.argmin(th1 ** 2 + th2 ** 2)
    print(f"\nF2 b=th1, g=th2^2: kappa at theta=0: {kap[i0]:.3f}; share of grid points of V with kappa infinite: {np.mean(~np.isfinite(kap[inV])):.4f}")
    print("U, out, nV, diam of g over admitted points in V, 2*kappa(0)*U")
    for U in Us:
        a = np.abs(b[:, 0] - 0.0) <= U
        aV = a & inV
        print(f"{U:.5f}, {int((a & ~inV).sum())}, {int(aV.sum())}, {g[aV].max()-g[aV].min():.6f}, {2*kap[i0]*U:.6f}")

# ------------------------------------------------------------ 3. first-order bounds against the spread: b = th1 + th2^2, pi = th1
if "3" in SEL:
    u, w = np.meshgrid(np.linspace(-1.5, 1.5, 6003)[1:-1], np.linspace(-1.5, 1.5, 303)[1:-1], indexing="ij")
    th1, th2 = (u - w * w).ravel(), w.ravel()
    inV = (np.abs(th1 + th2 ** 2) < 1.0) & (np.abs(th2) < 1.0)
    b = (th1 + th2 ** 2)[:, None]
    J = np.stack([np.ones_like(th1), 2 * th2], axis=1)[:, None, :]
    g = th1
    Dg = np.stack([np.ones_like(th1), np.zeros_like(th1)], axis=1)
    kap, leak = kappa(J, Dg, np.eye(1))
    # kappa at theta = 0 exactly: J = (1, 0), Dg = (1, 0) -> 1
    print("\nF3 b=th1+th2^2, pi=th1, record value 0, theta=0: kappa(theta)=1 by hand; "
          f"share of grid points of V with kappa infinite: {np.mean(~np.isfinite(kap[inV])):.4f}")
    print("U, out, max|pi(th')-pi(0)| over admitted th' in V, same/(2U), same over admitted th' with |th'|<0.1, that/(2U)")
    for U in [0.1, 0.05, 0.025, 0.0125, 0.00625]:
        a = np.abs(b[:, 0]) <= U
        aV = a & inV
        near = aV & (np.hypot(th1, th2) < 0.1)
        m1 = np.abs(g[aV]).max()
        m2 = np.abs(g[near]).max()
        print(f"{U:.5f}, {int((a & ~inV).sum())}, {m1:.5f}, {m1/(2*U):.3f}, {m2:.5f}, {m2/(2*U):.3f}")

# ------------------------------------------------------------ 4. level sets with several components: b = (cos th1, sin th1), g = th1
if "4" in SEL:
    x, y = np.meshgrid(np.linspace(-8.0, 8.0, 160003)[1:-1], np.linspace(-1.5, 1.5, 13)[1:-1], indexing="ij")
    th1, th2 = x.ravel(), y.ravel()
    inV = (np.abs(th1) < 1) & (np.abs(th2) < 1)
    b = np.stack([np.cos(th1), np.sin(th1)], axis=1)
    J = np.zeros((th1.size, 2, 2)); J[:, 0, 0] = -np.sin(th1); J[:, 1, 0] = np.cos(th1)
    g = th1
    Dg = np.stack([np.ones_like(th1), np.zeros_like(th1)], axis=1)
    kap, leak = kappa(J, Dg, E2)
    print(f"\nF4 b=(cos th1, sin th1) on |th1|<8, g=th1: kappa min {kap.min():.4f} max {kap.max():.4f}; |Dg| on ker J max {leak.max():.1e}")
    print("U, out, nV, diam over all admitted points of Theta, diam over admitted points in V, rV")
    for U in Us:
        diff = b - np.array([1.0, 0.0])[None, :]
        a = np.hypot(diff[:, 0], diff[:, 1]) <= U
        aV = a & inV
        dall = g[a].max() - g[a].min()
        dV = g[aV].max() - g[aV].min()
        print(f"{U:.5f}, {int((a & ~inV).sum())}, {int(aV.sum())}, {dall:.5f}, {dV:.6f}, {dV/(2*U*kap[inV].max()):.5f}")

# ------------------------------------------------------------ 5. a neighbourhood that is not a cube: C-shaped
if "5" in SEL:
    x, y = np.meshgrid(np.linspace(-1.5, 1.5, 6003)[1:-1], np.linspace(-1.5, 1.5, 303)[1:-1], indexing="ij")
    th1, th2 = x.ravel(), y.ravel()
    cube = (np.abs(th1) < 1) & (np.abs(th2) < 1)
    slot = (th1 >= -0.5) & (np.abs(th2) <= 0.3)
    inV = cube & ~slot  # open, connected, not convex; contains theta = (-0.75, 0)
    kfun = lambda s: np.where(s > -0.5, np.exp(-1.0 / np.maximum(s + 0.5, 1e-300)), 0.0)
    dk = lambda s: np.where(s > -0.5, np.exp(-1.0 / np.maximum(s + 0.5, 1e-300)) / np.maximum(s + 0.5, 1e-300) ** 2, 0.0)
    upper = th2 > 0
    g = np.where(upper, kfun(th1), 0.0)  # smooth on V; d g / d th2 = 0 on V
    b = th1[:, None]
    J = np.zeros((th1.size, 1, 2)); J[:, 0, 0] = 1.0
    Dg = np.stack([np.where(upper, dk(th1), 0.0), np.zeros_like(th1)], axis=1)
    kap, leak = kappa(J, Dg, np.eye(1))
    KV = kap[inV].max()
    print(f"\nF5 C-shaped V, b=th1: |Dg| on ker J max over V {leak[inV].max():.1e}; sup_V kappa = {KV:.5f}")
    print("U, nV, diam of g over admitted points in V, rV   (record value 0.5)")
    for U in [0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625]:
        aV = (np.abs(b[:, 0] - 0.5) <= U) & inV
        d = g[aV].max() - g[aV].min()
        print(f"{U:.5f}, {int(aV.sum())}, {d:.6f}, {d/(2*U*KV):.4f}")
