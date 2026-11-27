"""Evaluate the criteria registered in notes/estimator_plan.md against results.jsonl. Written before the full-system
cells were run. Usage: python3 estimator_analyse.py estimator_cells.json results.jsonl"""
import json, math, sys
import numpy as np
import importlib.util, os
spec = importlib.util.spec_from_file_location("er", os.path.join(os.path.dirname(os.path.abspath(__file__)), "estimator_run.py"))
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)

cells = {c["id"]: c for c in json.load(open(sys.argv[1]))}
rows = {}
for line in open(sys.argv[2]):
    try:
        r = json.loads(line)
    except Exception:
        continue
    rows.setdefault(r["id"], []).append(r)
S = {cid: er.summarise(rs, cells[cid]) for cid, rs in rows.items() if cid in cells and len(rs) > 2}
U0 = er.TRUE["u"]; P0 = er.TRUE["p"]; SG = er.TRUE["sigma"]


def verdict(ok):
    return "PASS" if ok else "FAIL"


def prior_bias(gamma, Delta):
    z = gamma * Delta
    R = 1 - (1 - math.exp(-z)) / z
    L2 = (1 + 2 * P0 * 1.1 / gamma) ** 2
    return R * L2 - 1 - 2 * (1 - R) * P0 * SG ** 2 / U0


print("cells present:", {k: len(v) for k, v in rows.items()})
for cid in ("V_chain", "V_fine", "V_fine2"):
    if cid not in S:
        continue
    print("\n== %s (known answer)%s" % (cid, " [superseded by V_fine2: recorded failure of the single-grid estimator]" if cid == "V_fine" else ""))
    for d, o in S[cid].items():
        u, e = o["u"], o["eta"]
        ok = 0.8 <= u["sd_ratio"] <= 1.2 and abs(u["bias_in_se"]) < 3
        line = "  Delta %s: u sd/pred %.3f, bias %.2f se | eta sd/pred %.3f, bias %.2f se | gmax max %.1e" % (
            d, u["sd_ratio"], u["bias_in_se"], e["sd_ratio"], e["bias_in_se"], o["gmax_max"])
        if cid == "V_chain":
            ok = ok and 0.8 <= e["sd_ratio"] <= 1.2 and abs(e["bias_in_se"]) < 3 and o["gmax_max"] < 0.02
            if "displaced_start_max_difference_in_pred_sd" in o:
                ok = ok and o["displaced_start_max_difference_in_pred_sd"] < 0.05
                line += " | displaced start max diff %.3f sd" % o["displaced_start_max_difference_in_pred_sd"]
        print(line, "->", verdict(ok))

reg = [c for c in ("F15", "F30", "F60", "F120") if c in S]
if reg:
    print("\n== (K) spread against the exact bound, and scaling [close to forced]")
    for cid in reg:
        for d, o in S[cid].items():
            if float(d) >= 0.2:
                print("  %s Delta %s: sd(u)/pred %.3f (R=%d) -> %s" % (cid, d, o["u"]["sd_ratio"], o["R"], verdict(0.75 <= o["u"]["sd_ratio"] <= 1.3)))
    print("  convergence of the fits (largest final gradient in predicted sd units; largest gap between the two starts):")
    for cid in reg + [c for c in ("F30h",) if c in S]:
        print("   ", cid, "; ".join("Delta %s: gmax %.1e%s, mean evaluations %.0f" % (
            d, o["gmax_max"], (", starts differ by %.3f sd" % o["displaced_start_max_difference_in_pred_sd"]) if "displaced_start_max_difference_in_pred_sd" in o else "",
            o["nev_mean"]) for d, o in S[cid].items()))
    if len(reg) >= 3:
        g = np.log([cells[c]["gamma"] for c in reg])
        y = np.log([S[c]["0.2"]["u"]["sd"] * math.sqrt(cells[c]["T"]) for c in reg])
        yp = np.log([S[c]["0.2"]["u"]["sd_pred"] * math.sqrt(cells[c]["T"]) for c in reg])
        sl = np.polyfit(g, y, 1)[0]; slp = np.polyfit(g, yp, 1)[0]
        print("  log-log slope of sd(u) sqrt(T) against gamma at Delta 0.2: measured %.3f, table %.3f -> %s" % (sl, slp, verdict(abs(sl - slp) < 0.12)))

    print("\n== (B) bias against spread [not forced]")
    print("  relative bias of u-hat (measured | hand prior +- slack | in units of its own sd), per cell and Delta")
    inside = 0; total = 0; b1_ok = True; b2_neg = True; b2_mag = []; b2_big = True; b3_ok = True
    for cid in reg:
        gam = cells[cid]["gamma"]; slack = 3.0 / gam; seq = []
        for d in ("0.1", "0.2", "0.5", "1.0"):
            if d not in S[cid]:
                continue
            o = S[cid][d]["u"]; pb = prior_bias(gam, float(d)); se = o["sd"] / math.sqrt(S[cid][d]["R"]) / U0
            hit = abs(o["bias_rel"] - pb) <= slack
            if d != "1.0":
                total += 1; inside += hit; seq.append(o["bias_rel"])
            print("  %-5s Delta %s: %+.3f (se %.3f) | prior %+.3f +- %.3f %s | %+.2f sd" % (cid, d, o["bias_rel"], se, pb, slack, "in " if hit else "OUT", o["bias_in_sd"]))
        b1_ok = b1_ok and all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))
        o2 = S[cid]["0.2"]["u"]; b2_neg = b2_neg and o2["bias_rel"] < 0; b2_mag.append(abs(o2["bias_rel"]))
        if cid in ("F15", "F30", "F60"):
            b2_big = b2_big and abs(o2["bias_in_sd"]) > 1
        if gam >= 30 and "0.5" in S[cid]:
            b3_ok = b3_ok and abs(S[cid]["0.5"]["u"]["bias_rel"]) < 0.1
    print("  B1 bias rises with Delta over 0.1, 0.2, 0.5 at each gamma ->", verdict(b1_ok))
    print("  -- added before reading (see plan): share with eta-hat at its bound, median of u-hat, relative bias of the median")
    med_inside = 0; med_total = 0; med_b1 = True
    for cid in reg:
        gam = cells[cid]["gamma"]; slack = 3.0 / gam; seq = []
        for d in ("0.1", "0.2", "0.5", "1.0"):
            if d not in rows[cid][0]["est"]:
                continue
            th = np.array([r["est"][d]["theta"] for r in rows[cid]])
            atb = float(np.mean(th[:, 3] < 2e-5)); med = float(np.median(th[:, 2])); mb = med / U0 - 1.0
            iqr = np.quantile(th[:, 2], [0.25, 0.75]); pb = prior_bias(gam, float(d))
            if d != "1.0":
                med_total += 1; med_inside += abs(mb - pb) <= slack; seq.append(mb)
            print("  %-5s Delta %s: at bound %.2f | median u %.4f (IQR %.4f to %.4f) | bias of median %+.3f | prior %+.3f%s" % (
                cid, d, atb, med, iqr[0], iqr[1], mb, pb, "  [BOUND-DRIVEN: mean and spread not interpreted]" if atb > 0 else ""))
        med_b1 = med_b1 and all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))
    print("  B1 on medians ->", verdict(med_b1), "| B4 on medians: %d of %d inside prior +- slack" % (med_inside, med_total))
    print("  B2 at Delta 0.2: negative everywhere %s; magnitude falls with gamma %s; exceeds one sd in F15, F30, F60 %s ->" % (
        b2_neg, all(b2_mag[i] > b2_mag[i + 1] for i in range(len(b2_mag) - 1)), b2_big),
        verdict(b2_neg and all(b2_mag[i] > b2_mag[i + 1] for i in range(len(b2_mag) - 1)) and b2_big))
    print("  B3 at Delta 0.5: |bias| < 0.1 u for gamma >= 30 ->", verdict(b3_ok))
    print("  B4 cells with Delta <= 0.5 inside prior +- slack: %d of %d ->" % (inside, total), "PASS" if inside >= 9 else ("FAIL (hand model wrong)" if inside < 6 else "INTERMEDIATE"))

if "F30" in S and "F30h" in S:
    print("\n== time step: F30h (dt halved) against F30")
    for d in ("0.2", "0.5"):
        a, b = S["F30"][d]["u"], S["F30h"][d]["u"]
        se = math.hypot(a["sd"] / math.sqrt(S["F30"][d]["R"]), b["sd"] / math.sqrt(S["F30h"][d]["R"]))
        print("  Delta %s: mean u %.4f against %.4f, difference %+.2f se -> %s" % (d, a["mean"], b["mean"], (b["mean"] - a["mean"]) / se, verdict(abs(b["mean"] - a["mean"]) < 2.5 * se)))

print("\n== (W) weak regime [not forced]")
print("  (a replicate whose eta-hat sits at its lower bound has u-hat = w-hat/eta-hat of order 1e3: the registered shape")
print("   statistics then pass because of the bound; the interior statistics below are descriptive, added before any row was read)")
for cid in ("W30", "W60", "W30m", "F30"):
    if cid in rows and len(rows[cid]) > 2 and "0.2" in rows[cid][0]["est"]:
        th = np.array([r["est"]["0.2"]["theta"] for r in rows[cid]]); eta0 = 1.0 / cells[cid]["gamma"]
        inner = th[:, 3] > 2e-5; u = th[inner, 2]; e = th[inner, 3]
        if inner.sum() > 5:
            q = np.quantile(u, [0.05, 0.25, 0.5, 0.75, 0.95])
            print("  %-5s interior %d of %d | u-hat quantiles 5/25/50/75/95%%: %s | tail ratio %.2f | eta-hat/eta: median %.2f, sd %.2f, skewness %+.2f" % (
                cid, inner.sum(), len(th), np.array2string(q, precision=3), (q[4] - q[2]) / (q[2] - q[0]), np.median(e) / eta0, e.std(ddof=1) / eta0,
                float(np.mean(((e - e.mean()) / e.std(ddof=1)) ** 3))))
for cid in ("W30", "W60", "W30m", "F30"):
    if cid in S and "0.2" in S[cid]:
        o = S[cid]["0.2"]; sh = o["u_shape"]
        line = "  %-5s tail ratio %.2f, kurtosis %.1f, skewness %+.2f, median u %.3f, share with u <= 0: %.2f, share with eta at its bound: %.2f" % (
            cid, sh["tail_ratio"], sh["kurt"], sh["skew"], sh["median"], sh["frac_nonpositive"], sh["frac_eta_at_bound"])
        if cid in ("W30", "W60"):
            dis = o.get("frac_starts_disagree", float("nan"))
            line += ", starts disagree in %.2f, best start %s -> %s" % (dis, o.get("best_start_counts"), verdict((sh["tail_ratio"] > 1.5 or sh["kurt"] > 4) and dis > 0.2))
        elif cid == "F30":
            line += " -> " + verdict(0.7 <= sh["tail_ratio"] <= 1.4 and abs(sh["skew"]) < 0.6)
        print(line)
