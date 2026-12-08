reviewed: false

# Lean record for the leak geometry, 2026-12-07

Specification: `notes/COLLAPSE_2026-12-07.md` §§1–2, through the seven items of the request. Lean file:
`~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/LeakGeometry.lean`, namespace
`LeakGeometry`. It imports `QuerySystem.ReductionHub` and Mathlib. 22 theorems and one definition (`cost`), no
`sorry`, no axiom declared. Not committed. The aggregator `QuerySystem.lean` has one new line,
`import QuerySystem.LeakGeometry`.

Written by the LLM. "Covers" and "does not cover" below are the LLM's reading of each statement against the
specification. The user has not read the statements. Hand remarks are marked ⟦HAND⟧.

Notation, as in `LEAN_HUB_2026-12-07.md`. Index type `c` for the reduced block, `k` for the fibre block.
`Sum.elim u κ` is the vector (u, κ); Lean prints it `u ⊕ᵥ κ`. Three expressions are written out in every statement
and are not definitions:

    M = fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)          (A, εCᵀ; εC, ε²L)
    lift u = Sum.elim u (-(ε⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u)))        (u, −ε⁻¹L⁻¹Cu)
    S = A - Cᵀ * L⁻¹ * C

A, C, L are real matrices at one point and ε is a real number. Nothing ties them to a model, to an information
matrix or to derivatives. Nothing is said about how they vary from point to point, so (B) and (F) of the
specification are outside the file. M is assumed neither symmetric nor positive, except in item 6.

Totalised operations. `M⁻¹`, `L⁻¹`, `S⁻¹` are Mathlib's inverse, which is 0 when the determinant is not a unit.
`ε⁻¹` and `(ε ^ 2)⁻¹` are 0 at ε = 0. Each item says which hypothesis excludes the default value. The supremum in
`cost` is taken in `ℝ≥0∞` and is a true supremum.

## Against the specification and the request

No sentence of §§1–2 that was formalised turned out false.

One hypothesis was needed that its item did not state.

- **Item 2, the base form: ε ≠ 0.** The request lists no hypothesis for item 2. At ε = 0 Lean's ε⁻¹ is 0, the lift
  of u is (u, 0), and the identity fails: with A = C = L = 1 (1 × 1) and u = u′ = 1 the left side is 1 and the right
  side is 0. Lean: `base_form_needs_eps_ne_zero`. `base_form` assumes ε ≠ 0 and det L a unit, the hypotheses of
  item 1.

Hypotheses of the request that the proofs did not need. Each is dropped from the statement.

- **Item 1: L symmetric.** With the fibre vector on the left, (0, κ′)·M(u, κ), the graph is κ = −ε⁻¹L⁻¹Cu for any
  invertible L. With the fibre vector on the right it is κ = −ε⁻¹(Lᵀ)⁻¹Cu ⟦HAND⟧. The two agree when L is symmetric,
  as for the specification's positive definite M.
- **Item 3: A symmetric.** The split uses L symmetric, det L and det S units, ε ≠ 0. A is arbitrary. L symmetric
  is needed (a hand counterexample is under item 3).
- **Item 4: L symmetric.** At d_k = 0 the identity holds for det L and det S units and ε ≠ 0.

One sentence of the specification needs a reading.

- §2: "The maps of Θ that preserve each fibre of ρ are still a group." All such maps form a monoid; the group is
  the bijections among them ⟦HAND⟧. The Lean statements on the cost hold for all maps. No group is built.

Other differences from the request.

- Item 6 is two theorems, `base_form_le` and `base_form_eq_iff`. As requested, its one hypothesis is M positive
  definite.
- Item 1 is one-sided: the fibre vector is on the left.
- Item 5 keeps all the hypotheses of both theorems, though three follow from the others ⟦HAND⟧ (under items 3–5).
- Invertibility is asked as `IsUnit det`. No positivity is assumed in items 1–5, apart from what
  `ReductionHub.cond_sq_split` asks in item 5.
- `[DecidableEq c]` is not assumed in items 1, 2 and 6: those statements take no inverse and no identity matrix
  over `c`. (The linter was not tried on it.) Three helpers of item 6 have `[Finite c]`: the project's linter set
  rejected `[Fintype c]` as unused in their statements.
- The file has two explicit Mathlib imports besides `QuerySystem.ReductionHub`:
  `Mathlib.Topology.EMetricSpace.Defs` and `Mathlib.Data.ENNReal.Operations`.
- Ten declarations beyond the request: `mulVec_horizontal_lift`, `base_form_needs_eps_ne_zero`,
  `upper_shear_mul_upper_shear_neg`, `gram_block_factorisation_base`, `cond_sq_split_base_general`,
  `fibre_block_pos`, `fibre_block_isUnit_det`, `fibre_block_inv_form`, `base_form_gap`, `edist_le_cost`.

## 1. Horizontal directions

Specification: "The M-orthogonal complement of V is H = { (u, −ε⁻¹L⁻¹C u) }", with V = {(0, k)}.

```lean
theorem horizontal_iff {c k : Type*} [Fintype c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hLdet : IsUnit L.det) (hε : ε ≠ 0) (u : c → ℝ) (κ : k → ℝ) :
    (∀ κ' : k → ℝ, Sum.elim (0 : c → ℝ) κ' ⬝ᵥ
        fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) *ᵥ Sum.elim u κ = 0)
      ↔ κ = -(ε⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u))
```

For det L a unit and ε ≠ 0: (u, κ) is orthogonal to every fibre direction (0, κ′), in the form of M and with the
fibre vector on the left, iff κ = −ε⁻¹L⁻¹Cu.

```lean
theorem mulVec_horizontal_lift {c k : Type*} [Fintype c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hLdet : IsUnit L.det) (hε : ε ≠ 0) (u : c → ℝ) :
    fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) *ᵥ Sum.elim u (-(ε⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u)))
      = Sum.elim ((A - Cᵀ * L⁻¹ * C) *ᵥ u) 0
```

Helper: M sends the lift of u to (Su, 0).

- Both hypotheses are used. A does not enter.
- Totalised: `L⁻¹` and `ε⁻¹`. Without det L a unit the statement is false (L⁻¹ = 0; take u = 0 and κ ≠ 0 with
  Lκ = 0) ⟦HAND⟧. Without ε ≠ 0 it is false (at ε = 0 the left side holds for every κ and the right side says κ = 0)
  ⟦HAND⟧.
- Does not cover: H and V as subspaces, and that together they span. The statement is the membership test for one
  vector.

## 2. The base form

Specification: "For u lifted to H, its squared length is uᵀ(A − CᵀL⁻¹C)u: free of ε."

```lean
theorem base_form {c k : Type*} [Fintype c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hLdet : IsUnit L.det) (hε : ε ≠ 0) (u u' : c → ℝ) :
    Sum.elim u (-(ε⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u))) ⬝ᵥ
        fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) *ᵥ Sum.elim u' (-(ε⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u')))
      = u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u'
```

For det L a unit and ε ≠ 0: the form of M at the lifts of u and u′ is u·Su′. The specification's sentence is the
case u′ = u.

```lean
theorem base_form_needs_eps_ne_zero :
    ∃ (A C L : Matrix (Fin 1) (Fin 1) ℝ) (u u' : Fin 1 → ℝ), IsUnit L.det ∧
      Sum.elim u (-((0 : ℝ)⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u))) ⬝ᵥ
          fromBlocks A ((0 : ℝ) • Cᵀ) ((0 : ℝ) • C) ((0 : ℝ) ^ 2 • L) *ᵥ
            Sum.elim u' (-((0 : ℝ)⁻¹) • (L⁻¹ *ᵥ (C *ᵥ u')))
        ≠ u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u'
```

At ε = 0 the identity fails for 1 × 1 blocks.

- det L a unit is used by the proof. The statement also holds for singular L, only through the default value:
  L⁻¹ = 0, the lift is (u, 0), and both sides are u·Au′ ⟦HAND⟧. The hypothesis is kept because without it `L⁻¹` is
  not the inverse.
- "Free of ε" here means that ε does not occur on the right side. That A, C, L do not depend on ε is the
  parametrisation, not a theorem.
- Does not cover: that S is positive definite when M is.

## 3, 4, 5. The split along horizontal and fibre directions

Specification: "κ_g² = dg M⁻¹ dgᵀ = d_c A⁻¹ d_cᵀ + ε⁻² w L⊥⁻¹ wᵀ = h (A − CᵀL⁻¹C)⁻¹ hᵀ + ε⁻² d_k L⁻¹ d_kᵀ
(h = d_c − ε⁻¹ d_k L⁻¹C)", and "For a claim in 𝒜_ρ (d_k = 0) it gives κ_g² = d_c (A − CᵀL⁻¹C)⁻¹ d_cᵀ".

```lean
theorem cond_sq_split_base {c k : Type*} [Fintype c] [Fintype k] [DecidableEq c] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hL : L.IsSymm) (hLdet : IsUnit L.det) (hS : IsUnit (A - Cᵀ * L⁻¹ * C).det) (hε : ε ≠ 0)
    (dc : c → ℝ) (dk : k → ℝ) :
    Sum.elim dc dk ⬝ᵥ (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L))⁻¹ *ᵥ Sum.elim dc dk
      = (dc - ε⁻¹ • (Cᵀ *ᵥ (L⁻¹ *ᵥ dk))) ⬝ᵥ
            (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ (dc - ε⁻¹ • (Cᵀ *ᵥ (L⁻¹ *ᵥ dk)))
        + (ε ^ 2)⁻¹ * (dk ⬝ᵥ L⁻¹ *ᵥ dk)
```

Item 3. L symmetric, det L and det S units, ε ≠ 0. All four are used. Without L symmetric the statement is false
⟦HAND⟧: with `c` of size 1, `k` of size 2, A = 2, C = (1; 0), L = (1, 1; 0, 1), ε = 1, d_c = 0, d_k = (0, 1) one
gets S = 1, h = 1, d·M⁻¹d = 1, and the right side is 2.

```lean
theorem cond_sq_basic {c k : Type*} [Fintype c] [Fintype k] [DecidableEq c] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hLdet : IsUnit L.det) (hS : IsUnit (A - Cᵀ * L⁻¹ * C).det) (hε : ε ≠ 0) (dc : c → ℝ) :
    Sum.elim dc (0 : k → ℝ) ⬝ᵥ
        (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L))⁻¹ *ᵥ Sum.elim dc (0 : k → ℝ)
      = dc ⬝ᵥ (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ dc
```

Item 4, the case d_k = 0. det L and det S units, ε ≠ 0.

```lean
theorem two_splits_agree {c k : Type*} [Fintype c] [Fintype k] [DecidableEq c] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hA : A.PosDef) (hLperp : (L - C * A⁻¹ * Cᵀ).PosDef)
    (hL : L.IsSymm) (hLdet : IsUnit L.det) (hS : IsUnit (A - Cᵀ * L⁻¹ * C).det) (hε : ε ≠ 0)
    (dc : c → ℝ) (dk : k → ℝ) :
    dc ⬝ᵥ A⁻¹ *ᵥ dc
        + (ε ^ 2)⁻¹ * ((dk - ε • (C *ᵥ (A⁻¹ *ᵥ dc))) ⬝ᵥ
            (L - C * A⁻¹ * Cᵀ)⁻¹ *ᵥ (dk - ε • (C *ᵥ (A⁻¹ *ᵥ dc))))
      = (dc - ε⁻¹ • (Cᵀ *ᵥ (L⁻¹ *ᵥ dk))) ⬝ᵥ
            (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ (dc - ε⁻¹ • (Cᵀ *ᵥ (L⁻¹ *ᵥ dk)))
        + (ε ^ 2)⁻¹ * (dk ⬝ᵥ L⁻¹ *ᵥ dk)
```

Item 5. The first two hypotheses and ε ≠ 0 are those of `ReductionHub.cond_sq_split`; the next three and ε ≠ 0 are
those of `cond_sq_split_base`. The left side is the paper's split, the right side the new one. Proof: both equal
d·M⁻¹d.

```lean
theorem cond_sq_split_base_general {c k : Type*} [Fintype c] [Fintype k] [DecidableEq c]
    [DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hLdet : IsUnit L.det) (hS : IsUnit (A - Cᵀ * L⁻¹ * C).det) (hε : ε ≠ 0)
    (dc : c → ℝ) (dk : k → ℝ) :
    Sum.elim dc dk ⬝ᵥ (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L))⁻¹ *ᵥ Sum.elim dc dk
      = (dc - ε⁻¹ • (Cᵀ *ᵥ ((L⁻¹)ᵀ *ᵥ dk))) ⬝ᵥ
            (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ (dc - ε⁻¹ • (Cᵀ *ᵥ (L⁻¹ *ᵥ dk)))
        + (ε ^ 2)⁻¹ * (dk ⬝ᵥ L⁻¹ *ᵥ dk)
```

The split with no symmetry. The two arguments of S⁻¹ differ by a transpose of L⁻¹. Items 3 and 4 are proved from
this.

```lean
theorem gram_block_factorisation_base {c k : Type*} [Fintype c] [Fintype k] [DecidableEq c]
    [DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hLdet : IsUnit L.det) (hε : ε ≠ 0) :
    fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)
      = fromBlocks 1 (ε⁻¹ • (Cᵀ * L⁻¹)) 0 1
        * fromBlocks (A - Cᵀ * L⁻¹ * C) 0 0 (ε ^ 2 • L)
        * fromBlocks 1 0 (ε⁻¹ • (L⁻¹ * C)) 1
```

Helper: M = (1, ε⁻¹CᵀL⁻¹; 0, 1) · diag(S, ε²L) · (1, 0; ε⁻¹L⁻¹C, 1). No symmetry. Proved by multiplying the blocks
out.

```lean
theorem upper_shear_mul_upper_shear_neg {c k : Type*} [Fintype c] [Fintype k] [DecidableEq c]
    [DecidableEq k] (X : Matrix c k ℝ) :
    fromBlocks (1 : Matrix c c ℝ) X 0 (1 : Matrix k k ℝ) * fromBlocks 1 (-X) 0 1 = 1
```

Helper: (1, X; 0, 1)·(1, −X; 0, 1) = 1.

- Totalised: `M⁻¹`, `L⁻¹`, `S⁻¹`, `ε⁻¹`, `(ε ^ 2)⁻¹`. The hypotheses make each a true inverse. For `M⁻¹` the proof of
  `cond_sq_split_base_general` exhibits a right inverse of M.
- h is written as the column d_c − ε⁻¹CᵀL⁻¹d_k. The specification writes the row d_c − ε⁻¹d_kL⁻¹C. Its transpose
  is d_c − ε⁻¹Cᵀ(L⁻¹)ᵀd_k, the left argument in `cond_sq_split_base_general`. For L symmetric they are equal.
- In `two_splits_agree` the three hypotheses of `cond_sq_split_base` follow from those of `cond_sq_split`: L =
  L⊥ + CA⁻¹Cᵀ is symmetric and positive definite; M is positive definite (`ReductionHub.gram_block_posDef`); then
  S is positive definite by `base_form` ⟦HAND⟧. That is not proved in Lean, and the statement asks for all of them.
- Gaps. The left side is the number d·M⁻¹d. That it is κ_g² needs M positive definite
  (`ReductionHub.cond_sq_isGreatest`) and is not restated. "The second is the splitting T = H ⊕ V", "the
  expression in Proposition 4(ii)" and the paragraph "In statistics' words" are not stated or checked.
- The specification's "checked numerically on 300 random blocks" is superseded by the proofs for the identities
  listed here.

## 6. The base form is no larger than the reduced block

Request (no sentence of the specification): with M positive definite, u·Su ≤ u·Au, with equality iff Cu = 0.

```lean
theorem base_form_le {c k : Type*} [Fintype c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hM : (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef) (u : c → ℝ) :
    u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u ≤ u ⬝ᵥ A *ᵥ u
```

```lean
theorem base_form_eq_iff {c k : Type*} [Fintype c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hM : (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef) (u : c → ℝ) :
    u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u = u ⬝ᵥ A *ᵥ u ↔ C *ᵥ u = 0
```

```lean
theorem base_form_gap {c k : Type*} [Fintype c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (u : c → ℝ) :
    u ⬝ᵥ A *ᵥ u - u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u = (C *ᵥ u) ⬝ᵥ L⁻¹ *ᵥ (C *ᵥ u)
```

Helper: the difference of the two forms is the form of L⁻¹ at Cu. No hypothesis. For singular L both sides are 0.

```lean
theorem fibre_block_pos {c k : Type*} [Finite c] [Fintype k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hM : (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef) {κ : k → ℝ} (hκ : κ ≠ 0) :
    0 < κ ⬝ᵥ L *ᵥ κ
```

```lean
theorem fibre_block_isUnit_det {c k : Type*} [Finite c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hM : (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef) : IsUnit L.det
```

```lean
theorem fibre_block_inv_form {c k : Type*} [Finite c] [Fintype k] [DecidableEq k]
    (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ)
    (hM : (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef) (v : k → ℝ) :
    0 ≤ v ⬝ᵥ L⁻¹ *ᵥ v ∧ (v ⬝ᵥ L⁻¹ *ᵥ v = 0 ↔ v = 0)
```

Helpers: from M positive definite, the form of L is positive off zero, L is invertible, and the form of L⁻¹ is
nonnegative and vanishes only at zero.

- Totalised: `L⁻¹`. M positive definite makes it the true inverse (`fibre_block_isUnit_det`).
- ε ≠ 0 is not assumed. For `k` nonempty it follows from M positive definite ⟦HAND⟧; the proofs do not split into
  cases.
- Of `M.PosDef` the proofs use only the sign of the form at the vectors (0, κ). They use neither the symmetry of M
  nor the sign at other vectors.

## 7. The cost of a map of the parameter space

Specification: "The maps of Θ that preserve each fibre of ρ are still a group. Each has a cost
c(φ) = sup_θ d(P_θ, P_φ(θ)), with c(φ∘ψ) ≤ c(φ) + c(ψ) and c(id) = 0: a group with a length. The exact symmetries
are the elements of length zero; with a leak the length is of order ε times the displacement along the fibre in L."

```lean
noncomputable def cost {Θ P : Type*} [PseudoEMetricSpace P] (Ψ : Θ → P) (φ : Θ → Θ) : ℝ≥0∞ :=
  ⨆ θ, edist (Ψ θ) (Ψ (φ θ))
```

The one definition of the file. `Ψ θ` is the specification's P_θ and `edist` is its d.

```lean
theorem cost_id {Θ P : Type*} [PseudoEMetricSpace P] (Ψ : Θ → P) : cost Ψ id = 0
```

```lean
theorem cost_comp_le {Θ P : Type*} [PseudoEMetricSpace P] (Ψ : Θ → P) (φ ψ : Θ → Θ) :
    cost Ψ (φ ∘ ψ) ≤ cost Ψ ψ + cost Ψ φ
```

```lean
theorem cost_eq_zero_iff {Θ P : Type*} [PseudoEMetricSpace P] (Ψ : Θ → P) (φ : Θ → Θ) :
    cost Ψ φ = 0 ↔ ∀ θ, edist (Ψ θ) (Ψ (φ θ)) = 0
```

```lean
theorem cost_symm {Θ P : Type*} [PseudoEMetricSpace P] (Ψ : Θ → P) (e : Θ ≃ Θ) :
    cost Ψ e.symm = cost Ψ e
```

```lean
theorem cost_eq_zero_of_fibre_preserving {Θ P B : Type*} [PseudoEMetricSpace P]
    (Λ : B → P) (ρ : Θ → B) (φ : Θ → Θ) (hφ : ∀ θ, ρ (φ θ) = ρ θ) :
    cost (Λ ∘ ρ) φ = 0
```

```lean
theorem edist_le_cost {Θ P : Type*} [PseudoEMetricSpace P] (Ψ : Θ → P) (φ : Θ → Θ) (θ : Θ) :
    edist (Ψ θ) (Ψ (φ θ)) ≤ cost Ψ φ
```

Helper: each displacement is at most the cost.

- `Θ` is a bare type. `P` is any type with an extended pseudo-distance (`PseudoEMetricSpace`): the distance may be
  ∞, and distinct points may be at distance 0. Which distance between laws is meant is not fixed.
- The cost is an extended nonnegative real. It may be ∞. Over an empty `Θ` it is 0.
- `φ` and `ψ` are arbitrary maps `Θ → Θ` in all but `cost_symm`, which takes a bijection `e : Θ ≃ Θ`. The proofs use
  `edist_self`, the triangle inequality and `edist_comm`.
- Does not cover: the group. That the fibre-preserving bijections form a group is not stated.
- Cost 0 is distance 0 at every θ (`cost_eq_zero_iff`). In a pseudo-distance that is not Ψ(φ θ) = Ψ(θ).
- `cost_eq_zero_of_fibre_preserving` is one direction: fibre-preserving gives cost 0 when Ψ = Λ ∘ ρ exactly. The
  converse fails for Λ not injective ⟦HAND⟧ and is not stated.
- Does not cover: "with a leak the length is of order ε times the displacement along the fibre in L". Nothing
  links `cost` to the matrices of items 1–6.

## Axioms

Each of the 22 theorems, and the definition `cost`, depends on `[propext, Classical.choice, Quot.sound]` and nothing
else. These are the three axioms Mathlib's classical mathematics uses. The file pins each line with `#guard_msgs`
in the two-line form, 23 pins. A pin prints nothing when it holds and fails the compile when it does not, so a
`sorry` or a new axiom in any dependency breaks the file. The compile below passed all 23 pins.

Each line was also seen printed, unguarded. The first compile, before the pins were added, printed 18 of them as
above; one helper had an error then, and it and its four dependents showed `sorryAx`. After the final build a
scratch file outside the project, importing the built module, printed those five:

```
'LeakGeometry.upper_shear_mul_upper_shear_neg' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeakGeometry.cond_sq_split_base_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeakGeometry.cond_sq_split_base' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeakGeometry.cond_sq_basic' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeakGeometry.two_splits_agree' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Unused hypotheses

The compile reports none. What the linter cannot see:

- `base_form`: det L a unit is used, but the statement survives without it through L⁻¹ = 0.
- `two_splits_agree`: of `A.PosDef` and `(L - C * A⁻¹ * Cᵀ).PosDef` only what `ReductionHub.cond_sq_split` uses
  (symmetry and invertibility of A, invertibility of L⊥). Three of its hypotheses follow from the other three
  ⟦HAND⟧.
- `base_form_le`, `base_form_eq_iff`: of `M.PosDef` only the sign at the vectors (0, κ).

## Compile

From `~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem`, 2026-12-07, after the last edit:

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 900 lake env lean -DrelaxedAutoImplicit=false -Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3 QuerySystem/LeakGeometry.lean
```

Exit code 0, 35 seconds. No error and no warning from Lean. Lake printed ten lines of the form
`warning: <package>: repository '…/.lake/packages/<package>' has local changes` before Lean started; they are left
out below. The rest of the output, complete (the 23 `#check` lines):

```
@LeakGeometry.mulVec_horizontal_lift : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  IsUnit L.det →
    ε ≠ 0 →
      ∀ (u : c → ℝ),
        fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) *ᵥ (u ⊕ᵥ -ε⁻¹ • L⁻¹ *ᵥ C *ᵥ u) = (A - Cᵀ * L⁻¹ * C) *ᵥ u ⊕ᵥ 0
@LeakGeometry.horizontal_iff : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  IsUnit L.det →
    ε ≠ 0 →
      ∀ (u : c → ℝ) (κ : k → ℝ),
        (∀ (κ' : k → ℝ), (0 ⊕ᵥ κ') ⬝ᵥ fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) *ᵥ (u ⊕ᵥ κ) = 0) ↔
          κ = -ε⁻¹ • L⁻¹ *ᵥ C *ᵥ u
@LeakGeometry.base_form : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  IsUnit L.det →
    ε ≠ 0 →
      ∀ (u u' : c → ℝ),
        (u ⊕ᵥ -ε⁻¹ • L⁻¹ *ᵥ C *ᵥ u) ⬝ᵥ fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) *ᵥ (u' ⊕ᵥ -ε⁻¹ • L⁻¹ *ᵥ C *ᵥ u') =
          u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u'
LeakGeometry.base_form_needs_eps_ne_zero : ∃ A C L u u',
  IsUnit L.det ∧
    (u ⊕ᵥ -0⁻¹ • L⁻¹ *ᵥ C *ᵥ u) ⬝ᵥ fromBlocks A (0 • Cᵀ) (0 • C) (0 ^ 2 • L) *ᵥ (u' ⊕ᵥ -0⁻¹ • L⁻¹ *ᵥ C *ᵥ u') ≠
      u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u'
@LeakGeometry.upper_shear_mul_upper_shear_neg : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq c] [inst_3 : DecidableEq k] (X : Matrix c k ℝ), fromBlocks 1 X 0 1 * fromBlocks 1 (-X) 0 1 = 1
@LeakGeometry.gram_block_factorisation_base : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq c] [inst_3 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  IsUnit L.det →
    ε ≠ 0 →
      fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L) =
        fromBlocks 1 (ε⁻¹ • (Cᵀ * L⁻¹)) 0 1 * fromBlocks (A - Cᵀ * L⁻¹ * C) 0 0 (ε ^ 2 • L) *
          fromBlocks 1 0 (ε⁻¹ • (L⁻¹ * C)) 1
@LeakGeometry.cond_sq_split_base_general : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq c] [inst_3 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  IsUnit L.det →
    IsUnit (A - Cᵀ * L⁻¹ * C).det →
      ε ≠ 0 →
        ∀ (dc : c → ℝ) (dk : k → ℝ),
          (dc ⊕ᵥ dk) ⬝ᵥ (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L))⁻¹ *ᵥ (dc ⊕ᵥ dk) =
            (dc - ε⁻¹ • Cᵀ *ᵥ L⁻¹ᵀ *ᵥ dk) ⬝ᵥ (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ (dc - ε⁻¹ • Cᵀ *ᵥ L⁻¹ *ᵥ dk) +
              (ε ^ 2)⁻¹ * dk ⬝ᵥ L⁻¹ *ᵥ dk
@LeakGeometry.cond_sq_split_base : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq c] [inst_3 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  L.IsSymm →
    IsUnit L.det →
      IsUnit (A - Cᵀ * L⁻¹ * C).det →
        ε ≠ 0 →
          ∀ (dc : c → ℝ) (dk : k → ℝ),
            (dc ⊕ᵥ dk) ⬝ᵥ (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L))⁻¹ *ᵥ (dc ⊕ᵥ dk) =
              (dc - ε⁻¹ • Cᵀ *ᵥ L⁻¹ *ᵥ dk) ⬝ᵥ (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ (dc - ε⁻¹ • Cᵀ *ᵥ L⁻¹ *ᵥ dk) +
                (ε ^ 2)⁻¹ * dk ⬝ᵥ L⁻¹ *ᵥ dk
@LeakGeometry.cond_sq_basic : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq c] [inst_3 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  IsUnit L.det →
    IsUnit (A - Cᵀ * L⁻¹ * C).det →
      ε ≠ 0 →
        ∀ (dc : c → ℝ),
          (dc ⊕ᵥ 0) ⬝ᵥ (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L))⁻¹ *ᵥ (dc ⊕ᵥ 0) = dc ⬝ᵥ (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ dc
@LeakGeometry.two_splits_agree : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq c] [inst_3 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  A.PosDef →
    (L - C * A⁻¹ * Cᵀ).PosDef →
      L.IsSymm →
        IsUnit L.det →
          IsUnit (A - Cᵀ * L⁻¹ * C).det →
            ε ≠ 0 →
              ∀ (dc : c → ℝ) (dk : k → ℝ),
                dc ⬝ᵥ A⁻¹ *ᵥ dc +
                    (ε ^ 2)⁻¹ * (dk - ε • C *ᵥ A⁻¹ *ᵥ dc) ⬝ᵥ (L - C * A⁻¹ * Cᵀ)⁻¹ *ᵥ (dk - ε • C *ᵥ A⁻¹ *ᵥ dc) =
                  (dc - ε⁻¹ • Cᵀ *ᵥ L⁻¹ *ᵥ dk) ⬝ᵥ (A - Cᵀ * L⁻¹ * C)⁻¹ *ᵥ (dc - ε⁻¹ • Cᵀ *ᵥ L⁻¹ *ᵥ dk) +
                    (ε ^ 2)⁻¹ * dk ⬝ᵥ L⁻¹ *ᵥ dk
@LeakGeometry.fibre_block_pos : ∀ {c : Type u_1} {k : Type u_2} [Finite c] [inst : Fintype k] (A : Matrix c c ℝ)
  (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef → ∀ {κ : k → ℝ}, κ ≠ 0 → 0 < κ ⬝ᵥ L *ᵥ κ
@LeakGeometry.fibre_block_isUnit_det : ∀ {c : Type u_1} {k : Type u_2} [Finite c] [inst : Fintype k]
  [inst_1 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef → IsUnit L.det
@LeakGeometry.fibre_block_inv_form : ∀ {c : Type u_1} {k : Type u_2} [Finite c] [inst : Fintype k]
  [inst_1 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef → ∀ (v : k → ℝ), 0 ≤ v ⬝ᵥ L⁻¹ *ᵥ v ∧ (v ⬝ᵥ L⁻¹ *ᵥ v = 0 ↔ v = 0)
@LeakGeometry.base_form_gap : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (u : c → ℝ),
  u ⬝ᵥ A *ᵥ u - u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u = C *ᵥ u ⬝ᵥ L⁻¹ *ᵥ C *ᵥ u
@LeakGeometry.base_form_le : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef → ∀ (u : c → ℝ), u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u ≤ u ⬝ᵥ A *ᵥ u
@LeakGeometry.base_form_eq_iff : ∀ {c : Type u_1} {k : Type u_2} [inst : Fintype c] [inst_1 : Fintype k]
  [inst_2 : DecidableEq k] (A : Matrix c c ℝ) (C : Matrix k c ℝ) (L : Matrix k k ℝ) (ε : ℝ),
  (fromBlocks A (ε • Cᵀ) (ε • C) (ε ^ 2 • L)).PosDef →
    ∀ (u : c → ℝ), u ⬝ᵥ (A - Cᵀ * L⁻¹ * C) *ᵥ u = u ⬝ᵥ A *ᵥ u ↔ C *ᵥ u = 0
@LeakGeometry.cost : {Θ : Type u_1} → {P : Type u_2} → [PseudoEMetricSpace P] → (Θ → P) → (Θ → Θ) → ℝ≥0∞
@LeakGeometry.edist_le_cost : ∀ {Θ : Type u_1} {P : Type u_2} [inst : PseudoEMetricSpace P] (Ψ : Θ → P) (φ : Θ → Θ)
  (θ : Θ), edist (Ψ θ) (Ψ (φ θ)) ≤ LeakGeometry.cost Ψ φ
@LeakGeometry.cost_eq_zero_iff : ∀ {Θ : Type u_1} {P : Type u_2} [inst : PseudoEMetricSpace P] (Ψ : Θ → P) (φ : Θ → Θ),
  LeakGeometry.cost Ψ φ = 0 ↔ ∀ (θ : Θ), edist (Ψ θ) (Ψ (φ θ)) = 0
@LeakGeometry.cost_id : ∀ {Θ : Type u_1} {P : Type u_2} [inst : PseudoEMetricSpace P] (Ψ : Θ → P),
  LeakGeometry.cost Ψ id = 0
@LeakGeometry.cost_comp_le : ∀ {Θ : Type u_1} {P : Type u_2} [inst : PseudoEMetricSpace P] (Ψ : Θ → P) (φ ψ : Θ → Θ),
  LeakGeometry.cost Ψ (φ ∘ ψ) ≤ LeakGeometry.cost Ψ ψ + LeakGeometry.cost Ψ φ
@LeakGeometry.cost_symm : ∀ {Θ : Type u_1} {P : Type u_2} [inst : PseudoEMetricSpace P] (Ψ : Θ → P) (e : Θ ≃ Θ),
  LeakGeometry.cost Ψ ⇑e.symm = LeakGeometry.cost Ψ ⇑e
@LeakGeometry.cost_eq_zero_of_fibre_preserving : ∀ {Θ : Type u_1} {P : Type u_2} {B : Type u_3}
  [inst : PseudoEMetricSpace P] (Λ : B → P) (ρ : Θ → B) (φ : Θ → Θ),
  (∀ (θ : Θ), ρ (φ θ) = ρ θ) → LeakGeometry.cost (Λ ∘ ρ) φ = 0
```

Then, the check of record:

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 900 lake build QuerySystem.LeakGeometry
```

Exit code 0, 46 seconds. `Replayed QuerySystem.ReductionHub`, then `Built QuerySystem.LeakGeometry (32s)`, then
`Build completed successfully (2683 jobs).` The build printed the same 23 `#check` lines as `info:` and no warning
or error for this module. The whole library was not rebuilt: only this module and what it imports.

Two earlier compiles are not shown. The first had one error (a missing `neg_zero` in the simp set of
`upper_shear_mul_upper_shear_neg`), three linter warnings on `[Fintype c]` in the helpers of item 6, and one unused
simp argument. All were fixed before the second, which passed with the output above. Between the second and the
one shown only the header comment changed. No requested statement changed after the first compile.
