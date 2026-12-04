reviewed: false

# Example A, route (b): the spread between seeds and the time-step check (2026-12-03)

Open item: `notes/TARGETED_PASS_2026-12-03.md` item 4. At γ = 10, Δ = 1 the route-(b) efficient part of I_γγ, over
route (a)'s exact value, is 1.07 (4000 runs), 1.12 (2000), 1.26 (1000) at step dt = 0.02/γ and 1.05 (2000) at
dt = 0.01/γ. Step halving also moved the entry by −10% (Δ = 1) and −16% (Δ = 2). Background:
`notes/EXAMPLE_A_COARSE_2026-12-03.md` (§2 anchors), `notes/EXAMPLE_A_COARSE_REVERSAL_CHECK.md` (§6).
Scripts and text outputs: `notes/exampleA_coarse/spread/`. Per-run arrays: `notes/exampleA_coarse/spread_*.npz`
(git-ignored). Hand mathematics is flagged ⟦HAND⟧.

## 1. Pre-registration (written 2026-12-03, before any run in this note)

### Seen before writing this section

These are priors, not results.
- The four efficient ratios above and their jackknife standard errors (as ratios: 0.043, 0.050, 0.063 at 4000, 2000,
  1000 runs, dt = 0.02/γ; 0.049 at dt = 0.01/γ).
- The jackknife bias correction (20 groups, already in `route_b.py`) moves every J^b and efficient value by at most
  0.3% (`route_b_g*_jk.txt`).
- The reversal check's hand estimate of the integrator bias: about 1% (`EXAMPLE_A_COARSE_REVERSAL_CHECK.md` §6).
- Cost: 4000 runs at dt = 0.02/γ took 12 s and 560 MB resident (both Δ).

### Settled by reading the code ⟦HAND⟧, before any run

- In `route_b.py` the common random numbers are shared across the 7 parameter settings within a run (for the
  central differences in H), not across runs. Runs within a seed are separate columns of the normal draws: independent.
  Different seeds come from `default_rng(seed)`: independent.
- V is the covariance across runs of each run's score sum, divided by the transitions per run. Its standard error
  comes from the jackknife over groups of runs. Correlation within a run therefore cannot make the standard error too
  small, whatever the run length against the correlation time. What a short run can do is bias V (edge terms of
  order τ/T); that is a bias, not a standard-error error, and it does not depend on the number of runs.
- So the testable part of (ii) is: is the replicate standard deviation larger than the jackknife standard error, and
  are the per-run contributions heavy-tailed? A run has a few well switches; at a switch the 7 settings can
  decouple, which would put a large share of the variance of H in a few runs.

### Candidate explanations and their predictions

Write R_E = J^b_γγ / I^a_γγ (the entry) and R_S = (1/(J^b⁻¹)_γγ) / (1/(I^a⁻¹)_γγ) (the efficient part), both at
γ = 10, Δ = 1 unless stated. n = runs in an estimate.

- **(i) Plug-in bias of order 1/n.** E[R_S(n)] = R_S∞ + β/n.
  - To explain 1.26 (n = 1000) against 1.07 (n = 4000) needs β ≈ 0.19 / (1/1000 − 1/4000) ≈ 250, so
    E[R_S(500)] ≈ R_S∞ + 0.5.
  - ⟦HAND⟧ prior: a smooth plug-in's bias is about (relative SE)² times a constant of order one: 0.063² ≈ 0.004
    at n = 1000, so β ≈ 4, and up to about 15 with a large constant. The 0.3% jackknife correction at n = 4000 gives
    β ≈ 12. Prior that (i) explains the spread: 3%.
- **(ii) Standard errors too small.** The replicate standard deviation of R_S at fixed n exceeds the mean jackknife
  standard error by a factor κ > 1, and the per-run contributions to H_γγ are heavy-tailed. To make 1.26 vs 1.07 an
  ordinary (≤ 1.5 combined-SE) gap needs κ ≈ 1.6. Prior: 15%.
- **(iii) Time-step bias.** E[R(dt)] = R(0) + c·dt (weak order one: Euler–Maruyama on x, exact z at frozen x). The
  earlier pair suggests c·(0.01/γ) ≈ −0.10 on R_E; then the successive differences R(0.02) − R(0.01) and
  R(0.01) − R(0.005) are in ratio 2. The hand estimate says |c·dt| ≈ 1% at dt = 0.02/γ. (iii) bears only on the
  dt pair (1.12 → 1.05 for R_S, 1.115 → 1.008 for R_E); it cannot explain 1.26 vs 1.07, which share a step. Prior that
  a step effect ≥ 3% exists on R_E at Δ = 1: 35%.
- **(iv) Ordinary Monte Carlo spread, correct standard errors.** Signature: κ ≈ 1, no 1/n trend beyond noise, no step
  effect beyond noise. The 2.4 combined SE is the largest of six pairwise gaps among four estimates; for four
  equal-SE normal estimates the chance that the largest pairwise gap is ≥ 2.4 combined SE is about 10% ⟦HAND⟧.
  Prior: 45%. (Priors on (iii) and (iv) overlap: (iv) can hold for the n-spread while (iii) holds for the step pair.)

### Design

- System, estimator and score grids exactly as `route_b.py`: γ = 10, ε₀ = a = b = 1, σ = 0.45, T = 200 per run,
  burn-in 5, records every 0.25, Δ = 1 (primary) and Δ = 2 (secondary, from the same runs), relative steps
  (0.02, 0.02, 0.05) in (ε₀, ab, γ), route (a) grid N = 481.
- **Three time steps, coupled:** dt = 0.02/γ, 0.01/γ, 0.005/γ. Each run is integrated at all three from the same
  Brownian path (the coarser levels sum 2 or 4 fine increments), the standard coupling of multilevel Monte Carlo
  (Giles 2008). Each level's own law is exactly that of a separate run at that step; the coupling only makes the
  step differences precise. (0.04/γ is not usable: 0.25/0.004 is not an integer number of steps per record.)
- **Runs:** 32 chunks × 2000 runs = 64 000 runs per level, seeds 1001–1032, one process per chunk. Per run and level
  the script saves the 3 × 7 score means (each component at each setting) and the 3 score sums at the nominal
  setting. Those are all the Godambe estimator uses, so any subset of runs can be re-estimated exactly.
- **Replicates at each n:** disjoint sets of n consecutive runs. At n = 500, 1000, 2000, 4000 that gives 128, 64, 32
  and 16 independent replicates per level. Replicates at one n are independent; sets at different n are nested
  partitions of the same runs, so the n-comparison is paired.
- **Anchor through the real code path, before anything else:** the script in single-level mode with seed 2, 1000
  runs, dt = 0.02/γ must reproduce `route_b_g10_N1000.txt` (J_γγ 1.6501e−4, efficient 1.2075e−4) to the printed
  digits. If it does not, the run stops there.
- **Growing:** anchor; one coupled chunk of 500 runs (time and memory); one chunk of 2000; then the rest one chunk at
  a time. Each process wrapped `perl -e 'alarm shift; exec @ARGV' 600 python3 -I …`, under 1 GB.

### Estimators

- Per replicate: R_E, R_S exactly as `route_b.py` (Godambe J = HᵀV⁻¹H/Δ, efficient part 1/(J⁻¹)_γγ) and the
  20-group jackknife SE and jackknife bias-corrected value.
- **Replicate SE:** standard deviation over the independent replicates at that n. κ(n) = replicate SD / mean
  jackknife SE, with a 95% interval from the χ² law of the sample variance.
- **1/n trend (per level):** paired. For each 4000-run group g, D_g = (mean of its eight 500-run R_S) − R_S(g).
  E[D] = β(1/500 − 1/4000). β̂ = mean D / 0.00175, SE from the 16 groups. Also a weighted fit of the means at
  n = 500…4000 against 1/n, for display only.
- **Step effect:** per run-chunk, the paired differences R(0.02) − R(0.005) and R(0.01) − R(0.005) on each 4000-run
  group (16 groups); SE from their spread. Same for H_γγ/I^a and V_γγ/I^a, to locate any effect.
- **Pooled values:** R_E, R_S on all 64 000 runs per level, with the 20-group jackknife SE and a 32-chunk jackknife SE.
- **Tail check:** per run, h = (mean U_γ at γ+) − (mean U_γ at γ−). Share of Σ(h − h̄)² carried by the top 1% of
  runs; for a normal law it is about 5.7%.

### Minimum detectable effect

From the seen SEs (R_E 0.032, R_S 0.043 at 4000 runs, dt = 0.02/γ), unpaired, 64 000 runs per level: SE of a level
mean ≈ 0.008 (R_E), 0.011 (R_S). Unpaired SE of a step difference ≈ 0.011 (R_E), 0.015 (R_S); detectable at
2 SE with 80% power: about 3.2% (R_E) and 4.3% (R_S). Coupling can only shrink these; the realised paired SE is
reported and the realised minimum detectable effect (2.8 × paired SE) stated with it.

### Defeat conditions

- **(i) as a trend:** β̂ within 2 SE of 0 → no 1/n trend beyond noise; (i) defeated. **(i) as the explanation:**
  β̂ + 2 SE < 100 (the implied 1000-vs-4000 gap is under 0.075, less than 40% of the observed 0.19) → (i) defeated as
  the explanation of the spread, at every level.
- **(ii):** κ at n = 1000 and n = 4000 below 1.25 with 95% intervals containing 1 → defeated. Separately, a top-1%
  share above 15% is reported as heavy tails.
- **(iii):** at every level pair, the paired step differences in R_E and R_S at Δ = 1 within 2 SE of 0 → no step
  dependence beyond noise at the stated minimum detectable effect; (iii) defeated. If detected: order one is
  supported when the ratio of successive differences is within 2 SE of 2.
- **(iv):** defeated if (i) or (ii) holds, or if a step effect ≥ half of the earlier 10% (that is ≥ 5% on R_E between
  dt = 0.02/γ and 0.01/γ) is found.

### "Settled" and the reporting rule

- **The time-step question is settled** if (a) the 95% interval of the step effect between the two finest steps lies
  within ±3% on R_E and on R_S (Δ = 1), or (b) a detected effect follows order one and the zero-step extrapolation
  R₀ = 2R(0.005) − R(0.01) has SE ≤ 0.03. Otherwise not settled.
- **Agreement figure** at γ = 10, Δ = 1: R* = the finest-level pooled value if (iii) is defeated, else R₀. Figure =
  |R* − 1| + 2 SE, rounded up to a whole percent. Same rule for Δ = 2 (secondary).
- **Mapping to the sentence** (core.tex, grid cell §4.2): "its time-step check is not settled" is replaced only if
  settled, and then by a statement scoped to γ = 10. The efficient-part figure "7%" and its qualifier "in the largest
  runs" are replaced by the pooled figure if that is the better-supported number. "Within 15% for the entry" covers
  γ = 10–40 and both intervals from other runs; this study tests γ = 10 only, so it is kept unless a γ = 10 result
  falls outside 15%.

## 2. Results (2026-12-03, after section 1)

Outputs in `notes/exampleA_coarse/spread/`: `anchor.txt`, `sim_log.txt`, `analysis.txt` (registered), and three
post-hoc files marked below (`diag.txt`, `seed7.txt`, `single_check.txt`). Values are ratios to route (a), γ = 10.

### Anchor and runs

- `sim.py` (single mode, seed 2, 1000 runs, dt 0.02/γ) through `godambe.py` reproduces `route_b_g10_N1000.txt` to
  every printed digit: J_γγ 1.6501e−4 ± 6.9e−6, efficient 1.2075e−4 ± 6.0e−6 (Δ = 1); 6.9184e−5 ± 3.7e−6,
  3.2711e−5 ± 5.2e−6 (Δ = 2).
- 32 coupled chunks × 2000 runs (seeds 1001–1032), 64 000 runs per step, none failed. About 50 s per chunk, peak
  resident 698 MB.
- Seen before the other 28 chunks ran: a 4-chunk pass (seeds 1001–1004) to test the analysis code printed estimates
  (R_S ≈ 1.16 on 8000 runs) and the heavy tails. The study design was not changed after it; the post-hoc checks below
  were added because of the tails. A 500-run timing chunk (seed 999) was discarded.
- One code bug in `analyze.py` (the successive-difference line printed the wrong components) was fixed and the
  analysis re-run; the registered step-effect lines were not affected.

### (i) Plug-in bias in 1/n (Δ = 1)

Paired, 16 groups of 4000 runs. β is the 1/n coefficient in ratio units.

| step | β for R_E | β for R_S | R_S gap, 1000 vs 4000 runs |
|---|---|---|---|
| 0.02/γ | 6.2 ± 0.6 | 2.7 ± 0.4 | +0.0023 ± 0.0005 |
| 0.01/γ | 6.3 ± 0.6 | 2.5 ± 0.5 | +0.0021 ± 0.0005 |
| 0.005/γ | 6.2 ± 0.6 | 2.6 ± 0.5 | +0.0022 ± 0.0005 |

- A 1/n trend exists: β is 6 standard errors from 0. β + 2 SE ≤ 3.6 for R_S, against the 250 that the spread
  needs. **(i) holds as a trend and is defeated as the explanation.** It accounts for 0.002 of the 0.19 gap.
- The size matches the prior (β ≈ 4, and 12 from the old 0.3% jackknife correction).
- Jackknife bias-corrected R_S, mean over replicates at n = 500, 1000, 2000, 4000 (dt 0.005/γ): 1.0918, 1.0916,
  1.0914, 1.0911. Pooled 64 000 runs: 1.0912. Uncorrected means: 1.0961, 1.0939, 1.0925, 1.0917.
- Entry, same: corrected 1.0391, 1.0394, 1.0390, 1.0386, pooled 1.0390. Uncorrected 1.0510, 1.0453, 1.0418,
  1.0401.

### (ii) Standard errors (Δ = 1)

κ = replicate SD / mean jackknife SE, with 95% intervals.

| step | n | k | κ for R_E | κ for R_S | replicate SD of R_S |
|---|---|---|---|---|---|
| 0.02/γ | 500 | 128 | 0.99 [0.88, 1.13] | 1.18 [1.05, 1.34] | 0.130 |
| 0.02/γ | 1000 | 64 | 0.97 [0.82, 1.17] | 1.22 [1.04, 1.47] | 0.094 |
| 0.02/γ | 4000 | 16 | 0.89 [0.66, 1.38] | 1.14 [0.84, 1.76] | 0.047 |
| 0.01/γ | 1000 | 64 | 0.90 [0.77, 1.10] | 1.16 [0.99, 1.41] | 0.090 |
| 0.005/γ | 1000 | 64 | 0.90 [0.76, 1.09] | 1.15 [0.98, 1.40] | 0.090 |

(All n and steps in `analysis.txt`.)
- For the entry the jackknife SE is right or slightly large.
- For the efficient part κ is 1.06 to 1.22 in the coupled set. At n = 1000, dt 0.02/γ the interval excludes 1. By
  the registered rule **(ii) is not defeated** on the registered data, in this weak form. The three steps share noise
  and the n-sets are nested, so the rows are not independent; the χ² interval assumes normal replicates, which the
  tails below contradict.
- **Not replicated.** 64 000 uncoupled runs (post-hoc, below) give κ for R_S of 0.93, 0.87, 0.86 at n = 500, 1000,
  2000, with intervals containing 1. Across the two sets there is no consistent shortfall of the jackknife SE.
- The κ ≈ 1.6 needed to make the gap ordinary is excluded at n = 1000 in both sets (upper bounds 1.40–1.47 coupled,
  1.06 uncoupled).
- The jackknife SE also varies from replicate to replicate: its SD is 0.21 of its mean at n = 1000, against 0.16
  for a variance with 19 degrees of freedom ⟦HAND⟧. It correlates with the estimate, +0.40 to +0.50.
- **Tails.** Per run, h = (mean γ-score at γ+) − (mean at γ−). The top 1% of runs carry 57% of the variance of h
  (normal: 5.7%), with kurtosis 65 (Δ = 1). They are balanced in sign: they carry +0.9% of Σh. Dropping them moves
  R_S by less than 0.005.

### (iii) Time step (Δ = 1)

Pooled over 64 000 runs per step, paired by the coupling. SE from a delete-one-chunk jackknife over the 32 chunks.

| | dt 0.02/γ | dt 0.01/γ | dt 0.005/γ | R(0.02) − R(0.005) | R(0.01) − R(0.005) |
|---|---|---|---|---|---|
| R_E | 1.0366 ± 0.0061 | 1.0390 ± 0.0062 | 1.0391 ± 0.0061 | −0.0025 ± 0.0020 | −0.0000 ± 0.0012 |
| R_S | 1.0967 ± 0.0111 | 1.0928 ± 0.0115 | 1.0912 ± 0.0113 | +0.0055 ± 0.0036 | +0.0016 ± 0.0021 |
| H_γγ/I^a | 1.0035 | 1.0013 | 1.0000 | +0.0036 ± 0.0010 | +0.0013 ± 0.0007 |
| V_γγ/I^a | 1.0378 | 1.0328 | 1.0303 | +0.0075 ± 0.0002 | +0.0025 ± 0.0001 |

- R_E and R_S: every step difference is within 1.5 SE of 0. **(iii) is defeated**, at a realised minimum detectable
  effect (2.8 × paired SE) of 0.56% (R_E) and 1.0% (R_S) between dt 0.02/γ and 0.005/γ, and 0.34% and 0.59% between
  the two finest steps.
- The 95% interval of the effect between the two finest steps is [−0.24%, +0.24%] (R_E) and [−0.26%, +0.58%] (R_S).
  That is inside ±3%, so **the time-step question is settled** by criterion (a).
- The integrator's bias is resolved in V and H. V moves by 0.50% then 0.25% as the step halves: order one, 0.75%
  at dt 0.02/γ. H moves by 0.36%. That is the reversal check's ⟦HAND⟧ estimate of about 1%. In the ratios R_E and
  R_S these partly cancel.
- The earlier −10% (entry, seed 7, 2000 runs at each step) was Monte Carlo spread. Against the replicate SD at
  n = 2000 (0.035), 1.115 vs 1.008 is 2.1 SD apart, with the dt 0.02/γ value 2.2 SD above the mean.

### (iv) and the earlier values

- **By the registered rule (iv) is defeated**, because (ii) holds weakly on the registered data. That weak (ii) is
  not replicated (above). The substance of (iv) stands: no 1/n trend and no step effect of the needed size. The
  spread is Monte Carlo spread from heavy-tailed runs.
- Where the earlier dt 0.02/γ values sit among replicates of the same size. Pooled replicates of the coupled level 0
  and the 64 000 uncoupled runs (`earlier_values.txt`, post-hoc):

  | value | runs | replicates | at least as large | z (replicate SD) |
  |---|---|---|---|---|
  | R_S 1.258 | 1000 | 128 | 3.1% | +1.95 |
  | R_S 1.122 | 2000 | 64 | 31% | +0.45 |
  | R_S 1.072 | 4000 | 32 | 72% | −0.63 |
  | R_E 1.153 | 1000 | 128 | 0% | +2.06 |
  | R_E 1.115 | 2000 | 64 | 1.6% | +1.98 |
  | R_E 1.056 | 4000 | 32 | 31% | +0.53 |

  - With replicate SDs, R_S 1.258 vs 1.072 is 2.0 SD apart (2.4 with the jackknife SEs). The 1000-run set's
    jackknife SE (0.063) was below the mean jackknife SE at that size (0.077–0.079).
  - Two of the four earlier sets (seed 2 with 1000 runs, seed 7 with 2000 runs at dt 0.02/γ) sit near the top 2% of
    the replicate law. That is unusual (roughly 1% for two of four, before allowing for the selection: the item was
    opened because the values looked spread).
  - Small seeds are not special. Seeds 1–16 (2000 runs each, `smallseed.txt`) give R_E from 0.98 to 1.15 (seed 4:
    1.148), mean 1.057, SD 0.047. Their SD is larger than the coupled n = 2000 SD (0.035). With kurtosis near 70 an
    SD from 16–32 replicates is unstable, so the tail of the replicate law is not pinned down.
  - Reading: 1.07 was a low draw and 1.26 a high one, from a heavy-tailed law centred near 1.10.

### Post-hoc checks (not registered; added after the tails appeared, and after a review of section 2)

- **Well switches** (`diag.py`, 2000 runs, seed 2001, dt 0.02/γ). At the 0.25 records a run changes well about 12
  times in 200 time units. 3.2% of runs have the γ+ and γ− copies in different wells for more than 2% of the record.
  Those runs carry 75% (Δ = 1) and 79% (Δ = 2) of the variance of h. The 20 largest |h| all have such split spells
  (1–42% of the record). The ε₀± and ab± copies split at least once in 98% and 95% of runs.
- **The seed-7 runs** (`seed7.py`). `sim.py` reproduces both earlier seed-7 sets exactly (J_γγ 1.5963e−4 and
  1.4432e−4). In the dt 0.02/γ set at Δ = 1, one run carries 15% and five runs 37% of the variance of h. Dropping
  those five moves R_E from 1.115 to 1.099. At Δ = 2 the five largest runs in the ε₀ and ab columns carry 45–50%.
- **Coupled level 0 against route_b's own stream** (`single_check.py`, `uncoupled_check.py`; 64 000 uncoupled runs,
  seeds 3001–3016 and 4001–4016, dt 0.02/γ). The two laws are equal by construction (four fine normals summed).
  - Pooled, Δ = 1: R_E 1.0449 ± 0.0066 uncoupled vs 1.0366 ± 0.0061 coupled (+0.9 SE); R_S 1.0957 ± 0.0084 vs
    1.0967 ± 0.0111 (−0.1 SE).
  - Pooled, Δ = 2: R_E 0.952 ± 0.009 vs 0.932 ± 0.006 (+1.9 SE); R_S 0.863 ± 0.023 vs 0.849 ± 0.024.
  - The first 16 sets alone gave a 1.6-SE gap in R_E at Δ = 1; with all 32 it is 0.9 SE. Read as sampling.
  - κ for R_S from the uncoupled replicates: 0.93 [0.83, 1.07] (n = 500), 0.87 [0.74, 1.06] (1000), 0.86
    [0.69, 1.14] (2000). For R_E: 0.94, 0.88, 0.98.
- **All dt 0.02/γ runs pooled** (`pool_all.txt`; 160 000 runs: coupled level 0, seeds 1–16, 3001–3016, 4001–4016).
  Δ = 1: R_E 1.0434 ± 0.0043, R_S 1.0966 ± 0.0061. Δ = 2: R_E 0.943 ± 0.005, R_S 0.856 ± 0.014.
- **Run length** (`uncoupled_check.txt`, seeds 4001–4016). Each run's two halves are treated as windows of T = 100
  and compared with the whole runs (T = 200), paired by set:
  - V_γγ/I^a is 0.76% ± 0.43% lower at T = 100;
  - R_E is 0.86% ± 0.46% higher, and R_S 1.13% ± 0.53% higher;
  - H is identical by construction (the mean of the halves is the run mean).
  - V's edge bias is of order 1/T (the Bartlett term of a finite-window variance). So T = 200 may overstate R_E and
    R_S by about 0.9% and 1.1% against an infinite run. This is about 2 SE and not resolved. It is a systematic
    allowance, not a correction.
- **Not varied:** the difference steps (2%, 2%, 5%) and the score grid (N = 481). Route (a)'s own grid moved I^a by
  ≤ 0.3% (241 → 481).

### Δ = 2 (secondary)

- Pooled at dt 0.005/γ: R_E 0.931 ± 0.007, R_S 0.823 ± 0.026.
- Step: R_E moves +0.001 ± 0.003 between dt 0.02/γ and 0.005/γ. R_S moves +0.026 ± 0.009 (2.9 SE). Successive
  differences are 0.019 ± 0.007 and 0.007 ± 0.006. Zero-step extrapolation: R_S 0.816 ± 0.027.
- 1/n: β = 10.9 ± 1.0 (R_E), 7.2 ± 2.9 (R_S). κ for R_S 0.96–1.25 coupled, 0.92–1.06 uncoupled.
- Agreement figures by the rule: entry 8.3% → 9%; efficient part (zero-step) 18.4% + 5.4% → 24%. The paper makes no
  efficient-part claim at two units.

### The agreement figures (γ = 10, Δ = 1)

(iii) is defeated, so R* is the finest-step pooled value (registered rule).
- **Entry:** R_E = 1.0391 ± 0.0061 (64 000 runs). |R* − 1| + 2 SE = 5.1% → **6%**.
- **Efficient part:** R_S = 1.0912 ± 0.0113 (64 000 runs). 9.1% + 2.3% = 11.4% → **12%**. The SE comes three
  ways: 20-group jackknife 0.0110, 32-chunk jackknife 0.0113, and replicate SD/4 over 16 groups 0.0109.
- **Robust to the post-hoc checks.**
  - All 160 000 dt 0.02/γ runs give 5.2% and 10.9%.
  - Allowing the run-length term (−0.9%, −1.1%) lowers the point values and leaves the figures at or below 6% and
    12%.
- **The direction is not validated.** The point values put route (b) above route (a) by about 4% (entry) and 9%
  (efficient part). That reading needs the systematics bounded: run length (about 1%, unresolved), the difference
  steps and the score grid (not varied). It also needs the heavy-tailed sampling, where coupled and uncoupled pooled
  entries differ by 0.8%. If it held, J^b being a lower bound would mean the full record carries more efficient
  information about γ than eq:leakynoise gives. Recorded as a lead, not a finding.

## 3. Explanation by hand ⟦HAND⟧

- **Why the 1/n bias is small.**
  - J = HᵀV⁻¹H is quadratic in a noisy Ĥ, so E[Ĵ] − J is about the variance of Ĥ in the metric V⁻¹: of order
    (relative SE)² of the plug-in.
  - At 1000 runs the relative SE is about 5% (entry) and 9% (efficient part), so the bias is a few tenths of a
    percent. Observed: 0.62% and 0.26%.
  - A 19% bias would need a relative SE near 45%.
  - A short argument explains the size of β. β is therefore withdrawn as evidence of anything beyond this estimator.
- **Why the per-run sensitivities are heavy-tailed.**
  - H is a central difference with common random numbers. Within a well, the γ+ and γ− copies see the same noise
    and the well pulls both together, so they stay O(δγ) apart. Their difference in score mean is smooth in δγ.
  - Near the barrier top they separate at rate ε₀. When they straddle it, one copy crosses and the other does not.
    They then sit in different wells, O(1) apart, until a later crossing rejoins them.
  - The chance of a split at a crossing is proportional to δγ. Its effect on h = difference/(2δγ) is O(1/δγ). So
    the mean of h is fine, but its variance grows like 1/δγ instead of staying O(1).
  - This is the known behaviour of a common-random-numbers finite difference for a functional that is discontinuous
    along the path (Glasserman, *Monte Carlo Methods in Financial Engineering*, 2004, ch. 7; from memory, not re-read
    for this note).
  - The well-switch check bears this out: 3% of runs with split spells carry 75% of the variance.
- **Why the efficient part spreads more than the entry.** The 2% steps in ε₀ and ab move the barrier, so those
  copies split in 95–98% of runs. The efficient part 1/(J⁻¹)_γγ uses every column of H, so it takes in that noise
  as well. Replicate SD at 1000 runs: 0.082 (efficient part) against 0.052 (entry), pooled over both sets.
- **Why a single set's jackknife SE can mislead.**
  - With 20 groups, a few dominant runs fall in one or two groups. The variance estimate then rests on few effective
    observations: it is noisy and tracks whether the set drew a large run.
  - That gives the correlation of +0.46 between estimate and SE, and the spread of the SE (0.21 of its mean, against
    0.16 for 19 degrees of freedom).
  - On average it is about right (κ 0.86–1.22 across two independent sets).
- **Why the step barely matters.**
  - Over one step the exact-z update gives a low-frequency amplification (2abx²/γ)·γdt/(1 − e^{−γdt}) ≈
    (2abx²/γ) + abx²dt (reversal check §6). The offset is about 1% at dt = 0.02/γ and does not depend on γ at first
    order.
  - So V moves by about 1% (observed 0.75%, order one) and H much less (0.36%). The ratios move by less than their
    errors.
- **If the excess is real** ⟦HAND, unverified⟧. eq:leakynoise is correct to O(1/γ). The terms it drops change the
  γ-score by relative O(1/γ), about 10% at γ = 10 (reversal check §4, shared caveat). An excess of 4% and 9% would
  be of that size. Not checked: the systematics above, and whether it falls like 1/γ (the 4000-run sets at γ = 20
  and 40 are too noisy).

Bearing on the why: the spread came from how the estimator measures sensitivity across a barrier, not from the
reduction. With it accounted for, the reduced equation and the full system agree at γ = 10 to within 6% for the entry
and 12% for the efficient part. Whether the full record says slightly more about the discarded rate than the reduced
view (the 9% point value) is open.

## 4. Verdict

- **Explanation.**
  - The spread is Monte Carlo spread from heavy-tailed runs. The γ± copies split across the barrier in a few runs,
    and those few dominate the variance of the sensitivity H. A single set's jackknife SE is then noisy and moves with
    its estimate.
  - (i) holds as a trend but is defeated as the explanation: 1/n bias 0.26% at 1000 runs, against the 19% needed.
  - (ii): the registered coupled data show κ 1.06–1.22 for the efficient part (weak (ii)). It is not replicated by
    64 000 uncoupled runs (κ 0.86–0.93). No set allows the κ ≈ 1.6 that was needed.
  - (iii) is defeated, at a minimum detectable effect of 0.6% (entry) and 1.0% (efficient part).
  - The earlier values were draws from a law centred near 1.10. 1.26 was at about the 97th percentile, 1.07 at the
    28th. Seed 2's and seed 7's sets sit in the top 2–3%: unusual, not explained further.
- **Corrected figures, γ = 10, Δ = 1** (64 000 runs, dt 0.005/γ):
  - entry 1.039 ± 0.006, agreement figure 6%;
  - efficient part 1.091 ± 0.011, agreement figure 12%.
  - All 160 000 dt 0.02/γ runs: 1.043 ± 0.004 and 1.097 ± 0.006.
  - The direction (route (b) above route (a)) is not validated: about 1% run-length allowance, and the difference
    steps and grid not varied.
- **Time step: settled at γ = 10, Δ = 1.** Two halvings move R_E by −0.25 ± 0.20% and R_S by +0.55 ± 0.36%. The
  95% interval between the two finest steps is within ±0.6%.
- **Not settled here.**
  - γ = 20 and 40 rest on one 4000-run set each.
  - Δ = 2's efficient part has a detected step effect of 2.6% ± 0.9% (secondary; the paper makes no claim there).

## 5. Proposed change to core.tex (not applied)

Example A, "Information about the fibre" (§4.2 text, now prose after the restructure). The old string was checked
against the current core.tex with Python: `count == 1`.

- old:
  `A simulation of the full system sampled the same way agrees for $\gamma$ from $10$ to $40$: within $15\%$ for the entry and, in the largest runs at one unit, $7\%$ for the efficient part; its time-step check is not settled (\path{notes/exampleA_coarse/}).`
- new (recommended; the registered figures):
  `A simulation of the full system sampled the same way agrees for $\gamma$ from $10$ to $40$ within $15\%$ for the entry. At $\gamma=10$ and one unit, over $64\,000$ runs, it agrees within $6\%$ for the entry and $12\%$ for the efficient part, and a time step four times finer changes neither by more than its standard error (\path{notes/exampleA_coarse/}).`
- Alternative (not recommended; the direction is unvalidated): state the point values, "exceeds the effective
  equation by $4\%$ for the entry and $9\%$ for the efficient part". That needs the run-length, difference-step and
  grid checks first.
- Why it changes:
  - "7% ... in the largest runs" came from a low draw (1.07); the value is 1.09 ± 0.01.
  - The efficient-part figure for γ = 20 and 40 rested on single sets; it is dropped, not widened.
  - "not settled" is now settled at γ = 10.
- Unchanged: the Limits sentence "(within $15\%$ for the entry)" stays true. §4.2's pointer to `notes/exampleA_coarse/`
  stays.

Check run 2026-12-03, last, against the current core.tex (old and new parsed from this note): `old count == 1: True`
(count 1); new already present: 0.
