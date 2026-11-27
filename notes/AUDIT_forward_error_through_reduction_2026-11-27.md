# Audit: `notes/forward_error_through_reduction_2026-11-27.md` (mode: full), 2026-11-27

Saved verbatim from the auditor's reply. The main session's checks of the auditor's own claims are in a dated block
at the end of the target note, not here.

The auditor was an opus agent using open web sources and the held PDFs. Read-depth marks follow the 2026-11-19 audit: **[abs]**, **[intro]**, **[via X]**; **[read §]** means the named passage was read in the primary text. ⟦HAND⟧ marks the auditor's own hand mathematics.

### Declared contribution type(s): Type 6 (primary), Type 3 (candidate). Type 1 explicitly not claimed. Bars stated.

### Correctness, part by part (⟦HAND⟧ throughout; numerical checks noted)

**(b) needs a hypothesis.**
- "The leak resolves every direction of ker Dρ" must mean L_⊥ ≻ 0, not L ≻ 0.
- Counterexample ⟦HAND, checked numerically⟧: ℓ = 2s, so L ≻ 0 and L_⊥ = 0. Then I₁ is singular for every ε > 0, and its null vector (ε, −1)/√(1+ε²) has a component along the reduced coordinate.
- So the reduced-model claim has cond = ∞ for every ε > 0, while at ε = 0 it is finite. The formula's (I_𝒞 − CᵀL⁻¹C) is singular there.
- In general, cond_g < ∞ iff w = D_ker g − ε C I_𝒞⁻¹ D_𝒞gᵀ lies in range(L_⊥).
- The third bullet ("where the leak does not reach…") therefore misses a case: a reduced-model claim also goes infinite when the leak only shifts the reduced coefficients.

**(b), rest.** Correct given L_⊥ ≻ 0, with two caveats:
- **Leading order only.** "Does not depend on ε" holds for the exact block form. eq:blocks is leading-order, so the value is ε-free up to O(ε).
- **The ε-independence is forced, not found.** Rescaling the kernel coordinate to k̃ = εk removes ε from I₁, and the efficient information for c with k as nuisance is invariant under that rescaling.
- **Equality condition.** Woodbury gives (I_𝒞 − CᵀL⁻¹C)⁻¹ = I_𝒞⁻¹ + I_𝒞⁻¹Cᵀ L_⊥⁻¹ C I_𝒞⁻¹. So "≥ the no-leak value, equality iff C I_𝒞⁻¹ Dg′ᵀ = 0" is right (checked numerically).
- **Second bullet.** cond_g = c_g/ε + O(1) is right. The O(1) term is not determined, because next-order block corrections enter at that order. c_g is invariant at leading order under a change of complement.
- **The exact split's first term depends on coordinates.** Confirmed: it is the variance in a particular narrow slice.

**(0).** Correct as a local first-order bound, under two conditions:
- Θ_tol(y) must lie in a single constant-rank neighbourhood. Θ_tol is long along small singular directions, so this is not automatic.
- FE as the diameter of a compatible set is Higham's forward error only by analogy (inverse map, set diameter). It is the optimal-recovery "diameter of information", not the error of one computed solution.

**(a).** Correct.
- It needs Dρ onto ℝʳ (given) and Dφ′ injective.
- "Not bounded by any multiple of tol" holds for records y whose fibre carries variation of g. It does not hold for every y.

**(c).** The scaling is right, with two corrections:
- **What the condition depends on.** The first-order region along the fibre has half-width of order tol/(ε√λ_min(L_⊥)). It must fit inside both the domain and the linearisation radius, so the condition involves L_⊥ and curvature, not only "extent of the domain".
- **The discontinuity is in the linearised cond_g, not in FE.** Toy check, run here: b ∈ [0.5, 1.5], tol = 0.01, claim ab. FE/tol is
  - 2.000 for ε ≥ 0.02;
  - 1.823 at ε = 0.01;
  - 1.463 at ε = 10⁻³;
  - 1.414 at ε = 0.

  So FE is continuous in ε, and the crossover sits at ε × half-extent ≈ tol. As written, (c) can be read as a discontinuity of the forward error. It is a non-commuting limit (tol → 0 against ε → 0).

**(d) is incomplete.**
- The part of the leak inside range(Dφ′) is invisible to the backward error and biases the reduced fit.
- Toy (run here): the reduced fit of ab has bias ε/2 and backward error ε/√2. These are of the same size, so the leak does not "enter only the backward error".
- "Within O(ε)" needs λ bounded on the relevant region. It is in raw units: in tolerance units the gap is ε/tol (ε√T), which is large in the regime of (b).
- Correct form ⟦HAND⟧: the truth lies in the reduced compatible set at tolerance tol + ε‖λ(θ*)‖, so the forward error against the truth is ≲ 2 cond_(a) (tol + ε‖λ(θ*)‖). In regime (b) the reduced model is rejected (BE_red > tol); in regime (a) it is accepted with an O(ε) bias.

**Toy values** (1, 0.707, √2/ε): confirmed.

### Pure Verdict: KNOWN

Every part has an owner in print. No residual theorem.

- **(b) bullets 1–2, the exact split, and the equality condition: Claeskens & Hjort, focused information criterion (FIC).**
  - Source: author-hosted review draft, 30 Mar 2026, **[read §2 eqs. 3–6, §3.1]**; JASA 2003 [via review].
  - Narrow-model focus variance τ₀² = ∂μ/∂θ J₀₀⁻¹ ∂μ/∂θ. Wide-model variance τ₀² + ωᵀQω, with Q = (J₁₁ − J₁₀J₀₀⁻¹J₀₁)⁻¹ and ω = J₁₀J₀₀⁻¹∂μ/∂θ − ∂μ/∂γ.
  - Under k̃ = εk ⟦HAND mapping⟧ this is exactly the seed's split: ω = C I_𝒞⁻¹D_𝒞g − D_ker g/ε, Q = L_⊥⁻¹. ω = 0 is the equality condition.
  - Limits of the mapping:
    1. **Nesting.** FIC's narrow model is a nested slice. The reduced model equals a slice only if the leak vanishes there (true in the toy). Otherwise it is non-nested, with an extra O(ε) shift.
    2. **Nonlinear leaks.** For a leak nonlinear in k, the rescaled curvature is O(1/ε), and FIC's fixed-model asymptotics do not cover ε → 0.

    FIC owns the algebra; it does not own the dynamical setting.
- **(b) and (c) in estimator form: Andrews & Cheng 2012** **[read Thm 3.2, Assumptions D2/R, Thm 4.1; Cowles DP numbering]**.
  - √n B(β_n)(θ̂ − θ_n) → N(0, J⁻¹VJ⁻¹) with B = diag(I, β).
  - For ML, the ψ-block of J⁻¹ is the ε-free (I_𝒞 − CᵀL⁻¹C)⁻¹ ⟦HAND inference⟧.
  - Thm 4.1 splits a function r(θ) by d_π = 1(r_π ≠ 0). This is the seed's reduced-model against full-model claim.
  - Their weak, semi-strong and strong categories own the regimes.
- **(c), crossover scale.** The FIC tolerance strip |ωᵀδ| ≤ (ωᵀQω)^{1/2}, with δ = √n(γ − γ₀) (review §3.1; Hjort 1993 [via review]), has the same crossover scale. It is a different statement: it compares MSEs, not compatible-set saturation.
- **(c), numerical-analysis neighbours.**
  - Pseudo-inverse discontinuous at rank change: Stewart 1969 [abs; the rank-equality form only via another paper].
  - Numerical rank relative to a tolerance: Golub–Klema–Stewart 1976 [abs].
- **(d).**
  - FIC narrow-model MSE τ₀² + (ωᵀδ)²: the bias term the seed omits (review §3.1).
  - The framing "residual against modelling error; exact solution of just as good a model": Corless & Fillion **[read §2 near eqs. 6–7, and Conclusion]**.
- **(0).**
  - cond_g = ‖Lᵀ A⁺‖ for a linear function of a least-squares solution, b-only perturbation: Arioli–Baboulin–Gratton 2007 **[read abstract, Thm 1, Remark 3]**. This is the full-column-rank case; the rank-deficient case is Wei–Diao–Qiao 2004 [via ABG].
  - Diameter or modulus of information: Donoho 1994 [abs]; Micchelli–Rivlin 1977 [via Foucart–Liao, abs].
- **(a).**
  - Estimability of cᵀβ iff c ∈ row space (Searle; Rao; textbook, not opened).
  - Prediction identifiability: Kreutz et al. 2012 (held, read earlier).
  - Goal-oriented inference: Lieberman–Willcox 2012 [abs; row-space statement unconfirmed]; Spantini et al. 2017 [abs].

**Regions searched, one standard query each (weak negative: no further owner found).**
- Partial identification (projections of identified sets): neighbours only.
- Active and likelihood-informed subspaces: neighbours, posterior-focused.
- Mixed or componentwise condition numbers (Cucker–Diao–Wei 2007 [abs], full rank; Filomat 2019 [abs], rank-deficient).
- Profile likelihood for predictions (Kreutz; Simpson–Maclaren profile-wise analysis [abs]).
- Sloppy models (White et al. 2016 [abs]): no reduced-against-full quantified comparison found.

Not searched: White 1982 (pseudo-true values), Stock–Wright 2000.

### Applied Verdict: FAIL

- **Decision test.** It could change practice: for a reduced-model claim, fitting the full model costs an ε-free inflation; fit the reduced model inside the tolerance strip.
- **Comparison.** None on N systems, so no paper as it stands.
- **Practitioner test:** "I already do this with FIC (narrow against wide for a focus) or prediction profile likelihood." No concrete answer is available.

### Contribution Type Verdicts

**Type 6 (exposition): UNCLEAR.**
- Audience and literature named: yes.
- Already accessible? In part.
  - Claeskens–Hjort's textbook and review explain narrow against wide models for a focus parameter.
  - Maclaren & Nicholson (arXiv:1904.02826) **[read §5.1, Thm 25, Def 26]** already translate identifiability into Hadamard well-posedness and condition numbers for an applied audience.
- The residual that could clear "beyond notation" is the dictionary entry that puts these together:
  - a time-scale leak is both Andrews–Cheng's identification strength and FIC's local misspecification, with δ ↔ ε√T × (fibre extent);
  - the narrow model is the reduced model, which is non-nested in general;
  - the claim-dependence, read in backward-error terms.
- That residual is not yet worked out (nesting and nonlinear leak open). It passes only as a cited paragraph with those limits stated.

**Type 3 (unifying framework): FAIL.**
- No technique moves. cond_g is the partial condition number of the local-identification problem (ABG) under another name, and every case is owned on the statistics side.
- A possible transfer the seed does not show: FIC's focus-driven choice and tolerance radius used to decide reduced against full fits in slow–fast models. It would need a demonstration.

### Cross-reference
- The components are known and so is the assembly: FIC plus Andrews–Cheng already combine (b), (c) and (d).
- The only residual is the reduced-model ↔ narrow-model dictionary with its nesting caveat.
- Correctness fixes are needed in (b) and (d) before any version is written.

### Recommendation
- Redirect to expository use within the existing note: at most one cited paragraph crediting Claeskens–Hjort and Andrews–Cheng. No Proposition.
- Parking assessment: Type 3 failed the method-transfer bar; Type 6 is unclear on the "not already accessible" bar; Type 1 not claimed.

### Referee estimate: REJECT-LIKELY (as a stated proposition); BORDERLINE (as a cited dictionary paragraph in an expository note)
- **Venue class:** expository.
- **Value carried by:** factor 4 only, for the reduced-model reading of FIC and Andrews–Cheng.
- **Main risk a referee would raise:** "This is FIC's τ₀² + ωᵀQω and Andrews–Cheng's d_π split under ε-rescaling; and (d) omits the narrow-model bias."
- **Calibration:** community bank, not the project's own kills. The nearest items are NR1/NR3 (owner found → REJECT-LIKELY) and RV6 (valued exposition, T6 leaning fail, community accepts).

### Bearing on WHY.md
Local views (reduced observables) settle a claim exactly when the claim factors through what they share. A weak leak lets them reach further, but it charges an ε-free price on claims they had already settled. This is a lens on "when local views add up", not a bridge: it is local linear algebra.

---

**Corrections the statement needs before it could go in the paper**
1. (b): replace "resolves every direction of ker Dρ" with L_⊥ ≻ 0 (equivalently I₁ nonsingular). State that a reduced-model claim has cond = ∞ for every ε > 0 when C I_𝒞⁻¹Dg′ᵀ ∉ range(L_⊥).
2. (b): "does not depend on ε" becomes "to leading order in ε". Say it follows from rescaling the kernel coordinate.
3. (b), second bullet: keep c_g/ε. Drop or qualify "+ O(1)" as undetermined at this order.
4. (c): the regime condition is tol ≪ ε√λ_min(L_⊥) × min(domain extent, linearisation radius) along the fibre. Say that the discontinuity is in the linearised cond_g only, and that FE is continuous in ε at fixed tol (toy figures above).
5. (d): add the bias. The in-range part of the leak displaces the reduced fit: FE against the truth is ≲ 2 cond_(a)(tol + ε‖λ(θ*)‖). State "λ bounded", and compare ε‖λ‖ with tol rather than calling it O(ε).
6. (0): add "Θ_tol(y) within one constant-rank neighbourhood". Call FE a set diameter; Higham's forward error is an analogy.
7. Credit Claeskens–Hjort (FIC split and tolerance strip), Andrews–Cheng Thm 3.2/4.1, and Arioli–Baboulin–Gratton Thm 1. State the nesting limit of the FIC mapping. Read the FIC 2003 JASA paper itself before citing equation numbers.
