"""Is the biased fit detectable from the record? Registered in estimator_plan.md ("Goodness-of-fit check") before any run.

Two arms through one pipeline. FULL: records simulated from the full slow-fast system. REF: records simulated from the
effective model itself at the true parameters (the known-answer control). In both, the effective model is fitted by
maximum likelihood on the 401-point grid at a fit lag, and the fitted model's transition law is compared with the
observed transitions at the fit lag and at multiples of it (a Chapman-Kolmogorov check), all lags taken from the same paths.

Usage: python3 gof_check.py bench | run --arm full|ref --reps a b --out FILE [--T ...] | score FILE"""
import argparse, json, math, os, sys, time
import numpy as np
import importlib.util
spec = importlib.util.spec_from_file_location("er", os.path.join(os.path.dirname(os.path.abspath(__file__)), "estimator_run.py"))
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)

GAMMA = 60.0
T_FULL = 4.8e6
D0 = 0.1
LAGS = [0.1, 0.2, 0.4, 0.5, 1.0]                 # all from the same paths; 0.1 is the sampling step and is not tested
TESTS = {0.2: [0.2, 0.4, 1.0], 0.5: [0.5, 1.0]}  # fit lag -> lags at which the fitted model is confronted with the record
K = 20                                           # coarse bins, equal stationary mass under the true effective model
N_FIT = 401
N_DATA = 3201
SEED = 20261123


def coarse_bins():
    x, h = er.make_grid(N_FIT)
    pi = np.exp(er.chain(er.theta_true(GAMMA), x, h)[0]); pi /= pi.sum()
    c = np.cumsum(pi)
    return np.minimum((c * K).astype(int), K - 1)          # bin label of each fine grid point


def counts_chain_same_paths(theta, T, rng, M=1024):
    """Effective-model data with every lag taken from the same paths: a chain on N_DATA points stepped at D0."""
    xf, hf = er.make_grid(N_DATA)
    ch = er.chain(theta, xf, hf)
    pi = np.exp(ch[0]); pi /= pi.sum()
    P = np.maximum(er.transition(ch, D0), 0.0); P /= P.sum(1, keepdims=True)
    flat = (np.cumsum(P, axis=1) + np.arange(xf.size)[:, None]).ravel(); del P
    mp = er.bin_index(xf, *er.make_grid(N_FIT))
    mult = [int(round(d / D0)) for d in LAGS]
    N = {d: np.zeros((N_FIT, N_FIT)) for d in LAGS}
    i = rng.choice(xf.size, size=M, p=pi)
    prev = {d: mp[i] for d in LAGS}
    for m in range(1, int(math.ceil(T / (M * D0))) + 1):
        i = np.minimum(np.searchsorted(flat, rng.random(M) + i, side="right") - i * xf.size, xf.size - 1)
        j = mp[i]
        for k, d in zip(mult, LAGS):
            if m % k == 0:
                np.add.at(N[d], (prev[d], j), 1.0); prev[d] = j
    return N


def g2(Nfine, Pfine, lab):
    """Deviance of the coarse K x K transition table against the fitted model, conditional on the observed fine-grid
    starting counts. Cells with expected count below 5 are pooled within their row."""
    rows = Nfine.sum(1)
    Efine = rows[:, None] * Pfine
    O = np.zeros((K, K)); E = np.zeros((K, K))
    for a in range(K):
        ia = lab == a
        Oa = Nfine[ia].sum(0); Ea = Efine[ia].sum(0)
        O[a] = np.bincount(lab, weights=Oa, minlength=K); E[a] = np.bincount(lab, weights=Ea, minlength=K)
    stat = 0.0; cells = 0
    for a in range(K):
        big = E[a] >= 5.0
        o = list(O[a][big]) + [O[a][~big].sum()]; e = list(E[a][big]) + [E[a][~big].sum()]
        for oo, ee in zip(o, e):
            if ee > 0:
                cells += 1
                if oo > 0:
                    stat += 2.0 * oo * math.log(oo / ee)
        cells -= 1                                         # one constraint per row
    return stat, cells


def one(arm, rep, T):
    t0 = time.time()
    rng = np.random.default_rng(np.random.SeedSequence([SEED, 0 if arm == "full" else 1, rep]))
    th0 = er.theta_true(GAMMA)
    if arm == "full":
        N = er.counts_from_full(GAMMA, [N_FIT], LAGS, T, rng, M=4096)[N_FIT]
    else:
        N = counts_chain_same_paths(th0, T, rng)
    t_sim = time.time() - t0
    x, h = er.make_grid(N_FIT); lab = coarse_bins()
    out = dict(arm=arm, rep=rep, T=T, sim_seconds=round(t_sim, 1), fits={})
    for dfit, lags in TESTS.items():
        sd, cr = er.phi_scale_corr(er.predicted_cov(GAMMA, dfit, T, N_FIT), th0)
        th, ll, gmax, nev = er.mle(N[dfit], x, h, dfit, th0, sd, cr)
        ch = er.chain(th, x, h)
        res = dict(theta=[float(v) for v in th], gmax=gmax, nev=nev, stats={})
        for lag in lags:
            s, cells = g2(N[lag], er.transition(ch, lag), lab)
            res["stats"][str(lag)] = dict(g2=s, cells=cells, n=float(N[lag].sum()))
        out["fits"][str(dfit)] = res
    out["seconds"] = round(time.time() - t0, 1)
    return out


def fit_fixed_u(N, x, h, Delta, u_fix, th0, sd):
    """Maximum likelihood over (eps0, p, eta, sigma) with u held at u_fix. Nelder-Mead in units of the predicted
    standard deviations, restarted once from its own answer."""
    from scipy.optimize import minimize
    idx = [0, 1, 3, 4]
    sc = np.array([sd[0], sd[1], sd[3], sd[4]])

    def nll(z):
        th = np.array(th0, float); th[2] = u_fix; th[idx] = th0[idx] + sc * z
        if th[3] <= 1e-6 or th[4] <= 1e-3:
            return 1e12
        v = er.loglik(th, N, x, h, Delta)
        return 1e12 if not np.isfinite(v) else -v
    z = np.zeros(4)
    for _ in range(2):
        r = minimize(nll, z, method="Nelder-Mead", options=dict(xatol=2e-3, fatol=1e-4, maxiter=1500, maxfev=1500))
        z = r.x
    th = np.array(th0, float); th[2] = u_fix; th[idx] = th0[idx] + sc * z
    return th, -r.fun


def cmd_control(a):
    """Positive control PC1: model-true (reference) data, u forced to a wrong value, the other four refitted."""
    th0 = er.theta_true(GAMMA); x, h = er.make_grid(N_FIT); lab = coarse_bins(); dfit = 0.2
    cov = er.predicted_cov(GAMMA, dfit, a.T, N_FIT); sd_theta = np.sqrt(np.diag(cov))
    sdp, cr = er.phi_scale_corr(cov, th0)
    for rep in range(a.reps[0], a.reps[1]):
        t0 = time.time()
        rng = np.random.default_rng(np.random.SeedSequence([SEED, 1, rep]))        # the same data as reference replicate `rep`
        N = counts_chain_same_paths(th0, a.T, rng)
        th, ll, gmax, nev = er.mle(N[dfit], x, h, dfit, th0, sdp, cr)
        thc, llc = fit_fixed_u(N[dfit], x, h, dfit, a.u_fix, th0, sd_theta)
        out = dict(rep=rep, T=a.T, u_fix=a.u_fix, theta_free=[float(v) for v in th], theta_fixed=[float(v) for v in thc],
                   lr=2.0 * (ll - llc), sd_u_pred=float(sd_theta[2]), stats_free={}, stats_fixed={})
        for lag in TESTS[dfit]:
            out["stats_free"][str(lag)] = g2(N[lag], er.transition(er.chain(th, x, h), lag), lab)[0]
            out["stats_fixed"][str(lag)] = g2(N[lag], er.transition(er.chain(thc, x, h), lag), lab)[0]
        out["seconds"] = round(time.time() - t0, 1)
        with open(a.out, "a") as f:
            f.write(json.dumps(out) + "\n")
        print("control rep %d: %.0f s, LR %.1f" % (rep, out["seconds"], out["lr"]), flush=True)


def cmd_score2(a):
    """PC1 (power of the omnibus table) and PC2 (lag dependence of the estimate), as registered."""
    rows = [json.loads(l) for l in open(a.file)]
    full = [r for r in rows if r["arm"] == "full"]; ref = [r for r in rows if r["arm"] == "ref"]
    u0 = er.TRUE["u"]
    dfu = np.array([r["fits"]["0.2"]["theta"][2] - r["fits"]["0.5"]["theta"][2] for r in full])
    dru = np.array([r["fits"]["0.2"]["theta"][2] - r["fits"]["0.5"]["theta"][2] for r in ref])
    print("PC2, lag dependence u-hat(0.2) - u-hat(0.5), in units of u:")
    print("  reference (30): mean %+.3f sd %.3f min %+.3f max %+.3f" % (dru.mean() / u0, dru.std(ddof=1) / u0, dru.min() / u0, dru.max() / u0))
    print("  full (8): %s | z against reference %s | flagged (above reference max) %d of %d" % (
        np.array2string(dfu / u0, precision=3), np.array2string((dfu - dru.mean()) / dru.std(ddof=1), precision=1), int((dfu > dru.max()).sum()), len(dfu)))
    if a.control and os.path.exists(a.control):
        ctl = [json.loads(l) for l in open(a.control)]
        print("\nPC1, model-true data with u forced to %.3f (predicted sd of u %.4f, so %.1f sd from the truth); %d records" % (
            ctl[0]["u_fix"], ctl[0]["sd_u_pred"], (ctl[0]["u_fix"] - u0) / ctl[0]["sd_u_pred"], len(ctl)))
        print("  likelihood ratio 2(l_free - l_fixed): %s" % np.array2string(np.array([c["lr"] for c in ctl]), precision=1))
        for lag in TESTS[0.2]:
            sr = np.array([r["fits"]["0.2"]["stats"][str(lag)]["g2"] for r in ref])
            sf = np.array([c["stats_fixed"][str(lag)] for c in ctl]); s0 = np.array([c["stats_free"][str(lag)] for c in ctl])
            print("  lag %s: deviance with u forced %s | rise over the free fit %s | reference max %.0f | flagged %d of %d" % (
                lag, np.array2string(sf, precision=0), np.array2string(sf - s0, precision=1), sr.max(), int((sf > sr.max()).sum()), len(sf)))


def cmd_run(a):
    done = set()
    if os.path.exists(a.out):
        for line in open(a.out):
            r = json.loads(line); done.add((r["arm"], r["rep"]))
    for rep in range(a.reps[0], a.reps[1]):
        if (a.arm, rep) in done:
            continue
        r = one(a.arm, rep, a.T)
        with open(a.out, "a") as f:
            f.write(json.dumps(r) + "\n")
        print("%s rep %d: %.0f s (sim %.0f s)" % (a.arm, rep, r["seconds"], r["sim_seconds"]), flush=True)


def cmd_bench(a):
    t0 = time.time(); rng = np.random.default_rng(1)
    er.counts_from_full(GAMMA, [N_FIT], LAGS, 4.8e4, rng, M=4096)
    t = time.time() - t0
    print("full system, T = 4.8e4: %.1f s  ->  T = 4.8e6: about %.0f s per replicate" % (t, 100 * (t - 2.0) + 2.0))
    t0 = time.time(); counts_chain_same_paths(er.theta_true(GAMMA), 4.8e5, rng); t = time.time() - t0
    print("reference chain, T = 4.8e5: %.1f s  ->  T = 4.8e6: about %.0f s per replicate" % (t, 10 * t))


def cmd_score(a):
    rows = [json.loads(l) for l in open(a.file)]
    full = [r for r in rows if r["arm"] == "full"]; ref = [r for r in rows if r["arm"] == "ref"]
    print("replicates: full %d, reference %d; T = %.3g; gamma = %g; coarse table %d x %d" % (len(full), len(ref), rows[0]["T"], GAMMA, K, K))
    u0 = er.TRUE["u"]
    for dfit, lags in TESTS.items():
        uf = np.array([r["fits"][str(dfit)]["theta"][2] for r in full]); ur = np.array([r["fits"][str(dfit)]["theta"][2] for r in ref])
        print("\nfit at lag %s: mean bias of u, full %+.1f%% (single-grid fit), reference %+.1f%%; worst final gradient full %.1e, ref %.1e" % (
            dfit, 100 * (uf.mean() / u0 - 1), 100 * (ur.mean() / u0 - 1),
            max(r["fits"][str(dfit)]["gmax"] for r in full), max(r["fits"][str(dfit)]["gmax"] for r in ref)))
        for lag in lags:
            sf = np.array([r["fits"][str(dfit)]["stats"][str(lag)]["g2"] for r in full])
            sr = np.array([r["fits"][str(dfit)]["stats"][str(lag)]["g2"] for r in ref])
            cells = full[0]["fits"][str(dfit)]["stats"][str(lag)]["cells"]
            flagged = int((sf > sr.max()).sum())
            z = (sf - sr.mean()) / sr.std(ddof=1)
            kind = "one-step fit" if lag == dfit else "Chapman-Kolmogorov, %g steps" % round(lag / dfit)
            print("  confronted at lag %-4s (%s): reference deviance mean %.0f sd %.0f max %.0f (free cells %d) | full: %s | z %s | flagged %d of %d" % (
                lag, kind, sr.mean(), sr.std(ddof=1), sr.max(), cells, np.array2string(sf, precision=0), np.array2string(z, precision=1), flagged, len(sf)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bench")
    r = sub.add_parser("run"); r.add_argument("--arm", required=True); r.add_argument("--reps", type=int, nargs=2, required=True)
    r.add_argument("--out", required=True); r.add_argument("--T", type=float, default=T_FULL)
    s = sub.add_parser("score"); s.add_argument("file")
    c = sub.add_parser("control"); c.add_argument("--reps", type=int, nargs=2, required=True); c.add_argument("--out", required=True)
    c.add_argument("--u-fix", dest="u_fix", type=float, required=True); c.add_argument("--T", type=float, default=T_FULL)
    s2 = sub.add_parser("score2"); s2.add_argument("file"); s2.add_argument("--control", default=None)
    a = ap.parse_args()
    dict(bench=cmd_bench, run=cmd_run, score=cmd_score, control=cmd_control, score2=cmd_score2)[a.cmd](a)
