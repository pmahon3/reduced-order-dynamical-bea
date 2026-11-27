"""Estimator experiment for Example A with a noisy fast sector. Pre-registered in notes/estimator_plan.md.
numpy + scipy only; safe under the Windows 'spawn' start method.

Full system:        dx = (eps0 x - b x y) dt + sigma dW1,   dy = -gamma (y - a x^2) dt + s sqrt(2 gamma) dW2
Effective equation: dx = f dt + sqrt(2 D) dW,  with p = ab, u = (b s)^2 = c^2, eta = 1/gamma,
                    f = (eps0 x - p x^3)(1 + 2 p x^2 eta) + (3 p sigma^2 + u) x eta
                    D = (sigma^2/2)(1 + 2 p x^2 eta)^2 + u x^2 eta
Parameter vector everywhere: theta = (eps0, p, u, eta, sigma).

The effective equation is discretised as a birth-death chain on a grid (second-order central scheme). Its transition
matrix over a lag Delta is exact for that chain, from one symmetric tridiagonal eigen-decomposition. The estimator is
the maximum-likelihood estimator of the chain on Delta-sampled, grid-binned data.

  python estimator_run.py table                       exact discrete-sampling information of the effective model
  python estimator_run.py run --cells cells.json --out results.jsonl --workers 6
  python estimator_run.py summary --cells cells.json --out results.jsonl
  add --smoke to run for a seconds-long test; python estimator_run.py bench times the simulator
Data models of a cell: 'chain' (drawn from a chain on n_data grid points, by default the fit grid itself, where the
answer is known exactly) and 'full' (the two-dimensional system). A cell with two fit grids, e.g. "grids": [401, 801],
fits both and reports the Richardson extrapolation, which removes the order-h^2 error of the grid.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")                     # one BLAS thread per worker process
import argparse, json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize

L_BOX = 2.4
TRUE = dict(eps0=1.0, p=1.0, u=0.25, sigma=0.45)            # a = b = 1, s = 0.5, c = b s = 0.5
NAMES = ("eps0", "p", "u", "eta", "sigma")
GSTEP = 1e-2      # central-difference step of the gradient, in predicted standard deviations (rounding noise in the
                  # log-likelihood of ~1e7 observations is ~1e-6, so a step of 1e-3 left the gradient too noisy)
GTOL = 5e-3       # stop when every gradient component is below this, i.e. within about 0.02 standard deviations


def theta_true(gamma):
    return np.array([TRUE["eps0"], TRUE["p"], TRUE["u"], 1.0 / gamma, TRUE["sigma"]])


def make_grid(n):
    x = np.linspace(-L_BOX, L_BOX, n)
    return x, x[1] - x[0]


def coeffs(theta, x):
    e0, p, u, eta, sg = theta
    x2 = x * x
    lag = 1.0 + 2.0 * p * x2 * eta
    f = (e0 * x - p * x * x2) * lag + (3.0 * p * sg * sg + u) * x * eta
    D = 0.5 * sg * sg * lag * lag + u * x2 * eta
    return f, D


def chain(theta, x, h):
    """Rates of the birth-death chain, its log stationary law and the eigen-decomposition of the symmetrised generator.
    Returns None where the scheme is not a valid chain (a non-positive diffusion coefficient or a negative rate)."""
    if theta[3] <= 0 or theta[4] <= 0:
        return None
    f, D = coeffs(theta, x)
    up = D / h**2 + f / (2 * h)
    dn = D / h**2 - f / (2 * h)
    if (D <= 0).any() or (up[:-1] <= 0).any() or (dn[1:] <= 0).any():
        return None
    up = up[:-1]                      # rate i -> i+1, i = 0..n-2
    dn = dn[1:]                       # rate i+1 -> i, i = 0..n-2
    lp = np.concatenate(([0.0], np.cumsum(np.log(up) - np.log(dn))))        # detailed balance: pi_i up_i = pi_{i+1} dn_i
    lp -= lp.max()
    lp -= math.log(np.exp(lp).sum())
    diag = np.zeros(x.size)
    diag[:-1] -= up
    diag[1:] -= dn
    lam, V = eigh_tridiagonal(diag, np.sqrt(up * dn))
    return lp, lam, V


def transition(ch, Delta):
    lp, lam, V = ch
    S = (V * np.exp(Delta * lam)) @ V.T                 # exp(Delta * symmetrised generator)
    return S * np.exp(0.5 * (lp[None, :] - lp[:, None]))  # P_ij = sqrt(pi_j / pi_i) S_ij


def loglik(theta, N, x, h, Delta):
    ch = chain(theta, x, h)
    if ch is None:
        return -np.inf
    P = transition(ch, Delta)
    m = N > 0
    return float(np.sum(N[m] * np.log(np.maximum(P[m], 1e-300))))


def information(theta, x, h, Delta, rel=1e-4):
    """Fisher information per observation of the stationary chain sampled at lag Delta, by central differences."""
    ch = chain(theta, x, h)
    P = transition(ch, Delta)
    pi = np.exp(ch[0])
    mask = P > 1e-9
    S = []
    for a in range(5):
        d = rel * max(abs(theta[a]), 0.05)
        tp = theta.copy(); tm = theta.copy(); tp[a] += d; tm[a] -= d
        Pp = transition(chain(tp, x, h), Delta); Pm = transition(chain(tm, x, h), Delta)
        s = np.zeros_like(P)
        s[mask] = (np.log(np.maximum(Pp[mask], 1e-300)) - np.log(np.maximum(Pm[mask], 1e-300))) / (2 * d)
        S.append(s)
    W = pi[:, None] * P * mask
    return np.array([[np.sum(W * S[a] * S[b]) for b in range(5)] for a in range(5)])


def predicted_cov(gamma, Delta, T, n=401):
    """Cramer-Rao covariance of the five parameters for a record of length T sampled at lag Delta."""
    x, h = make_grid(n)
    return np.linalg.inv(information(theta_true(gamma), x, h, Delta)) * Delta / T


# ---------------------------------------------------------------- simulators (each returns {Delta: count matrix})
def bin_index(xv, x, h):
    return np.clip(np.rint((xv - x[0]) / h).astype(np.int64), 0, x.size - 1)


def counts_from_chain(theta, grids, deltas, T, rng, M=1024, n_data=None):
    """Data drawn from a chain on n_data grid points (default: the first fit grid itself): M stationary paths and T/Delta
    transitions for each Delta, binned to every fit grid in `grids`. Returns {n: {Delta: count matrix}}."""
    n_data = n_data or grids[0]
    xf, hf = make_grid(n_data)
    ch = chain(theta, xf, hf)
    pi = np.exp(ch[0]); pi /= pi.sum()
    maps = {n: bin_index(xf, *make_grid(n)) for n in grids}
    out = {n: {} for n in grids}
    nf_ = xf.size
    for d in deltas:
        P = np.maximum(transition(ch, d), 0.0)
        P /= P.sum(1, keepdims=True)
        flat = (np.cumsum(P, axis=1) + np.arange(nf_)[:, None]).ravel()      # row i occupies [i, i+1]: one sorted array
        del P
        i = rng.choice(nf_, size=M, p=pi)
        N = {n: np.zeros((n, n)) for n in grids}
        for _ in range(int(math.ceil(T / d / M))):
            # index of the first entry of row i exceeding the uniform draw, by one binary search
            j = np.minimum(np.searchsorted(flat, rng.random(M) + i, side="right") - i * nf_, nf_ - 1)
            for n in grids:
                np.add.at(N[n], (maps[n][i], maps[n][j]), 1.0)
            i = j
        for n in grids:
            out[n][d] = N[n]
    return out


def full_stepper(gamma, dt, rng, M, s_fast=0.5):
    """One step of the full system by a symmetric splitting: half step of y (exact Ornstein-Uhlenbeck toward a x^2),
    exact step of x at frozen y (linear in x), half step of y. Second order in the lag between y and a x^2."""
    eps0, a, b, sigma = TRUE["eps0"], 1.0, 1.0, TRUE["sigma"]
    eh = math.exp(-0.5 * gamma * dt); qh = s_fast * math.sqrt(1.0 - eh * eh)

    def step(xv, yv):
        m = a * xv * xv
        yh = m + (yv - m) * eh + qh * rng.standard_normal(M)
        lam = eps0 - b * yh
        z = 2.0 * lam * dt
        var = sigma * sigma * dt * np.where(np.abs(z) > 1e-6, np.expm1(z) / np.where(z == 0, 1.0, z), 1.0 + 0.5 * z)
        xn = xv * np.exp(lam * dt) + np.sqrt(var) * rng.standard_normal(M)
        mn = a * xn * xn
        yn = mn + (yh - mn) * eh + qh * rng.standard_normal(M)
        return xn, yn
    return step


def default_dt(gamma):
    return min(1e-3, 0.05 / gamma)


def counts_from_full(gamma, grids, deltas, T, rng, M=4096, dt=None, s_fast=0.5, t_burn=20.0):
    """Data from the full system: M stationary paths of length T/M each. x is sampled every Delta0 = min(deltas) and each
    Delta in deltas (an integer multiple of Delta0) gets its own count matrix from the same paths, on every fit grid.
    Returns {n: {Delta: count matrix}}."""
    d0 = min(deltas)
    mult = [int(round(d / d0)) for d in deltas]
    assert all(abs(k * d0 - d) < 1e-12 for k, d in zip(mult, deltas))
    dt = default_dt(gamma) if dt is None else dt
    n_d = int(round(d0 / dt)); dt = d0 / n_d
    step = full_stepper(gamma, dt, rng, M, s_fast)
    xv = np.sign(rng.standard_normal(M)) * (1.0 + 0.2 * rng.standard_normal(M)); yv = xv * xv
    for _ in range(int(t_burn / dt)):
        xv, yv = step(xv, yv)
    G = {n: make_grid(n) for n in grids}
    N = {n: {d: np.zeros((n, n)) for d in deltas} for n in grids}
    prev = {n: {d: bin_index(xv, *G[n]) for d in deltas} for n in grids}
    for m in range(1, int(math.ceil(T / (M * d0))) + 1):
        for _ in range(n_d):
            xv, yv = step(xv, yv)
        for n in grids:
            j = bin_index(xv, *G[n])
            for k, d in zip(mult, deltas):
                if m % k == 0:
                    np.add.at(N[n][d], (prev[n][d], j), 1.0)
                    prev[n][d] = j
    return N


# ---------------------------------------------------------------- the estimator
def to_phi(theta):
    """Optimiser coordinates: w = eta * u replaces u. The drift and diffusion are linear in w, so the likelihood is
    close to quadratic in (w, eta); in (u, eta) it is banana-shaped because the data see the product."""
    ph = np.array(theta, float); ph[2] = theta[2] * theta[3]
    return ph


def to_theta(phi):
    th = np.array(phi, float); th[2] = phi[2] / phi[3]
    return th


def phi_scale_corr(C, theta0):
    """Predicted standard deviations and correlation matrix in the optimiser coordinates, from the covariance C of theta."""
    A = np.eye(5); A[2, 2] = theta0[3]; A[2, 3] = theta0[2]
    Cp = A @ C @ A.T
    sd = np.sqrt(np.diag(Cp))
    return sd, Cp / np.outer(sd, sd)


def mle(N, x, h, Delta, theta0, scale, corr=None, z0=None, maxiter=150):
    """Maximum likelihood in scaled optimiser coordinates z = (phi - phi0)/scale. First scoring steps with the predicted
    correlation matrix (the inverse expected Hessian in z units) and a backtracking line search; if those do not bring
    the central-difference gradient below GTOL, L-BFGS-B from where they stopped. Returns the estimate of theta, the
    log-likelihood, the largest gradient component at the end (z units) and the number of likelihood evaluations."""
    phi0 = to_phi(theta0)
    lo = np.full(5, -np.inf)
    lo[3] = (1e-5 - phi0[3]) / scale[3]              # eta > 0
    lo[4] = (1e-3 - phi0[4]) / scale[4]              # sigma > 0
    nev = [0]

    def nll(z):
        nev[0] += 1
        v = loglik(to_theta(phi0 + scale * z), N, x, h, Delta)
        return 1e12 if not np.isfinite(v) else -v

    def grad(z):
        g = np.zeros(5)
        for a in range(5):
            d = np.zeros(5); d[a] = GSTEP
            g[a] = (nll(z + d) - nll(z - d)) / (2 * GSTEP)
        return g

    z = np.maximum(np.zeros(5) if z0 is None else np.asarray(z0, float), lo + 1e-6)
    fz = nll(z); g = grad(z)
    if corr is not None:
        for _ in range(12):
            if np.abs(g).max() < GTOL:
                break
            step = -corr @ g; t = 1.0; moved = False
            for _ in range(6):
                zn = np.maximum(z + t * step, lo + 1e-6); fn = nll(zn)
                if fn < fz:
                    z, fz, moved = zn, fn, True
                    break
                t *= 0.5
            if not moved:
                break
            g = grad(z)
    if np.abs(g).max() >= GTOL:
        res = minimize(nll, z, jac=grad, method="L-BFGS-B", bounds=[(lo[a] + 1e-6, None) for a in range(5)],
                       options=dict(maxiter=maxiter, ftol=1e-13, gtol=1e-6))
        if res.fun < fz:
            z, fz = res.x, res.fun
        g = grad(z)
    return to_theta(phi0 + scale * z), -fz, float(np.abs(g).max()), nev[0]


def start_points(theta0, scale, kind):
    """Starting points in z units of the optimiser coordinates. 'truth' alone; 'displaced' adds a start about two
    predicted standard deviations away; 'multi' adds a start toward eta -> 0 and one at doubled eta, both at the same w."""
    z = [("truth", np.zeros(5))]
    if kind == "displaced":
        z.append(("displaced", np.array([2.0, -2.0, 2.0, -1.5, 2.0])))
    if kind == "multi":
        for name, fac in (("ridge", 0.2), ("far", 2.0)):
            zz = np.zeros(5); zz[3] = (fac - 1.0) * theta0[3] / scale[3]
            z.append((name, zz))
    return z


def one_replicate(job):
    t0 = time.time()
    rng = np.random.default_rng(np.random.SeedSequence([job["seed"], job["cell_index"], job["rep"]]))
    grids = job["grids"]
    th0 = theta_true(job["gamma"])
    deltas = job["deltas"]
    if job["model"] == "full":
        Ns = counts_from_full(job["gamma"], grids, deltas, job["T"], rng, M=job["M"], dt=job.get("dt"))
    else:
        Ns = counts_from_chain(th0, grids, deltas, job["T"], rng, n_data=job.get("n_data"))
    t_sim = time.time() - t0
    out = dict(id=job["id"], rep=job["rep"], est={}, sim_seconds=round(t_sim, 2))
    x1, h1 = make_grid(grids[0])
    for d in deltas:
        scale = np.array(job["scale"][str(d)]); corr = np.array(job["corr"][str(d)]) if job.get("polish", True) else None
        fits = []
        for name, z0 in start_points(th0, scale, job["starts"]):
            th, ll, gmax, nev = mle(Ns[grids[0]][d], x1, h1, d, th0, scale, corr, z0=z0)
            fits.append(dict(start=name, theta=[float(v) for v in th], loglik=ll, gmax=gmax, nev=nev))
        best = max(fits, key=lambda f_: f_["loglik"])
        e = dict(theta=best["theta"], loglik=best["loglik"], gmax=best["gmax"], best_start=best["start"],
                 nev=int(sum(f_["nev"] for f_ in fits)), loglik_true=loglik(th0, Ns[grids[0]][d], x1, h1, d),
                 n_obs=float(Ns[grids[0]][d].sum()))
        if len(fits) > 1:
            e["starts"] = fits
        if len(grids) == 2:
            x2, h2 = make_grid(grids[1])
            zb = (to_phi(np.array(best["theta"])) - to_phi(th0)) / scale
            th2, ll2, g2, nev2 = mle(Ns[grids[1]][d], x2, h2, d, th0, scale, corr, z0=zb)
            ratio = ((grids[1] - 1) / (grids[0] - 1)) ** 2                 # (h1/h2)^2
            e["theta_coarse"] = best["theta"]; e["theta_fine"] = [float(v) for v in th2]
            e["theta"] = [float((ratio * b - a) / (ratio - 1)) for a, b in zip(best["theta"], th2)]     # order-h^2 term removed
            e["gmax"] = max(best["gmax"], g2); e["nev"] += nev2
        out["est"][str(d)] = e
    out["seconds"] = round(time.time() - t0, 2)
    return out


def build_jobs(cells, seed, smoke=False, done=()):
    jobs = []
    for ci, c in enumerate(cells):
        grids = c.get("grids", [401])
        n = grids[0]
        T = min(c["T"], 3000.0) if smoke else c["T"]
        R = 2 if smoke else c["R"]
        scale, corr = {}, {}
        for d in c["deltas"]:
            sd, cr = phi_scale_corr(predicted_cov(c["gamma"], d, T, n), theta_true(c["gamma"]))
            scale[str(d)] = [float(v) for v in sd]; corr[str(d)] = cr.tolist()
        for r in range(R):
            if (c["id"], r) in done:
                continue
            starts = "multi" if c.get("starts") == "multi" else ("displaced" if r < c.get("displaced", 20) else "truth")
            jobs.append(dict(id=c["id"], cell_index=ci, model=c.get("model", "full"), gamma=c["gamma"], deltas=c["deltas"], T=T,
                             grids=grids, n_data=c.get("n_data"), M=c.get("M", 4096), dt=c.get("dt"), rep=r, seed=seed, scale=scale, corr=corr,
                             polish=c.get("polish", True), starts=starts))
    return jobs


def summarise(rows, cell, smoke_T=None):
    n = cell.get("grids", [401])[0]; T = smoke_T or cell["T"]; th0 = theta_true(cell["gamma"]); res = {}
    for d in cell["deltas"]:
        es = [r["est"][str(d)] for r in rows]
        th = np.array([e["theta"] for e in es])
        sd_pred = np.sqrt(np.diag(predicted_cov(cell["gamma"], d, T, n)))
        o = dict(R=len(es), gmax_max=float(max(e["gmax"] for e in es)), nev_mean=float(np.mean([e["nev"] for e in es])))
        for a, nm in enumerate(NAMES):
            v = th[:, a]; sd = float(v.std(ddof=1))
            o[nm] = dict(true=float(th0[a]), mean=float(v.mean()), sd=sd, sd_pred=float(sd_pred[a]), sd_ratio=sd / float(sd_pred[a]),
                         bias_rel=float(v.mean() / th0[a] - 1.0), bias_in_se=float((v.mean() - th0[a]) / (sd / math.sqrt(len(v)))),
                         bias_in_sd=float((v.mean() - th0[a]) / sd))
        u = th[:, 2]; c0 = u.mean(); s0 = u.std(ddof=1); med = np.median(u)
        o["u_shape"] = dict(skew=float(np.mean(((u - c0) / s0) ** 3)), kurt=float(np.mean(((u - c0) / s0) ** 4)),
                            frac_nonpositive=float(np.mean(u <= 0)), median=float(med),
                            tail_ratio=float((np.quantile(u, 0.95) - med) / (med - np.quantile(u, 0.05))),
                            frac_eta_at_bound=float(np.mean(th[:, 3] < 2e-5)))
        if "theta_coarse" in es[0]:
            for key in ("theta_coarse", "theta_fine"):
                uu = np.array([e[key][2] for e in es])
                o["u_" + key[6:]] = dict(mean=float(uu.mean()), bias_rel=float(uu.mean() / th0[2] - 1.0),
                                         bias_in_se=float((uu.mean() - th0[2]) / (uu.std(ddof=1) / math.sqrt(len(uu)))))
        dd = [np.abs(np.array(f_["theta"]) - np.array(e.get("theta_coarse", e["theta"]))) / sd_pred
              for e in es for f_ in e.get("starts", []) if f_["start"] == "displaced"]
        if dd:
            o["displaced_start_max_difference_in_pred_sd"] = float(np.max(dd))
        multi = [e for e in es if any(f_["start"] == "ridge" for f_ in e.get("starts", []))]
        if multi:
            o["best_start_counts"] = {k: int(sum(e["best_start"] == k for e in multi)) for k in ("truth", "ridge", "far")}
            o["frac_starts_disagree"] = float(np.mean([max(abs(f_["theta"][2] - e["theta"][2]) for f_ in e["starts"]) > 0.5 * sd_pred[2] for e in multi]))
        res[str(d)] = o
    return res


# ---------------------------------------------------------------- commands
def cmd_table(args):
    print("Exact discrete-sampling information of the effective model (stationary chain, lag Delta), true parameters.")
    print("kappa_u = sd(u-hat) sqrt(T); S10_T = record length at which sd(u-hat) = u/10; rel_eta = sd(eta-hat)/eta at that T")
    rows = []
    for n in args.n:
        x, h = make_grid(n)
        for g in args.gammas:
            for D_ in args.deltas:
                th = theta_true(g)
                C = np.linalg.inv(information(th, x, h, D_)) * D_
                ku = math.sqrt(C[2, 2]); ke = math.sqrt(C[3, 3])
                T10 = (ku / (0.1 * th[2])) ** 2
                rows.append(dict(n=n, gamma=g, Delta=D_, kappa_u=ku, kappa_u_over_gamma=ku / g, S10_T=T10,
                                 rel_eta_at_S10=ke / math.sqrt(T10) / th[3], corr_u_eta=C[2, 3] / math.sqrt(C[2, 2] * C[3, 3])))
                r = rows[-1]
                print("n=%4d gamma=%5.0f Delta=%4.2f  kappa_u=%8.3f  kappa_u/gamma=%6.4f  S10_T=%10.0f  rel_eta=%5.3f  corr(u,eta)=%+.3f"
                      % (n, g, D_, r["kappa_u"], r["kappa_u_over_gamma"], r["S10_T"], r["rel_eta_at_S10"], r["corr_u_eta"]))
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(rows, fh, indent=1)


def cmd_bench(args):
    rng = np.random.default_rng(1)
    for g in args.gammas:
        dt = default_dt(g); M = args.M; step = full_stepper(g, dt, rng, M)
        xv = np.ones(M); yv = np.ones(M); t0 = time.time(); k = 2000
        for _ in range(k):
            xv, yv = step(xv, yv)
        el = time.time() - t0
        print("gamma=%g dt=%.2e M=%d: %.1f microseconds per vector step, %.1f ns per path-step, %.2e path-steps/s per core"
              % (g, dt, M, 1e6 * el / k, 1e9 * el / (k * M), k * M / el))
    x, h = make_grid(401); t0 = time.time()
    for _ in range(20):
        transition(chain(theta_true(30.0), x, h), 0.2)
    print("likelihood evaluation: %.1f ms" % (1e3 * (time.time() - t0) / 20))


def lower_priority():
    """Below-normal priority for this process; worker processes created afterwards inherit it."""
    try:
        if os.name == "nt":
            import ctypes
            k = ctypes.windll.kernel32
            k.SetPriorityClass(k.GetCurrentProcess(), 0x00004000)        # BELOW_NORMAL_PRIORITY_CLASS
        else:
            os.nice(5)
    except Exception as exc:
        print("priority not changed:", exc)


def cmd_run(args):
    import multiprocessing as mp
    if args.low_priority:
        lower_priority()
    cells = json.load(open(args.cells))
    if args.only:
        cells_run = [c for c in cells if c["id"] in args.only]
    else:
        cells_run = cells
    done = set()
    if os.path.exists(args.out):
        for line in open(args.out):
            try:
                r = json.loads(line); done.add((r["id"], r["rep"]))
            except Exception:
                pass
    index = {c["id"]: i for i, c in enumerate(cells)}
    jobs = build_jobs(cells_run, args.seed, args.smoke, done)
    for j in jobs:
        j["cell_index"] = index[j["id"]]                       # seeds do not depend on which cells are selected
    print("%d replicates to run, %d already in %s" % (len(jobs), len(done), args.out)); sys.stdout.flush()
    t0 = time.time()
    with open(args.out, "a") as fh:
        if args.workers <= 1:
            it = map(one_replicate, jobs)
        else:
            pool = mp.Pool(args.workers); it = pool.imap_unordered(one_replicate, jobs)
        for k, row in enumerate(it):
            fh.write(json.dumps(row) + "\n"); fh.flush()
            if k % 5 == 0 or k == len(jobs) - 1:
                print("  %d/%d done, %.0f s elapsed (last: %s rep %d, %.1f s of which simulation %.1f s)"
                      % (k + 1, len(jobs), time.time() - t0, row["id"], row["rep"], row["seconds"], row["sim_seconds"]))
                sys.stdout.flush()
    print("finished in %.0f s" % (time.time() - t0)); sys.stdout.flush()


def cmd_summary(args):
    cells = {c["id"]: c for c in json.load(open(args.cells))}
    rows = {}
    for line in open(args.out):
        try:
            r = json.loads(line)
        except Exception:
            continue
        rows.setdefault(r["id"], []).append(r)
    res = {cid: dict(cell=cells[cid], **summarise(rs, cells[cid], smoke_T=(min(cells[cid]["T"], 3000.0) if args.smoke else None)))
           for cid, rs in rows.items() if cid in cells and len(rs) > 1}
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("table"); a.add_argument("--gammas", type=float, nargs="+", default=[15, 30, 60, 120])
    a.add_argument("--deltas", type=float, nargs="+", default=[0.1, 0.2, 0.5, 1.0]); a.add_argument("--n", type=int, nargs="+", default=[401]); a.add_argument("--out")
    a = sub.add_parser("bench"); a.add_argument("--gammas", type=float, nargs="+", default=[15, 30, 60, 120]); a.add_argument("--M", type=int, default=4096)
    a = sub.add_parser("run"); a.add_argument("--cells", required=True); a.add_argument("--out", required=True); a.add_argument("--only", nargs="+")
    a.add_argument("--workers", type=int, default=1); a.add_argument("--seed", type=int, default=20261120); a.add_argument("--smoke", action="store_true")
    a.add_argument("--low-priority", dest="low_priority", action="store_true")
    a = sub.add_parser("summary"); a.add_argument("--cells", required=True); a.add_argument("--out", required=True); a.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    {"table": cmd_table, "bench": cmd_bench, "run": cmd_run, "summary": cmd_summary}[args.cmd](args)
