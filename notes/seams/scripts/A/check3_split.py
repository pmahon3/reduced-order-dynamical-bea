"""Check 3a (seam A): the split max(Ds, Dd) <= diam <= Ds + Dd on the admitted set, and its limits.
Membership from the definition ||F(theta) - y|| <= U on a (theta1, theta2) grid, looped over theta1."""
import numpy as np, sys

eps = 0.1
UoE_list = [3, 1, 0.3, 0.1, 0.03, 0.01]
H = {
    "lin": (lambda k: k, 1.0),
    "tanh": (np.tanh, 8.0),
    "sin": (np.sin, 8.0),
}
cases = [  # record, h, k*
    ("scalar", "lin", 0.3), ("scalar", "tanh", 0.0),
    ("two", "lin", 0.3), ("two", "tanh", 0.0), ("two", "tanh", 1.5), ("two", "sin", 0.5), ("two", "sin", np.pi/2),
]
which = sys.argv[1] if len(sys.argv) > 1 else "all"
if which == "scalar":
    cases = [c for c in cases if c[0] == "scalar"]
elif which == "two":
    cases = [c for c in cases if c[0] == "two"]

def resid2(rec, t1, eh, y):
    if rec == "scalar":
        return (t1 + eh - y[0])**2
    return (t1 - y[0])**2 + (t1 + eh - y[1])**2

def phi_pre(rec, c, y, R):          # c in phi'^*(B_R(y)) ?
    if rec == "scalar":
        return np.abs(c - y[0]) <= R
    return (c - y[0])**2 + (c - y[1])**2 <= R*R

for rec, hn, ks in cases:
    h, W = H[hn]
    gnames = ["th2", "th1+th2"] + (["sin th2"] if hn == "sin" else [])
    for UoE in UoE_list:
        U = UoE*eps
        dk = min(1e-3, UoE/400) if hn == "lin" else min(1e-3, UoE/100)
        k = np.linspace(-W, W, int(round(2*W/dk))+1)
        eh = eps*h(k)
        estar = eps*h(np.array([ks]))[0]
        y = np.array([0.0 + estar]) if rec == "scalar" else np.array([0.0, estar])
        R1 = U + 2*eps*1.0 if rec == "scalar" else U   # theta1 range that can be admitted (|h|<=1 on window)
        N1 = 801
        t1grid = np.linspace(y[0]-R1, y[0]+R1, N1)
        res = {g: dict(smax=0.0, mids=[], gmin=np.inf, gmax=-np.inf) for g in gnames}
        any_kept_edge_t1 = False
        for i, t1 in enumerate(t1grid):
            kept = resid2(rec, t1, eh, y) <= U*U      # the definition
            if not kept.any():
                continue
            if i in (0, N1-1):
                any_kept_edge_t1 = True
            kk = k[kept]
            for g in gnames:
                if g == "th2":
                    gv = kk
                elif g == "th1+th2":
                    gv = t1 + kk
                else:
                    gv = np.sin(kk)
                lo, hi = gv.min(), gv.max()
                r = res[g]
                r["smax"] = max(r["smax"], hi-lo)
                r["mids"].append(0.5*(lo+hi))
                r["gmin"] = min(r["gmin"], lo); r["gmax"] = max(r["gmax"], hi)
        # (F4) bound with g' = fibre midpoint over the window, delta = half the fibre spread over the window
        cgrid = np.linspace(y[0]-(U+eps)*1.5, y[0]+(U+eps)*1.5, 20001)
        cin = cgrid[phi_pre(rec, cgrid, y, U+eps)]
        for g in gnames:
            r = res[g]
            Ds = r["smax"]; Dd = max(r["mids"]) - min(r["mids"]); diam = r["gmax"] - r["gmin"]
            if g == "th2":
                f4 = 0.0 + 2*W                         # g'=0, delta=W
            elif g == "th1+th2":
                f4 = (cin.max()-cin.min()) + 2*W        # g'(c)=c, delta=W
            else:
                f4 = 0.0 + 2*1.0                       # sin over a window of length > 2pi: g'=0, delta=1
            lowok = max(Ds, Dd) <= diam + 1e-9
            upok = diam <= Ds + Dd + 1e-9
            print(f"{rec:6s} {hn:4s} k*={ks:5.3f} U/eps={UoE:5.2f} g={g:8s} diam={diam:9.5f} Dslice={Ds:9.5f} Ddrift={Dd:9.5f} "
                  f"pyth=(Ds^2+Dd^2)/diam^2={(Ds**2+Dd**2)/diam**2 if diam>0 else float('nan'):7.4f} "
                  f"F4={f4:8.4f} low={lowok} up={upok} t1edge={any_kept_edge_t1}")
