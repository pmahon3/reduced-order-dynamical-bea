reviewed: false

# Reversal check: the orders in eq:blocks (2026-12-03)

Hostile check of the challenge (STEP2_ASSUMED_ITEMS_2026-12-03.md, item 1; not opened until the numbers below were
in this file): with x recorded continuously the kernel block of eq:blocks is of order ε per unit log γ, not ε²; the
order ε² holds at a sampling interval Δ ≫ ε, but then L_⊥ is nearly zero; eq:blocks names no sampling. Paper read:
`paper/core.tex` §5.2 (eq:blocks, eq:efficient, eq:leakrate, lines 522–545), Limits (line 648), Appendix A
(eq:slowfast, eq:small, conj:leaky, the information bullet at line 799), Example C. Scripts:
`/Users/pmahon/.claude/jobs/898b1db8/tmp/reversal_blocks/`. Hand mathematics is flagged ⟦HAND⟧.

## 1. Pre-registration (written before any script ran)

### The case

Linear pair, in the averaging scaling (fast generator ∝ γ, so the fast variable keeps O(1) variance):

    dx = (−a x + b z) dt + √(2 D_x) dW₁
    dz = −γ (z − c x) dt + √(2 γ D_z) dW₂        ε = 1/γ, slow time units.

The paper's own linear check (`notes/check_averaging_correction.py`) uses fast noise √σ₂ with σ₂ fixed; that is the
case D_z = σ₂/(2γ), between the two cases run here. Two cases are run:
- **D_z = 0**, a deterministic fast sector, as in Example A;
- **D_z > 0**, averaging scaling.

The scaling (b, c, D_z) ↦ (b/λ, λc, λ²D_z) leaves the law of x exactly unchanged, so the law of x depends on
(κ, D_x, γ, u, B) with κ = a − bc, u = bc, B = b²D_z.

- **Reduced coefficients** (ε = 0): the OU process dx = −κ x dt + √(2D_x) dW. ρ = (κ, D_x).
- **Fibre / kernel coordinates:** log γ, u, B at fixed (κ, D_x).
- **Rank** ⟦HAND⟧: the spectrum of x is S(ω) = [2D_x(ω²+γ²) + 2γB] / [(γκ − ω²)² + ω²(κ+u+γ)²], four combinations
  (2D_x, γκ, κ+u+γ, 2D_xγ² + 2γB) of five parameters. One exact null direction, through γ, u, B and an O(ε) shift of
  κ. So the information with all five free is singular (structural), as Example C of the paper says.
- **Configurations reported:**
  - K1: free (κ, D_x, log γ); u, B known. Kernel block 1×1, L_⊥ its Schur complement.
  - K2: free (κ, D_x, log γ, u); B known. Kernel block 2×2; report the log γ entry of L_⊥ and its smallest eigenvalue.
- **"Per unit length":** per unit of slow time, I_1 = lim I_T/T. **Parametrisation:** kernel coordinate log γ, as the
  paper's Example A uses ("per unit of log γ"). Information in ε = 1/γ is γ² times information in log γ, so an order
  ε^p in log γ is ε^(p−2) in ε. The paper's ε² claim for log γ is ε⁰ in the coordinate ε itself.
- **D_x:** a continuous record fixes D_x by its quadratic variation, so it is taken as known under scheme (i). Under
  scheme (ii) L_⊥ is reported both with D_x known and with D_x free; the reduced model has D_x free.
- Parameter point: κ = 1, D_x = 1, u = 1 (a = 2), B ∈ {0, 1}; γ ∈ {10, 20, 40, 80, 160, 320}. Slopes fitted over
  γ ∈ [40, 320].

### Defeat conditions

Let L(γ) be the log γ diagonal entry of the kernel block per unit time, L_⊥(γ) its Schur complement after the free
reduced coefficients (and after u in K2). Slope = fitted d log L / d log γ.

- **Paper's ε² confirmed** under a scheme if the slope of L_⊥ lies in [−2.2, −1.8] and L_⊥/L tends to a nonzero
  constant (ratio > 0.05, slope of the ratio in [−0.2, 0.2]).
- **Challenge confirmed, scheme (i), x continuous:** slope of L and of L_⊥ in [−1.2, −0.8].
- **Challenge confirmed, scheme (ii), x sampled at Δ with γΔ ≥ 10:** slope of L in [−2.2, −1.8], and L_⊥/L falls with
  ε (ratio slope ≤ −0.5) or stays below 0.01.
- **Challenge defeated** on (i) if the L_⊥ slope is in [−2.2, −1.8]; on (ii) if L_⊥ is order ε² with a ratio to L that
  does not fall.
- Degenerate case u = 0 (no coupling, z feeds x only through B): with B = 0 the law of x does not depend on γ at all, so
  L = 0 exactly. Expected and not evidence.

### Prior ⟦HAND⟧ (not a result)

- (i) At ω = γs, log S = log(2D_x/ω²) + h(s)/γ + O(γ⁻²) with h of order u and B/D_x. So (γ∂_γ log S)² ~ γ⁻² over a
  band of width ~γ, and the Whittle integral (1/4π)∫(∂log S)² dω gives L ~ γ⁻¹ = ε, from ω ~ γ. The reduced scores
  live at ω ~ κ, so the cross term is small and L_⊥ ~ ε. The low band ω ~ κ adds only ε². Expect slope −1.
- (ii) At Δ ≫ 1/γ the fast pole is invisible (e^{−γΔ}). The sampled autocovariance is a slow exponential (A₁, λ₁)
  plus a lag-0 excess A₂. γ moves (A₁, λ₁) at O(ε), which gives L ~ ε², but with κ and D_x free that shift is imitated
  exactly by the reduced coefficients. What is left is A₂ and its γ-dependence, which I guess is O(ε²), so L_⊥ ~ ε⁴
  (slope ≈ −4) with D_x free. With D_x known the level shift D_x + B/γ cannot be imitated and L_⊥ ~ ε² for B > 0.
- Example A ⟦HAND⟧: the fast variable z = ∫γe^{−γs} a x²(t−s) ds is a filter of a rough path. ∂_γ z = ∫K(s) d(ax²)
  with K(s) = −s e^{−γs}, so Var ∂_γ z ~ (quadratic variation rate of ax²)·∫K² = O(γ⁻³), not the O(γ⁻⁴) of the smooth
  expansion. Expect the continuous-record γγ entry of Example A to fall as γ⁻³, order ε per unit log γ.

## 2. Results (2026-12-03, after the pre-registration above)

Terms used below:
- κ is the reduced relaxation rate and D_x the slow noise level.
- u = bc is the coupling strength through the fast variable.
- B = b²D_z is the fast noise felt by x. B = 0 means a deterministic fast sector, as in Example A.
- K1: log γ is the only unknown fibre coordinate. K2: the coupling u is unknown as well.

Point κ = 1, D_x = 1, u = 1. Information per unit slow time, kernel coordinate log γ. One deterministic computation
per entry (no Monte Carlo) except Example A. Scripts in `/Users/pmahon/.claude/jobs/898b1db8/tmp/reversal_blocks/`.

Three routes, built separately:
- (a) `whittle.py`: Whittle information (1/4π)∫∂log S ∂log S dω of the closed-form spectrum, analytic derivatives,
  adaptive quadrature. Continuous record, D_x known.
- (b) `kalman.py`: exact sampled likelihood through the steady-state Kalman filter of the exact discretisation
  (Van Loan), with the information from the stationary covariance of the filter-plus-sensitivity system. No spectrum is
  used. Central differences at h = 1e−4 and 3e−4, which agree. Valid for γΔ ≤ 20; beyond that the near-singular
  transition matrix breaks the Riccati solver (rows dropped).
- (c) `toeplitz.py`: exact Gaussian information ½tr(Σ⁻¹∂Σ Σ⁻¹∂Σ) of n samples, from the closed-form autocovariance
  (Lyapunov solution and matrix exponential), complex-step derivatives, rate [I(2n) − I(n)]/(nΔ), n = 200 or 400.
  Valid at any γΔ.

L_⊥ is computed directly along the least-favourable direction, not by subtracting two large numbers. The Schur
subtraction agrees with it wherever both are above rounding.

Cross-route agreement:
- (a) and (b) as Δ → 0: γ = 10, γΔ = 0.03: L = 1.8112e−2 (b) against 1.8116e−2 (a); L_⊥(K1) 1.5248e−2 against
  1.5252e−2. γ = 320: 7.7266e−4 against 7.7278e−4.
- (b) and (c) at γΔ ≤ 20, Δ = 0.25: γ = 80, L_⊥ with D_x free is 3.7884e−6 by both; γ = 40, 6.1107e−5 by both.

### Scheme (i): x recorded continuously (Whittle, D_x known)

| γ | L, B=0 | L_⊥ K1, B=0 | L_⊥ K2 (u free), B=0 | γ·L, B=0 | L, B=1 | L_⊥ K1, B=1 | γ·L, B=1 |
|---|---|---|---|---|---|---|---|
| 10 | 1.81e−2 | 1.53e−2 | 9.45e−3 | 0.181 | 5.53e−3 | 5.53e−3 | 0.055 |
| 40 | 5.74e−3 | 5.47e−3 | 2.90e−3 | 0.230 | 1.51e−3 | 1.51e−3 | 0.061 |
| 160 | 1.53e−3 | 1.51e−3 | 7.67e−4 | 0.245 | 3.88e−4 | 3.88e−4 | 0.062 |
| 320 | 7.73e−4 | 7.68e−4 | 3.87e−4 | 0.247 | 1.95e−4 | 1.95e−4 | 0.062 |

Fitted slopes over γ ∈ [40, 320]:
- B = 0: L −0.97, L_⊥ K1 −0.95, L_⊥ K2 (log γ) −0.97, smallest eigenvalue of K2 −0.98.
- B = 1: all −0.98 to −0.99.
- L_⊥/L → 1 (0.99 at γ = 320, B = 0).
- Cross block I_{κ,log γ}: γ·I → −0.49 (B = 0), so the cross term is of order ε.

So the kernel block and its efficient part are **order ε per unit log γ** (order ε⁻¹ per unit ε). This meets the
challenge's pre-registered condition (i) and defeats the paper's ε² on this scheme.

Where in frequency (`freqsplit.py`), γ = 320, B = 0, share of L_⊥:

| ω < 3 | 3 to γ/10 | γ/10 to γ | γ to 10γ | > 10γ |
|---|---|---|---|---|
| 0.009 | 0.222 | 0.693 | 0.075 | 0.001 |

B = 1 gives the same shares.

**Sampling at Δ = s/γ** (Kalman route, γ = 320; the product γ·L_⊥):

| γΔ | 0.03 | 0.3 | 3 | 10 | 20 |
|---|---|---|---|---|---|
| B = 0, D_x free | 0.246 | 0.242 | 0.086 | 0.0038 | 0.00044 |
| B = 0, D_x known | 0.246 | 0.243 | 0.198 | 0.127 | 0.076 |
| B = 1, D_x free | 0.062 | 0.061 | 0.022 | 0.00095 | 0.00011 |
| B = 1, D_x known | 0.062 | 0.062 | 0.050 | 0.032 | 0.019 |

- **D_x free:** the order-ε information survives while γΔ ≲ 1 and is gone by γΔ ≈ 10.
- **D_x known:** it declines slowly, roughly as 1/(γΔ) at large γΔ, and joins the fixed-Δ ε² row below.

At fixed Δ with D_x known, γ²·L_⊥ at γ = 320 is:

| Δ | 0.25 | 0.5 | 1 |
|---|---|---|---|
| B = 0 | 5.94 | 2.43 | 0.785 |
| B = 1 | 1.50 | 0.614 | 0.199 |

So the coarse-sampling coefficient L(Δ) grows roughly like Δ^{−1.3} to Δ^{−1.6} as Δ shrinks (κΔ is not small
at Δ = 1). The fixed-Δ ε² is not uniform in Δ.

### Scheme (ii): x sampled at fixed Δ, γΔ ≥ 10 (Toeplitz route; slopes over the rows with γΔ ≥ 10)

| Δ | B | slope L | slope L_⊥, D_x known | slope L_⊥, D_x free | L_⊥, D_x and u free |
|---|---|---|---|---|---|
| 0.5 | 0 | −1.84 | −1.83 | −4.03 | ≤ 2e−12 at γΔ = 10, then rounding (≈1e−29) |
| 1 | 0 | −1.85 | −1.85 | −4.08 | same |
| 0.5 | 1 | −1.89 | −1.89 | −4.07 | same |
| 1 | 1 | −1.94 | −1.95 | −4.14 | same |
| 0.25 | 0 | −1.81 | −1.80 | −4.01 | same (n = 400) |

The local slope of L on the last doubling (Δ = 1, B = 0) is −1.98. Numbers at Δ = 1, B = 0:

| γ | L | L_⊥, D_x known | L_⊥, D_x free |
|---|---|---|---|
| 40 | 5.54e−4 | 4.36e−4 | 1.69e−7 |
| 160 | 3.85e−5 | 3.02e−5 | 6.13e−10 |
| 320 | 9.78e−6 | 7.67e−6 | 3.79e−11 |

- **L:** order ε².
- **L_⊥, D_x free** (the reduced model's own coefficients): order ε⁴, so L_⊥/L ~ ε², which falls.
- **L_⊥, D_x known:** order ε², with L_⊥/L ≈ 0.78 (B = 0) or 0.97 (B = 1), which does not fall.
- **L_⊥ with u free as well:** zero to every order in ε, exponentially small in γΔ.

So on (ii) with D_x free the challenge's condition holds: L_⊥/L slope ≈ −2 against the threshold −0.5. With D_x
known the paper's ε² holds (ratio steady). The outcome on (ii) depends on whether the noise level is a free reduced
coefficient.

**Bookkeeping against the pre-registration.**
- The table's slopes are fitted over the rows with γΔ ≥ 10, not over the registered γ ∈ [40, 320].
- Refitted over the registered range, the D_x-known L_⊥ slopes are −1.89 / −1.94 (B = 0, Δ = 0.5 / 1) and
  −1.94 / −1.99 (B = 1). On the last doubling they are −1.96 to −1.99. The D_x-free slopes are −4.02 to −4.06.
- At Δ = 0.25 (B = 0) the D_x-known slope is −1.7985. That is just outside the registered window [−2.2, −1.8]. Its
  last-doubling slope is −1.92, so the window miss is pre-asymptotic. It does not change the reading.

### Example A, continuous record (`exampleA_continuous.py`, Monte Carlo)

Setting: ε₀ = a = b = 1, σ = 0.45, 200 runs × 20 slow times each, step 0.02/γ. The fast equation and its γ-sensitivity
are integrated exactly over each step. The quantity is the γγ Girsanov information E[(b x ∂_γ z)²]/σ².

| γ | I_γγ (MC) ± se | paper's line-799 formula | ⟦HAND⟧ a²b²E[x⁴]/γ³ | L_⊥/L |
|---|---|---|---|---|
| 10 | 8.37e−4 ± 1.6e−5 | 4.91e−4 | 1.01e−3 | 0.84 |
| 40 | 1.42e−5 ± 2.5e−7 | 2.16e−6 | 1.50e−5 | 0.95 |
| 160 | 2.34e−7 ± 3.6e−9 | 8.96e−9 | 2.35e−7 | 0.99 |

L_⊥/L is the share left after the scores of ε₀ and ab.
- **Slopes:** Monte Carlo −2.96, the paper's formula −3.95.
- **In log γ:** γ²I_γγ falls as ε¹, 6.0e−3 at γ = 160.
- **Size:** at γ = 160 the paper's display is 26 times too small.
- **Efficient share:** the efficient part is 84% to 99% of the block, not the 7.5% that line 799 gives at γ = 10.

The hand formula from the rough filter matches the Monte Carlo to 0.3% at γ = 160.

**Anchor for the Monte Carlo** (`anchor_linear_mc.py`). The same update loop and the same run count (200 runs × 20
slow times) were run on the linear pair with a deterministic fast sector. The results, against the exact Whittle
value:
- γ = 40: 3.5917e−6 ± 2.0e−8 against 3.5858e−6 (ratio 1.0017).
- γ = 160: 5.9931e−8 ± 1.7e−10 against 5.9722e−8 (1.0035).

Halving the step to 0.01/γ moves the linear value at γ = 40 to ratio 1.0036, and Example A at γ = 40 from 1.4206e−5 to
1.4232e−5 (+0.2%). So the loop is anchored to an exact route at 0.4%.

## 3. Explanation by hand ⟦HAND⟧

- **Linear case, continuous.** At frequencies between κ and γ, x moves with the effective diffusion of the reduced
  model, D_x(1 + O(ε)), or D_x + B/γ when the fast variable is noisy. Above γ the fast variable cannot follow, and x
  moves with its bare diffusion D_x, which the quadratic variation fixes exactly. So log S carries a step of height
  O(ε) at ω ≈ γ. Its γ-derivative is O(ε) over a band of width O(γ). The Whittle integral is O(ε²) × O(γ) = O(ε).
  - In plain words: a record fine enough to see time scales shorter than 1/γ compares the noise level at short and
    long scales, and the difference is the leak. There are about γT independent frequency cells in which to compare.
  - These frequencies are far above the band ω ~ κ where the reduced scores live, so the cross term is small and
    L_⊥ ≈ L.
  - 69% of L_⊥ sits in γ/10 < ω < γ and less than 1% at ω < 3.
- **Linear case, sampled at Δ ≫ 1/γ.**
  - The fast pole e^{−γΔ} is invisible. The sampled autocovariance is a slow exponential A₁e^{−λ₁τ} plus a lag-0
    excess A₂.
  - γ moves (λ₁, A₁) at O(ε). That gives L ~ ε², but κ and D_x can imitate any change of (λ₁, A₁): the corrected slow
    dynamics is still an OU process. This is the paper's own case "the leak only shifts the reduced coefficients".
  - What is left is A₂, of order ε², so L_⊥ ~ ε⁴. A₂ is also imitated once u is free, which leaves only
    exponentially small terms.
  - With D_x known, A₁λ₁ = D_x^eff ≠ D_x cannot be imitated, so L_⊥ ~ ε².
  - Its size: the record holds about 1/Δ increments per unit time, and each carries O(1) relative information on the
    apparent diffusion. The O(ε) shift of D_x^eff then gives L_⊥ ~ ε²/Δ.
  - At Δ ~ ε this is ε, the continuous value. The two schemes are one curve, and ε² at fixed Δ is its coarse end.
- **Example A, continuous.**
  - z = ∫γe^{−γs} a x²(t−s) ds filters a rough path. ∂_γ z = ∫K(s) d(ax²)(t−s) with K(s) = −s e^{−γs}, so
    Var ∂_γ z ≈ (4a²σ²x²)∫K² = a²σ²x²/γ³.
  - This gives I_γγ ≈ a²b²E[x⁴]/γ³, against the γ⁻⁴ of the smooth expansion.
  - Line 799 applies the continuous-record formula (Kutoyants) to the effective equation eq:leakynoise. That equation
    is valid only at resolutions coarser than 1/γ. Read at full resolution, it would also make γ exactly identified
    through the quadratic variation of its γ-dependent noise amplitude, which the true x does not have.
- **Whole state recorded** (line 542 and eq:pathdistance), linear pair ⟦HAND, unverified⟧.
  - Treating γ as a drift parameter only, the z equation gives E[γ²(z − cx)²]/(2γD_z) = γ/2 per unit log γ, order
    ε⁻¹.
  - In the averaging scaling used here the fast noise √(2γD_z) itself depends on γ. Then the quadratic variation of z
    fixes γD_z exactly, and with D_z known it fixes γ exactly.
  - With D_z = 0, as in Example A, the path of z fixes γ exactly.
  - "Whole state" at l.542 may instead mean the generic setting of eq:pathdistance. So this is a pointer, not a firm
    finding.

## 4. Verdict: PARTLY CONFIRMED

eq:blocks names no sampling scheme and no coordinate. Its order ε² for the kernel block holds only for a record that
does not resolve the fast time scale.

**Confirmed: x recorded continuously, or sampled at Δ ≲ 1/γ.**
- The kernel block and L_⊥ are of order ε per unit log γ, not ε²:
  - linear pair, deterministic or noisy fast sector, slopes −0.95 to −0.99;
  - Example A, one Monte Carlo route (200 runs × 20 slow times per γ, anchored to an exact route at 0.4%) plus a
    hand law: slope −2.96 in γ for I_γγ, so ε per unit log γ.
- The cross block stays of order ε.
- eq:leakrate is then not just loose but false as a lower bound. It sets a variance floor c²/(ε²T), and an efficient
  estimator can reach about c²/(εT), which is smaller by a factor ε.
- The line-799 numbers for Example A are wrong for a continuous record: in order, in size (26 times at γ = 160) and in
  efficient share (7.5% stated at γ = 10; 84% found). For a coarsely sampled record they are unchecked. That case is
  open; see below.

**Holds, as the paper says: sampled at fixed Δ with γΔ ≳ 10.** The kernel block L is of order ε²:
- slopes −1.81 to −1.98;
- last-doubling slopes −1.96 to −1.99.

Its coefficient is not uniform in Δ. It grows as Δ shrinks, roughly like 1/Δ, and meets the continuous order ε at
Δ ~ ε.

**The challenge's second leg is confirmed only in scope.** At coarse sampling the order of L_⊥ depends on which
coordinates are free:
- ε² with nonzero ratio to L (0.78 to 0.97) when the slow noise level is known and the kernel is log γ alone. This is
  the convention of the paper's Example A, "σ known".
- ε⁴ when the noise level is a free reduced coefficient.
- Zero to every order, exponentially small in γΔ, when a second kernel coordinate (u = bc) is also free.

"L_⊥ nearly zero" is the linear pair's property. There the corrected slow dynamics is still an OU process, so the
first-order leak only shifts the reduced coefficients. The paper already names that case as giving a singular L_⊥.
It is not a general feature of coarse sampling.

**Crossover.** At Δ = s/γ, γ·L_⊥ stays at its continuous value for s ≲ 1. After that it depends on the configuration.
- **D_x free:** it falls to about 1/3 at s = 3, 1/60 at s = 10 and 1/500 at s = 20, onto the fixed-Δ ε⁴ tail.
- **D_x known:** it falls slowly, to 0.8, 0.5 and 0.3 of the continuous value at s = 3, 10 and 20, roughly ε²/Δ.
  It meets the fixed-Δ ε² row.

### Corrected statement (proposed; for the user's judgment)

Name the kernel coordinate, here log γ; in the coordinate ε each kernel-block power drops by 2. Then, to leading
order in ε:

| Record | Kernel block | (I_T⁻¹)_ker | eq:leakrate | Resolution |
|---|---|---|---|---|
| sampled at Δ with Δ/ε ≫ 1 (in the linear pair, γΔ ≳ 10) | ε²L | L_⊥⁻¹/(ε²T) | Var ≥ c_g²/(ε²T) | ε√T large, where L_⊥ is nonsingular at this order |
| continuous, or Δ ≲ ε | εL_f | L_⊥⁻¹/(εT) | Var ≥ c_g²/(εT) | εT large |

- In both rows the reduced block is I_C and the cross block is εC.
- L_f comes from frequencies of order 1/ε: the crossover between the bare noise level and the effective one.
- L_⊥ = L_f + O(ε) in the continuous row.
- Between the two rows the order depends on what is free.
  - With the noise level known it is one curve, about ε²L(Δ) with L(Δ) growing roughly like 1/Δ. The first row is
    its fixed-Δ end and the second its Δ ~ ε end. So the first row's constant is not uniform in Δ.
  - With the noise level free the order-ε part dies within a few units of Δ/ε, leaving ε⁴ in the linear pair.
- ⟦HAND, unverified⟧ With the whole state recorded the kernel block looks larger still: order 1/ε, or exact
  identification of γ through quadratic variation or a deterministic fast path. This is a pointer only.

### What it means for eq:leakrate and the ε√T regime

- On a continuous record the regime variable is εT, not ε²T. The record resolves the kernel once T ≫ 1/ε, sooner than
  the paper says. But eq:leakrate's floor c_g²/(ε²T) is wrong, too high by a factor 1/ε.
- At coarse sampling ε√T is right where L_⊥ is nonsingular at order ε², which needs the noise level known in the
  linear pair. Where the leak only shifts the reduced coefficients, the paper's own clause "it may at a higher order
  or never" applies. In the linear pair with the noise level free that order is ε⁴, so ε²√T sets the regime.
- Example A sampled coarsely is still open. Its x⁵ part cannot be absorbed by (ε₀, ab), so ⟦HAND, unverified⟧ L_⊥ is
  probably of order ε² there even with σ free. Not computed here.

### Sentences in core.tex that assert the old claim (line numbers of 2026-12-03)

- **l.525–528**, eq:blocks: "I_T(θ)=T( I_C, εCᵀ; εC, ε²L )" and "a stiff block, a leak block of order ε² and a cross
  block of order ε." It names no sampling and no coordinate.
- **l.530**, eq:efficient: "(I_T⁻¹)_ker = (1/(Tε²)) L_⊥⁻¹".
- **l.535–538**, eq:leakrate: "Var ĝ ≥ c_g²/(ε²T) … valid when ε√T is large" and "Where D_ker g lies in the range of
  L_⊥ the record resolves g once ε√T is large."
- **l.542**: "Let I_1 = lim I_T/T be the information per unit length of what is recorded, at its sampling, where the
  limit is finite. To leading order in ε it is the bracket of eq:blocks." The phrase "at its sampling" names the
  dependence, but the next sentence asserts the ε² bracket for every sampling.
  - Not in the firm list: "With the whole state recorded, drift parameters and a stationary record, eq:pathdistance
    gives I_1 in closed form." ⟦HAND, unverified⟧ in the slow–fast case that closed form is probably not of the ε²
    form. To be checked.
- **l.545**: "c_g²/(ε²T) = (cond_g unc)² to leading order in ε".
- **l.562**: "…which is c_g of eq:leakrate when JᵀJ = I_1". The proposition's algebra (eq:blocksJ, eq:split) is
  correct for a given block form. Only its identification with I_1 inherits the order.
- **l.597**: "whole record, units above: A = I_C, C, L of eq:blocks".
- **l.602–605**, eq:reach: "ε‖L_⊥^{1/2}Δk‖ ≤ 2unc … closes to a length of order unc/ε along them". On a continuous
  record this is unc/√ε.
- **l.610**, eq:fic: "Q = ε⁻²L_⊥⁻¹".
- **l.648**, Limits: "eq:leakrate holds when ε√T is large."
- **l.656**, Conclusion table: "of order 1/ε where the leak reaches g". On a continuous record this is 1/√ε.
- **l.795–799**, Example A bullet: "a stationary record with process noise σ on x carries O(T)…", the displayed
  I_γγ(T) ≈ (T/γ⁴)E_π[…], "Per unit of log γ this is of order ε² with ε = 1/γ, the scaling of eq:blocks", and "At
  γ = 10 … it is 7.5% of the display".
  - The bullet ends: "a record finer than 1/γ sees the filtered fast fluctuations directly". That clause is attached to
    the noise amplitude. It does not withdraw the drift computation, which is the continuous-record Kutoyants formula
    applied to an equation valid only coarser than 1/γ.
- **l.805**, fig:leak caption: "the density ∝ (∂_γ f)²π/D of the γγ entry … and the density ∝ r²π/D of its efficient
  part". It inherits the same continuous-record drift computation.
- **Partly scoped already:**
  - l.538 "for the assumed expansion of the score";
  - l.648 "The approximate grade rests on an expansion of the score in ε that is assumed and not derived";
  - l.520 (§5.1) "A record long enough … resolves a functional in the approximate grade at the rate the leak sets".
  - These hedge the expansion's existence, not its order or its dependence on sampling.

## 5. Comparison with STEP2_ASSUMED_ITEMS_2026-12-03.md, item 1 (read after §§2–4 were written)

**Agreements:**
- Continuous record: order ε per unit log γ. Their γ²I_γγ values (1.8116e−2, 5.7372e−3, 1.5289e−3, 7.7278e−4 at
  γ = 10, 40, 160, 320) equal mine at B = 0 to every digit shown. Their point (κ = 2, a = b = 1, D = ½) has the same
  reduced rate κ − ab = 1 and the same coupling ab = 1 as mine. The log γ information does not depend on the noise
  scale when B = 0. So the agreement is between independent code at the same effective point.
- The mechanism: the crossover between the apparent diffusion D_eff and the bare D near ω ~ γ. The effective equation
  is mutually singular with the true law on a continuous record.
- Coarse sampling: L of order ε², approached slowly in γΔ.
- The coordinate matters: log γ against ε, a factor γ².
- eq:blocks and eq:leakrate need a sampling hypothesis and a named coordinate.

**Conflicts or refinements:**
1. **"L_⊥ is zero" at coarse sampling (their P1).** Their nuisance set was κ, ab and D. Here ab = u is a second
   kernel coordinate, not a reduced coefficient (the reduced rate is κ − ab). I reproduce their result in that
   configuration: exponentially small, at rounding beyond γΔ ≈ 20. With u known, which leaves a one-dimensional
   kernel:
   - L_⊥ ~ ε⁴ with D free;
   - L_⊥ ~ ε² with D known, at a ratio 0.78 to 0.97 to L.

   So their line "The linear pair cannot decide this, because there L_⊥ = 0" is too strong. Under the paper's own
   convention (noise known, kernel log γ alone) the linear pair supports ε² at coarse sampling. Their outcome-table
   phrase "L_⊥ is zero up to terms that fall about tenfold per unit of γΔ" holds only for the two-dimensional kernel.
2. **Example A, continuous.** They checked the linear deterministic case by Girsanov. I added a Monte Carlo of Example
   A itself:
   - I_γγ ∝ γ^{−2.96};
   - the hand law a²b²E[x⁴]/γ³ fits to 0.3%;
   - the efficient share is 84% to 99%.

   So the line-799 numbers (order, size and the 7.5% share) are wrong for a continuous record, not merely unchecked.
   For a coarse record they remain unchecked, as their note says.
3. **Whole-state records** (l.542). Not in their note. ⟦HAND, unverified⟧ larger than ε², a pointer only.
4. **eq:leakrate on a continuous record.** They say the block is "larger". I add that this makes the stated variance
   floor false, not merely loose.

Their estimator and bias discussion (lines 84–96) was not checked here.

## 6. Bearing on the why

What a reduced description hides depends on the record's resolution as well as its length. A record that resolves the
fast scale sees the hidden coordinate through the mismatch between short-scale and long-scale noise, at order ε. A
coarse record sees it only through the corrected slow law, at order ε², or not at all when that correction is itself
a change of the reduced coefficients. So "local views add up" is resolution-relative. Whether a coarse view can be
completed depends on whether the finer view was recorded.
