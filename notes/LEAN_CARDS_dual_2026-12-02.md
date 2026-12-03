reviewed: false

# Statement-audit cards: the dual structure (2026-12-02)

Lean file: `~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/DualStructure.lean`
(not in the library index `QuerySystem.lean`). Paper: `paper/core.tex` as of 2026-12-02. Claims: the hand claims of
`doc/LOG.md`, entry 2026-12-02 ("the dual structure"), numbered D1–D6 in the request for the file.

Compile 2026-12-02, from the project directory, toolchain v4.29.0:
`lake env lean QuerySystem/DualStructure.lean` gives 0 errors, 0 warnings, 0 `sorry`. A second run with the
`lakefile.toml` options passed by hand (`-Dpp.unicode.fun=true -DrelaxedAutoImplicit=false
-Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3`) is also silent. `lake build` was not run. Axioms: each
theorem uses a subset of `[propext, Classical.choice, Quot.sound]`, pinned by `#guard_msgs` (two-line form); a
corrupted pin in a copy of the final file was seen to fail.

These cards are the statement audit of `~/Research/Mathematics/Resolvent_Framework/notes/programme/WORKFLOW.md`
(§ Lean as verification) in draft. The audit is done only when the user has read them. A change to any statement
below voids the read.

## Definitions used

No project definition. The file imports Mathlib only and defines nothing. Representability is written inline in each
statement as `∃ w, ∀ v, ℓ v = inner ℝ w (J v)`.

Mathlib objects in the statements, with what they unfold to:
- `f '' A` (`Set.image`): `{b | ∃ a ∈ A, f a = b}`. `f ⁻¹' B` (`Set.preimage`): `{a | f a ∈ B}`.
- `⋂ i, B i`, `⋃ i, B i`: intersection and union over an index type (`ι : Sort*`, any index, possibly empty).
  `Bᶜ`: complement.
- `A ⊂ B`: `A ⊆ B ∧ ¬ B ⊆ A`.
- `GaloisConnection l u`: `∀ a b, l a ≤ b ↔ a ≤ u b` (here `≤` on sets is `⊆`).
- `IsGreatest S a`: `a ∈ S ∧ ∀ b ∈ S, b ≤ a`. `IsLeast S a`: `a ∈ S ∧ ∀ b ∈ S, a ≤ b`.
  `BddAbove S`: `∃ M, ∀ r ∈ S, r ≤ M`.
- `Metric.closedBall z U`: `{x | dist x z ≤ U}`. `U : ℝ` may be negative; then the ball is empty.
- `Set.univ.pi B`: `{x | ∀ i, x i ∈ B i}`, the box.
- `inner ℝ x y`: the real inner product ⟪x, y⟫. `‖x‖`: the norm it induces. `|r|`: absolute value on ℝ (equal to
  `‖r‖` there).
- `E →L[ℝ] F`: continuous ℝ-linear maps. `K →ₗ[ℝ] ℝ`: linear maps (no continuity) on a subspace `K`.
- `ContinuousLinearMap.adjoint J`: the map `J† : F →L[ℝ] E` with `⟪J† y, x⟫ = ⟪y, J x⟫` for all x, y (needs `E`, `F`
  complete). `(A.comp B) v = A (B v)`.
- Typeclasses: `PseudoMetricSpace V` (distance, possibly 0 between distinct points), `SeminormedAddCommGroup V`
  (seminorm; `dist x y = ‖x - y‖`), `InnerProductSpace ℝ E`, `FiniteDimensional ℝ F`, `CompleteSpace E`.

Section variables, verbatim. In D1–D4: `variable {α β γ : Type*}`. In D5–D6:
`variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [NormedAddCommGroup F] [InnerProductSpace ℝ F]`.
Namespace `DualStructure`, with `open Set`.

How the paper's notions map. The binding function F = φ∘Ψ is any map `F : Θ → V`; `V` is ℝᵏ with the norm on the
values of φ; `z` is the data value φ(y); `U` is the data uncertainty. `ρ : Θ → C` is the reduction and `φ' : C → V`
the reduced observable. In D5–D6, `J` is the Jacobian of the binding function at a point and `ℓ` is Dg for a scalar
claim g; `E` is the space of parameter changes, `F` the space of statistic values, each with an inner product
(Definition 2: "Let the norms come from inner products"). In this section `F` is a type; in D1–D4 `F` is a function.

Statements below are pasted mechanically from the file (theorem header up to `:=`).

---

## D1a `image_subset_iff_subset_preimage`

**Claim (LOG; no sentence of core.tex).** "image and preimage are adjoint, f₊A ⊆ B ⟺ A ⊆ f*B".

```lean
theorem image_subset_iff_subset_preimage (f : α → β) (A : Set α) (B : Set β) :
    f '' A ⊆ B ↔ A ⊆ f ⁻¹' B
```

**Gaps.** Mathlib's `Set.image_subset_iff`, restated. Nothing new.

## D1b `galoisConnection_image_preimage`

**Claim (LOG).** The same adjunction, as an order-theoretic statement: image is left adjoint to preimage.

```lean
theorem galoisConnection_image_preimage (f : α → β) :
    GaloisConnection (Set.image f) (Set.preimage f)
```

**Gaps.** Added beyond the request. Mathlib's `Set.image_preimage`, restated. "Adjoint" here is the order-theoretic sense (a Galois connection
between the two power sets ordered by ⊆), not the adjoint of a linear map.

## D1c `preimage_isGreatest`

**Claim (request D1).** `f ⁻¹' B` is the greatest A with `f '' A ⊆ B`.

```lean
theorem preimage_isGreatest (f : α → β) (B : Set β) :
    IsGreatest {A : Set α | f '' A ⊆ B} (f ⁻¹' B)
```

**Gaps.** None beyond D1a: it is D1a read at its largest solution.

## D1d `compatible_isGreatest`

**Claim (LOG).** "so Θ_U(y) is the largest set of models whose predictions all lie in the disc".

```lean
theorem compatible_isGreatest {Θ V : Type*} [PseudoMetricSpace V] (F : Θ → V) (z : V) (U : ℝ) :
    IsGreatest {A : Set Θ | F '' A ⊆ Metric.closedBall z U} {θ | dist (F θ) z ≤ U}
```

**Gaps.**
- The compatible set is written in its metric form `{θ | dist (F θ) z ≤ U}`; D3b gives the norm form of eq:beta.
- "Disc" is the closed ball `Metric.closedBall z U` in the distance of `V`. "Largest" is with respect to ⊆.

## D2a `preimage_comp_eq`

**Claim (LOG).** "preimages compose contravariantly".

```lean
theorem preimage_comp_eq (f : α → β) (g : β → γ) (B : Set γ) :
    (g ∘ f) ⁻¹' B = f ⁻¹' (g ⁻¹' B)
```

**Gaps.** Mathlib's `Set.preimage_comp`, restated. It holds by unfolding.

## D2b `tube_eq`

**Paper (§3.2, eq:tube).** "At ε=0 the binding function of a reduced observable is φ′∘ρ, so the models a record
admits are Θ_U(y) = ρ⁻¹(φ′⁻¹(B_U(φ(y)))), a set of reduced coefficients, small where φ′ is well conditioned, pulled
back to a union of whole fibres." And the diagram after it: "with each set in the bottom row the inverse image of the
next".

```lean
theorem tube_eq {Θ C V : Type*} [PseudoMetricSpace V] (ρ : Θ → C) (φ' : C → V) (z : V)
    (U : ℝ) :
    {θ | dist ((φ' ∘ ρ) θ) z ≤ U} = ρ ⁻¹' (φ' ⁻¹' Metric.closedBall z U)
```

**Gaps.**
- ε = 0 is built in: the binding function is exactly `φ' ∘ ρ`. The leak O(ε) is not modelled.
- The left side uses `dist`; the paper's Θ_U(y) is defined with `‖Δφ(θ)‖`. For a normed `V` the two agree by D3b.
- "Pulled back to a union of whole fibres" (that the set is saturated for ρ) is not stated. "Small where φ′ is well
  conditioned" is not stated.
- `C` is any type; the paper's 𝒞 is an open set of a Euclidean space. Nothing here uses that.

## D3a `compatible_eq_preimage`

**Paper (Definition 1, eq:beta, second equality).** "Θ_U(y) = {θ : ‖Δφ(θ)‖ ≤ U} = (φ∘Ψ)⁻¹(B_U(φ(y)))". Also
§2.3: "The level set gives way to the inverse image of the ball about the data."

```lean
theorem compatible_eq_preimage {Θ V : Type*} [PseudoMetricSpace V] (F : Θ → V) (z : V) (U : ℝ) :
    {θ | dist (F θ) z ≤ U} = F ⁻¹' Metric.closedBall z U
```

**Gaps.** Metric form, `dist (F θ) z`, not the paper's `‖Δφ(θ)‖`; see D3b. It holds by unfolding the definition of
the closed ball.

## D3b `compatible_eq_preimage_norm`

**Paper (eq:beta, as written).** Δφ(θ) = φ(Ψ(θ)) − φ(y) and Θ_U(y) = {θ : ‖Δφ(θ)‖ ≤ U} = (φ∘Ψ)⁻¹(B_U(φ(y))).

```lean
theorem compatible_eq_preimage_norm {Θ V : Type*} [SeminormedAddCommGroup V] (F : Θ → V) (z : V)
    (U : ℝ) :
    {θ | ‖F θ - z‖ ≤ U} = F ⁻¹' Metric.closedBall z U
```

**Gaps.**
- `F θ - z` is Δφ(θ) with F = φ∘Ψ and z = φ(y). The ball is the one of the metric `dist x y = ‖x - y‖`.
- `V` is any seminormed group, so any norm on ℝᵏ is covered, as the paper allows.

## D4a `preimage_iInter_eq`

**Claim (LOG; no sentence of core.tex).** "preimage preserves intersections".

```lean
theorem preimage_iInter_eq {ι : Sort*} (f : α → β) (B : ι → Set β) :
    f ⁻¹' (⋂ i, B i) = ⋂ i, f ⁻¹' (B i)
```

**Gaps.** Mathlib's `Set.preimage_iInter`. The index type is arbitrary, possibly infinite or empty (empty: both sides
are the whole space).

## D4a′ `preimage_iUnion_eq`

**Claim (request D4).** Preimage commutes with arbitrary unions.

```lean
theorem preimage_iUnion_eq {ι : Sort*} (f : α → β) (B : ι → Set β) :
    f ⁻¹' (⋃ i, B i) = ⋃ i, f ⁻¹' (B i)
```

**Gaps.** Mathlib's `Set.preimage_iUnion`.

## D4a″ `preimage_compl_eq`

**Claim (request D4).** Preimage commutes with complement.

```lean
theorem preimage_compl_eq (f : α → β) (B : Set β) :
    f ⁻¹' Bᶜ = (f ⁻¹' B)ᶜ
```

**Gaps.** Mathlib's `Set.preimage_compl`. D4a, D4a′ and D4a″ together say that preimage is a homomorphism of complete
Boolean algebras of sets; that bundled statement is not written in the file.

## D4b `image_inter_subset_inter`

**Claim (LOG).** "and image does not" (preserve intersections): one direction survives.

```lean
theorem image_inter_subset_inter (f : α → β) (A A' : Set α) :
    f '' (A ∩ A') ⊆ f '' A ∩ f '' A'
```

**Gaps.** Mathlib's `Set.image_inter_subset`. Binary intersection only.

## D4b′ `image_iUnion_eq`

**Claim (added).** Image does preserve unions (it is a left adjoint, D1b). Stated so the failure of D4b is not read as
image preserving nothing.

```lean
theorem image_iUnion_eq {ι : Sort*} (f : α → β) (A : ι → Set α) :
    f '' (⋃ i, A i) = ⋃ i, f '' (A i)
```

**Gaps.** Mathlib's `Set.image_iUnion`.

## D4b″ `image_inter_ssubset_example`

**Claim (LOG).** "image does not" preserve intersections: the inclusion of D4b can be strict.

```lean
theorem image_inter_ssubset_example :
    (fun _ : Bool => ()) '' ({true} ∩ {false}) ⊂
      (fun _ : Bool => ()) '' {true} ∩ (fun _ : Bool => ()) '' {false}
```

**Gaps.**
- One counterexample: the constant map `Bool → Unit`, with `{true}` and `{false}`. The left side is empty; the right
  side is the one point.
- It shows image is not a Boolean-algebra homomorphism. It does not say when image does preserve intersections
  (⟦HAND, unverified⟧: for injective maps it does; not stated here).

## D4c `admitted_iInter`

**Claim (request D4c).** "combining records by intersecting admitted sets is the same as pulling back the joint
constraint."

```lean
theorem admitted_iInter {ι : Sort*} (f : α → β) (B : ι → Set β) :
    f ⁻¹' (⋂ i, B i) = ⋂ i, f ⁻¹' (B i)
```

**Gaps.**
- Word for word the same statement as `preimage_iInter_eq` (D4a), under a second name.
- One map `f` for every record. That fits several records of one statistic under one model, each giving a constraint
  `B i` on the same values. The paper's §4 has a different binding function per condition; that is D4c′.

## D4c′ `admitted_together_eq_preimage_pi`

**Paper (§4).** "With a record y_k, data uncertainty U_k and the model of condition k for each condition, the models
the records admit together are Θ_adm ∩ ⋂_{k=1}^K Θ_{U_k}(y_k)."

```lean
theorem admitted_together_eq_preimage_pi {ι Θ : Type*} {V : ι → Type*} (F : ∀ i, Θ → V i)
    (B : ∀ i, Set (V i)) :
    ⋂ i, F i ⁻¹' B i = (fun θ i => F i θ) ⁻¹' Set.univ.pi B
```

**Gaps.**
- Θ_adm is left out. ⟦HAND, unverified⟧: Θ_adm = {θ : h(θ) = 0} = h⁻¹({0}) is one more preimage, so the same rule
  applies; that version is not stated.
- With `B i` the ball of condition i, the left side is ⋂_k Θ_{U_k}(y_k) by D3. The right side is the preimage of the
  box ∏_k B_{U_k}(φ_k(y_k)) under the joint binding function. The paper does not state this right side.
- The index type `ι` is any type; the paper's family is finite (k = 1, …, K). Nothing here uses finiteness.

## D5a `weak_duality`

**Claim (LOG; request D5a).** Half of "κ_g = sup{|Dg v| : ‖Jv‖ ≤ 1} = min{‖w‖ : Jᵀw = Dgᵀ}": every representing w
bounds the supremum. Paper: Definition 2, eq:condg, κ_g = sup{‖Dg v‖ : ‖Jv‖ ≤ 1}, for a scalar claim.

```lean
theorem weak_duality (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ) (w : F)
    (hw : ∀ v, ℓ v = inner ℝ w (J v)) :
    ∀ v, ‖J v‖ ≤ 1 → |ℓ v| ≤ ‖w‖
```

**Gaps.**
- Scalar claims only (q = 1). For a scalar claim ‖Dg v‖ = |Dg v|.
- `ℓ v = ⟪w, J v⟫` for all v is the coordinate-free form of Jᵀw = Dgᵀ.
- `J` and `ℓ` are abstract continuous linear maps. Nothing ties them to derivatives of a binding function or a claim.
- `E` carries an inner product the statement does not need; only the norm on `F` enters. No finite dimension is
  assumed.

## D5b `attainment`

**Claim (request D5b).** The other half: some representing w₀ is attained by some v₀ with ‖Jv₀‖ ≤ 1.

```lean
theorem attainment [FiniteDimensional ℝ F] (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ) (w : F)
    (hw : ∀ v, ℓ v = inner ℝ w (J v)) :
    ∃ w₀ : F, (∀ v, ℓ v = inner ℝ w₀ (J v)) ∧
      ∃ v₀ : E, ‖J v₀‖ ≤ 1 ∧ |ℓ v₀| = ‖w₀‖
```

**Gaps.**
- `F` finite-dimensional, so the range of J is closed and the orthogonal projection onto it exists. `E` may be
  infinite-dimensional.
- The proof takes w₀ to be the orthogonal projection of w onto the range of J. The case w₀ = 0 is handled on its
  own, with v₀ = 0 (⟦HAND, unverified⟧: then ℓ = 0). Otherwise v₀ = u/‖w₀‖ for some u with J u = w₀. The statement does not say that
  w₀ is the projection, only that it represents ℓ and is attained.
- ⟦HAND, unverified⟧ Without the hypothesis `hw` the conclusion fails whenever ℓ is nonzero on ker J: the
  conclusion gives a representing w₀, and D5d (→) then forces ℓ to vanish on ker J (for example J = 0 and ℓ ≠ 0).
  Not proved in Lean as a separate statement.

## D5ab `sup_eq_min`

**Claim (LOG).** "κ_g = sup{|Dg v| : ‖Jv‖ ≤ 1} = min{‖w‖ : Jᵀw = Dgᵀ}", when some w exists.

```lean
theorem sup_eq_min [FiniteDimensional ℝ F] (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ) (w : F)
    (hw : ∀ v, ℓ v = inner ℝ w (J v)) :
    ∃ m : ℝ, IsGreatest {r | ∃ v, ‖J v‖ ≤ 1 ∧ r = |ℓ v|} m ∧
      IsLeast {r | ∃ w' : F, (∀ v, ℓ v = inner ℝ w' (J v)) ∧ r = ‖w'‖} m
```

**Gaps.**
- Stated with `IsGreatest` and `IsLeast`, not with `sSup` and `sInf`. So the supremum is a maximum, the infimum is a
  minimum, and they are one number m. No totalised operation enters.
- Same scope as D5a and D5b: scalar claim, `F` finite-dimensional, `J` and `ℓ` abstract.
- The LOG's third form, κ_g² = Dg (JᵀJ)⁺ Dgᵀ, is not checked.

## D5c `unbounded_of_ker`

**Paper (Lemma 1, proof).** "If Dg v ≠ 0 for some v ∈ ker J, then J(sv) = 0 and ‖Dg(sv)‖ → ∞ as s → ∞, so κ_g = ∞."
LOG: "∞ when no w".

```lean
theorem unbounded_of_ker (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ) (v : E) (hJ : J v = 0)
    (hℓ : ℓ v ≠ 0) :
    ∀ M : ℝ, ∃ v' : E, ‖J v'‖ ≤ 1 ∧ M < |ℓ v'|
```

**Gaps.**
- "κ_g = ∞" is rendered as: for every M some admissible v has |ℓ v| > M. No extended reals.
- "∞ when no w" needs D5d as well: no representing w ⟺ ℓ is nonzero somewhere on ker J. Joined in `bddAbove_iff_ker`.
- No finite dimension assumed.

## D5d (→) `ker_of_representable`

**Claim (request D5d, easy direction).** If ℓ is representable through J, ℓ vanishes on ker J.

```lean
theorem ker_of_representable (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ)
    (h : ∃ w : F, ∀ v, ℓ v = inner ℝ w (J v)) :
    ∀ v, J v = 0 → ℓ v = 0
```

**Gaps.** None beyond the D5 scope. No finite dimension assumed.

## D5d helper `riesz_on_submodule`

**Claim (helper, not in the paper).** A linear functional on a subspace K of a finite-dimensional F is ⟪u, ·⟫ for some
u in F.

```lean
theorem riesz_on_submodule [FiniteDimensional ℝ F] (K : Submodule ℝ F) (f : K →ₗ[ℝ] ℝ) :
    ∃ u : F, ∀ y : K, f y = inner ℝ u (y : F)
```

**Gaps.**
- `u` is not claimed to lie in K, and is not claimed to be unique.
- Proof route: the functional is extended to F through the orthogonal projection onto K, then Riesz on F. The
  requested route, Riesz on K itself (`InnerProductSpace.toDual ℝ K`), failed: Lean found no `CompleteSpace ↥K` for
  that call, in this Mathlib with the plain `lake env lean` options.

## D5d `representable_iff_ker`

**Claim (request D5d; LOG "local identification is Dg in the image of Jᵀ").** ℓ is representable through J iff ℓ
vanishes on ker J.

```lean
theorem representable_iff_ker [FiniteDimensional ℝ F] (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ) :
    (∃ w : F, ∀ v, ℓ v = inner ℝ w (J v)) ↔ ∀ v, J v = 0 → ℓ v = 0
```

**Gaps.**
- Both directions are proved. `F` finite-dimensional; `E` arbitrary.
- This is linear algebra about one J. Whether local identification is this condition, and for which matrix (the
  paper uses R = [Dρ_1; …; Dρ_K; Dh], not J), is Propositions 2–3's business. The matrix form of the same fact is
  `LocalIdentification.ker_le_iff_mem_rowspan` (cards of 2026-12-01).
- In matrix terms (⟦HAND, unverified⟧): with the standard inner product on F = ℝᵏ, representable means Dgᵀ = Jᵀw for
  some w, that is, Dg lies in the row span of J.

## D5 joined `bddAbove_iff_ker`

**Paper (Lemma 1, last sentence).** "At a point, κ_g is finite exactly when Dg vanishes on ker J."

```lean
theorem bddAbove_iff_ker [FiniteDimensional ℝ F] (J : E →L[ℝ] F) (ℓ : E →L[ℝ] ℝ) :
    BddAbove {r | ∃ v, ‖J v‖ ≤ 1 ∧ r = |ℓ v|} ↔ ∀ v, J v = 0 → ℓ v = 0
```

**Gaps.**
- Scalar claims only. "κ_g finite" is rendered as `BddAbove` of the set of values; no `sSup`.
- `F` finite-dimensional. The paper's proof of the ← direction uses the least nonzero singular value of J
  (κ_g ≤ ‖Dg‖/η); the Lean proof goes through a representing w and D5a instead. The bound ‖Dg‖/η is not checked.
- "At a point": `J` and `ℓ` are the values at one point; nothing about neighbourhoods or constant rank.

## D6 `norm_sq_eq_inner_adjoint_comp`

**Claim (request D6; no sentence of core.tex).** The pulled-back metric: ‖Jv‖² = ⟪v, J†J v⟫. Nearest text: after
Lemma 1, "with noise, for drift parameters and a stationary record of the whole state given X(0),
‖JΔθ‖² = Δθᵀ I₁ Δθ by (eq:pathdistance)"; §4, "vᵀ(Σ_k Dρ_kᵀ I_{𝒞,k} Dρ_k) v = Σ_k (Dρ_k v)ᵀ I_{𝒞,k} (Dρ_k v)". Both
assert more (J†J = I₁; a weight I_{𝒞,k}; a sum over k), and that is not checked.

```lean
theorem norm_sq_eq_inner_adjoint_comp [CompleteSpace E] [CompleteSpace F] (J : E →L[ℝ] F)
    (v : E) :
    ‖J v‖ ^ 2 = inner ℝ v (((ContinuousLinearMap.adjoint J).comp J) v)
```

**Gaps.**
- Nothing ties the inner product of `F` to I₁, to I_{𝒞,k} or to a Fisher information. The content of
  ‖JΔθ‖² = Δθᵀ I₁ Δθ is that identification (the Girsanov step), and it is not checked. The §4 display is a weighted
  sum over k of the Dρ_k, not one J.
- `E` and `F` need only be complete; no finite dimension.
- In coordinates (⟦HAND, unverified⟧): with ⟨a, b⟩_F = aᵀ W b on F = ℝᵏ and any inner product on E = ℝⁿ, the
  right side is vᵀ Jᵀ W J v, whatever the inner product on E. With J = Dρ_k and W = I_{𝒞,k} it is one term of the
  §4 display.

---

## Not checked

- Claims with values in ℝ^q, q > 1. D5 is scalar; the form for q > 1 is not stated.
- From the LOG: κ_g² = Dg (JᵀJ)⁺ Dgᵀ; "A_ρ is the image of the pullback ρ*"; the remark on Lindenbaum–Tarski duality.
- From the paper: the bounds of Lemma 1 (eq:settled, eq:forward, eq:forwardg), anything "to first order", and "a claim
  is the same across Θ_0(y) to first order exactly when Dg vanishes on ker J".

## Weakened, strengthened, added

- Weakened: nothing. D5d is proved in both directions.
- Stronger than requested: `E` is never assumed finite-dimensional. `F` is assumed finite-dimensional only in
  `attainment`, `sup_eq_min`, `riesz_on_submodule`, `representable_iff_ker`, `bddAbove_iff_ker`. D6 assumes only
  completeness.
- Added beyond the request: `galoisConnection_image_preimage`, `compatible_isGreatest`,
  `compatible_eq_preimage_norm`, `image_iUnion_eq`, `admitted_together_eq_preimage_pi`, `sup_eq_min`,
  `bddAbove_iff_ker`, and the helper `riesz_on_submodule`.

## Not done here (WORKFLOW § Lean as verification)

- Item 1: no paper sentence cites these names yet, so there is nothing to resolve.
- Item 2: `#statement_closure` was not run; the file has no project definitions, so the closure is Mathlib only.
- Item 3 (totalised operations): none in the statements (no division, `sSup`, `sInf`, inverse or derivative).
  `U < 0` gives the empty set on both sides of D2b, D3a, D3b. The coercion `(y : F)` from the subspace appears in
  `riesz_on_submodule`.
- Item 4 (unused hypotheses): the compile reports no unused variables. In D5 the inner product of `E` itself plays
  no role; `[InnerProductSpace ℝ E]` supplies only the module structure there.
- Item 6: no pins file generated for these statements.
- Item 7: the statements are already in Mathlib's objects; there is no hand-written form to compare.
- Item 8 (hypothesis mutation): not proved in Lean. The D5b note on `hw` is by hand.
- Item 9 (a witness that the hypotheses hold together): not given in Lean.
- Item 10 (cold pre-read) and item 11 (blind second formalisation): not run.
- The user's read: not done. These cards are not the audit until it is.
