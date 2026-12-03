reviewed: false

# Example A, coarse record: independent reversal check (2026-12-03)

Claim under test: `notes/EXAMPLE_A_COARSE_2026-12-03.md`. Paper: `paper/core.tex`, Example A, grid cell §4.2, Figure 3(b).
Checker's own code: `notes/exampleA_coarse/check/`.

**Provenance.** Done blind (before reading the claim's note, scripts or outputs): the defeat conditions (§1),
`fp_fisher.py`, `run_check.py`, the OU anchors, the main table, grid refinement, the Δ → 0 limit and the γ/Δ scan.
Done after reading the claim's note: `cn_route.py` (the second numerical method), `noise_only.py`, the hand
explanation (§4, which overlaps the claim's §3 and is not independent of it), §6 and §8.

## 1. Defeat conditions (written before any computation)

Setting: eq:leakynoise with ε₀ = a = b = 1 (only ab enters), σ = 0.45 known, stationary record sampled at interval Δ.
Free parameters (ε₀, ab, γ). "Sampled information" = (1/Δ)·E_π[(∂ log p_Δ(x'|x))²], the exact per-unit-time
Fisher information of the sampled effective SDE.

The display and the 7.5% stand (claim defeated) if any of:
- **D1.** Sampled I_γγ per unit time at Δ = 1, γ = 10 and 20, lies within ±25% of the display.
- **D2.** The efficient share of the sampled record (γ score after regression on the ε₀ and ab scores) at γ = 10,
  Δ = 1, lies within 7.5% ± 3 points, or the claim's 55–68% is off by more than 10 points in my computation.
- **D3.** (Voids my check, not the claim.) My solver misses the exact Ornstein–Uhlenbeck sampled information by more
  than 1%, or my γ = 10, Δ = 1 values move by more than 2% under grid refinement.

Separate test of the display as a formula:
- **D4.** If the Δ → 0 limit of the drift-only sampled information (diffusion frozen, only the drift varied with γ)
  differs from the display by more than 1%, the display is wrong even as the continuous drift-only formula.

## 2. Method (own code, written before reading the claim's scripts or numbers)

- `check/fp_fisher.py`: generator of eq:leakynoise, f = ẋ₀(1 + 2abx²/γ) + 3abσ²x/γ, g² = σ²(1 + 2abx²/γ)², as a
  birth–death chain on a uniform grid (central differences). P = expm(QΔ); ∂P by `scipy.linalg.expm_frechet` in each
  of (ε₀, ab, γ). Per-unit-time information (1/Δ)Σᵢ πᵢ Σⱼ ∂P_ij ∂P_ij / P_ij. Efficient share = Schur complement of
  the γγ entry after (ε₀, ab), over the entry.
- `check/cn_route.py`: a second numerical route sharing no code: forward Fokker–Planck in flux form, Crank–Nicolson
  with a Rannacher start from a point mass at each node, ∂P by central finite differences in the parameters.
- `check/run_check.py`: OU anchors, main table, Δ → 0 limit, γ and Δ scan.
- This is the same method family as the claim's route (a) (both chose a chain + expm_frechet). The CN route is the
  method-independent check.

## 3. Results (2026-12-03)

### Anchors (D3)

- OU, dx = −θx dt + s dW, θ = 2, s = 0.45, information in θ against the exact AR(1) value: relative error
  +2.7e−4 to +3.1e−4 at Δ = 0.1, 0.5, 1, 2 (N = 301).
- OU information in the noise amplitude s against the exact 2/(s²Δ): +2.0e−4 to +2.8e−4 at Δ = 0.5, 1, 2. This tests
  the diffusion-score path, which the θ anchor does not isolate.
- Grid: N = 401 (L = 2.4) → N = 801 moves I_γγ by ≤ 0.08%; N = 301 on L = 2.0 agrees to 0.05%.
- CN route (one run only: N = 241, dt = 0.01) agrees with the chain route within 0.65% on every entry below
  (largest gap 0.62%, γ = 20, Δ = 2); shares within 0.003.
- D3 not met: the check stands.

### Δ → 0, drift only (D4)

Diffusion held at its value, only the drift's γ-dependence differentiated. Ratio to the display:

| Δ | 0.2 | 0.1 | 0.05 | 0.02 |
|---|---|---|---|---|
| γ = 10 | 0.732 | 0.894 | 0.967 | 0.994 |
| γ = 20 | 0.782 | 0.921 | 0.976 | 0.996 |

Tends to 1, error roughly linear in Δ. **D4 not met: the display is the correct continuous-record drift-only
formula** E_π[(∂_γ f)²/g²] for eq:leakynoise. The drift-only continuous efficient share is 0.0753 (γ = 10), 0.105
(γ = 20): the paper's 7.5% is reproduced as what it is, a drift-only continuous number.

### Sampled record, γ in drift and noise (the equation as written)

Per unit γ, per unit time; display γ⁴·I = 4.960 (γ = 10), 5.479 (γ = 20). Chain route N = 801; CN route N = 241.

| γ | Δ | I_γγ (chain) | I_γγ (CN) | I/display | efficient share (chain / CN) | efficient / display | drift-only sampled: I/display, share |
|---|---|---|---|---|---|---|---|
| 10 | 1 | 1.431e−4 | 1.438e−4 | 0.289 | 0.671 / 0.669 | 0.194 | 0.269, 0.081 |
| 10 | 2 | 6.509e−5 | 6.541e−5 | 0.131 | 0.401 / 0.401 | 0.053 | 0.168, 0.074 |
| 20 | 1 | 1.163e−5 | 1.169e−5 | 0.340 | 0.619 / 0.617 | 0.210 | 0.298, 0.106 |
| 20 | 2 | 5.055e−6 | 5.087e−6 | 0.148 | 0.372 / 0.371 | 0.055 | 0.183, 0.098 |

Scan (chain, N = 401), γ⁴I_γγ and share:

| γ \ Δ | 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| 10 | 11.13, 0.998 | 3.91, 0.933 | 1.43, 0.671 | 0.651, 0.401 | 0.348, 0.252 |
| 40 | 16.95, 0.938 | 6.10, 0.815 | 2.18, 0.578 | 0.932, 0.348 | 0.472, 0.230 |
| 80 | 18.29, 0.907 | 6.64, 0.783 | 2.38, 0.555 | 1.010, 0.333 | 0.507, 0.222 |

Local slope of I_γγ over γ ∈ [10, 40] at Δ = 1: −3.70; γ⁴I rises 1.43 → 2.18 → 2.38, approaching a constant, so
the order γ⁻⁴ (ε² per unit log γ) holds. The value depends on Δ by a factor of ~30 between Δ = 0.25 and Δ = 4; the
display has no Δ.

### Against the defeat conditions

- D1 (display within ±25% at Δ = 1): **not met.** 0.29 (γ = 10), 0.34 (γ = 20).
- D2 (share ≈ 7.5% ± 3 points, or claim's 55–68% off by > 10 points): **not met.** 67% (γ = 10), 62% (γ = 20).
- D3: not met (anchors pass). D4: not met (display is the right drift-only continuous limit).

## 4. Explanation by hand ⟦HAND⟧

- **The display is right as a formula, wrong as a record.** It is Kutoyants' drift information of eq:leakynoise
  (D4 confirms). But no record of eq:leakynoise has that information. Recorded continuously, its quadratic variation
  σ²(1 + 2abx²/γ)² fixes γ exactly (infinite information); the drift-only reading tacitly holds the noise amplitude
  fixed. Recorded coarsely, the continuous formula does not apply.
- **Coarse sampling loses most of the drift part.** The drift's γ-score is mainly a change of speed (2abx²ẋ₀/γ).
  Near a well the flow relaxes at rate 2ε₀ = 2; after Δ = 1 the sample has mostly forgotten how fast it got there.
  Drift only, sampled: 0.27 of the display at Δ = 1, 0.17 at Δ = 2. As Δ grows past the relaxation time the samples
  become nearly independent draws from π, so information per unit time falls like 1/Δ.
- **The noise amplitude matters, and adds what (ε₀, ab) cannot imitate.** For 1/γ ≪ Δ the amplification is real
  for the full system: ξ = z − ax² obeys dξ = −γξ dt − a d(x²), so ξ ≈ −(2ax/γ)ẋ and −bxξ ≈ (2abx²/γ)ẋ, noise
  included. With σ known, the γ-dependence of the spread about each well is not in the span of the ε₀ and ab
  scores, which is why the efficient share jumps from 8% (drift only) to 67% (both), Δ = 1, γ = 10. The efficient
  information itself is 0.19 of the display at Δ = 1, more than twice the display's own efficient part (0.075).
- **Drift and noise parts partly cancel.** Near a well x is locally OU with rate κs and noise σs, s = 1 + 2abx²/γ;
  its variance σ²s/(2κ) moves as s, not s². For independent draws the information on log s is then ¼ of the
  noise-only value. Consistent with the numbers: noise-only (γ in the noise amplitude only, `check/noise_only.py`) 4.924e−4 at
  Δ = 1 and 2.814e−4 at Δ = 2 (γ = 10), a quarter of which is 1.23e−4 and 0.70e−4, against both = 1.43e−4 and
  0.65e−4. (Reproduces the claim's 4.92e−4, 2.81e−4, 3.80e−5, 2.11e−5.)
- **Δ ↓ 1/γ.** The table's growth of γ⁴I at Δ = 0.25 is the 1/Δ growth of the diffusion information. That is an
  artefact of the effective equation there: the full system's x has quadratic variation σ² exactly, so for Δ ≲ 1/γ
  the amplified noise is not there to see. The effective-equation numbers are meaningful only for γΔ ≫ 1.
- **Shared caveat (both paper and claim).** eq:leakynoise is O(1/γ). Its γ-score is O(γ⁻²); the neglected O(γ⁻²)
  terms contribute O(γ⁻³) to it, a relative O(1/γ) ≈ 10% at γ = 10. The drift-only efficient residual (7.5%) is
  the part most exposed to this; the coarse efficient share (67%) much less.

## 5. The claim's numbers (read after §§2–4)

- Route (a) agrees with mine to 3–4 digits at every shared point: I_γγ 1.4317e−4 vs 1.4313e−4 (γ = 10, Δ = 1);
  shares 0.671, 0.619, 0.401, 0.372 vs 0.671, 0.619, 0.401, 0.372; drift-only 1.3346e−4 vs 0.269 × 4.96e−4 =
  1.334e−4; γ = 40, 80 scan identical. Its Δ → 0 anchor (4.92e−4 at Δ = 0.025) matches my 0.994 at Δ = 0.02.
- The brief's "30–37% at Δ = 2" is route (b) (0.32, 0.37, 0.30). Route (a) gives 0.40, 0.37, 0.35 (γ = 10, 20, 40).
  Where the paper is repaired, quote route (a) (as repair 1 does: 40%).
- The ratios "0.12–0.40" mix Δ = 1 (0.30–0.40) and Δ = 2 (0.12–0.16) and route (b); route (a) gives 0.29–0.38 and
  0.13–0.16 over γ = 10–40.

## 6. Step-halving caveat (route (b))

- Route (b) integrates z by the exact exponential at frozen x and x by Euler, dt = 0.02/γ or 0.01/γ.
- ⟦HAND⟧ Bias of this scheme: ξ_{n+1} = e^{−γdt}ξ_n − aΔ(x²)_n, so the low-frequency amplification is
  (2abx²/γ)·γdt/(1 − e^{−γdt}) ≈ (2abx²/γ) + abx²dt. With dt fixed across the perturbed settings, the added piece
  does not depend on γ, so the γ-derivative of the amplification (what H measures) is unchanged at first order; the
  offset is ≈ 1% of the amplification at dt = 0.02/γ. Euler on x at dt = 0.002 is negligible against the slow
  rate 2. Predicted step bias: of order 1%, not 10%.
- Outputs (γ = 10, ×1e−4 for Δ = 1, ×1e−5 for Δ = 2), dt = 0.02/γ: 1000 runs 1.650 ± 0.069 / 6.92 ± 0.37;
  2000 runs 1.596 ± 0.069 / 6.88 ± 0.29; 4000 runs 1.512 ± 0.046 / 6.16 ± 0.16. dt = 0.01/γ, 2000 runs:
  1.443 ± 0.045 / 5.77 ± 0.22.
- The three same-step seeds agree with each other within their errors (largest gap 1.7 combined se). So the claim's
  "spread between seeds as large" does not show the standard errors are understated.
- Step halving, pairwise as registered: Δ = 1 −10% (1.9 combined se); Δ = 2 −16% (6.88 → 5.77, 3.0 combined se),
  its efficient part −23% (2.28 → 1.75). Against the inverse-variance pool of the three dt = 0.02 runs: Δ = 1
  1.564 ± 0.033 → 1.443 ± 0.045 (2.2 se); Δ = 2 6.40 ± 0.13 → 5.77 ± 0.22 (2.5 se). The two Δ come from the same
  runs and are not independent.
- Reading: a step effect of a few per cent, smaller J at the finer step, is not excluded and is somewhat favoured;
  the hand estimate above predicts ~1% and may miss a mechanism. Not settled without a third step. ⟦HAND,
  unverified⟧. At the finer step route (b) gives J^b/I^a = 1.01 (Δ = 1), 0.89 (Δ = 2) and efficient ratios 1.05,
  0.67.
- **What depends on route (b).**
  - The display's value fails on route (a) alone, and even on the drift alone: the drift-only sampled information
    is 0.27 (Δ = 1) and 0.17 (Δ = 2) of the display. That uses no conjectured noise term beyond the noise level.
  - The share's move from 8% to 67% comes entirely through the noise-amplitude term of eq:leakynoise, which is
    Conjecture 1. For the effective equation route (a) settles it. For the full system it rests on route (b), which
    gives shares 0.68/0.70 (Δ = 1) and 0.32/0.30 (Δ = 2) at the two steps, about 9× and 4× the 7.5%. A 10–23% step
    or Monte Carlo error cannot bring that to 7.5%; the 3.75–15% band is far away. Route (b) bears only on whether eq:leakynoise describes the full system's
  coarse record (J^b/I^a 0.89–1.15), i.e. on the repair's sentence "a simulation of the full system agrees".
- What route (b) cannot do: J^b is a lower bound on the full system's coarse information, and the display (4.96e−4)
  lies between it (≈1.5e−4) and the continuous-record ceiling (8.37e−4). So the full system's coarse information
  equalling the display is not excluded by a bound. It would need the full record at Δ = 1 to carry ~3× what the
  effective score captures, from structure on the 1/γ scale that a Δ = 1 sample does not resolve. Not plausible, but
  not computed. The paper's own claim is about eq:leakynoise, where route (a) is exact.

## 7. Verdict: REVERSAL CONFIRMED (for a coarse record), with the order kept

- **Wrong for a coarse record:** the display's value, the 7.5%, and Figure 3(b)'s label "for a record sampled coarser
  than 1/γ". Corrected values (eq:leakynoise, σ = 0.45 known, ε₀ = ab = 1, per unit γ per unit time):
  - γ = 10: I_γγ = 1.43e−4 (Δ = 1), 6.51e−5 (Δ = 2), against 4.96e−4; efficient share 67% (Δ = 1), 40% (Δ = 2).
  - γ = 20: 1.16e−5, 5.06e−6, against 3.42e−5; shares 62%, 37%.
  - γ⁴I_γγ at Δ = 1: 1.43 (γ = 10) → 2.38 (γ = 80), toward ≈ 2.6 (claim's γ = 320 run, extrapolated); Δ = 2: 0.65 →
    1.01, toward ≈ 1.1.
- **Holds:** the order, I_γγ ∝ γ⁻⁴ (ε² per unit log γ) at fixed Δ ≫ 1/γ; slope −3.70 over [10, 40] approaching −4.
- **Display as a formula:** correct as the continuous drift-only information (D4). Its error is the reading, not the
  algebra: it is the information of no record of eq:leakynoise.
- **Scope.** The display's value fails on route (a) alone. The corrected share is exact for eq:leakynoise; that it
  holds for the full system rests on Conjecture 1's noise term and on route (b) (step anchor missed, §6), with a
  margin of 4–9× over 7.5%.
- So the claim's "PARTLY" and this check's "confirmed" agree on substance: order holds, value/share/label fail.

## 8. The six repairs (`notes/exampleA_coarse/repairs_check.py`; each old string occurs once, re-run 2026-12-03)

1. **Correct, with three points.** Numbers match mine (1.4, 2.6, 0.65, 1.1, 67%, 40%). (i) "tends to 2.6" and "1.1" rest
   on route (a) at γ ≤ 320 extrapolated; say "about 2.6" / "about 1.1" or "rises to 2.5 by γ = 160". (ii) "agrees ...
   within 15% for the entry and 35% for its efficient part" is honest to the runs but should not carry more weight
   than route (b) has (anchor missed). (iii) "35% for its efficient part": at the finer step the Δ = 2 efficient
   ratio is 0.67, on the edge of 35%, and the step check moved it 23%. Say so, or give the efficient agreement for
   Δ = 1 only (ratios 0.99–1.07 at γ = 10–40, 1.05 at the finer step). Optional: keep the drift-only formula in one clause
   ("the drift's continuous-record information, the formula of Kutoyants, is 3.5 times the entry at one unit") so the
   reader sees why the old number was wrong; otherwise kutoyants2004 drops from the bibliography, which is fine.
   The sentence "depends on γ only through 1/γ ... So ... T/γ⁴ times a factor" is correct (needs the information in
   1/γ at 1/γ = 0 to be nonzero, which the numbers show).
2. **Correct.** 1.42e−5 / 8.86e−7 = 16.0 (route (b)); with route (a) 8.52e−7 it is 16.7. "about 16" is fine. The
   1.42e−5 ± 2.5e−7 is in `notes/BLOCKS_REVERSAL_CHECK.md` line 193 (continuous record, γ = 40; Monte Carlo, not
   re-run here).
3. **Correct as far as it goes, leaves panel (b) without a role.** After repair 4 nothing in the text points to (b) as
   a coarse-record picture, so (b) would show a drift-only continuous quantity that is the information of no record.
   Better: redraw (b) at Δ = 1 with the coarse record's density by start point, π(x)E[U_γ² | x], and its efficient
   analogue, from `check/fp_fisher.py` or the claim's route (a); or drop the two dashed curves. That is the user's
   structural choice. `fig_instantiated.py` line 172's assert stays true (it computes the drift-only number) but its
   comment "the 7.5% quoted in Section 3.3" goes stale.
4. **Correct**, consequent on 3. If (b) is redrawn as the coarse-record density, keep the pointer instead.
5. **Correct, scope it.** tab:rows row 1 asserts the kernel block ε²L and (I_T⁻¹)_ker = L_⊥⁻¹/(ε²T) per unit log γ.
   Checked: the kernel block's order (slope −3.70 → −4) and its efficient part (−3.80). Not checked: the cross block
   εC of eq:blocks. My cross entries per unit γ do not scale as γ⁻² between γ = 10 and 20 (J(ε₀,γ) 2.9e−3 → 9.7e−5,
   J(ab,γ) 4.3e−4 → 1.04e−3 at Δ = 1; sign changes at Δ = 2); they are far below the Cauchy–Schwarz size, consistent
   with C ≈ 0 at leading order. That does not contradict an O(ε) statement but is not a check of it. Only route (b)
   touches the full system, and only for γ ∈ [10, 40]. Suggest "and the first by the effective equation's exact sampled law and a simulation of the full
   system (\path{notes/exampleA_coarse/})", naming the kernel block if space allows.
6. **Correct**, subject to §6: "checked against a simulation of the full system" holds for the entry (within 15%);
   for the efficient part at Δ = 2 only to about 35%.
- Not covered by the repairs: none found in core.tex (the display, Kutoyants and 7.5% occur only in the grid cell;
  "coarse record" elsewhere refers to the order, which holds). `doc/LOG.md` history lines left as history.
