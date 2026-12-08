# One-parameter cases (n = r = 1, d = 2): image a curve in the plane.
# Each case: grid over Theta (wider than V), V an interval of the parameter (already the straightening coordinate),
# binding function b, claim g, inner-product norm with matrix W on the statistic's values.
# kappa_g(t) = |g'(t)| / ||b'(t)||_W  (sup of |Dg v| over ||J v||_W <= 1 for n = 1).
# Reported per (record value z, U):
#   out   = number of admitted grid points outside V (containment Theta_U(y) in V holds on the grid iff out == 0)
#   nV    = number of admitted grid points in V
#   diam  = max g - min g over admitted points in V
#   rV    = diam / (2 U sup_V kappa_g)
#   rU    = diam / (2 U sup over admitted points in V of kappa_g)
import sys
import numpy as np

SEL = sys.argv[1] if len(sys.argv) > 1 else 'ABCD'
E = np.eye(2)


def wnorm(dx, dy, W):
    return np.sqrt(W[0, 0] * dx * dx + 2 * W[0, 1] * dx * dy + W[1, 1] * dy * dy)


class Case:
    def __init__(self, name, t, inV, b, db, g, dg, W=E, Wk=None):
        self.name, self.t, self.inV, self.W = name, t, inV, W
        self.bx, self.by = b(t)
        dbx, dby = db(t)
        self.g = g(t)
        Wk = W if Wk is None else Wk  # norm used for kappa (differs from W only in the mismatch case)
        self.kap = np.abs(dg(t)) / wnorm(dbx, dby, Wk)
        self.KV = self.kap[inV].max()
        self.h = t[1] - t[0]

    def run(self, z, U):
        a = wnorm(self.bx - z[0], self.by - z[1], self.W) <= U
        out = int(np.count_nonzero(a & ~self.inV))
        aV = a & self.inV
        nV = int(np.count_nonzero(aV))
        if nV == 0:
            return out, 0, np.nan, np.nan, np.nan
        gg = self.g[aV]
        d = gg.max() - gg.min()
        KU = self.kap[aV].max()
        rU = 0.0 if d < 1e-12 else (d / (2 * U * KU) if KU > 0 else np.inf)  # diam at rounding level gives ratio 0, not 0/0
        return out, nV, d, d / (2 * U * self.KV), rU

    def table(self, z, Us, label):
        print(f"\n## {self.name} | {label} | z = ({z[0]:.5f}, {z[1]:.5f}) | sup_V kappa = {self.KV:.5f} | h = {self.h:.1e}")
        print("U, out, nV, diam, rV, rU")
        for U in Us:
            out, nV, d, rV, rU = self.run(z, U)
            print(f"{U:.5f}, {out}, {nV}, {d:.6f}, {rV:.5f}, {rU:.5f}")

    def scan_normal(self, b, db, t0s, Us, label, noff=41):
        # records z = b(t0) + off * (Euclidean unit normal at t0), off in [-U, U] (noff values) and in [-U^2, U^2] (21 values)
        print(f"\n## {self.name} | {label} | records within U of the image at {len(t0s)} base points | sup_V kappa = {self.KV:.5f} | h = {self.h:.1e}")
        print("U, worst rV, at (t0, off), (worst rV - 1)/U^2, worst rU, at (t0, off)")
        for U in Us:
            bV, bU, wV, wU = 0.0, 0.0, None, None
            offs = np.concatenate([np.linspace(-U, U, noff), np.linspace(-U * U, U * U, 21)])
            for t0 in t0s:
                x0, y0 = b(np.array([t0]))
                dx, dy = db(np.array([t0]))
                nn = np.hypot(dx[0], dy[0])
                nx, ny = -dy[0] / nn, dx[0] / nn
                for off in offs:
                    out, nV, d, rV, rU = self.run((x0[0] + off * nx, y0[0] + off * ny), U)
                    if nV < 2:
                        continue
                    if rV > bV:
                        bV, wV = rV, (t0, off)
                    if rU > bU:
                        bU, wU = rU, (t0, off)
            fz = lambda q: "(none)" if q is None else f"({q[0]:.3f},{q[1]:+.5f})"
            print(f"{U:.5f}, {bV:.6f}, {fz(wV)}, {(bV-1)/U**2:+.4f}, {bU:.6f}, {fz(wU)}")

    def scan(self, zs, Us, label):
        # largest rV and rU over a list of record values, for each U
        print(f"\n## {self.name} | {label} | scan over {len(zs)} record values | sup_V kappa = {self.KV:.5f}")
        print("U, worst rV, at z, worst rU, at z, records with admitted models in V")
        for U in Us:
            bV, bU, zV, zU, cnt = 0.0, 0.0, None, None, 0
            for z in zs:
                out, nV, d, rV, rU = self.run(z, U)
                if nV < 2:
                    continue
                cnt += 1
                if rV > bV:
                    bV, zV = rV, z
                if rU > bU:
                    bU, zU = rU, z
            fz = lambda q: "(none)" if q is None else f"({q[0]:.4f},{q[1]:.4f})"
            print(f"{U:.5f}, {bV:.5f}, {fz(zV)}, {bU:.5f}, {fz(zU)}, {cnt}")


Us = [0.4, 0.2, 0.1, 0.05, 0.025, 0.0125]

# ---------------------------------------------------------------- A. parabola, kappa varying
if 'A' in SEL:
    N = 3_000_001
    t = np.linspace(-1.5, 1.5, N)
    inV = np.abs(t) < 1.0
    par = lambda t: (t, t * t)
    dpar = lambda t: (np.ones_like(t), 2 * t)
    gA = lambda t: np.sin(3 * t) + t
    dgA = lambda t: 3 * np.cos(3 * t) + 1
    A = Case("A parabola b=(t,t^2), g=sin3t+t", t, inV, par, dpar, gA, dgA)
    A.table((0.3, 0.09), Us, "record on the image")
    A.table((0.3, 0.09 + 0.02), Us, "record off the image by 0.02 (convex side)")
    A.table((0.0, 0.0), Us, "record on the image at the vertex")
    W = np.array([[0.3, 0.1], [0.1, 0.5]])
    AW = Case("A-W parabola, weighted norm W=[[0.3,0.1],[0.1,0.5]] for ball and kappa", t, inV, par, dpar, gA, dgA, W=W)
    AW.table((0.3, 0.09), Us, "record on the image")
    AM = Case("A-M parabola, ball in W, kappa in Euclidean norm (mismatch)", t, inV, par, dpar, gA, dgA, W=W, Wk=E)
    AM.table((0.3, 0.09), Us, "record on the image")
    tau = np.array([1.0, 0.6])
    print(f"predicted mismatch limit of rU at t=0.3: ||tau||_E/||tau||_W = {np.sqrt(tau@tau)/np.sqrt(tau@W@tau):.5f}")

    AM.table((0.0, 0.0), Us, "record on the image at the vertex")
    print(f"predicted mismatch limit at the vertex: 1/sqrt(W11) = {1/np.sqrt(W[0,0]):.5f}")
    tm = np.linspace(-1.5, 1.5, 600_001)
    inVm = np.abs(tm) < 1.0
    A2 = Case("A2 parabola, g=t (kappa largest at the vertex)", tm, inVm, par, dpar, lambda t: t, lambda t: np.ones_like(t))
    A2.scan_normal(par, dpar, [0.0, 0.1, 0.3, 0.6], [0.2, 0.1, 0.05, 0.025], "Euclidean")
    A3 = Case("A3 parabola, g=sin3t+t", tm, inVm, par, dpar, gA, dgA)
    A3.scan_normal(par, dpar, [-0.6, -0.3, 0.0, 0.1, 0.3, 0.6], [0.2, 0.1, 0.05, 0.025], "Euclidean")
    A4 = Case("A4 parabola, g=t, weighted norm W for ball and kappa", tm, inVm, par, dpar, lambda t: t, lambda t: np.ones_like(t), W=W)
    A4.scan_normal(par, dpar, [-0.1, 0.0, 0.1, 0.3, 0.6], [0.2, 0.1, 0.05, 0.025], "weighted")
    # g = arclength of the image in the norm in use: kappa_g = 1 everywhere, ratio = (intrinsic diameter of the admitted arc)/(2U)
    tf = np.linspace(-1.5, 1.5, 1_500_001)
    inVf = np.abs(tf) < 1.0

    def arclen(Wn):
        def sp_(t):
            dx, dy = dpar(t)
            return wnorm(dx, dy, Wn)
        def g_(t):
            v = sp_(t)
            return np.concatenate([[0.0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(t))])
        return g_, sp_

    gE, dgE = arclen(E)
    A5 = Case("A5 parabola, g = Euclidean arclength (kappa = 1)", tf, inVf, par, dpar, gE, dgE)
    A5.scan_normal(par, dpar, [0.0, 0.3, 0.6], [0.2, 0.1, 0.05, 0.025], "Euclidean; curvature radius at the vertex 0.5: predicted excess U^2/(6*0.25) = 0.667 U^2", noff=21)
    gW, dgW = arclen(W)
    A6 = Case("A6 parabola, g = arclength in the weighted norm (kappa = 1)", tf, inVf, par, dpar, gW, dgW, W=W)
    A6.scan_normal(par, dpar, [-0.1, 0.0, 0.3, 0.6], [0.2, 0.1, 0.05, 0.025], "weighted", noff=21)

    # scan of record values on a grid in the plane (coarser parameter grid to keep it cheap)
    ts = np.linspace(-1.5, 1.5, 200_001)
    As = Case("A parabola (coarser grid)", ts, np.abs(ts) < 1.0, par, dpar, gA, dgA)
    zs = [(x, y) for x in np.linspace(-0.9, 0.9, 25) for y in np.linspace(-0.2, 1.0, 17)]
    As.scan(zs, [0.2, 0.1, 0.05, 0.025], "Euclidean")


# ---------------------------------------------------------------- B. spiral: image returns near itself
if 'B' in SEL:
    c = 0.02
    tB = np.linspace(-0.5, 4 * np.pi + 0.5, 3_000_001)
    inVB = (tB > 0.0) & (tB < 4 * np.pi)
    sp = lambda t: ((1 + c * t) * np.cos(t), (1 + c * t) * np.sin(t))
    dsp = lambda t: (c * np.cos(t) - (1 + c * t) * np.sin(t), c * np.sin(t) + (1 + c * t) * np.cos(t))
    B = Case("B spiral r=1+0.02t on (0,4pi), g=t", tB, inVB, sp, dsp, lambda t: t, lambda t: np.ones_like(t))
    r1, r2 = 1 + c * np.pi, 1 + c * 3 * np.pi
    zmid = (-(r1 + r2) / 2, 0.0)
    print(f"\nspiral: radial spacing of the turns at angle pi = {r2-r1:.5f}; half = {(r2-r1)/2:.5f}")
    B.table(zmid, [0.2, 0.1, 0.07, 0.064, 0.0632, 0.063, 0.0629, 0.0628, 0.0627, 0.062, 0.05], "record midway between two turns")
    B.table((-r1, 0.0), [0.2, 0.13, 0.126, 0.12, 0.1, 0.05, 0.025, 0.0125], "record on the inner turn")
    tBs = np.linspace(-0.5, 4 * np.pi + 0.5, 300_001)
    Bs = Case("B spiral (coarser grid)", tBs, (tBs > 0) & (tBs < 4 * np.pi), sp, dsp, lambda t: t, lambda t: np.ones_like(t))
    zs = [(-rr, yy) for rr in np.linspace(r1 - 0.05, r2 + 0.05, 46) for yy in np.linspace(-0.05, 0.05, 5)]
    Bs.scan(zs, [0.1, 0.07, 0.064, 0.06, 0.05, 0.025, 0.0125], "records across the two turns near angle pi")

    Bs.scan_normal(sp, dsp, [np.pi, 3 * np.pi, 2 * np.pi, 1.0, 11.0], [0.06, 0.05, 0.025, 0.0125], "records within U of the image")


# ---------------------------------------------------------------- C. arc of the unit circle that nearly closes
if 'C' in SEL:
    for a in [0.05, 0.0]:
        lo, hi = a, 2 * np.pi - a
        if a > 0:
            tC = np.linspace(lo - a / 2, hi + a / 2, 3_000_001)  # Theta wider than V: closure of V inside Theta
        else:
            tC = np.linspace(lo, hi, 3_000_001)[1:-1]  # Theta = V = (0, 2pi): closure of V not in Theta
        inVC = (tC > lo) & (tC < hi)
        circ = lambda t: (np.cos(t), np.sin(t))
        dcirc = lambda t: (-np.sin(t), np.cos(t))
        C = Case(f"C arc of unit circle, V=({a},2pi-{a}), g=t", tC, inVC, circ, dcirc, lambda t: t, lambda t: np.ones_like(t))
        print(f"\narc: sin a = {np.sin(a):.5f}")
        C.table((np.cos(a), 0.0), [0.2, 0.1, 0.06, 0.051, 0.05, 0.0499, 0.04, 0.02, 0.01, 0.005], "record in the gap")
        if a > 0:
            C.table((np.cos(0.07), np.sin(0.07)), [0.2, 0.13, 0.11, 0.1, 0.05, 0.025, 0.0125, 0.00625], "record on the image, 0.02 inside one end of V")


# ---------------------------------------------------------------- D. W-shaped image, step-shaped claim
if 'D' in SEL:
    aW = 1.0
    tD = np.linspace(-2.0, 2.0, 3_000_001)
    inVD = np.abs(tD) < 1.6
    wc = lambda t: (t, (t * t - aW * aW) ** 2)
    dwc = lambda t: (np.ones_like(t), 4 * t * (t * t - aW * aW))


    def step(t):  # smooth step from 0 (t <= -0.5) to 1 (t >= 0.5)
        s = np.clip((t + 0.5), 0.0, 1.0)
        f = lambda x: np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)
        return f(s) / (f(s) + f(1 - s))


    def dstep(t):
        hh = 1e-6
        return (step(t + hh) - step(t - hh)) / (2 * hh)


    D = Case("D W-curve b=(t,(t^2-1)^2), g = smooth step on (-0.5,0.5)", tD, inVD, wc, dwc, step, dstep)
    sD = 1.2
    print(f"\nW-curve: record at (0,-{sD}); distance to the two minima = {np.hypot(aW, sD):.5f}; to the top of the bump = {sD+aW**4:.5f}")
    D.table((0.0, -sD), [2.3, 2.2, 1.9, 1.6, 1.57, 1.5621, 1.5], "record below the bump")
    D.table((1.0, 0.0), [0.4, 0.2, 0.1, 0.05, 0.025], "record on the image at a minimum")
    D.table((0.0, 1.0), [0.4, 0.2, 0.1, 0.05, 0.025], "record on the image at the top of the bump (claim steepest)")
    tDs = np.linspace(-2.0, 2.0, 200_001)
    Ds = Case("D W-curve (coarser grid)", tDs, np.abs(tDs) < 1.6, wc, dwc, step, dstep)
    zs = [(x, y) for x in np.linspace(-1.5, 1.5, 31) for y in np.linspace(-0.3, 1.3, 17)]
    Ds.scan(zs, [0.4, 0.2, 0.1, 0.05, 0.025], "records on a grid around the image")

    Ds.scan_normal(wc, dwc, [-1.0, -0.5, -0.25, 0.0, 0.25, 0.5, 1.0], [0.2, 0.1, 0.05, 0.025, 0.0125], "records within U of the image")

