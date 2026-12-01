reviewed: false

# Statement-audit cards: Propositions 1–3, new proof steps (2026-12-01)

Lean file: `~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/LocalIdentification.lean`
(not in the library index `QuerySystem.lean`). Paper: `paper/core.tex` as of 2026-12-01.
Compile 2026-12-01 (`lake env lean` with `~/.elan/bin` on PATH, toolchain v4.29.0): 0 errors, 0 warnings, 0 `sorry`. Axioms: subsets of
`[propext, Classical.choice, Quot.sound]`; several theorems use none.

These cards are the statement audit of `~/Research/Mathematics/Resolvent_Framework/notes/programme/WORKFLOW.md`
(§ Lean as verification) in draft. The audit is done only when the user has read them. A change to any statement or
definition below voids the read.

## Definitions used (from `QuerySystem/IdentifiedAlgebra.lean`)

```lean
def ObsEquiv (ρ : Θ → C) (Λ : C → P) (θ θ' : Θ) : Prop := Λ (ρ θ) = Λ (ρ θ')

def ObsEquivFamily (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (θ θ' : Θ) : Prop :=
  ∀ k, Λ k (ρ k θ) = Λ k (ρ k θ')

def IdentifiedOn (A : Set Θ) (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (g : Θ → G) : Prop :=
  ∀ θ ∈ A, ∀ θ' ∈ A, ObsEquivFamily ρ Λ θ θ' → g θ = g θ'

def FactorsOn (A : Set Θ) (ρ : ∀ k, Θ → Cf k) (g : Θ → G) : Prop :=
  ∃ g' : (∀ k, Cf k) → G, ∀ θ ∈ A, g θ = g' (fun k => ρ k θ)
```

Mathlib names used in statements: `𝓝 θ` (neighbourhood filter), `∀ᶠ x in 𝓝 θ, P x` (P holds on some neighbourhood
of θ), `Set.InjOn f N`, `Set.MapsTo f U N` (f '' U ⊆ N), `ContinuousAt`, `Matrix.rank` (dimension of the range of
`v ↦ M v`), `Matrix.row M` (= M, the family of rows), `Matrix.fromRows R D` (R stacked over D), `Matrix.replicateRow
Unit d` (the 1×n matrix with row d), `Submodule.span ℝ (Set.range R.row)` (the row span), `R *ᵥ v`, `d ⬝ᵥ v`.
No definition is new in `LocalIdentification.lean`. The file sets `set_option autoImplicit false`.

Statements below are pasted mechanically from the file (theorem header up to `:=`). Section variables in scope, also
verbatim: everywhere `variable {Θ : Type*}`; in T2/T2b/T2c `variable {K : Type*} {Cf : K → Type*} {Pf : K → Type*}`;
in T3 `open Matrix` and `variable {m n p : Type*} [Fintype n]` (omitted for `span_rows_fromRows`); in T4
`variable {C P Y Z : Type*}`. Namespaces open: `Filter Topology Set IdentifiedAlgebra`.

How the paper's notions map. `Λ k (ρ k θ)` is the record law under condition k at ε = 0 (Ψ_k = Λ_k ∘ ρ_k). Equality of
record laws is the finest equivalence: it implies equal value of every statistic. Where the paper means equivalence
with respect to a family of statistics φ_k, Lean takes `Λ k := φ k ∘ Λ` (as in T1c). Definition `def:local` is
`IdentifiedOn (A ∩ U)` for some U ∈ 𝓝 θ.

---

## T1a `obsEquiv_of_same_fibre`

**Paper (Prop 1, step Equivalence).** "At ε=0, (eq:factor) is Ψ=Λ∘ρ, so Ψ(θ')=Λ(ρ(θ'))=Λ(ρ(θ))=Ψ(θ)."

```lean
theorem obsEquiv_of_same_fibre {C P : Type*} (ρ : Θ → C) (Λ : C → P) {θ θ' : Θ}
    (h : ρ θ' = ρ θ) : ObsEquiv ρ Λ θ' θ
```

**Gaps.** ε = 0 is built in: the model is `Λ ∘ ρ` exactly. "Same regularity" is modelled as equal law. Trivial
(rewriting).

## T1 `not_identifiedOn_of_not_isolated`

**Paper (Prop 1, step Non-identification).** "By the first step every point of the fibre is equivalent to θ. θ is not
isolated in its fibre, so every neighbourhood U of θ holds a point θ'≠θ of it, equivalent to θ. So the identity map is
identified on the fibre meet U for no U (Definition def:local), and on the fibre for the same reason."

```lean
theorem not_identifiedOn_of_not_isolated [TopologicalSpace Θ]
    {K : Type*} {Cf : K → Type*} {Pf : K → Type*}
    (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (F : Set Θ) (θ : Θ) (hθ : θ ∈ F)
    (hacc : ∀ U ∈ 𝓝 θ, ∃ θ' ∈ F ∩ U, θ' ≠ θ)
    (hequiv : ∀ a ∈ F, ∀ b ∈ F, ObsEquivFamily ρ Λ a b) :
    (∀ U ∈ 𝓝 θ, ¬ IdentifiedOn (F ∩ U) ρ Λ id) ∧ ¬ IdentifiedOn F ρ Λ id
```

**Gaps.**
- F is any set; pairwise equivalence on F is a hypothesis. For the fibre it is supplied by T1c.
- "Not isolated" is `hacc`: every neighbourhood of θ holds a point of F other than θ. This is the standard meaning.
- The paper's proof uses only equivalence to θ; Lean assumes all pairs equivalent. For the fibre both hold.

## T1c `fibre_not_identified`

**Paper (Prop 1, statement).** "θ is not identified within its fibre by any of them, locally or globally."

```lean
theorem fibre_not_identified [TopologicalSpace Θ] {C P : Type*} (ρ : Θ → C) (Λ : C → P)
    {K : Type*} {Pf : K → Type*} (φ : ∀ k, P → Pf k) (θ : Θ)
    (hacc : ∀ U ∈ 𝓝 θ, ∃ θ' ∈ ρ ⁻¹' {ρ θ} ∩ U, θ' ≠ θ) :
    (∀ U ∈ 𝓝 θ, ¬ IdentifiedOn (ρ ⁻¹' {ρ θ} ∩ U)
        (fun _ : K => ρ) (fun k c => φ k (Λ c)) id) ∧
      ¬ IdentifiedOn (ρ ⁻¹' {ρ θ}) (fun _ : K => ρ) (fun k c => φ k (Λ c)) id
```

**Gaps.**
- A statistic is a function φ k of the record law. The paper's reduced observables are statistics of the record, so
  this covers them; "reduced" plays no role in the proof.
- One reduction ρ for all k (Prop 1 has one condition); the family index K is the family of statistics.
  "By any of them", one reduced observable φ at a time, is the case K = Unit; the case of a family is the general K.
- No topology or regularity on C, P; none is needed.
- The Fisher-information and compatible-set clauses of Prop 1 are not checked.

## T2 `rho_eq_of_obsEquivFamily_local`

**Paper (Prop 3, step Equivalence near θ).** "Each Λ_k is injective near ρ_k(θ) and each ρ_k is continuous, so there
is a neighbourhood U of θ on which joint equivalence of θ',θ''∈U∩Θ_adm gives ρ_k(θ')=ρ_k(θ'') for every k."
Also Prop 2, step Locally: "With Λ injective, observational equivalence is ρ(θ')=ρ(θ'')" (the → half; ← is T1a).

```lean
theorem rho_eq_of_obsEquivFamily_local (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k)
    (N : ∀ k, Set (Cf k)) (hΛ : ∀ k, InjOn (Λ k) (N k)) (U : Set Θ)
    (hU : ∀ k, MapsTo (ρ k) U (N k)) :
    ∀ a ∈ U, ∀ b ∈ U, ObsEquivFamily ρ Λ a b → ∀ k, ρ k a = ρ k b
```

**Gaps.**
- N k need not be a neighbourhood here; the existence of U is T2b.
- Θ_adm plays no role: the statement holds on U, hence on U ∩ Θ_adm.

## T2b `exists_nhds_mapsTo`

**Paper.** Same sentence: "… and each ρ_k is continuous, so there is a neighbourhood U of θ …".

```lean
theorem exists_nhds_mapsTo [TopologicalSpace Θ] [∀ k, TopologicalSpace (Cf k)] [Finite K]
    (ρ : ∀ k, Θ → Cf k) (θ : Θ) (hc : ∀ k, ContinuousAt (ρ k) θ)
    (N : ∀ k, Set (Cf k)) (hN : ∀ k, N k ∈ 𝓝 (ρ k θ)) :
    ∃ U ∈ 𝓝 θ, ∀ k, MapsTo (ρ k) U (N k)
```

**Gaps.**
- Needs finitely many conditions (`Finite K`); the paper has k = 1,…,K, so this holds.
- "Λ_k injective near ρ_k(θ)" is read as: injective on some neighbourhood N k of ρ_k(θ).
- Continuity only at θ is used.

## T2c `identifiedOn_of_factorsOn_local`, `identifiedOn_iff_factorsOn_local`

**Paper.** No single sentence. It is the step from "equivalence gives equal ρ_k on U" to "g identified on U ∩ Θ_adm
iff g is constant on the level sets of (ρ_1,…,ρ_K) there", which Prop 3 then passes to the slices.

```lean
theorem identifiedOn_of_factorsOn_local {G : Type*} (ρ : ∀ k, Θ → Cf k)
    (Λ : ∀ k, Cf k → Pf k) (N : ∀ k, Set (Cf k)) (hΛ : ∀ k, InjOn (Λ k) (N k))
    (U A : Set Θ) (hU : ∀ k, MapsTo (ρ k) U (N k)) (g : Θ → G)
    (hg : FactorsOn (U ∩ A) ρ g) : IdentifiedOn (U ∩ A) ρ Λ g

theorem identifiedOn_iff_factorsOn_local {G : Type*} [Nonempty G] (ρ : ∀ k, Θ → Cf k)
    (Λ : ∀ k, Cf k → Pf k) (N : ∀ k, Set (Cf k)) (hΛ : ∀ k, InjOn (Λ k) (N k))
    (U A : Set Θ) (hU : ∀ k, MapsTo (ρ k) U (N k)) (g : Θ → G) :
    IdentifiedOn (U ∩ A) ρ Λ g ↔ FactorsOn (U ∩ A) ρ g
```

**Gaps.**
- A is any set; the paper uses Θ_adm = {h = 0}. The constraint h enters the paper's level set
  (ρ_1,…,ρ_K,h); here h is not in the joint reduction. On A both readings agree, since h = 0 there.
- `Nonempty G` is needed only to build g' off the image.

## T3a `ker_le_iff_mem_rowspan`

**Paper (Prop 3).** "By linear algebra, Dg v=0 for every v∈ker R ⟺ Dg∈rowspan R." Also "Conversely (eq:rank) gives the
annihilation on U∩Θ_adm."

```lean
theorem ker_le_iff_mem_rowspan (R : Matrix m n ℝ) (d : n → ℝ) :
    (∀ v : n → ℝ, R *ᵥ v = 0 → d ⬝ᵥ v = 0) ↔
      d ∈ Submodule.span ℝ (range R.row)
```

**Gaps.**
- One row d. For Dg with q rows apply it row by row.
- The row index m may be infinite; columns finite (Θ finite-dimensional).
- d and R are matrices, not derivatives.

## T3b `rowspan_iff_rank_fromRows`, `mem_rowspan_iff_rank`

**Paper (Prop 3, step From Θ_adm to a neighbourhood).** "At the points of U∩Θ_adm, Dg∈rowspan R, so [R;Dg] and R have
equal rank there." Prop 2: "there Dg∈rowspan Dρ, so the two ranks agree at θ".

```lean
theorem rowspan_iff_rank_fromRows [Finite m] [Finite p] (R : Matrix m n ℝ) (D : Matrix p n ℝ) :
    (∀ i, D i ∈ Submodule.span ℝ (range R.row)) ↔
      (Matrix.fromRows R D).rank = R.rank

theorem mem_rowspan_iff_rank [Finite m] (R : Matrix m n ℝ) (d : n → ℝ) :
    d ∈ Submodule.span ℝ (range R.row) ↔
      (Matrix.fromRows R (Matrix.replicateRow Unit d)).rank = R.rank
```

**Gaps.** Both directions are proved; the paper uses → here and ← in T3c. D may have several rows (g valued in ℝ^q).

## T3c `eventually_rowspan_of_rank_const`, `eventually_mem_rowspan_of_rank_const`

**Paper (Prop 3).** "Both ranks are constant near θ, so they are equal on a neighbourhood of θ, and that is
(eq:rank)." Prop 2: "With [Dρ;Dg] of constant rank as well, the condition at the point suffices: there
Dg∈rowspan Dρ, so the two ranks agree at θ and so near it."

```lean
theorem eventually_rowspan_of_rank_const [Finite m] [Finite p] {X : Type*} [TopologicalSpace X]
    (R : X → Matrix m n ℝ) (D : X → Matrix p n ℝ) (θ : X)
    (hR : ∀ᶠ x in 𝓝 θ, (R x).rank = (R θ).rank)
    (hRD : ∀ᶠ x in 𝓝 θ, (Matrix.fromRows (R x) (D x)).rank =
      (Matrix.fromRows (R θ) (D θ)).rank)
    (h0 : ∀ i, D θ i ∈ Submodule.span ℝ (range (R θ).row)) :
    ∀ᶠ x in 𝓝 θ, ∀ i, D x i ∈ Submodule.span ℝ (range (R x).row)

theorem eventually_mem_rowspan_of_rank_const [Finite m] {X : Type*} [TopologicalSpace X]
    (R : X → Matrix m n ℝ) (d : X → n → ℝ) (θ : X)
    (hR : ∀ᶠ x in 𝓝 θ, (R x).rank = (R θ).rank)
    (hRd : ∀ᶠ x in 𝓝 θ, (Matrix.fromRows (R x) (Matrix.replicateRow Unit (d x))).rank =
      (Matrix.fromRows (R θ) (Matrix.replicateRow Unit (d θ))).rank)
    (h0 : d θ ∈ Submodule.span ℝ (range (R θ).row)) :
    ∀ᶠ x in 𝓝 θ, d x ∈ Submodule.span ℝ (range (R x).row)
```

**Gaps.**
- R(·), D(·) are arbitrary functions; nothing ties them to Dρ_k, Dh, Dg. No continuity is assumed or needed.
- "Constant rank near θ" is read as: equal to the value at θ on a neighbourhood. This is the paper's hypothesis.
- Only the point θ is used. The paper's Prop 3 argues from all points of U ∩ Θ_adm; θ ∈ Θ_adm is one of them, so
  the hypothesis at θ alone suffices (the Lean statement is the stronger of the two readings).
- The bridge "Dg ∈ rowspan R on a neighbourhood ⟺ g locally identified" is NOT formalised. It also needs the slice step (T4) and the calculus
  lemma `ReductionExamples.const_on_fibre_iff_fderiv_comp_zero`, whose parametrisation of the slice is a hypothesis.

## T3d `eventually_ker_of_rank_const`

**Paper (Prop 2, step Locally).** "With [Dρ;Dg] of constant rank as well, the condition at the point suffices: there
Dg∈rowspan Dρ, so the two ranks agree at θ and so near it." The condition is "Dg v=0 for every v∈ker Dρ"; this is the
composition T3a → T3c → T3a back, one row.

```lean
theorem eventually_ker_of_rank_const [Finite m] {X : Type*} [TopologicalSpace X]
    (R : X → Matrix m n ℝ) (d : X → n → ℝ) (θ : X)
    (hR : ∀ᶠ x in 𝓝 θ, (R x).rank = (R θ).rank)
    (hRd : ∀ᶠ x in 𝓝 θ, (Matrix.fromRows (R x) (Matrix.replicateRow Unit (d x))).rank =
      (Matrix.fromRows (R θ) (Matrix.replicateRow Unit (d θ))).rank)
    (h0 : ∀ v : n → ℝ, R θ *ᵥ v = 0 → d θ ⬝ᵥ v = 0) :
    ∀ᶠ x in 𝓝 θ, ∀ v : n → ℝ, R x *ᵥ v = 0 → d x ⬝ᵥ v = 0
```

**Gaps.** One row: g real-valued. For g valued in ℝ^q the several-row form T3c with T3a applied row by row gives it;
that composition is ⟦HAND, unverified⟧, not compiled. Matrices are not tied to derivatives, as in T3c.

## T4 `rho_eq_iff_slice`, `identifiedOn_iff_const_on_slices`

**Paper (Prop 2, step Locally).** "θ',θ''∈U have ρ(θ')=ρ(θ'') if and only if they lie in one slice. With Λ injective,
observational equivalence is ρ(θ')=ρ(θ''), as in the step If. So g is identified on U if and only if it is constant on
every slice." Prop 3 uses the same step for the map (ρ_1,…,ρ_K,h).

```lean
theorem rho_eq_iff_slice (ρ : Θ → C) (φ : Θ → Y × Z) (ψ : Y → C) (hψ : Function.Injective ψ)
    (U : Set Θ) (hρ : ∀ θ ∈ U, ρ θ = ψ (φ θ).1) :
    ∀ a ∈ U, ∀ b ∈ U, ρ a = ρ b ↔ (φ a).1 = (φ b).1

theorem identifiedOn_iff_const_on_slices {G : Type*} (ρ : Θ → C) (Λ : C → P) (N : Set C)
    (hΛ : InjOn Λ N) (U : Set Θ) (hU : MapsTo ρ U N) (φ : Θ → Y × Z) (ψ : Y → C)
    (hψ : Function.Injective ψ) (hρ : ∀ θ ∈ U, ρ θ = ψ (φ θ).1) (g : Θ → G) :
    IdentifiedOn U (fun _ : Unit => ρ) (fun _ => Λ) g ↔
      ∀ a ∈ U, ∀ b ∈ U, (φ a).1 = (φ b).1 → g a = g b
```

**Gaps.**
- **The constant rank theorem is assumed, not proved:** the coordinates φ and the injective ψ with ρ = ψ ∘ fst ∘ φ on U
  are hypotheses. Mathlib has no constant rank theorem.
- φ need not be a homeomorphism and U need not be a cube: the proof uses only the factorisation and injectivity of ψ.
  Slices being connected with tangent space ker Dρ is NOT checked here.
- The theorem says "ρ = ψ ∘ (projection) ∘ φ"; the constant rank theorem gives ρ = ψ ∘ (linear projection) ∘ φ
  with ψ a chart of the image, injective on the image of the cube. Lean asks ψ injective on all of Y. That taking Y to
  be the image of U removes the difference is ⟦HAND, unverified⟧.
- One condition (Prop 2). `rho_eq_iff_slice` applies as stated to the joint map (ρ_1,…,ρ_K,h). The Prop 3 instance
  of `identifiedOn_iff_const_on_slices` (joint equivalence on U ∩ Θ_adm, h having no law map) is NOT formalised; a
  route through T2 then `rho_eq_iff_slice` is ⟦HAND, unverified⟧.

---

## Not checked (stated in the Lean header)

Prop 1: Fisher-information and compatible-set clauses. Prop 3: step Joint equivalence (null space of the joint data
metric). Counterexamples ρ=θ₁, g=θ₂² (Prop 2); c ↦ c³ (Prop 3); f(c)=c+c² sin(1/c) (the paragraph after Prop 3).
Weakened relative to the targets of 2026-12-01: nothing.
