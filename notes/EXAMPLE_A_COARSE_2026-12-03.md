reviewed: false

# Example A, coarsely sampled record: information about γ (2026-12-03)

Open case left by `notes/BLOCKS_REVERSAL_CHECK.md`: the paper's coarse-record numbers for Example A (the I_γγ display
in the Appendix grid cell "§4.2 Information about the fibre", the 7.5% efficient share at γ = 10, Figure 3(b)) are
"unchecked against a simulation of a coarsely sampled record". Scripts and outputs: `notes/exampleA_coarse/`. Hand
mathematics is flagged ⟦HAND⟧.

## 1. Pre-registration (written 2026-12-03, before either route ran)

The only number computed before this section was written is the paper's own formula, by re-running
`notes/check_efficient_information.py` (Gate E). That is the prediction, not a result.

### System and coordinates

- Full system (eq:small with noise on x): dx = (ε₀x − b x z)dt + σ dW, dz = −γ(z − a x²)dt.
  Point of Figure 3: ε₀ = a = b = 1, σ = 0.45. σ is known.
- The law of x depends on (ε₀, ab, γ) only (the rescaling (a, b, z) ↦ (λa, b/λ, λz) is exact).
  Free parameters θ = (ε₀, ab, γ). Reduced coefficients (ε₀, ab); kernel coordinate γ.
- Record: x(kΔ), stationary. Information per unit time, I = lim I_T / T.
- **Coordinate: per unit γ throughout** (the paper's display is in γ). Per unit log γ multiply by γ².
  So ε² per unit log γ is I_γγ ∝ γ⁻⁴.
- Δ held **fixed** across γ: Δ = 1 and Δ = 2 (γΔ ≥ 10 at γ = 10, 20, 40). A Δ-scan at γ = 40 (Δ = 0.25, 0.5, 1, 2)
  is reported separately and is not used for slopes.

### Quantities

- **I^a(Δ, γ)**, route (a): the 3×3 Fisher information per unit time of x(kΔ) under the effective Itô equation
  eq:leakynoise, from its exact transition kernel on a grid (Markov generator Q of a birth–death chain,
  P = expm(QΔ), dP/dθ by `scipy.linalg.expm_frechet`), rate (1/Δ)Σ π_i Σ_j (∂P_ij)²/P_ij.
  - Entry I^a_γγ; efficient part S^a_γγ = 1/(I^a⁻¹)_γγ (Schur complement after ε₀ and ab).
  - Three variants: γ in the drift only (the paper's display counts this only), γ in the noise amplitude only, γ in
    both (the equation as written). "Both" is the effective-equation answer.
- **J^b(Δ, γ)**, route (b): the full two-dimensional system simulated finely, sampled at Δ. The fixed estimating
  function U = score of route (a)'s effective kernel at the nominal θ. Godambe information J = Hᵀ V⁻¹ H with
  H = ∂/∂θ_true E_θtrue[U] (common random numbers, central differences in each of ε₀, ab, γ) and V the long-run
  covariance of U (run sums; lag autocorrelations reported). Entry J^b_γγ and efficient part 1/(J^b⁻¹)_γγ.

What each route establishes:
- (a) is the hypothesis: it reads eq:leakynoise (Conjecture 1) at sampling Δ. It does not touch the full system.
- (b) uses the full system. J^b is a lower bound on the full system's coarse information (estimating-function bound).
  It equals I^a if the effective kernel is right to the order of its γ-derivative. It does not exclude extra
  information in the full record beyond what U captures.
- **On disagreement route (b) governs**, as a lower bound; route (a) is then the effective equation's error.

### Predictions from the paper's formula (Gate E, `check_efficient_information.py`, re-run 2026-12-03)

Per unit γ, per unit time. The display is "diagonal"; "efficient" is its Schur complement after ε₀ and ab, drift only.

| γ | display I_γγ | efficient | share |
|---|---|---|---|
| 10 | 4.960e−4 | 3.735e−5 | 0.075 |
| 20 | 3.425e−5 | 3.611e−6 | 0.105 |
| 40 | 2.243e−6 | 2.868e−7 | 0.128 |

The paper's formula has no Δ: the same prediction stands at Δ = 1 and Δ = 2. Slope of the display over γ ∈ [10, 40]:
−3.90.

Ceiling (not a prediction): the sampled full-system information cannot exceed the continuous-record Monte Carlo of
`BLOCKS_REVERSAL_CHECK.md` (8.37e−4 at γ = 10, 1.42e−5 at γ = 40).

### Defeat conditions

With "the value" meaning J^b where route (b) ran and I^a ("both") otherwise:
- **D1, order.** The fitted slope of log I_γγ against log γ over γ ∈ {10, 20, 40} at fixed Δ lies outside
  [−4.4, −3.6] → the order ε² per unit log γ fails at that Δ.
- **D2, value of the display.** The value / display lies outside [0.5, 2] at any γ ∈ {10, 20, 40} at Δ = 1 or Δ = 2 →
  the display fails at that Δ.
- **D3, efficient share.** The efficient share lies outside [0.5, 2] × the predicted share (at γ = 10 outside
  [3.75%, 15%]) → the 7.5% fails. The efficient value itself is also held to the factor-2 band.
- **D4, adequacy of the effective equation.** J^b_γγ / I^a_γγ outside [0.5, 2] → eq:leakynoise is not adequate
  at this sampling for this purpose; the route-(a) numbers are then not evidence.
- **D5, sanity.** Any value above the continuous-record ceiling → bug or the effective equation outside validity.
- **Figure 3(b)** shows the density of the drift-only continuous-record γγ entry and of its drift-only efficient part,
  labelled "for a record sampled coarser than 1/γ". If D2 or D3 fails, the caption's label fails with it.

Anchors for route (a), required before its numbers are read:
- the chain's stationary law matches exp(∫f/D)/D (D = σ_eff²/2) to < 1e−3 relative in total variation;
- an Ornstein–Uhlenbeck chain dx = −κx dt + s dW matches the exact AR(1) information in κ to < 1%;
- the drift-only variant tends to the display (4.96e−4 at γ = 10) as Δ → 0;
- doubling the grid moves I^a_γγ by < 2%.
Anchor for route (b): halving the step moves J^b_γγ by less than its standard error or 3%.

### Prior ⟦HAND⟧ (not a result)

- **Order.** eq:leakynoise depends on γ only through 1/γ, so every score in γ is (1/γ²) × an O(1) function, and any
  sampled information at fixed Δ is γ⁻⁴ × a Δ-dependent constant. Expect slope ≈ −4 in route (a). For the full system:
  over Δ ≫ 1/γ, ∫₀^Δ ∂_γ z dt ≈ −(1/γ²)[a x²]₀^Δ plus end pieces of size γ^(−5/2) from the rough filter (K(s) = −s e^{−γs}
  over a window 1/γ at each end). The leading piece is the speed factor that eq:leakynoise carries; the end pieces are
  smaller by γ^(−1/2). So expect slope −4 in route (b) too, with relative corrections possibly as large as γ^(−1/2)
  (30% at γ = 10).
- **Value.** The display counts the drift only, read with the continuous-record formula.
  - Sampling at Δ ≈ 1, about two relaxation times near the wells (rate 2ε₀), loses part of the drift information.
  - The noise amplitude σ(1 + 2abx²/γ) depends on γ. At Δ ≫ 1/γ that dependence is real: −b x(z − ax²) ≈
    (2abx²/γ)(ẋ₀dt + σdW) amplifies the increments. A sampled record gets roughly (1/(2Δ))E[(∂_γ log σ_eff²)²] ≈
    8a²b²E[x⁴]/(Δγ⁴) ≈ 8/(Δγ⁴) from it while Δ is below the relaxation time, less beyond. That is comparable to the
    display (4.96/γ⁴).
  - Net: the value at Δ = 1 lies between about 0.5 and 2.5 times the display. I put about even odds on D2 failing at
    Δ = 1, lower at Δ = 2.
- **Efficient share.** The x²-dependent noise amplitude cannot be imitated by (ε₀, ab) with σ known. If the noise part
  is a sizeable share of I_γγ, the efficient share is well above 7.5%. Prior about 75% that D3 fails (share > 15%).
- **Adequacy.** Expect J^b/I^a within [0.7, 1.3] at γ = 10, closer at γ = 40.

## 2. Results (2026-12-03, after section 1)

Scripts in `notes/exampleA_coarse/`: `route_a.py` (anchors and main), `route_b.py`, `route_a_large_gamma.py`
(supplementary, not registered), `repairs_check.py`. Outputs: `anchors.txt`, `route_a_N241.txt`, `route_a_N481.txt`,
`route_b_g*_N*.txt`, `route_a_large_gamma.txt`, score grids `scores_*.npz`. All values per unit γ, per unit time,
σ known, ε₀ = a = b = 1, σ = 0.45.

### Anchors

- Route (a), all passed:
  - chain stationary law against exp(∫f/D)/D: total variation 1.7e−4 (N = 241), 4.2e−5 (N = 481);
  - Ornstein–Uhlenbeck information in κ against the exact AR(1) value: ratio 1.0002 (N = 481) at Δ = 0.25, 1, 2;
  - drift-only variant as Δ → 0 at γ = 10: 3.63e−4, 4.44e−4, 4.80e−4, 4.92e−4 at Δ = 0.2, 0.1, 0.05, 0.025, tending
    to the display 4.960e−4 (efficient 3.70e−5 against 3.735e−5);
  - grid doubling 241 → 481 moves I^a_γγ by ≤ 0.3%.
- Route (b), step halving at γ = 10 (2000 runs × 200 time units each, independent noise): J^b_γγ at Δ = 1 moved from
  1.596e−4 ± 6.9e−6 to 1.443e−4 ± 4.5e−6 (−10%, 1.9 combined standard errors). The registered anchor (within one
  standard error or 3%) is **not met**. The spread between seeds at the same step is as large (1.51e−4, 1.60e−4,
  1.65e−4 at 4000, 2000, 1000 runs). A jackknife bias correction (20 groups; J is a quadratic form in a noisy H, so
  it is biased upward) moves every J^b and efficient value by at most 0.3%, so the spread is not that bias. I read it
  as Monte Carlo spread, with the jackknife standard error somewhat too small; it reaches no defeat band.
  (Rerun with the correction printed: `route_b_g*_N4000_jk.txt`, `route_b_g10_N2000_dt*_jk.txt`.)
- Ceiling: every value below the continuous-record Monte Carlo (8.37e−4 at γ = 10, 1.42e−5 at γ = 40). D5 not met.
- Compute: route (b) at γ = 40 with 4000 runs peaked at 1.09 GB resident, over the 1 GB cap; not repeated at that size.

### Route (a), the effective equation (N = 481)

| γ | Δ | I^a_γγ (both) | efficient | share | drift only: I_γγ | its share | noise only: I_γγ |
|---|---|---|---|---|---|---|---|
| 10 | 1 | 1.432e−4 | 9.60e−5 | 0.671 | 1.335e−4 | 0.081 | 4.92e−4 |
| 20 | 1 | 1.164e−5 | 7.20e−6 | 0.619 | 1.019e−5 | 0.106 | 3.80e−5 |
| 40 | 1 | 8.520e−7 | 4.93e−7 | 0.578 | 7.08e−7 | 0.124 | 2.68e−6 |
| 10 | 2 | 6.511e−5 | 2.61e−5 | 0.401 | 8.31e−5 | 0.074 | 2.81e−4 |
| 20 | 2 | 5.058e−6 | 1.88e−6 | 0.372 | 6.27e−6 | 0.098 | 2.11e−5 |
| 40 | 2 | 3.640e−7 | 1.27e−7 | 0.348 | 4.33e−7 | 0.114 | 1.46e−6 |
| 40 | 0.25 | 6.620e−6 | 6.21e−6 | 0.938 | 1.67e−6 | 0.124 | 1.07e−5 |
| 40 | 0.5 | 2.383e−6 | 1.94e−6 | 0.815 | 1.15e−6 | 0.125 | 5.26e−6 |

Slopes over γ ∈ {10, 20, 40}: I^a_γγ −3.70 (Δ = 1), −3.74 (Δ = 2); efficient −3.80, −3.84.

### Route (b), the full system (4000 runs × 200 time units per γ, 7 settings on common noise)

| γ | Δ | J^b_γγ ± se | J^b / I^a | efficient ± se | eff. / route (a) | share | H_γγ / I^a | V_γγ / I^a |
|---|---|---|---|---|---|---|---|---|
| 10 | 1 | 1.512e−4 ± 4.6e−6 | 1.056 | 1.029e−4 ± 4.1e−6 | 1.07 | 0.681 | 0.994 | 1.010 |
| 20 | 1 | 1.199e−5 ± 3.4e−7 | 1.030 | 7.40e−6 ± 3.3e−7 | 1.03 | 0.617 | 1.019 | 1.021 |
| 40 | 1 | 8.862e−7 ± 2.6e−8 | 1.040 | 4.86e−7 ± 2.4e−8 | 0.99 | 0.548 | 1.011 | 0.986 |
| 10 | 2 | 6.161e−5 ± 1.6e−6 | 0.946 | 1.98e−5 ± 2.6e−6 | 0.76 | 0.322 | 0.927 | 1.025 |
| 20 | 2 | 5.184e−6 ± 2.3e−7 | 1.025 | 1.91e−6 ± 2.1e−7 | 1.02 | 0.369 | 1.001 | 0.996 |
| 40 | 2 | 3.685e−7 ± 1.7e−8 | 1.012 | 1.09e−7 ± 1.3e−8 | 0.86 | 0.296 | 0.991 | 0.975 |
| 40 | 0.25 | 5.897e−6 ± 1.8e−7 | 0.891 | 5.22e−6 ± 1.4e−7 | 0.84 | 0.885 | 0.908 | 0.933 |
| 40 | 0.5 | 2.450e−6 ± 6.5e−8 | 1.028 | 1.96e−6 ± 6.3e−8 | 1.01 | 0.799 | 0.999 | 0.972 |

- Other runs (1000 and 2000 runs, other seeds, halved step) give J^b/I^a from 0.89 to 1.15 and efficient ratios from
  0.67 to 1.26.
- Score autocorrelations at lags 1 to 3 are all below 0.01.
- Under the full system the effective scores in ε₀ and ab have a nonzero mean: 0.031 ± 0.002 per transition at
  γ = 10, Δ = 1, falling to 0.004 ± 0.002 at γ = 40. Halving the step leaves it (0.032), so it is not the integrator.
  It is a misfit of the effective law in the reduced directions. It falls with γ; three points, the last within two
  standard errors of zero, do not fix the rate. The γ score has mean zero within error.
- The nonzero mean does not affect the bound. H is the derivative, in the true parameter, of the mean of a fixed
  statistic, so J = HᵀV⁻¹H bounds the full system's information (method of moments) whether or not that mean is zero.
- Slopes over γ ∈ {10, 20, 40}: J^b_γγ −3.71 (Δ = 1), −3.69 (Δ = 2); efficient −3.86, −3.75.

### Against the registered predictions

| γ | display | J^b, Δ = 1 (ratio) | J^b, Δ = 2 (ratio) | share predicted | share, Δ = 1 | share, Δ = 2 |
|---|---|---|---|---|---|---|
| 10 | 4.960e−4 | 1.51e−4 (0.30) | 6.16e−5 (0.12) | 0.075 | 0.68 | 0.32 |
| 20 | 3.425e−5 | 1.20e−5 (0.35) | 5.18e−6 (0.15) | 0.105 | 0.62 | 0.37 |
| 40 | 2.243e−6 | 8.86e−7 (0.40) | 3.68e−7 (0.16) | 0.128 | 0.55 | 0.30 |

Efficient value / predicted efficient value: 2.76, 2.05, 1.69 (Δ = 1); 0.53, 0.53, 0.38 (Δ = 2).

- **D1 (order) not met.** Slopes −3.71 and −3.69, inside [−4.4, −3.6]. That is 0.09 inside the edge. The slope's
  standard error is about 0.03 from the jackknife errors and about 0.05 from the spread between seeds. Route (a) gives
  −3.70 with no sampling error.
- **D2 (display) met** at every γ at both Δ. The ratio is 0.30 to 0.40 at Δ = 1 and 0.12 to 0.16 at Δ = 2.
- **D3 (efficient share) met** at every γ at both Δ. The share is 4 to 9 times the predicted one. The efficient value
  is outside the factor-2 band at γ = 10, 20 for Δ = 1 and at γ = 40 for Δ = 2.
- **D4 (adequacy) not met.** J^b/I^a is 0.89 to 1.15 across all runs. H and V each match route (a) within 9%.
- **D5 (sanity) not met.**

Supplementary, not registered (`route_a_large_gamma.txt`, route (a) only). γ⁴I^a_γγ at γ = 10, 20, 40, 80, 160, 320:
- Δ = 1: 1.43, 1.86, 2.18, 2.38, 2.49, 2.55, with the efficient share falling 0.67 → 0.535;
- Δ = 2: 0.65, 0.81, 0.93, 1.01, 1.05, 1.08, with the share 0.40 → 0.32;
- γ⁴ × display: 4.96, 5.48, 5.74, 5.87, 5.94, 5.97.
So the slope of −3.7 over [10, 40] is the approach to −4. The limit ratio to the display is about 0.43 at Δ = 1 and
0.18 at Δ = 2. These limits are route (a) only; route (b) stops at γ = 40.

## 3. Explanation by hand ⟦HAND⟧

- **Order.** eq:leakynoise depends on γ only through 1/γ, so each γ-score is (1/γ²) × a score in 1/γ, and the
  information at fixed Δ is γ⁻⁴ × c(Δ). The factors 1 + 2abx²/γ in the denominators give c(Δ) an O(1/γ) correction,
  which is why γ⁴I still rises from γ = 10 to 40 and the fitted slope is −3.7. The display's own slope is −3.90 for the
  same reason. In the full system, over an interval Δ ≫ 1/γ the γ-sensitivity of ∫b x z dt is −(1/γ²)Δ(ax²) plus end
  pieces of order γ^(−5/2). The first is the speed factor the effective equation carries. The route (b) slope agrees
  with route (a), so at these γ the end pieces do not show at the precision reached.
- **Why the display is too large.**
  - The display reads the drift with the continuous-record formula. Sampling loses most of that. The drift's γ-score
    is mostly a change of speed along the deterministic flow (the term 2abx²ẋ₀/γ). Near the wells the flow relaxes
    at rate 2ε₀ = 2, so after Δ = 1 the sample has forgotten most of how fast it got there. Drift alone, sampled at
    Δ = 1, keeps 1.33e−4 of 4.96e−4 (27%).
  - At Δ ≫ 1/γ the noise-amplitude term is real. With ξ = z − ax², dξ ≈ −γξ dt − 2ax dx, so ξ ≈ −(2ax/γ)ẋ and
    −bxξ ≈ (2abx²/γ)ẋ: increments, noise included, are amplified. Route (b) confirms the full system carries it.
    H_γγ matches I^a within 1% at Δ = 1 although the noise-amplitude part alone would be 3.4 times the total.
  - The two parts nearly cancel. Near a well, x is locally an Ornstein–Uhlenbeck process with rate κs and noise σs,
    s = 1 + 2abx²/γ. Its variance σ²s²/(2κs) = sσ²/(2κ) moves as s, while the noise alone would move it as s². So the
    speed-up of the drift cancels half the change in log variance and leaves a quarter of the information. Check:
    4.92e−4/4 = 1.23e−4 against 1.43e−4 (Δ = 1); 2.81e−4/4 = 0.70e−4 against 0.65e−4 (Δ = 2).
  - Δ ≫ 1/(2ε₀) makes each transition nearly a fresh draw, so information per unit time falls as 1/Δ: 1.43e−4 to
    0.65e−4 from Δ = 1 to 2 (ratio 2.2). The display has no Δ, so it cannot be right at more than one sampling.
- **Why the efficient share is large and falls with Δ** ⟦HAND, unverified⟧.
  - What γ changes at coarse sampling is mainly the spread about each well, by the factor s, with the wells left at
    ±√(ε₀/ab).
  - With σ known, (ε₀, ab) ↦ (ε₀/s, ab/s) also multiplies the spread by s and keeps the wells. But it slows the
    relaxation by 1/s and lowers the barrier. The efficient part is what the record says about relaxation and barrier
    crossing.
  - Relaxation shows less as Δ grows, so the share falls: 0.94, 0.82, 0.58, 0.35 at Δ = 0.25, 0.5, 1, 2 (γ = 40).
  - The paper's drift-only 7.5% is small for another reason. The drift score 2abx²ẋ₀ + 3abσ²x = 2ab(ε₀x³ − abx⁵) +
    3abσ²x lies mostly in the span of ∂_{ε₀}f ∝ x and ∂_{ab}f ∝ −x³ near |x| ≈ 1.

## 4. Verdict: PARTLY

- **Holds.** The order. At a fixed sampling interval coarser than 1/γ, the information about γ is of order ε² per
  unit log γ (I_γγ ∝ γ⁻⁴): slope −3.7 over γ ∈ [10, 40], tending to −4. The effective equation eq:leakynoise is
  adequate for it at γΔ ≥ 10: the full system matches route (a) within 15%, both in its sensitivity H and in its
  score variance V. That is also a new check of Conjecture 1 at the level of the sampled law's γ-derivative.
- **Fails: the display's value.** It depends on Δ, which the display lacks. At γ = 10 the full-system value is
  1.51e−4 (Δ = 1) and 6.2e−5 (Δ = 2), against 4.96e−4: 0.30 and 0.12 of the display. At γ = 40: 8.9e−7 and 3.7e−7
  against 2.24e−6. In route (a) γ⁴I_γγ is 1.43 at γ = 10 for Δ = 1, tending to about 2.6, and 0.65 for Δ = 2, tending to
  about 1.1 (the limits route (a) only).
- **Fails: the 7.5%.** The efficient share at γ = 10 is 68% (Δ = 1) or 32% (Δ = 2), not 7.5%. The efficient value is
  1.03e−4 or 2.0e−5, against 3.7e−5. In route (a) the γ-dependence of the noise amplitude carries most of it: with γ
  in the drift only the efficient value at Δ = 1 would be 1.07e−5. The display omits that dependence.
- **Fails: Figure 3(b)'s label.** Its dashed curves weight π by the drift-only γ-score. That is not the coarse
  record's information, which includes the noise amplitude and loses most of the drift part. The caption's "for a record
  sampled coarser than 1/γ" fails. `paper/fig_instantiated.py` asserts the 7.5% (line 172).
- **Not established.**
  - J^b is a lower bound on the full system's coarse information. Information in the full record beyond the effective
    score is not excluded. The hand estimate of the end pieces puts it at relative order γ^(−1/2) or below.
  - The step-halving anchor was not met at its registered tolerance; see the anchors above.
  - γ above 40 is route (a) only.
  - The estimator study named in Limits (`notes/estimator_plan.md`) is Example A with a noisy fast sector and a hidden
    coupling u, against the fitted chain's exact information. It does not use the display, so the Limits sentence on
    it needs no repair from this check.

Bearing on the why: the local view (the reduced pitchfork) sees the discarded fast variable only through how the
noise is amplified near the wells, not through the drift the paper pictured. Where the leak shows depends on how
coarsely the record is read.

## 5. Proposed repairs to core.tex (not applied)

The exact old and new strings for all six are in `notes/exampleA_coarse/repairs_check.py`. Below they are wrapped
for reading and item 1's display is elided, so copy from the script, not from here. Each old string occurs exactly once
in core.tex (`count == 1`; last run recorded at the end of this section). The old strings avoid the symbols being
renamed (K, S, Δ). The new strings avoid Δ by saying "interval", and avoid c, which the paper uses for the reduced
coefficients.

1. Example A grid cell, the coarse display:
   - old: `Sampled coarser than $1/\gamma$, with $\sigma$ known, the effective equation \eqref{eq:leakynoise} read with
     the continuous-record formula \parencite{kutoyants2004} gives` … [display] … `of order $\epsilon^{2}$ per unit of
     $\log\gamma$, the first row of Table~\ref{tab:rows}. Its numbers are unchecked against a simulation of a coarsely
     sampled record. At $\gamma=10$, with the values of Figure~\ref{fig:leak}, its efficient part is $7.5\%$ of the
     display, counting the drift only (\path{notes/check_efficient_information.py}).`
   - new: `Sampled at a fixed interval coarser than $1/\gamma$, with $\sigma$ known, the effective equation
     \eqref{eq:leakynoise} depends on $\gamma$ only through $1/\gamma$, in its drift and in its noise amplitude. So, to
     leading order, $I_{\gamma\gamma}(T)$ is $T/\gamma^{4}$ times a factor set by the interval: of order
     $\epsilon^{2}$ per unit of $\log\gamma$, the first row of Table~\ref{tab:rows}. With the values of
     Figure~\ref{fig:leak} and an interval of one unit of time, $\gamma^{4}I_{\gamma\gamma}/T$ is $1.4$ at
     $\gamma=10$ and tends to $2.6$ as $\gamma$ grows; with two units, $0.65$ and $1.1$.
     The efficient part is $67\%$ of the entry at $\gamma=10$ with one unit and $40\%$ with two. A simulation of the
     full system sampled the same way agrees for $\gamma$ from $10$ to $40$: within $15\%$ for the entry and $35\%$
     for its efficient part (\path{notes/exampleA_coarse/}).`
   - (Exact strings, display included, in `repairs_check.py`. This removes the only citation of kutoyants2004 in
     core.tex; biblatex then drops it from the bibliography.)
2. Same cell:
   - old: `At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is about 26 times the display, and the law`
   - new: `At $\gamma=40$ the continuous entry is about 16 times the entry sampled at an interval of one unit. At $\gamma=160$, with the
     values of Figure~\ref{fig:leak}, the law`
   - 1.42e−5 / 8.86e−7 = 16.0.
3. fig:leak caption, panel (b):
   - old: `(b) For a record sampled coarser than $1/\gamma$: the stationary density $\pi(x)$ of the effective equation
     \eqref{eq:leakynoise} with process noise $\sigma=0.45$ at $\gamma=10$, the density $\propto(\partial_\gamma
     f)^{2}\pi/D$ of the $\gamma\gamma$ entry of the drift's kernel block from \S\ref{sub:ex5} (dashed), and the density
     $\propto r^{2}\pi/D$ of its efficient part in \eqref{eq:efficient}, where`
   - new: `(b) The stationary density $\pi(x)$ of the effective equation \eqref{eq:leakynoise} with process noise
     $\sigma=0.45$ at $\gamma=10$, the density $\propto(\partial_\gamma f)^{2}\pi/D$ from the $\gamma$-derivative of its
     drift $f$ alone (dashed), and the density $\propto r^{2}\pi/D$, where`
   - Alternative, a structural change for the user: redraw (b) with the coarse record's density by start point,
     π(x)E[U_γ² | x] and its efficient analogue from route (a), or drop the dashed curves. `fig_instantiated.py` line
     172 asserts the 7.5% and would need the same change.
4. §4.2:
   - old: `a property of the reduction and of the record's sampling (Figure~\ref{fig:leak}, for a coarse record).`
   - new: `a property of the reduction and of the record's sampling.`
5. §4.2:
   - old: `and the second row for Example~A by Monte Carlo (\path{notes/blocks_reversal/}).`
   - new: `and for Example~A the second row by Monte Carlo (\path{notes/blocks_reversal/}) and the first by two routes
     (\path{notes/exampleA_coarse/}).`
6. Limits:
   - old: `and its worked rate for a coarse record on a conjectured generator (Conjecture~\ref{conj:leaky}).`
   - new: `and its worked rate for a coarse record on a conjectured generator (Conjecture~\ref{conj:leaky}), checked
     against a simulation of the full system for $\gamma$ from $10$ to $40$.`

Outside the paper, `doc/LOG.md` lines 31 and 371 quote the 7.5% as a current fact. That is history; flagged, not
proposed.

Last run of `repairs_check.py`, 2026-12-03 13:40:

```
1 count == 1: True (count 1) | new already present: 0
2 count == 1: True (count 1) | new already present: 0
3 count == 1: True (count 1) | new already present: 0
4 count == 1: True (count 1) | new already present: 0
5 count == 1: True (count 1) | new already present: 0
6 count == 1: True (count 1) | new already present: 0
```
