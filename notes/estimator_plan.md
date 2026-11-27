# Estimator run on the full system: plan and pre-registration
2026-11-20. User: "I'll get you hooked to the tower to run an estimator". Script: `notes/estimator_run.py` (numpy + scipy).
Nothing in this file has been run on the full system. Paper untouched by this work.

## What the run can and cannot show
The claim in the paper (§3.3 eq:leakrate, §4.5 Example A with a noisy fast sector) is an information bound for the record:
a response coefficient carried only by the leak has spread at least c_g/(ε√T). The run fits the *effective* equation to
Δ-sampled data of the *full* system by maximum likelihood.
- It can show: the rate is achieved by an estimator a practitioner would use; how it scales with γ; the size of the
  bias from fitting a reduced model with a leak to full-system data; what happens when ε√T is of order one.
- It cannot show: that no estimator does better on the full record. A record sampled near the fast time scale carries
  more (hand estimate, `condition_number.md`), and the bound in the paper is stated for Δ ≫ 1/γ only.
- Forcedness (second opinion, 2026-11-20): the full system's lag-Δ increment variance already matches the effective
  equation within about 5% (Gates V, V′), so an efficient estimator of the effective model landing near the effective
  model's bound is the easy region. The run is therefore built around three items that are not forced:
  **(B) bias against spread, (W) the weak regime, (K) the constant.**

## Established methods relied on, with read level
- Likelihood of a discretely observed diffusion by numerical solution of its Kolmogorov equation: Lo (1988,
  Econometric Theory 4) as I recall it; NOT read; cited from memory. The implementation here is a second-order
  birth–death discretisation of the generator with the exact transition matrix of that chain.
- Fitting a coarse-grained equation to multiscale data: Pavliotis–Stuart 2007 (arXiv:math/0603668v1; abstract,
  introduction and the loose statements of Thms 1.1–1.2 read): without subsampling the estimators converge to the
  unhomogenised coefficients; sampling between the two time scales removes the bias; an optimal sampling rate exists.
  Papavasiliou–Pavliotis–Stuart 2009 (arXiv:0806.3248v1; abstract and Thms 1.1–1.2 read): the drift estimator is
  asymptotically unbiased for averaging problems and biased for homogenisation problems unless subsampled.
  Krumscheid–Pavliotis–Kalliadasis 2013 (arXiv:1111.1916v3) and Kalliadasis–Krumscheid–Pavliotis 2015
  (arXiv:1409.1787v2): abstracts only; maximum likelihood and quadratic-variation estimators "can be strongly biased";
  their semi-parametric method estimates space-dependent drift and diffusion. Abdulle–Pavliotis–Zanoni 2022
  (arXiv:2104.10587v2): abstract only; for discrete observations "the unbiasedness of the estimator depends on the rate
  with which the observations are sampled"; filtering removes that dependence.
- These papers concern the *bias* of estimators of the O(1) coefficients of the coarse-grained equation. None was found
  to treat the *rate* for a parameter that enters only through the O(ε) correction. PDFs in `notes/literature/`.
- Owner of the paper's sampling-interval caveat (found by this reading): Pavliotis–Stuart 2007. Not yet cited in the
  paper; offered to the user.

## Step 1 (laptop): the exact discrete-sampling information of the effective model
Replaces the small-Δ formula of Gate K. Registered before running:
- prior: κ_u/γ tends to a constant in γ at fixed Δ; at Δ = 0.5 it lies within a factor 2 of Gate K's 0.73
  (κ_u = 2cκ_c = κ_c at c = 0.5); κ_u grows with Δ, roughly as √Δ while Δ is below the slow relaxation time;
- discretisation: halving the grid spacing changes κ_u by less than 1%; the chain's stationary law matches the
  analytic π ∝ (1/D)exp(∫f/D) within 1e-3 in L1; all rates positive.
If the bound does not grow with γ the instance in §4.5 is wrong and the paper needs a correction.

### Outcome of Step 1 (run locally 2026-11-20, `estimator_run.py table`, saved in `estimator_table.json`)
κ_u = sd(û)·√T for u = c², all five parameters unknown (κ_c = κ_u at c = 0.5):

| γ | Δ = 0.1 | Δ = 0.2 | Δ = 0.5 | Δ = 1.0 | κ_u/γ at Δ = 0.2 | T for sd(û) = u/10 at Δ = 0.2 |
|---|---|---|---|---|---|---|
| 15 | 17.5 | 20.0 | 28.7 | 47.8 | 1.33 | 6.4·10⁵ |
| 30 | 27.7 | 31.0 | 44.2 | 74.2 | 1.03 | 1.54·10⁶ |
| 60 | 49.1 | 54.8 | 78.1 | 132 | 0.91 | 4.8·10⁶ |
| 120 | 92.6 | 103 | 147 | 250 | 0.86 | 1.7·10⁷ |

- The bound grows as γ at every Δ; κ_u/γ is still falling toward its limit at these γ (local log–log slope 0.79 over
  15–120 at Δ = 0.2). The paper's "information of order 1/γ²" stands.
- Prior check: at Δ = 0.5 κ_u/γ is 1.92, 1.47, 1.30, 1.23. Within a factor 2 of Gate K's 0.73 for γ ≥ 60 and above it at
  γ = 15, 30. Gate K's small-Δ formula overstated the information by a factor of about 1.6 in κ at large γ.
  Growth with Δ is slower than √Δ below Δ = 0.5 and faster above.
- **Not anticipated:** at the record length where u is known to 10%, the time-scale ratio is known to 4% (column
  rel_eta), and u = w/η with w = ηu. The term (2pσ² + u)·sd(η̂)/η = 0.655 × 0.04 = 0.026 is the whole of sd(û) = 0.025.
  So the bound on the hidden coupling is set almost entirely by how well the record pins γ. Hand check, not a theorem.
- Discretisation: 401 against 801 grid points changes κ_u by less than 0.05%; chain stationary law against the analytic
  one differs by 1.1·10⁻⁴ in L1 at 401 points and 2.8·10⁻⁵ at 801; all rates positive. As registered.

## Step 2: the estimator and its known-answer tests
Estimator: maximum likelihood of the birth–death chain on the 401-point grid, data binned to the nearest grid point,
all five parameters free, û = ŵ/η̂ with the optimiser working in (ε₀, p, w = ηu, η, σ). Scoring steps with the predicted
correlation matrix, L-BFGS-B as fallback, central-difference gradient with step 0.01 predicted standard deviations.
(Two earlier versions were discarded before any registered run: a gradient step of 0.001 sat in the rounding noise of the
log-likelihood, and optimising in (u, η) needed hundreds of evaluations because the likelihood is banana-shaped there.
Three full-size known-answer replicates gave the same optimum under all three versions, to 10⁻⁴.)
Simulator of the full system: symmetric splitting, exact Ornstein–Uhlenbeck half-steps for y around an exact step of x
at frozen y, dt = min(10⁻³, 0.05/γ). One simulated set of paths is subsampled at Δ ∈ {0.1, 0.2, 0.5, 1.0}.

Cells: `notes/estimator_cells.json`. Seed 20261120. Registered before any of them was run at full size on the tower:

**V_chain** (data drawn from the fitted chain itself, γ = 30, T = 1.54·10⁶, R = 100). Pass if, at Δ = 0.2 and 0.5:
sd(û)/predicted ∈ [0.8, 1.2]; |mean(û) − u| < 3 standard errors; the same two for η̂; largest final gradient < 0.02;
start two standard deviations away gives the same optimum within 0.05 predicted sd in the 20 replicates that have it.
If it fails the code or the table is wrong: stop, interpret nothing else.
**V_fine** (data from a chain on a four times finer grid, binned): same two criteria for û. Tests binning and grid.

## Step 3 (tower): the full system
Regular cells F15, F30 (R = 100, sd(û) = u/10 predicted at Δ = 0.2), F60 (R = 60, same target), F120 (R = 40,
sd(û) = u/5), F30h (F30 with dt halved, R = 40). Weak cells W30, W60 (sd(û) = u predicted), W30m (sd(û) = u/3), three
starts each, best log-likelihood taken.

**(K) spread and constant. Close to forced; recorded, not counted as evidence beyond achievability.**
sd(û)/predicted ∈ [0.75, 1.3] in every regular cell at Δ ≥ 0.2; log–log slope of sd(û)√T against γ at Δ = 0.2 within
0.12 of the table's 0.79.

**(B) bias against spread. Not forced.** Hand prior ⟦HAND — unverified⟧ for the pseudo-true value u*: the lag-Δ
increment variance of the full system carries the fast-noise term at R·L² times the effective equation's value
(R = 1 − (1 − e^{−γΔ})/(γΔ), L² = (1 + 2p·1.1/γ)², both measured in Gates V, V′), and, by the same filtering argument but
untested, the deterministic lag term 4pσ²x²Δ/γ at R times its value. With η pinned by the drift the fit absorbs both
in û: **u*/u − 1 = R·L² − 1 − 2(1 − R)pσ²/u**. Unknown second-order drift terms add a slack of about ±3/γ.

| γ | Δ = 0.1 | Δ = 0.2 | Δ = 0.5 | Δ = 1.0 | slack |
|---|---|---|---|---|---|
| 15 | −1.21 | −0.62 | −0.08 | +0.12 | ±0.20 |
| 30 | −0.73 | −0.31 | −0.03 | +0.06 | ±0.10 |
| 60 | −0.37 | −0.15 | −0.02 | +0.03 | ±0.05 |
| 120 | −0.18 | −0.07 | −0.01 | +0.02 | ±0.025 |

Registered:
- B1: at each γ the relative bias of û rises monotonically with Δ over 0.1, 0.2, 0.5.
- B2: at Δ = 0.2 the bias is negative at every γ, shrinks in magnitude as γ grows, and exceeds one standard deviation
  of û in F15, F30 and F60. So at the record length where the spread says c is resolved, the estimate is wrong by more.
- B3: at Δ = 0.5 the bias is within ±0.1u for γ ≥ 30.
- B4: the measured relative bias lies within prior ± slack in at least 9 of the 12 cells with Δ ≤ 0.5. Fewer than 6:
  the hand model of the bias is wrong and is reported as such.
- dt: mean û in F30h and F30 agree within 2.5 standard errors of the difference at Δ = 0.2 and 0.5. If not, the
  simulator's time step is redone before anything is interpreted.

**(W) the weak regime. Not forced, with a hand expectation.** û = ŵ/η̂ and the relative error of η̂ is of order one, so
û is a ratio. Registered at Δ = 0.2: in W30 and W60 the tail ratio (q95 − median)/(median − q05) of û exceeds 1.5 or
its kurtosis exceeds 4, and the three starts end at estimates more than half a predicted standard deviation apart in
more than 20% of replicates. In F30 the tail ratio lies in [0.7, 1.4] and |skewness| < 0.6. W30m is descriptive only.

## What a result will be used for
Recorded here and reported. No edit to the paper without the user's word. If B2 holds, the proposal will be one rider
on §4.5's "for a record sampled at an interval Δ ≫ 1/γ", with the measured size, and the citation of Pavliotis–Stuart.

## Tower
`pmahon@tower.local` (user, 2026-11-20). Windows 11, Ryzen 5 5500 (6 cores, 12 threads), 48 GB, Python 3.12.10,
numpy 2.5.2, scipy 1.18.0; two NVIDIA cards idle but no GPU array library installed (torch is a CPU build). Nothing is
installed there by this work. Folder `C:\Users\pmahon\itr_estimator`. Six workers at below-normal priority.
Budget from the local benchmark (35 ns per path-step on the laptop): about 1.2·10¹² path-steps and 5,000 fits.

## Outcome of the known-answer cells (tower, 2026-11-20) and a change to the estimator made because of it
**V_chain passed.** sd(û)/predicted 1.05 (Δ = 0.2) and 1.09 (Δ = 0.5); bias −0.75 and −0.19 standard errors; η̂: 1.05,
1.07 and +1.28, +0.76; largest final gradient 4.7·10⁻³; the displaced start reaches the same optimum within 0.006
predicted sd. The estimator attains the exact bound on data from the chain it fits.
**V_fine failed.** Data from a chain on a four times finer grid, binned to 401 points and fitted there: û is biased by
+4.5 standard errors at Δ = 0.2 and +4.0 at Δ = 0.5 (about +4.5% of u, 0.45 predicted sd), η̂ by −3.9 and −3.1
(about −1.5%). The spreads are right (0.93, 0.96). Reading: the information table is stable under grid refinement, but the
point estimate carries an order-h² error of the 401-point generator, a relative error of order (f h/D)²/12 that grows
with |x| and so imitates the x² term that carries u. Hand estimate, consistent in size; not derived.
Operational note, no effect on results: the first launch of these cells was stopped after 50 replicates and resumed with
a faster sampler (one binary search per draw in place of a row scan; bit-identical count matrices, checked locally).

**Change, made before any full-system cell was run.** The estimator becomes the Richardson extrapolation of two fits of
the same data, on 401 and on 801 grid points: θ̂ = (4θ̂₈₀₁ − θ̂₄₀₁)/3, which removes the order-h² term. Weak cells keep
the 401-point fit alone, since a 4.5% bias is irrelevant where the spread is 100%. V_chain is not re-run: it tests the
401-point estimator on its own chain and stands. **V_fine is re-registered** as V_fine2 with data from a 3201-point
chain binned to both grids, same criteria: sd(û)/predicted ∈ [0.8, 1.2] and |bias| < 3 standard errors at Δ = 0.2 and
0.5, for the extrapolated estimate. Also recorded, descriptive: the bias of the 401 and 801 fits separately; if the
error is order h² the second is a quarter of the first. If V_fine2 fails the full-system cells are not run.

**V_fine2 passed (tower, 2026-11-20).** Extrapolated û: sd/predicted 0.94 (Δ = 0.2) and 1.01 (Δ = 0.5); bias −0.48 and
+0.55 standard errors (−0.45% and +0.80% of u); η̂: 0.94, 0.99 and +0.61, −0.02. The 401-point fit alone is biased by
+2.5% and +3.1%, the 801-point fit alone by +0.3% and +1.4%; each of those has a standard error of 1%, so their ratio
does not test the h² law. The full-system cells use the extrapolated estimator. Launched after this line was written.

## Checks added after a second opinion, while the full-system cells run (2026-11-20, before any F or W row was read)
- **The new simulator had not been checked against anything.** The known-answer cells test the estimator, and the
  splitting scheme differs from the Euler scheme behind Gates A, V and V′. Registered: with the new stepper at
  dt = 10⁻³ the increment-variance slope of Gate V at γ = 30, Δ = 0.2 is reproduced: r within 0.06 of 0.951 (2.5
  standard errors of the difference between two independent runs). If not, the tower run is stopped.
- **The time-step check is weaker than it looks.** F30h tests γ·dt = 0.03 against 0.015 with unpaired replicates (one
  standard error of the difference about 2% of u), while F60 and F120 run at γ·dt = 0.05. So every bias figure carries
  a floor of about 2% of u, and criterion B4 is soft for γ ≥ 60. F30 against F30h is read as soon as both are
  complete. If it is marginal a halved-step cell at γ = 60 is appended to the end of the cells file.
- **The analysis script predates two changes** and is corrected before any F or W row is read: it now knows V_fine2 and
  reports V_fine as superseded; it prints the final gradient and the displaced-start agreement for the F cells; and
  for the weak cells it reports the share of replicates with η̂ at its lower bound and the shape of û on the others.
  Reason for the last: when η̂ hits the bound û = ŵ/η̂ is of order 10³, so the registered tail-ratio and kurtosis
  criterion would pass because of the bound and could not fail. The registered criterion is still evaluated as
  written; the interior statistics are descriptive.
- Throughput on the tower: 53 s of simulation per F15 replicate with ten workers, as budgeted, but about 100 s of
  fitting per replicate, five times the estimate. New estimate for the whole run: about 3.7 hours.

## Parked for the step-back (user, 2026-11-20, while the run was going): "optimise identified algebras to minimise leakiness?"
Not started; no new thread opened while the batch runs. Assessment given in conversation:
- "Minimise the leak" has two readings that pull opposite ways. Small leak makes the claims in the identified algebra
  safe (little bias from fitting the reduced model) and makes the hidden content invisible. The leak is also the only
  source of information about the hidden content (spread ∝ 1/ε).
- What this run supplies, if it works: for one model class a computable pair (spread, bias) per design, here per
  sampling interval. Choosing the interval that minimises bias² + variance is the "optimal subsampling rate" of
  Pavliotis–Stuart 2007 (read at headline level).
- Sharper form that fits the paper: do not minimise the leak; choose record and conditions so that the target lies in
  the identified algebra (a rank condition at ε = 0, Prop 3) or so that c_g of eq:leakrate is small (a variance to
  minimise with a leak). From memory, unread: the second is c-optimal design (Elfving 1952); minimising the leak over
  reductions is closure theory (lumpability, Mori–Zwanzig, the variational approach for Markov processes).
- Distance: computing a leak needs the full model, which is the unknown in applications. So this is design within an
  assumed model class, not a general recipe.

**Time-step check, read as soon as F30 and F30h were complete (2026-11-21, run still going).** Mean û with dt = 10⁻³
against dt = 5·10⁻⁴: 0.4496 against 0.4559 at Δ = 0.2 (+0.76 standard errors of the difference) and 0.2396 against
0.2484 at Δ = 0.5 (+1.37). Both inside 2.5: **passed as registered.** The differences are +2.5% and +3.5% of u, so the
floor of about 2% of u on every bias figure stands, and both differences have the same sign. Final gradients 5·10⁻³ at
Δ ≥ 0.2.
Seen in passing while running this check, NOT yet evaluated against the registered criteria (that waits for the end of
the run and the fixed script): at γ = 30 the mean of û is 0.45 at Δ = 0.2, far above the true 0.25 and opposite in sign
to the hand prior; and at Δ = 0.1 some fits end with η̂ at its lower bound, where û = ŵ/η̂ is of order 10².

**Analysis change logged before any F or W row was evaluated (2026-11-21, run ended).** The time-step check showed that
at Δ = 0.1 some regular-cell fits end with η̂ at its lower bound, where û = ŵ/η̂ is of order 10². Means and spreads of û
in such a cell are driven by the bound, and they feed criteria B1 (monotonicity in Δ) and B4 (count inside the prior).
So the analysis now also reports, for every regular cell and Δ: the share of replicates with η̂ at the bound, the median
of û, and the relative bias of the median. A cell with any replicate at the bound is marked, its mean and spread are not
interpreted, and B1 and B4 are evaluated twice: as registered (means) and on medians. The registered verdicts are
reported as written; the median versions are descriptive.

## Outcome of the full-system cells (tower, run ended 2026-11-21 after 10,536 s; 860 replicates; analysis output in `notes/estimator_results/analysis_2026-11-21.txt`)

**Lead: the hand prediction of the bias was wrong, in sign, at short sampling intervals.** At Δ = 0.2 the estimate of
u = c² is too LARGE at every γ (registered prior: too small). B1, B2 and B4 fail; B3 passes.

Registered verdicts, as written:

| item | verdict | numbers |
|---|---|---|
| known-answer cells | V_chain PASS; V_fine FAIL (led to the two-grid estimator); V_fine2 PASS | above |
| time step | PASS | +0.76 and +1.37 se at Δ = 0.2, 0.5 |
| (K) spread within [0.75, 1.3] of the exact bound at every Δ ≥ 0.2 | **FAIL** | Δ = 0.2: 4.91, 1.60, 1.57, 1.53 (γ = 15, 30, 60, 120). Δ = 0.5: 0.82, 0.97, 1.02, 1.15, all inside. Δ = 1.0: 0.86, 0.88, 1.01 inside, 1.37 outside at γ = 120 (R = 40) |
| (K) log–log slope at Δ = 0.2 within 0.12 of 0.79 | **FAIL** | measured 0.28 |
| B1 bias rises with Δ | **FAIL** | it falls: large and positive at short Δ, slightly negative at long Δ |
| B2 at Δ = 0.2 negative, shrinking with γ, beyond one sd for γ ≤ 60 | **FAIL on sign** | +3.59, +0.80, +0.27, +0.19 of u; shrinking with γ holds; 7.3, 5.0, 1.7 sd for γ = 15, 30, 60 |
| B3 at Δ = 0.5 within ±0.1u for γ ≥ 30 | PASS | −0.04, −0.03, +0.07 (γ = 15: −0.14) |
| B4 at least 9 of 12 cells inside prior ± slack | **FAIL, hand model wrong** | 3 of 12 on means, 4 of 12 on medians |
| (W) W30 | PASS | tail ratio 5.2, kurtosis 47, starts disagree in 39% |
| (W) W60 | **FAIL** | tail ratio 4.6, kurtosis 48, but starts disagree in only 4% |
| (W) F30 regular | PASS | tail ratio 1.15, skewness +0.13 |

Bound-driven cells (η̂ at its lower bound): F15 at Δ = 0.1 (99% of fits) and F30 at Δ = 0.1 (4%). Their means and spreads
are not interpreted. Medians of û at Δ = 0.2: 1.13, 0.447, 0.318, 0.292 (true 0.25); at Δ = 0.5: 0.215, 0.240, 0.235,
0.253; at Δ = 1.0: 0.164, 0.216, 0.218, 0.247.

**What can be said for Δ = 0.5. This interval was singled out AFTER the results were seen; the registered spread
criterion covered every Δ ≥ 0.2 and failed.**
- At Δ = 0.5 this estimator's spread is 0.82 to 1.15 of the exact bound of the effective equation at all four γ;
  sd(û)√T is 23.6, 42.9, 79.7, 169 for γ = 15, 30, 60, 120. So the rate with its constant is ACHIEVED BY THIS ESTIMATOR at
  that interval. (Its log–log slope, about 0.94, was never registered and is not to be used in the paper.)
- At Δ = 0.5 the bias for γ ≥ 30 is NOT RESOLVED FROM ZERO: −4%, −3%, +7% on means (−4%, −6%, +1% on medians)
  against a time-step floor of about 2% of u measured only at γ = 30; γ = 60 and 120 ran at a time step that was never
  halved. At γ = 15 it is −14%.
- At a record length where the spread is of the size of u itself, û is a strongly right-skewed ratio (W30, W60, also
  on replicates away from the bound).

**What failed and what it relocates (compute, explain, relocate).**
- The hand model assumed the fit pins η = 1/γ without bias and absorbs all mismatch into û. It does not pin η.
  Post-hoc and descriptive, NOT registered (`estimator_results`, script in the session log): the median of η̂/η is
  0.31, 0.69, 0.86, 0.92 at Δ = 0.2 and 1.08, 1.03, 1.02, 0.98 at Δ = 0.5 for γ = 15, 30, 60, 120. With the observed
  η̂ in place of η the old variance-matching formula u = R(2pσ² + L²u₀)η/η̂ − 2pσ² reproduces the median û in all
  interior cells with γ ≥ 30 within 6% (e.g. 0.435 against 0.447; 0.309 against 0.318; 0.361 against 0.360) and in
  the γ = 15 cells within 5% to 15% (1.19 against 1.13; 0.182 against 0.215; 0.145 against 0.164). So the bias in the
  hidden coupling is ACCOUNTED FOR, post hoc, by the bias in the estimated time-scale ratio: at short lags the reduced
  model reads the separation as larger than it is. This is a description of the fits, not a tested claim.
- This matches the table's finding for the spread. For both spread and bias, γ is the bottleneck.
- Relocated question: why η̂ is biased low at short lags, and by how much as a function of Δ and γ (it is not a
  function of γΔ alone). No hand argument yet.
- The spread at Δ = 0.2 exceeds the bound by 1.5 to 4.9. Under misspecification the maximum-likelihood spread is not
  bound by the model's own information; not analysed further.
- W60: the multi-start disagreement criterion failed (4%); the shape criterion alone would have passed. The registered
  criterion was a conjunction and is reported as failed.
- Convergence: the largest final gradient in F15 at Δ = 0.2 is 0.022, just above the 0.02 used for the known-answer
  cells; the two starts there differ by 0.047 predicted sd. Elsewhere at Δ ≥ 0.2 it is at most 0.008.

**For the paper (proposals only; nothing edited).**
1. §4.5 footnote: replace "no estimator was run on the full system" by the Δ = 0.5 result with its constant, stated as
   achieved by one estimator at an interval chosen after the fact.
2. §4.5 and Limits: the rider on "for a record sampled at an interval Δ ≫ 1/γ". Measured: sampled at Δ = 0.2 the
   reduced-model estimate of c² is too large by 17% at γ = 120 and by a factor 4.5 at γ = 15, well beyond its error bar
   for γ ≤ 60; at Δ = 0.5 it is within 6% for γ ≥ 30. Cite Pavliotis–Stuart 2007 for the phenomenon.
3. The γ-bottleneck (hand check + this run) as one sentence: the record reads the hidden coupling only as a product
   with the time-scale ratio.

**Paper edits made 2026-11-21 on the user's word ("alright lets run those edits").** §4.5, Example A with a noisy fast
sector: the sentence "for a record sampled at an interval Δ ≫ 1/γ" is replaced by the product sentence (c enters only
as c²/γ), the sampling rider with Pavliotis–Stuart 2007, and the measured statements for Δ = 0.5 and Δ = 0.2; the
footnote now gives the estimator, the bound's constants at Δ = 0.5, the spread ratios and biases at both intervals, and
says Δ = 0.5 was singled out after the results were seen. Limits: one sentence replaced. The unregistered slope is not
in the paper. Backup `paper/core_before_estimator_edits.tex.bak`. 23 pages; detex words 9773 → 9927.

## Second tower batch (declared 2026-11-21; user: "feel free to use the spare cycles on tower to run anything")
**Why these runs.** (1) The paper now states biases at γ = 60 and 120, where the time step was never halved; the first
batch halved it only at γ = 30. (2) The edit says Δ ≫ 1/γ is not enough but does not say what is; a finer set of sampling
intervals maps bias and spread against Δ and tests which time scale sets the usable interval. No new system, no new
estimator, no new question beyond these two.

Cells, appended to `estimator_cells.json` so that the seeds of the first batch are unchanged:
- F60h: γ = 60, time step halved (4.17·10⁻⁴), T = 4.8·10⁶, R = 40, Δ ∈ {0.1, 0.2, 0.5, 1.0}.
- F120h: γ = 120, time step halved (2.08·10⁻⁴), T = 4.26·10⁶, R = 24, same Δ.
- G30: γ = 30, T = 1.54·10⁶, R = 60, Δ ∈ {0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0}.
- G60: γ = 60, T = 4.8·10⁶, R = 40, same eight Δ.

Registered before launch (analysis script `estimator_analyse2.py`, written before any of these rows exists):
- **Time step.** Mean û in F60h against F60 and in F120h against F120 agree within 2.5 standard errors of the
  difference at Δ = 0.2 and 0.5. The differences in % of u are reported as the floor at those γ.
- **Replication.** Mean û in G30 against F30 and in G60 against F60 agree within 2.5 standard errors at Δ = 0.2, 0.5.
- **P1 (nearly forced by the first batch).** The bias of the median falls monotonically in Δ over 0.2 … 0.6, at both γ.
- **P2 (nearly forced).** It changes sign between Δ = 0.3 and Δ = 0.6, at both γ.
- **P3 (the content: which scale).** The sign change at γ = 60 falls in the same interval of the Δ grid as at γ = 30,
  or one grid step below. Hand reason: at Δ = 0.2 the bias falls only from +79% to +27% when γ doubles, so the usable
  interval cannot shrink like 1/γ. If the sign change at γ = 60 sits at half the γ = 30 value or less, P3 fails and
  the fast scale sets the interval after all.
- **P4.** The Δ minimising bias² + variance, at each cell's record length, is 0.4, 0.5 or 0.6 at both γ.
- Prior guesses: sign change near Δ = 0.4 at γ = 30 and between 0.35 and 0.45 at γ = 60.
Budget: about 3.6 hours at ten workers. Results append to the same `results.jsonl`; one process only.

### Revision of the second batch before launch (second opinion, 2026-11-21; nothing had run)
- **F120h is dropped: it could not answer its question.** With 24 replicates one standard error of the difference to
  F120 is about 8% of u, so the registered pass would have meant "within 20% of u", the size of the effect at stake.
- **Time-step cells are now F60h (halved), F60d (doubled) and F120d (doubled), 40 replicates each.** One standard
  error of a difference to the default-step cell is about 3.2% of u at γ = 60 and 6.8% at γ = 120. If the scheme is
  second order and the default step carries an error e, the doubled step shows 3e and the halved step 0.75e. At two
  standard errors the doubled cells detect e ≥ 2.1% of u (γ = 60) and e ≥ 4.5% (γ = 120); the halved cell alone would
  need e ≥ 8.5%. Registered: |doubled − default| < 2.5 standard errors at Δ = 0.2 and 0.5 means the floor is below
  about 2.7% of u at γ = 60 and 5.7% at γ = 120. Otherwise e is estimated as (doubled − default)/3, and the ratio
  (doubled − default)/(default − halved) is read for the order of the scheme (4 for second order, 2 for first).
- **P3 is replaced.** The zero crossing sits where the bias is not resolved, so a few per cent of noise or floor
  moves it by a grid cell. Registered instead: let Δ₁₀ be the interval at which the bias of the median falls through
  +10% of u (linear interpolation on the grid). Then ρ = Δ₁₀(γ = 60)/Δ₁₀(γ = 30) exceeds 0.65. The fast scale alone
  would give 0.5, the slow scale alone 1. Prior guess 0.8. The zero crossing is reported as a description only.
- **P4 is a property of the design, not of the system:** the interval of least error depends on the record length by
  construction. It is reported for these record lengths only.
- Order of reading: the γ = 60 time-step result first, then the map, whose γ = 60 conclusions inherit that floor.
- A smoke test of the new intervals, the two new time steps and the second analysis script goes to a separate output
  file before the real launch.
- The paper's headline sentence was re-anchored on γ = 60 (+27% ± 2% at γΔ = 12) before this batch; the γ = 120
  figure (+19% ± 5%) is in the footnote with its error.

**Second batch launched 2026-11-21, 10:45 tower time** (220 replicates: F60d, F60h, F120d, G30, G60; ten workers at
below-normal priority; about 3.3 hours). Before launch: the new intervals, both new time steps and
`estimator_analyse2.py` were smoke-tested into a separate file (`smoke2.jsonl` on the tower; toy record length, numbers
meaningless, every code path ran, including the "no verdict" branch of the which-scale test). No row of the real
batch had been read when this was written. Watcher: fires when F60d and F60h are complete, so the γ = 60 time-step
result is read before the map.

### Second batch, time step at γ = 60 (read 2026-11-21, before any map row existed)
- Registered test (doubled against default within 2.5 se): **PASS** at Δ = 0.2 (+4.2% of u, +1.58 se) and Δ = 0.5
  (+2.6%, +0.91 se). So the step floor at γ = 60 is below about 2.7% of u at the default step, as registered.
- Doubled and halved cells both sit above the default cell by 4–5% at Δ = 0.2 and agree with each other
  (halved − doubled = +0.9% of u, +0.33 se; +1.2%, +0.38 se at Δ = 0.5). No dependence on the step is resolved. The
  order ratio printed by the script (−0.8, −0.7) is meaningless here, since both differences have the same sign; the
  scheme's order is not measured.
- Reading (post hoc): the default cell F60 sits low by chance (about 1.6 se). Seeds are independent across cells
  (SeedSequence of run seed, cell index, replicate); the two new cells correlate at −0.17 by replicate index.
- Pooled over F60, F60d, F60h (140 replicates), bias of the mean: **+29.9% ± 1.2%** at Δ = 0.2 and −1.3% ± 1.2% at
  Δ = 0.5. The paper states +27% ± 2% and −3% ± 2% from F60 alone: consistent with the pooled values, not a correction.

### Second batch, complete (finished on the tower in 8821 s; read 2026-11-21; output `estimator_results/analysis2_2026-11-21.txt`)
Registered verdicts, all **PASS**:
- Time step: F60d (+4.2%, +2.6% of u; under 1.6 se) and F120d (−1.3%, −1.4%; under 0.25 se) against default.
- Replication: G30 against F30 (+0.17, −0.19 se), G60 against F60 (+1.27, +0.97 se).
- P1 monotone fall over 0.2 … 0.6 at both γ. P2 one sign change, between 0.4 and 0.5, at both γ.
- P3 (re-registered): +10% crossing at Δ = 0.351 (γ = 30) and 0.301 (γ = 60); ratio 0.86 > 0.65. The fast scale
  alone would give 0.5. Prior guess 0.8.
- P4: least root-mean-square error at Δ = 0.5 at both γ (property of these record lengths).
Descriptive: at Δ ≥ 0.6 the bias turns negative and stays there (γ = 30: −15% to −18% of the median; γ = 60: −3% to
−7%). η̂/η rises through 1 between Δ = 0.4 and 0.5 at both γ.

**Correction to the paper (made).** §4.5 said the bias at Δ = 0.5 "is not resolved from zero for γ ≥ 30". False at
γ = 30 already in the first batch (−4.2% ± 1.4%, 3 se; the footnote's own numbers showed it). Pooled F30 + G30:
−4.3% ± 1.0%. Now reads "a few per cent: −4% at γ = 30 and not resolved from zero at γ = 60 and 120". Footnote: the
time-step clause now covers γ = 60 and 120, and pooled values are given. Backup `paper/core_before_batch2_correction.tex.bak`.
Pooled (all cells per γ): Δ = 0.2: +80.0 ± 1.4% (30), +30.2 ± 1.0% (60), +18.4 ± 3.2% (120); Δ = 0.5: −4.3 ± 1.0%,
−1.1 ± 1.0%, +6.0 ± 3.2% (median −0.2%).

**Proposal only, not edited:** the map (usable interval set mostly by the slow scale: the +10% crossing moves from
0.35 to 0.30 when γ doubles) could replace "So Δ ≫ 1/γ is not enough" with a measured statement. Two γ values only.

## Goodness-of-fit check (registered 2026-11-23, before any full-length run; user: "lets do those checks")
**Question.** At γ = 60 the fit of the effective equation to a record read every 0.2 overestimates c² by about 30%
(pooled +29.9 ± 1.2%). Would a check that uses only that record have flagged the fit? This decides whether the case is
"small backward error, large forward error, nothing on the record warns you", or one an ordinary fit check catches.

**Established method, with read level.** Deviance (likelihood-ratio) test of a fitted Markov transition law against the
observed transition table (Anderson–Goodman 1957; Billingsley 1961), and the Chapman–Kolmogorov check used to validate
Markov state models (confront the fitted model's multi-step law with the observed multi-step transitions; Prinz et al.
2011). All three are cited from memory and unread. They are used for naming only: the reference distribution here is not
the asymptotic χ², it is obtained by simulation through the identical pipeline (known-answer control), so validity does
not rest on those sources. Not used: probability-integral-transform tests (Hong–Li 2005, unread).

**Design** (`notes/gof_check.py`; smoke-tested at toy length into a scratch file, numbers meaningless).
- γ = 60, T = 4.8·10⁶, the record sampled every 0.1 and all lags (0.2, 0.4, 0.5, 1.0) taken from the same paths.
- FULL arm: 8 records of the full system (seeds independent of the earlier batches). REF arm: 30 records drawn from the
  effective model itself at the true parameters (chain on 3201 points, stepped at 0.1).
- In both arms: maximum-likelihood fit on the 401-point grid at a fit lag (single grid, no Richardson step, the same in
  both arms), then the deviance of a 20 × 20 coarse transition table (bins of equal stationary mass; expected counts
  conditional on the observed fine-grid starting counts; cells with expectation below 5 pooled within the row).
- Fit lag 0.2: confronted at lag 0.2 (one-step fit), 0.4 and 1.0 (Chapman–Kolmogorov, 2 and 5 steps).
  Fit lag 0.5: confronted at 0.5 and 1.0. The observer of the 0.2-record can form every one of these.
- **Flagged** = a full-arm deviance above the largest of the 30 reference deviances (a one-sided level of about 3%).
  Also reported: z-scores against the reference mean and spread.

**Forcedness and degenerate sizes.** Not forced: with 2.4·10⁷ transitions the test has power against tiny misfit, but the
fit has five free parameters and the bias itself is evidence that they absorb the short-lag discrepancy. Sparse cells
(jumps between wells within one lag) are pooled.

**Registered predictions (hand priors).**
- **G1, one-step fit at lag 0.2: flagged in at most 3 of 8.** Prior 0.6. Reason: the misfit at short lags enters as an
  x²-dependent change of the noise, and the model has two x²-dependent noise terms (u·η and the lag factor) whose
  trade-off can absorb it; the bias in u with a compensating bias in η is that absorption.
- **G2, Chapman–Kolmogorov at lag 1.0 from the lag-0.2 fit: flagged in at least 5 of 8.** Prior 0.6. Reason: the fit at
  0.2 puts η about 14% low, and estimates at lag 1.0 differ from those at 0.2 by more than a standard error.
- **G3, control at fit lag 0.5: one-step and two-step checks flagged in at most 2 of 8 each.** Prior 0.75.
- If G1 fails (the one-step check flags most records), the case is NOT "nothing on the record warns you", and the paper's
  footnote should say an ordinary deviance check detects the misspecification.
Scope: one system, one γ, one record length, one estimator, one coarse table. Nothing goes into the paper without the
user's word.

### Goodness-of-fit check: outcome (run finished and scored 2026-11-23; `estimator_results/gof_analysis_2026-11-23.txt`)
8 full-system records, 30 reference records, γ = 60, T = 4.8·10⁶. Registered verdicts:
- **G1 (one-step fit at lag 0.2 flagged in at most 3 of 8): HELD.** Flagged 0 of 8. Full-arm deviances 185–247 against a
  reference of mean 248, sd 28, max 304 (214 free cells).
- **G2 (Chapman–Kolmogorov at lag 1.0 from the lag-0.2 fit flagged in at least 5 of 8): FAILED.** Flagged 0 of 8 (also 0 of
  8 at lag 0.4). Full-arm deviances 299–359 against a reference of mean 330, sd 26, max 391. My prediction was wrong.
- **G3 (control at fit lag 0.5, at most 2 of 8 each): HELD.** Flagged 0 and 0.
- In this run the single-grid fit at lag 0.2 is biased by +42% in c² in the full arm against +6.5% in the reference arm
  (the reference's bias is the known 401-point grid bias). So a fit that is off by tens of per cent is not flagged by the
  deviance of a 20 × 20 transition table at the fit lag or at 2 and 5 times it.
**Two caveats, found on reading the output (not registered).**
1. The reference deviances sit about 35 above their free-cell count (248 against 214 at lag 0.2). The reference data are
   drawn on 3201 grid points and fitted on 401, so the reference arm carries a discretisation misfit of its own, which makes
   "above the reference maximum" a conservative flag. Against the nominal χ² the full arm is also unremarkable (mean 205
   on 214 cells at lag 0.2).
2. **No positive control.** The run does not show that this table can detect a misfit of this size at all. Before any
   sentence says the bias is undetectable from the record, a constrained fit (for example η fixed at its true value) should
   be shown to be flagged by the same statistic.
Nothing has been put in the paper.

### Positive control for the goodness-of-fit check (registered 2026-11-23, before computing either part; user: "proceed")
**Hand calculation first, which changes the design.** The exact information puts the standard deviation of c² at about a
tenth of its value for this record at lag 0.2. A displacement of the estimate by 30–40% is then three to four standard
deviations, worth roughly 10–15 units of log-likelihood ratio. The omnibus deviance of the 20 × 20 table has about 214
free cells and a spread near 28. A rise of 10–15 in a statistic with spread 28 cannot be flagged. So the "0 of 8" above is
what an omnibus table would give whether or not the record contains the information. Registered accordingly:
- **PC1 (power of the omnibus table).** Reference records (data drawn from the effective model at the true parameters,
  the same eight as reference replicates 0–7), fitted with c² forced to 0.355 (+42%, the full-arm mean) and the other four
  parameters free. **Prediction: the forced fit is flagged in at most 2 of 8 at each of lags 0.2, 0.4, 1.0.** Prior 0.8.
  If it holds, the omnibus table has no power at this effect size and its silence is withdrawn as evidence. Also reported:
  the likelihood ratio between the free and the forced fit (expected 10–15).
- **PC2 (a directed check from the fits already saved).** The dependence of the estimate on the lag, ĉ²(0.2) − ĉ²(0.5),
  per record, both lags from the same paths. Flagged = above the largest of the 30 reference differences.
  **Prediction: flagged in at least 3 of 8.** Prior 0.6. Known before registering: the arm means only (full +42% and
  +10.8%; reference +6.5% and +2.4%); no per-record difference or spread has been looked at.
- If PC2 flags most records, the record does warn, but only through a check aimed at the right thing: refit at another
  sampling interval and compare.

**PC2 outcome (scored 2026-11-23 from the saved fits).** Prediction (at least 3 of 8 flagged): **FAILED, 2 of 8.**
ĉ²(0.2) − ĉ²(0.5) in units of c²: reference mean +0.041, sd 0.120, max +0.321 (30 records); full arm
0.428, 0.127, 0.231, 0.261, 0.263, 0.288, 0.161, 0.740, i.e. z = 3.2, 0.7, 1.6, 1.8, 1.9, 2.1, 1.0, 5.9 against the
reference. Every full-arm difference is positive and their mean (+0.31) is far from the reference mean (about 6 standard
errors of a mean of 8), so the lag dependence is real; but a single record of this length exceeds the largest of 30
reference values only a quarter of the time. Reading: at the record length that gives c² to about 10–15%, comparing two
sampling intervals warns in some records and not in most.

**PC1 outcome (scored 2026-11-23; records 0–3 before a restart, 4–7 after, same seeds).** Prediction (forced fit
flagged in at most 2 of 8 at each of lags 0.2, 0.4, 1.0): **HELD: 1, 0, 1 of 8.** Both flags come from records whose
free fit already sat at the reference maximum (rep 3 at lag 0.2: deviance 307 against max 304, rise from forcing 3.3;
rep 1 at lag 1.0: 397 against 391, rise 6.1), not from the forced shift. Rise of the table deviance from forcing:
1.4–10.5 at lag 0.2, against a reference spread of about 28. Reading: the omnibus table has no power at this effect
size, so its "0 of 8" on the biased fit is withdrawn as evidence that the record holds no warning.
Secondary expectation (likelihood ratio 10–15): **NOT MET.** 2(l_free − l_fixed) = 13.1, 11.4, 3.8, 6.3, 10.6, 9.5,
1.4, 2.1 (mean 7.3); three of eight in range, five below. The forced value is 4.2 predicted sd from the truth, which
would give about 17 if the four free parameters absorbed nothing. Not explained yet: the gap between 17 and 7.3 points
to the free parameters compensating for the forced c² (a fibre-like direction in the fitted family) or to the predicted
sd being too small. Not checked; not in the paper.
