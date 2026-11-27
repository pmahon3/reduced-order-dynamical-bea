"""Second tower batch: evaluate the criteria registered in notes/estimator_plan.md ("Second tower batch").
Written before any F60h, F120h, G30 or G60 row existed. Usage:
  python3 estimator_analyse2.py estimator_cells.json results.jsonl"""
import json, math, sys, collections
import numpy as np

cells = {c["id"]: c for c in json.load(open(sys.argv[1]))}
rows = collections.defaultdict(list)
for line in open(sys.argv[2]):
    try:
        r = json.loads(line)
    except Exception:
        continue
    rows[r["id"]].append(r)
U0 = 0.25


def col(cid, d, k=2):
    return np.array([r["est"][d]["theta"][k] for r in rows[cid] if d in r["est"]])


def stat(cid, d):
    u = col(cid, d); e = col(cid, d, 3)
    return dict(n=len(u), mean=u.mean(), sd=u.std(ddof=1), med=float(np.median(u)), se=u.std(ddof=1) / math.sqrt(len(u)),
                at_bound=float(np.mean(e < 2e-5)), eta_ratio=float(np.median(e) * cells[cid]["gamma"]),
                gmax=max(r["est"][d]["gmax"] for r in rows[cid] if d in r["est"]))


def verdict(ok):
    return "PASS" if ok else "FAIL"


print("replicates:", {k: len(v) for k, v in rows.items() if k in ("F60h", "F120h", "G30", "G60", "F30", "F60", "F120")})

print("\n== time step (registered: within 2.5 se at Delta 0.2 and 0.5)")
diffs = {}
for a, b in (("F60", "F60d"), ("F60", "F60h"), ("F120", "F120d")):
    if a in rows and b in rows and len(rows[b]) >= 2:
        for d in ("0.1", "0.2", "0.5", "1.0"):
            A, B = stat(a, d), stat(b, d); se = math.hypot(A["se"], B["se"]); df = B["mean"] - A["mean"]
            diffs[(b, d)] = (df, se)
            tag = (" -> " + verdict(abs(df) < 2.5 * se)) if (d in ("0.2", "0.5") and b.endswith("d")) else ""
            print("  %s against %s, Delta %s: mean u %.4f against %.4f; difference %+.4f = %+.2f se = %+.1f%% of u%s"
                  % (b, a, d, B["mean"], A["mean"], df, df / se, 100 * df / U0, tag))

for g in ("F60", "F120"):
    for d in ("0.2", "0.5"):
        if (g + "d", d) in diffs:
            df, se = diffs[(g + "d", d)]
            line = "  %s Delta %s: step error of the default cell if second order, e = (doubled - default)/3 = %+.1f%% of u (se %.1f%%)" % (g, d, 100 * df / 3 / U0, 100 * se / 3 / U0)
            if (g + "h", d) in diffs:
                dh, sh = diffs[(g + "h", d)]
                line += "; order ratio (doubled - default)/(default - halved) = %s" % (("%.1f" % (df / (-dh))) if abs(dh) > sh else "not resolved (halved difference within one se)")
            print(line)
print("\n== replication (registered: within 2.5 se at Delta 0.2 and 0.5)")
for a, b in (("F30", "G30"), ("F60", "G60")):
    if a in rows and b in rows and len(rows[b]) >= 2:
        for d in ("0.2", "0.5"):
            A, B = stat(a, d), stat(b, d); se = math.hypot(A["se"], B["se"]); df = B["mean"] - A["mean"]
            print("  %s against %s, Delta %s: mean u %.4f against %.4f; difference %+.2f se -> %s" % (b, a, d, B["mean"], A["mean"], df / se, verdict(abs(df) < 2.5 * se)))

print("\n== map of bias and spread against the sampling interval")
cross = {}; level = {}
for cid in ("G30", "G60"):
    if cid not in rows or len(rows[cid]) < 2:
        continue
    ds = [str(d) for d in cells[cid]["deltas"]]; T = cells[cid]["T"]; bm = {}; mse = {}
    print("  %s (gamma %g, T %.3g, R %d)" % (cid, cells[cid]["gamma"], T, len(rows[cid])))
    print("   Delta   at bound   median u   bias of median   mean bias (se)     sd(u)    rmse/u   eta-hat/eta   gmax")
    for d in ds:
        S = stat(cid, d); bm[d] = S["med"] / U0 - 1.0
        mse[d] = math.sqrt((S["med"] - U0) ** 2 + S["sd"] ** 2) / U0
        print("   %s     %.2f       %.4f     %+.3f           %+.3f (%.3f)     %.4f   %.3f    %.3f         %.1e%s" % (
            d, S["at_bound"], S["med"], bm[d], S["mean"] / U0 - 1.0, S["se"] / U0, S["sd"], mse[d], S["eta_ratio"], S["gmax"],
            "  [bound-driven]" if S["at_bound"] > 0 else ""))
    seq = [bm[d] for d in ("0.2", "0.3", "0.4", "0.5", "0.6")]
    p1 = all(seq[i] > seq[i + 1] for i in range(4))
    grid = ["0.2", "0.3", "0.4", "0.5", "0.6", "0.8", "1.0"]
    sc = [(grid[i], grid[i + 1]) for i in range(len(grid) - 1) if bm[grid[i]] > 0 >= bm[grid[i + 1]]]
    cross[cid] = sc
    lv = [(float(grid[i]), float(grid[i + 1]), bm[grid[i]], bm[grid[i + 1]]) for i in range(len(grid) - 1) if bm[grid[i]] > 0.10 >= bm[grid[i + 1]]]
    level[cid] = (lv[0][0] + (lv[0][2] - 0.10) / (lv[0][2] - lv[0][3]) * (lv[0][1] - lv[0][0])) if len(lv) == 1 else None
    print("   interval at which the bias of the median falls through +10%% of u: %s" % (("%.3f" % level[cid]) if level[cid] else "no single crossing on the grid: %s" % lv))
    p2 = len(sc) == 1 and sc[0] in (("0.3", "0.4"), ("0.4", "0.5"), ("0.5", "0.6"))
    best = min((d for d in ds if stat(cid, d)["at_bound"] == 0), key=lambda d: mse[d])
    print("   P1 bias of the median falls monotonically over 0.2 ... 0.6 ->", verdict(p1))
    print("   P2 one sign change, between 0.3 and 0.6: sign changes at %s ->" % sc, verdict(p2))
    print("   P4 interval of least root-mean-square error: %s -> %s" % (best, verdict(best in ("0.4", "0.5", "0.6"))))
if "G30" in level and "G60" in level:
    if level["G30"] and level["G60"]:
        rho = level["G60"] / level["G30"]
        print("\n  P3 as re-registered (which scale): ratio of the +10%% crossings, gamma 60 over gamma 30 = %.2f (fast scale alone 0.5, slow scale alone 1) -> %s" % (rho, verdict(rho > 0.65)))
    else:
        print("\n  P3 as re-registered: NO VERDICT, a +10% crossing was not found exactly once on the grid for both gamma")
    print("  zero crossings (descriptive only): gamma 30 %s, gamma 60 %s" % (cross.get("G30"), cross.get("G60")))
