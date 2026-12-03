reviewed: false

# Statement-audit cards: how far a claim is from identified (2026-12-02)

Lean file: `~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/DetailDistance.lean`
(not in the library index `QuerySystem.lean`; the `lakefile.toml` glob `QuerySystem.+` still puts it in `lake build`).
Claims: (F2), (F4) and the third question under Q2 of `notes/CORE_SUBSTRUCTURE_2026-12-02.md` (⟦HAND⟧, reviewed:
false), numbered Q2a–Q2c in the request for the file. Paper: `paper/core.tex` as of 2026-12-02. A grep of it for
"make no difference", "details", "oscillat", "diam", "distance", "\sup", "\inf", "finer", "coarser", "refine",
"midpoint", "half", "uniform", "nearest", "closest" and "approximat" found no sentence asserting Q2a–Q2c; the nearest
ones (§3.7, §4) are quoted on the cards.

Compile 2026-12-02, from the project directory, toolchain v4.29.0, one run at a time under a 900 s alarm:
- `lake env lean QuerySystem/DetailDistance.lean`: exit 0, no Lean output (0 errors, 0 warnings).
- The same with `-DrelaxedAutoImplicit=false -Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3`:
  exit 0, no Lean output.
- Lake's "repository ... has local changes" warnings about the packages (ten on the scratch run, where they were
  read) were filtered out of both runs with `grep -v 'has local changes'`; they are not from Lean.
- Before these: a file with a false `rfl` failed under the same command (exit 1, two errors). A copy of the final file
  with one axiom pin altered failed with the lakefile options (exit 1, the guard mismatch shown).
- `lake build` was not run. No `sorry` in the file.

Axioms, pinned by `#guard_msgs` in the two-line form: `fibre_subset_fibre` uses `[propext]`; the other fourteen
use `[propext, Classical.choice, Quot.sound]`.

These cards are the statement audit of `~/Research/Mathematics/Resolvent_Framework/notes/programme/WORKFLOW.md`
(§ Lean as verification) in draft. The audit is done only when the user has read them. A change to any statement
below voids the read.

## A worked case (⟦HAND⟧)

Four models, Θ = {1, 2, 3, 4}. The reduction sends 1, 2 to a and 3, 4 to b. The claim is g = (0, 2, 5, 6).
- Fibre a: g takes 0 and 2, diameter 2. Fibre b: g takes 5 and 6, diameter 1. So D = 2 and D/2 = 1.
- The midpoints are g′(a) = 1 and g′(b) = 5.5. The errors are 1, 1, 0.5, 0.5: at most 1 = D/2.
- No g′ does better: on fibre a, one value g′(a) is within M of both 0 and 2 only if M ≥ 1.
- Q2b with S = {1, 2, 3} and δ = 1: g over S spans 0 to 5, diameter 5. The reduced points are a and b, where g′ is 1
  and 5.5, diameter 4.5. And 5 ≤ 4.5 + 2·1.
- Q2c with ρ₂ the identity on Θ and ρ₁ = ρ = h ∘ ρ₂ for h = ρ: every ρ₂-fibre is one point, so D for ρ₂ is 0 ≤ 2.

## Definitions used

No project definition. The file imports Mathlib only and defines nothing.

Mathlib objects in the statements, with what they unfold to:
- `ρ ⁻¹' {c}` (`Set.preimage`): `{θ | ρ θ ∈ {c}}`, the fibre over `c`; empty when `c` is not a value of `ρ`.
  `g '' A` (`Set.image`): `{x | ∃ θ ∈ A, g θ = x}`. `range g`: `{x | ∃ θ, g θ = x}`.
- `Metric.diam s`: `ENNReal.toReal (Metric.ediam s)`, where `Metric.ediam s = ⨆ (x ∈ s) (y ∈ s), edist x y`,
  possibly ∞ (`Mathlib/Topology/MetricSpace/Bounded.lean`, `Mathlib/Topology/EMetricSpace/Diam.lean`, read). So
  `Metric.diam s` is the sup of `|x − y|` over the set when that is finite, and **0 when `s` is unbounded**
  (`ENNReal.toReal ∞ = 0`). `Metric.diam ∅ = 0`.
- `⨆ c, f c` on ℝ: `sSup (range f)`. `sSup s` on ℝ (`Real.sSup_def`, read): a least upper bound if `s` is nonempty
  and bounded above, **0 otherwise**. `sInf s = -sSup (-s)` (`Real.sInf_def`): the greatest lower bound when `s` is
  nonempty and bounded below, **0 otherwise**.
- `BddAbove s`: `∃ M, ∀ x ∈ s, x ≤ M`. `BddBelow s`: `∃ m, ∀ x ∈ s, m ≤ x`. `Bornology.IsBounded s` on ℝ: contained in
  some closed ball, equivalently bounded above and below.
- `IsLeast S a`: `a ∈ S ∧ ∀ b ∈ S, a ≤ b`.
- `|x|`: absolute value on ℝ. `Nonempty Θ`: `Θ` has an element.
- `f ∘ g`: composition, `(f ∘ g) x = f (g x)`.

Section variables, verbatim. Q2a and Q2b: `variable {Θ C : Type*}`. Q2c: `variable {Θ C₁ C₂ : Type*}`. Namespace
`DetailDistance`, with `open Set`. Every hypothesis and instance is in the theorem's own signature.

Symbol map.
- Θ, the models, and 𝒞, the reduced coefficients: `Θ` and `C`, any types. No topology or smoothness is used.
- ρ: `ρ : Θ → C`, any function. The paper's ρ is smooth on an open set; nothing here uses that.
- A claim g: `g : Θ → ℝ`. The paper's claims take values in ℝ^q; here q = 1.
- A fibre-constant function g′∘ρ: `g' ∘ ρ` with `g' : C → ℝ`. The identified algebra A_ρ of the note is
  `range (fun g' : C → ℝ => g' ∘ ρ)`; it is written inline and not tied to `IdentifiedAlgebra.lean`.
- diam g(S) (eq:diam): `Metric.diam (g '' S)`. They agree when g is bounded on S. When it is not, (eq:diam) is ∞ and
  `Metric.diam` is 0.
- D = sup_c diam g(ρ⁻¹(c)): `⨆ c, Metric.diam (g '' (ρ ⁻¹' {c}))`.
- dist_∞(g, A_ρ) = inf over g′ of sup_θ |g θ − g′(ρ θ)|: the least element of
  `{M : ℝ | ∃ g' : C → ℝ, ∀ θ, |g θ - g' (ρ θ)| ≤ M}`, the errors some g′ achieves as a bound. ⟦HAND⟧: when this set
  has a least element, that element is the inf of the sup errors and is attained. The real `⨆ θ, |…|` is not used:
  it is 0 for an unbounded family, which would make 0 look achievable.
- Q2b: Θ_U(y) and φ′*(B_{U+ε}) of the note become any `S : Set Θ` and any `T : Set C`; the leak ε is absent.
- Q2c: ρ₁ = h ∘ ρ₂ is the hypothesis `hρ : ρ₁ = h ∘ ρ₂`; ρ₂ is the finer reduction.

Statements below are pasted mechanically from the file (theorem header up to `:=`).

---

## Q2a-0 `diam_eq_sSup_sub_sInf`

**Claim (request Q2a).** "diam in ℝ equals sup − inf for bounded sets": the diameter is the oscillation.

```lean
theorem diam_eq_sSup_sub_sInf (S : Set ℝ) (hA : BddAbove S) (hB : BddBelow S) :
    Metric.diam S = sSup S - sInf S
```

**Gaps.**
- Added beyond the request. Mathlib's `Real.diam_eq`, restated with `BddAbove`/`BddBelow` in place of `IsBounded`.
- `S = ∅` is allowed: both sides are 0, by the junk values of `sSup ∅` and `sInf ∅`.

## Q2a-1 `half_diam_fibre_le`

**Claim (request Q2a).** "for every g′, sup_θ |g θ − g′ (ρ θ)| ≥ ½ · diam (g '' ρ⁻¹{c}) for each c". In bound form:
a value within M of g on the whole fibre over c forces M ≥ half the diameter there.

```lean
theorem half_diam_fibre_le (ρ : Θ → C) (g : Θ → ℝ) (g' : C → ℝ) (c : C) (M : ℝ) (hM0 : 0 ≤ M)
    (hM : ∀ θ ∈ ρ ⁻¹' {c}, |g θ - g' c| ≤ M) :
    Metric.diam (g '' (ρ ⁻¹' {c})) / 2 ≤ M
```

**Gaps.**
- The sup is a bound `M` (symbol map).
- The error bound is needed only on the one fibre, which is stronger than requested.
- `hM0` matters only when the fibre is empty: then the diameter is 0 and `hM` holds for every `M`, negative too.
- No boundedness of `g` is assumed. If `g` is unbounded on the fibre the diameter is the junk 0, and the statement
  says nothing there. (No `M` satisfies `hM` then, so it is empty in that case anyway.)

## Q2a-2 `half_iSup_diam_le`

**Claim (note (F2), the "≥" half).** "dist_∞(g, A_ρ) = ½ · sup_c diam g(ρ⁻¹(c))": no fibre-constant function is
closer than D/2.

```lean
theorem half_iSup_diam_le [Nonempty Θ] (ρ : Θ → C) (g : Θ → ℝ) (g' : C → ℝ) (M : ℝ)
    (hM : ∀ θ, |g θ - g' (ρ θ)| ≤ M) :
    (⨆ c, Metric.diam (g '' (ρ ⁻¹' {c}))) / 2 ≤ M
```

**Gaps.**
- Added beyond the request as a named step; it is the second half of `isLeast_uniformError`.
- `[Nonempty Θ]` is needed: for empty Θ, D = 0, `hM` holds for every `M`, and `0 ≤ M` fails for negative `M`.
- No boundedness of `g`. Unbounded: each unbounded fibre contributes the junk 0, and if the diameters are unbounded
  the real `⨆` is the junk 0 too; then the bound is weaker than it reads. (No `g'` satisfies `hM` in either case,
  so the statement is then empty.)
- Empty fibres contribute 0 to the `⨆`, and every diameter is ≥ 0, so they never raise D.

## Q2a-3 `exists_error_gt`

**Claim (request Q2a (i)).** "every g′ has some θ with |g θ − g′(ρ θ)| ≥ D/2 − η for each η > 0."

```lean
theorem exists_error_gt [Nonempty Θ] (ρ : Θ → C) (g : Θ → ℝ) (g' : C → ℝ) (η : ℝ)
    (hη : 0 < η) :
    ∃ θ, (⨆ c, Metric.diam (g '' (ρ ⁻¹' {c}))) / 2 - η < |g θ - g' (ρ θ)|
```

**Gaps.**
- Strict `>` where the request has `≥`: stronger.
- `[Nonempty Θ]`: for empty Θ there is no θ.
- No boundedness of `g`; the junk values of the previous card apply. If D is the junk 0, the statement only says
  some error exceeds −η.

## Q2a-4 `midpoint_error_le`

**Claim (request Q2a (ii); note (F2)).** "there is a g′ (the per-fibre midpoint) with |g θ − g′ (ρ θ)| ≤ ½ · sup_c
diam (g '' ρ⁻¹{c}) for all θ"; "On each fibre the best constant is the midpoint, and its error is half the
oscillation."

```lean
theorem midpoint_error_le (ρ : Θ → C) (g : Θ → ℝ) (hgA : BddAbove (range g))
    (hgB : BddBelow (range g)) (θ : Θ) :
    |g θ - (sSup (g '' (ρ ⁻¹' {ρ θ})) + sInf (g '' (ρ ⁻¹' {ρ θ}))) / 2|
      ≤ (⨆ c, Metric.diam (g '' (ρ ⁻¹' {c}))) / 2
```

**Gaps.**
- The midpoint is written out: g′(c) = (sSup g(ρ⁻¹(c)) + sInf g(ρ⁻¹(c)))/2, evaluated at c = ρ θ. The fibre of ρ θ
  contains θ, so `sSup` and `sInf` there are the real ones, not junk.
- At a `c` outside the image of ρ the midpoint is (0 + 0)/2 = 0 by the junk values. It is never evaluated at such
  a `c`.
- The bound is D/2 at every θ, not half the diameter of θ's own fibre. The per-fibre bound is in the proof, not in
  the statement.
- `g` bounded above and below is used: it makes each fibre's `sSup`/`sInf` real and the family of diameters bounded,
  so that `⨆` is not junk. ⟦HAND, unverified⟧: bounded fibres with bounded diameters would suffice (g(θ) = θ on ℝ
  with ρ = floor), and that version is not stated.
- "Is the best" is not this card; it is `half_iSup_diam_le`.

## Q2a-5 `isLeast_uniformError`

**Claim (note (F2)).** "For a bounded real claim g, dist_∞(g, A_ρ) = ½ · sup_c diam g(ρ⁻¹(c))."

```lean
theorem isLeast_uniformError [Nonempty Θ] (ρ : Θ → C) (g : Θ → ℝ) (hgA : BddAbove (range g))
    (hgB : BddBelow (range g)) :
    IsLeast {M : ℝ | ∃ g' : C → ℝ, ∀ θ, |g θ - g' (ρ θ)| ≤ M}
      ((⨆ c, Metric.diam (g '' (ρ ⁻¹' {c}))) / 2)
```

**Gaps.**
- dist_∞(g, A_ρ) is rendered as the least error bound some `g'` achieves (symbol map). It also says the distance is
  attained, by the midpoint.
- `[Nonempty Θ]` is needed: for empty Θ the set is all of ℝ and has no least element.
- Bounded `g` as in the previous card.
- ℝ-valued `g` only; the note's ℝ^q remark (Chebyshev radius) is not checked.

## Q2b-1 `diam_image_le_add`

**Claim (request Q2b; note (F4) without the leak step).** "Let S ⊆ Θ, g′ : C → ℝ and δ ≥ 0, with |g θ − g′ (ρ θ)| ≤ δ
for all θ. Then diam (g '' S) ≤ diam (g′ '' (ρ '' S)) + 2δ."

```lean
theorem diam_image_le_add (ρ : Θ → C) (g : Θ → ℝ) (g' : C → ℝ) (S : Set Θ) (δ : ℝ)
    (hδ : 0 ≤ δ) (hS : ∀ θ ∈ S, |g θ - g' (ρ θ)| ≤ δ)
    (hb : Bornology.IsBounded (g' '' (ρ '' S))) :
    Metric.diam (g '' S) ≤ Metric.diam (g' '' (ρ '' S)) + 2 * δ
```

**Gaps.**
- The error bound is needed only on `S`, not for all θ: stronger than requested.
- `hδ` matters only for `S = ∅`.
- `hb` excludes the junk 0 on the right. ⟦HAND, unverified⟧: the statement seems to survive without `hb`, but only
  through junk: if `g '' S` is unbounded the left side is the junk 0, and otherwise `g' '' (ρ '' S)` lies within δ
  of it and is bounded. Grade J if so; not proved.
- The note's two-term reading (a coefficient term that shrinks with data, a detail term 2δ that does not) is not in
  the statement.

## Q2b-2 `diam_le_add_of_subset_preimage`

**Claim (note (F4), its shape).** "diam g(Θ_U(y)) ≤ diam g′(φ′*(B_{U+ε})) + 2δ", where Θ_U(y) lies inside the tube
ρ*φ′*(B_{U+ε}) by (S4). Here: any `S` inside a tube `ρ ⁻¹' T`.

```lean
theorem diam_le_add_of_subset_preimage (ρ : Θ → C) (g : Θ → ℝ) (g' : C → ℝ) (S : Set Θ)
    (T : Set C) (δ : ℝ) (hδ : 0 ≤ δ) (hST : S ⊆ ρ ⁻¹' T)
    (hS : ∀ θ ∈ S, |g θ - g' (ρ θ)| ≤ δ) (hT : Bornology.IsBounded (g' '' T)) :
    Metric.diam (g '' S) ≤ Metric.diam (g' '' T) + 2 * δ
```

**Gaps.**
- Added beyond the request.
- The leak inclusion (S4), Θ_U(y) ⊆ ρ*φ′*(B_{U+ε}), is not checked. With it (by hand) this card gives (F4) with
  `T = φ′ ⁻¹' closedBall z (U + ε)`; the composite is not stated in Lean.
- `hT`: `g'` bounded on `T`. Monotonicity of `Metric.diam` needs the larger set bounded.

## Q2b-3 `diam_preimage_le_add`

**Claim (request Q2b, tube form).** "if S = ρ ⁻¹' T, then ρ '' S ⊆ T, so diam (g '' (ρ ⁻¹' T)) ≤ diam (g′ '' T) + 2δ,
with boundedness of g′ on T assumed."

```lean
theorem diam_preimage_le_add (ρ : Θ → C) (g : Θ → ℝ) (g' : C → ℝ) (T : Set C) (δ : ℝ)
    (hδ : 0 ≤ δ) (hall : ∀ θ, |g θ - g' (ρ θ)| ≤ δ) (hT : Bornology.IsBounded (g' '' T)) :
    Metric.diam (g '' (ρ ⁻¹' T)) ≤ Metric.diam (g' '' T) + 2 * δ
```

**Gaps.** None beyond Q2b-2, of which it is the instance `S = ρ ⁻¹' T`. The error bound is taken for all θ, as
requested.

## Q2c-1 `fibreConstant_mono`

**Claim (request Q2c).** "If ρ₁ = h ∘ ρ₂, then every fibre-constant function for ρ₁ is fibre-constant for ρ₂."

```lean
theorem fibreConstant_mono (ρ₁ : Θ → C₁) (ρ₂ : Θ → C₂) (h : C₂ → C₁) (hρ : ρ₁ = h ∘ ρ₂) :
    range (fun g' : C₁ → ℝ => g' ∘ ρ₁) ⊆ range (fun g' : C₂ → ℝ => g' ∘ ρ₂)
```

**Gaps.**
- "Fibre-constant" is `g' ∘ ρ` (symbol map), not "constant on each fibre". By reading, `g ∈ range (fun g' => g' ∘ ρ)`
  is `IdentifiedAlgebra.InIdentifiedAlgebra ρ g` (`∃ g' : C → G, g = g' ∘ ρ`) with `G = ℝ`; this file does not import
  it, and the match is not proved.
- "Constant on each fibre ↔ of the form `g' ∘ ρ`" is not checked here. `identified_iff_inIdentifiedAlgebra` is the
  nearest Lean statement; it is about observational equivalence under `Λ ∘ ρ` with `Λ` injective and `[Nonempty G]`.
- Real-valued only.

## Q2c-2 `exists_same_error`

**Claim (request Q2c).** "for any g′₁ there is a g′₂ (namely g′₁ ∘ h) with the same error at every θ."

```lean
theorem exists_same_error (ρ₁ : Θ → C₁) (ρ₂ : Θ → C₂) (h : C₂ → C₁) (hρ : ρ₁ = h ∘ ρ₂)
    (g : Θ → ℝ) (g'₁ : C₁ → ℝ) :
    ∃ g'₂ : C₂ → ℝ, ∀ θ, |g θ - g'₂ (ρ₂ θ)| = |g θ - g'₁ (ρ₁ θ)|
```

**Gaps.** The witness `g'₁ ∘ h` is in the proof, not in the statement.

## Q2c-3 `uniformErrors_mono`

**Claim (request Q2c).** "So the set of achievable sup-errors for ρ₂ contains that for ρ₁."

```lean
theorem uniformErrors_mono (ρ₁ : Θ → C₁) (ρ₂ : Θ → C₂) (h : C₂ → C₁) (hρ : ρ₁ = h ∘ ρ₂)
    (g : Θ → ℝ) :
    {M : ℝ | ∃ g' : C₁ → ℝ, ∀ θ, |g θ - g' (ρ₁ θ)| ≤ M}
      ⊆ {M : ℝ | ∃ g' : C₂ → ℝ, ∀ θ, |g θ - g' (ρ₂ θ)| ≤ M}
```

**Gaps.** Added beyond the request as a separate name. Errors are bounds (symbol map), the same set as in
`isLeast_uniformError`. That the least elements are then ordered is `iSup_diam_mono` with Q2a-5, by hand; not
stated as one theorem.

## Q2c-4 `fibre_subset_fibre`

**Claim (request Q2c, fibre form).** "every ρ₂-fibre is contained in a ρ₁-fibre."

```lean
theorem fibre_subset_fibre (ρ₁ : Θ → C₁) (ρ₂ : Θ → C₂) (h : C₂ → C₁) (hρ : ρ₁ = h ∘ ρ₂)
    (c : C₂) :
    ρ₂ ⁻¹' {c} ⊆ ρ₁ ⁻¹' {h c}
```

**Gaps.** The containing ρ₁-fibre is named: the one over `h c`. Holds for empty fibres trivially.

## Q2c-5 `diam_fibre_mono`

**Claim (request Q2c, fibre form).** "so diam g over a ρ₂-fibre ≤ diam g over the ρ₁-fibre containing it."

```lean
theorem diam_fibre_mono (ρ₁ : Θ → C₁) (ρ₂ : Θ → C₂) (h : C₂ → C₁) (hρ : ρ₁ = h ∘ ρ₂)
    (g : Θ → ℝ) (c : C₂) (hb : Bornology.IsBounded (g '' (ρ₁ ⁻¹' {h c}))) :
    Metric.diam (g '' (ρ₂ ⁻¹' {c})) ≤ Metric.diam (g '' (ρ₁ ⁻¹' {h c}))
```

**Gaps.** `hb` (g bounded on the coarser fibre) is needed: without it the right side is the junk 0 while the left can
be positive. Nearest paper sentence, §4: "diam g(F(θ)) ≤ diam g(ρ_k⁻¹(ρ_k(θ)))", for the joint fibre F(θ), not a
factorisation; that sentence is not what is checked here.

## Q2c-6 `iSup_diam_mono`

**Claim (note Q2, "is there an order on reductions by how much detail they absorb?").** A finer reduction has a
largest fibre diameter no larger, so with Q2a-5 its distance from a bounded claim is no larger.

```lean
theorem iSup_diam_mono (ρ₁ : Θ → C₁) (ρ₂ : Θ → C₂) (h : C₂ → C₁) (hρ : ρ₁ = h ∘ ρ₂)
    (g : Θ → ℝ) (hgA : BddAbove (range g)) (hgB : BddBelow (range g)) :
    (⨆ c, Metric.diam (g '' (ρ₂ ⁻¹' {c}))) ≤ ⨆ c, Metric.diam (g '' (ρ₁ ⁻¹' {c}))
```

**Gaps.**
- Added beyond the request.
- It compares D, not D/2 and not the distances; the step to distances is Q2a-5, by hand.
- The order is only for reductions related by a factorisation `ρ₁ = h ∘ ρ₂`. Reductions not so related are not
  compared.
- Empty `C₂` is allowed: the left side is then 0.

## Not checked

- Claims with values in ℝ^q, q > 1 (the note's Chebyshev radius).
- The leak: (S4), and (F4) as the note writes it, with Θ_U(y) and B_{U+ε}.
- (F3), the L² form.
- (F2) for `g` with bounded fibre diameters but unbounded range (⟦HAND, unverified⟧ that the proof needs only that).
- Q2b without `hb` (⟦HAND, unverified⟧, junk only).
- The note's first-order remark "to first order it is ≤ 2κ_{g′}(U+ε)".

## Weakened, strengthened, added

- Weakened: nothing asked for. The sup error is rendered as a bound throughout.
- Assumed beyond the request: `[Nonempty Θ]` in `half_iSup_diam_le`, `exists_error_gt` and `isLeast_uniformError`
  (each is false for empty Θ); `0 ≤ M` in `half_diam_fibre_le`.
- Stronger than requested: error bound only on the fibre (`half_diam_fibre_le`) or only on `S` (`diam_image_le_add`,
  `diam_le_add_of_subset_preimage`); strict `>` in `exists_error_gt`; no boundedness in the lower bounds.
- Added beyond the request: `diam_eq_sSup_sub_sInf`, `half_iSup_diam_le`, `diam_le_add_of_subset_preimage`,
  `uniformErrors_mono`, `iSup_diam_mono`.

## Not done here (WORKFLOW § Lean as verification)

- Item 1: no paper sentence or note cites these names yet, so there is nothing to resolve.
- Item 2: `#statement_closure` was not run; the file has no project definitions, so the closure is Mathlib only.
- Item 3 (totalised operations): `Metric.diam` (0 when unbounded), real `⨆` (0 when the range is unbounded or
  empty), `sSup`/`sInf` (0 on the empty or unbounded set). The hypothesis that excludes each is on the cards; the
  lower bounds carry none and are read with the junk in mind. Division is only by 2. No coercions.
- Item 4 (unused hypotheses): neither compile reports an unused variable.
- Item 5: axiom pins in place; a corrupted pin was seen to fail.
- Item 6: no pins file generated for these statements.
- Item 7: the statements are in Mathlib's objects; there is no hand-written form to compare.
- Item 8 (hypothesis mutation): not proved in Lean. By hand: `[Nonempty Θ]` (empty Θ breaks all three), boundedness
  in `midpoint_error_le` (g unbounded on a fibre: no `g'` has a finite error bound, so the set in Q2a-5 is empty),
  `hb` in `diam_fibre_mono` (junk right side), `hb` in `diam_image_le_add` (seems removable, junk only).
- Item 9 (a witness that the hypotheses hold together): not given in Lean; the worked case above is one by hand.
- Item 10 (cold pre-read) and item 11 (blind second formalisation): not run.
- The user's read: not done. These cards are not the audit until it is.
