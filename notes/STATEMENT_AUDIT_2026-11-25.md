# Statement audit of the Lean receipts, 2026-11-25

reviewed: false. Machine-prepared. **The read of each card against the paper is the user's and is owed.** A card is
not an audit, and a passing Lean file does not show that a statement says what the paper's sentence says.

- Protocol and registration: `../README.md`, entry of 2026-11-25. Adopted wording:
  `~/Research/Mathematics/Resolvent_Framework/notes/programme/WORKFLOW.md` § Lean as verification.
- Lean side of the checks: `QuerySystem/StatementAuditReductionNote.lean` in the shared Lean project (compiles with no
  error; every item is a proved `example`, a proved companion theorem, or a `#guard_msgs` test).
- Grades: **W** the citing sentence asserts something the Lean statement does not establish, and it matters;
  **C** coverage gap (Lean is a special case and the sentence does not say so); **N** a name or docstring overstates,
  or a citation does not resolve; **J** the statement survives without a hypothesis only through a totalised
  operation; none.

## Findings in one place

| # | Finding | Grade | Where | Found by |
|---|---|---|---|---|
| 1 | Five of the 26 Lean names the paper cites do not exist as written: `ReductionExamples.drift_deriv_gamma_noise`, `ReductionExamples.exampleA_hidden_rescaling`, `ReductionExamples.exampleA_leaky_effect`, `ReductionExamples.integrated_autocov_symmetric_part`, `ReductionExamples.leaky_condition_number`. They are declared after `end ReductionExamples`, so they have no prefix. | N | `core.tex` footnotes | `#check` on every cited name |
| 2 | Propositions 4 and 5 are written for a hidden variable `y` with no dimension stated. The Lean statements (`effective_potential_hasDerivAt`, `averaged_drift_hasDerivAt`, `conditional_mean_of_recorded`) integrate over `y : ℝ` with Lebesgue measure: a scalar hidden coordinate. The footnotes say "at fixed x" and not "for a scalar hidden coordinate". | C | `core.tex` 570, 582, 614 | reading the card |
| 3 | `leaky_condition_number_limit` evaluates a formula at ε = 0. It is not a limit statement. The paper's footnote says only "Checks … for the 2×2 case", so the paper does not overstate; the name does. A punctured-limit companion is now proved (`StatementAudit.leaky_condition_number_tendsto`). | N | Lean name | reading the card |
| 4 | In both leaky theorems the hypothesis `hd : m a − c² ≠ 0` is not used by the proof, and the statements are true without it, because both sides then divide by zero and equal 0. | J | `ReductionExamples.lean` 600, 609 | the linter (already in the build log), confirmed by a proved variant for each |
| 5 | The paper takes the target's value set `G` to be any set (line 265). Lean needs `G` non-empty. The two differ only when the parameter set is empty as well, where the equivalence is false if there is a reduced coefficient. | none (noted) | `core.tex` Prop. 2 | proved counterexample |

~~No grade W finding.~~ SUPERSEDED the same day by finding 6 (foot of this file): the footnote for card 2 states an
equivalence that is false without a hypothesis it does not state. Whether that is grade C or W is the user's call.
No totalised operation was found that a hypothesis does not exclude; two are excluded only indirectly (cards 4 and 5).

## Cards

### 1. `IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra`
- **Citing sentence** (`core.tex` 276): "The global statement is machine-checked in Lean 4 with Mathlib as the theorem
  … (axioms propext, Classical.choice, Quot.sound). The local form is the constant rank theorem … together with two
  machine-checked lemmas". Cited again at 570: "the last clause is Proposition 2 with g = Δ_d".
- **Lean statement:** `∀ {Θ C P G} [Nonempty G] (ρ : Θ → C) (Λ : C → P), Function.Injective Λ → ∀ (g : Θ → G),
  Identified ρ Λ g ↔ InIdentifiedAlgebra ρ g`, with `ObsEquiv ρ Λ θ θ' := Λ (ρ θ) = Λ (ρ θ')`,
  `Identified := ∀ θ θ', ObsEquiv ρ Λ θ θ' → g θ = g θ'`, `InIdentifiedAlgebra := ∃ g' : C → G, g = g' ∘ ρ`.
- **Symbol map:** Θ parameters; C reduced coefficients; P record laws (an arbitrary type: no measure theory);
  Λ reduced-law map; "observationally equivalent with respect to every flow observable" is rendered as equal record
  laws, which the paper states is the ε = 0 reading.
- **Not covered:** the local, constant-rank form (the sentence says so); anything with a leak.
- **Checks:** the definition is not trivial (product identified, first factor not, in the small case); hypotheses
  hold together; without `hΛ` the equivalence is false (proved); without `Nonempty G` it is false (proved; finding 5);
  axioms as stated in the paper.
- **Grade:** none.

### 2. `IdentifiedAlgebra.identifiedOn_iff_factorsOn`
- **Citing sentence** (325): "The global statement behind this, that g is identified on Θ_adm across the conditions
  iff it factors there through the joint reduction θ ↦ (ρ_k(θ))_k, is machine-checked as …".
- **Lean statement:** `∀ {Θ G K} {Cf Pf : K → Type} [Nonempty G] (A : Set Θ) (ρ : (k : K) → Θ → Cf k)
  (Λ : (k : K) → Cf k → Pf k), (∀ k, Function.Injective (Λ k)) → ∀ (g : Θ → G), IdentifiedOn A ρ Λ g ↔ FactorsOn A ρ g`.
- **Symbol map:** A = Θ_adm; K the set of conditions; `FactorsOn` = some `g'` on the product of the `Cf k` agrees
  with `g` on A.
- **Not covered:** the rank form (the sentence says so). ~~The sentence does not repeat that each `Λ k` is injective;
  the Proposition does.~~ WRONG, see finding 6: no sentence in the several-conditions section states it.
- **Checks:** axioms. No witness or mutation written for this one (same shape as card 1).
- **Grade:** ~~none~~ C or W (finding 6).

### 3. `ReductionExamples.const_on_fibre_iff_fderiv_comp_zero`
- **Citing sentence** (276): "(g∘γ is constant on the piece iff Dg∘Dγ = 0 on it)".
- **Lean statement:** for normed spaces E, Θ, G over ℝ, `W : Set E` open and preconnected, `γ` differentiable at
  every point of W, `g` differentiable at every `γ x`: `(∀ x ∈ W, ∀ y ∈ W, g (γ x) = g (γ y)) ↔ ∀ x ∈ W,
  (fderiv ℝ g (γ x)).comp (fderiv ℝ γ x) = 0`.
- **Totalised operations:** `fderiv` is 0 where a function is not differentiable; excluded by the two
  differentiability hypotheses. `IsPreconnected` admits the empty set, where both sides hold trivially.
- **Checks:** hypotheses hold together and the theorem applies (proved instance); axioms. Connectedness does work
  ⟦HAND, unverified⟧: on two intervals a locally constant step has zero derivative and is not constant. Not proved in
  Lean.
- **Grade:** none.

### 4. `ReductionExamples.conditional_mean_of_recorded`
- **Citing sentence** (582): "∫V(x)e^{−βU}dy / ∫e^{−βU}dy = V(x)", footnote naming the theorem.
- **Lean statement:** `∀ (f : ℝ → ℝ) (c : ℝ), ∫ y, f y ≠ 0 → (∫ y, c * f y) / ∫ y, f y = c`.
- **Symbol map:** `f` = e^{−βU(x, ·)} at fixed x; `c` = V(x).
- **Totalised operations:** division by `∫ f` excluded by the hypothesis. The integral of a non-integrable function
  is 0 in Mathlib, so the same hypothesis also forces `f` to be integrable (proved).
- **Not covered:** `y` is one real coordinate (finding 2). The identity itself holds in any measure space.
- **Checks:** without the hypothesis the statement is false (proved, `f = 0`, `c = 1`); axioms.
- **Grade:** C, shared with card 5.

### 5. `ReductionExamples.averaged_drift_hasDerivAt`
- **Citing sentence** (614): "Machine-checked at fixed x as …, from `tilt_integral_hasDerivAt`; hypotheses:
  integrability of F e^{−βU} and of the dominating functions on a window |h| < ε. The averaging principle is cited,
  not formalised."
- **Lean statement:** for `β > 0`, measurable `U V F : ℝ → ℝ`, `ε > 0`, and four integrability hypotheses,
  `HasDerivAt (fun h => (∫ y, F y * exp (-β * (U y - h * V y))) / ∫ y, exp (-β * (U y - h * V y)))
  (β * (E[F V] − E[F] E[V])) 0`, the expectations written as ratios of integrals against `exp (-β U)`.
- **Totalised operations:** it divides by `∫ exp (-β U)` and no hypothesis says that is non-zero. It follows from
  integrability because the integrand is positive (proved). `HasDerivAt` is used, not `deriv`, so no default value
  can enter.
- **Not covered:** scalar hidden coordinate only (finding 2); fixed x (stated); the averaging principle (stated).
- **Checks:** axioms. No witness written: the hypotheses hold for `U y = y²`, `V = F = 0` ⟦HAND, unverified⟧.
- **Grade:** C.

### 6. `leaky_condition_number` (demonstration; I had read it before fixing the protocol)
- **Citing sentence** (footnote to eq. `leakrate`): "Checks: `ReductionExamples.leaky_condition_number` and
  `leaky_condition_number_limit` for the 2×2 case".
- **Lean statement:** `∀ (m a c g₁ g₂ ε : ℝ), ε ≠ 0 → m * a - c ^ 2 ≠ 0 → ε ^ 2 * ((g₁ ^ 2 * (ε ^ 2 * a) -
  2 * g₁ * g₂ * (ε * c) + g₂ ^ 2 * m) / (m * (ε ^ 2 * a) - (ε * c) ^ 2)) = (g₁ ^ 2 * ε ^ 2 * a - 2 * g₁ * g₂ * ε * c
  + g₂ ^ 2 * m) / (m * a - c ^ 2)`.
- **Symbol map:** information matrix `[[m, εc], [εc, ε²a]]` (stiff, cross, leak); target differential `(g₁, g₂)`;
  the left side is ε² times `gᵀ I⁻¹ g`, written out by hand.
- **Checks:** the written-out form equals `gᵀ I⁻¹ g` with Mathlib's matrix inverse (proved); without `hε` the
  statement is false (proved); without `hd` it is true by division by zero (proved; finding 4); the cited name does
  not resolve (finding 1); axioms.
- **Grade:** N (name in the citation), J (`hd`).

### 7. `leaky_condition_number_limit` (demonstration)
- **Lean statement:** `∀ (m a c g₁ g₂ : ℝ), m ≠ 0 → m * a - c ^ 2 ≠ 0 → (g₁ ^ 2 * 0 ^ 2 * a - 2 * g₁ * g₂ * 0 * c +
  g₂ ^ 2 * m) / (m * a - c ^ 2) = g₂ ^ 2 / (a - c ^ 2 / m)`.
- **What it is:** the right side of card 6 with 0 written in place of ε. Card 6 needs ε ≠ 0, so the two together do
  not state a limit.
- **Checks:** companion `leaky_condition_number_tendsto`: as ε → 0 through non-zero values the left side of card 6
  tends to `g₂² / (a − c²/m)` (proved). The limit must be punctured: at ε = 0 the left side is 0 (proved). Without
  `hm` the statement is false (proved). `hd` unused, and the statement is true without it (proved; finding 4). Axioms.
- **Grade:** N (name), J (`hd`).

## What each check did on this case

| Check | Found | Cost |
|---|---|---|
| `#check` every cited name | 5 broken citations of 26 | one compile, seconds |
| Card read against the citing sentence | the scalar-coordinate gap; the evaluation-not-limit | reading |
| Totalised-operation scan | nothing unexcluded; two indirect exclusions made explicit | reading |
| Linter output for unused hypotheses | `hd` unused, twice | none: it was already in the build log |
| Proved counterexample or variant per hypothesis | four hypotheses do work; `hd` survives by division by zero | a few lines each |
| Instance through Mathlib's own objects | nothing wrong; confirmed the hand-expanded inverse | a few lines each |
| Witness that hypotheses hold together | nothing | a line each |
| `#guard_msgs` on `#print axioms` | nothing; fails on a `sorry`, tested | a line each |

One false pass happened while doing this: the first "compile" ran nothing, because the Lean tools were not on the
shell's path and the exit code read was another program's. The run printed no statements, which is how it was caught.
A check that prints nothing has not run.

## Checked after the first write (2026-11-25, 08:40)

The first version of this file rested on less than it said in four places. What was then checked:
- **Finding 2.** I had read only lines 555 to 616 of `core.tex`, cut at 520 characters. Now searched the whole file
  for where the hidden coordinate's dimension is fixed ("scalar", "one-dimensional", `y ∈`, `ℝ^`, "for simplicity"):
  nothing fixes it for Propositions 4 and 5. The general setting writes the hidden state as `z` with no dimension
  (line 434); the worked examples have one hidden coordinate. The footnotes at 570 and 614 were read in full.
  `effective_potential_hasDerivAt` was opened: `U V : ℝ → ℝ`, same scalar setting. The finding stands as written.
- **Finding 1.** The reason given (declared after `end ReductionExamples`) had been checked for two of the five
  names. All five now resolve without the prefix, in the compiled audit file, which carries all 26 `#check` lines.
- **Finding 4.** The proved variant existed for `leaky_condition_number` only. The one for
  `leaky_condition_number_limit` is now proved too.
- **Finding 5.** Reworded: it had said "Proposition 2 as written fails", which overstated a case that needs an
  empty parameter set.

## Added after the method tests (2026-11-25, later the same day)

- **Finding 6 (grade C or W: the user's call), missed in the first run.** Card 2 said the Proposition states that each Λ_k is injective.
  It does not. The footnote at `core.tex` 325 states "identified on Θ_adm across the conditions iff it factors there
  through the joint reduction" with no injectivity hypothesis, and the several-conditions section assumes none for
  the global statement. The Lean theorem needs `∀ k, Function.Injective (Λ k)`; with a constant Λ the equivalence is
  false. Checked against every occurrence of "injectiv" in `core.tex` (lines 273, 276, 289, 325): the hypothesis is
  stated for a single reduction only; line 325 mentions injectivity of Λ_k in passing and does not assume it.
  Two readings. C: the footnote says "the global statement behind this" and a reader carries the hypothesis over
  from Proposition 2. W: the sentence as written asserts an equivalence that is false without it.
  Proposed for the footnote, not applied: "for injective Λ_k".
- **Card 2, definitions it lacked** (as Lean prints them, pinned in `QuerySystem/StatementPinsReductionNote.lean`):
  `ObsEquivFamily ρ Λ θ θ' := ∀ k, Λ k (ρ k θ) = Λ k (ρ k θ')`;
  `IdentifiedOn A ρ Λ g := ∀ θ ∈ A, ∀ θ' ∈ A, ObsEquivFamily ρ Λ θ θ' → g θ = g θ'`;
  `FactorsOn A ρ g := ∃ g', ∀ θ ∈ A, g θ = g' (fun k => ρ k θ)`.
- **Card 1, one more line under "Not covered".** Lean's `ObsEquiv` is equality of record laws. The paper defines
  observational equivalence through reduced observables. The step between the two (every statistic is a reduced
  observable at ε = 0, and statistics separate laws) is prose in the paper and was not in the project's Lean; it is
  proved in `statement_audit_methods_2026-11-25/Blind.lean` and `Compare.lean`.
- **Two cited statements rest on project definitions shown on no card:** `landau_marginal` on
  `ReductionExamples.F a b c k h m y := a/2·m² + b/4·m⁴ + k/2·(y − c m²)² − h y`, and `exampleC_response_x` on
  `ReductionExamples.Adrift α δ κ κ' := !![α, κ; κ', δ]`. Their cards are not written.
- **The reads are still owed**, now of seven cards plus these additions.
