reviewed: false

# Lean record: from null directions to local fibres (2026-12-07)

File: `~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/LocalFibres.lean`,
namespace `LocalFibres`. Serves hub items H4, H5, H12 (`notes/HUB_2026-12-07.md`) and the step "Locally" of
Proposition 2 (`paper/core.tex`, `prop:target`). Written by the LLM; the user has not read the statements against
the sentences they are for. Nothing here is new mathematics (implicit function theorem: Mathlib; constant rank
theorem: Lee 2012, Thm 4.12).

Running record, appended as each part lands. A part not listed as landed is not in the file.

## Plan (hand reasoning, to be checked by the compile) ⟦HAND⟧

- One chart lemma (`exists_chart`): Mathlib's implicit-function chart `e x = (ρ x, P (x − θ))`, cut down so that its
  target is a product of two balls and so that `ρ`, `e`, `e⁻¹` are continuously differentiable on source and target.
  A shrink parameter `s ∈ 𝓝 θ` puts the source inside any given neighbourhood.
- A2 to A5 are proved for any chart with those properties (hypotheses, no new definition), then combined in one
  statement with one `U`.
- Part B is Part A applied to `π ∘ f`, `π` a continuous projection of `F` onto the range of `Df(x₀)`: constant rank
  gives `ker D(π∘f)(x) = ker Df(x)` near `x₀`, and then A3 (→) with `g := f` gives that `f` is constant on the local
  fibres of `π ∘ f`, which is the factorisation `f = Ft ∘ π ∘ f`.

## Part A landed (2026-12-07): the submersion case

16 theorems, no `sorry`, no project axiom. Import added to the aggregator `QuerySystem.lean` (after
`KernelClosureCalculus`).

Variables. Section `Chart`: `E F K G` real normed spaces. Section `Submersion`: `E` a real Banach space
(`[CompleteSpace E]`), `F` finite-dimensional (`[FiniteDimensional ℝ F]`); `(fderiv ℝ ρ θ).ker` is the kernel of the
derivative at `θ`, a subspace of `E` used as a type.

### A1. The chart: `exists_chart`

```lean
theorem exists_chart (ρ : E → F) (θ : E) (hρ : ContDiffAt ℝ 1 ρ θ)
    (hsurj : Function.Surjective (fderiv ℝ ρ θ)) (s : Set E) (hs : s ∈ 𝓝 θ) :
    ∃ (e : OpenPartialHomeomorph E (F × (fderiv ℝ ρ θ).ker)) (r : ℝ),
      0 < r ∧ θ ∈ e.source ∧ e.source ⊆ s ∧
      e.target = ball (ρ θ) r ×ˢ ball (0 : (fderiv ℝ ρ θ).ker) r ∧
      e θ = (ρ θ, 0) ∧
      (∀ x, (e x).1 = ρ x) ∧
      (∀ x ∈ e.source, ContDiffAt ℝ 1 ρ x) ∧
      (∀ x ∈ e.source, ContDiffAt ℝ 1 e x) ∧
      (∀ p ∈ e.target, ContDiffAt ℝ 1 e.symm p)
```

- Covers: for every neighbourhood `s` of `θ`, a chart with `θ ∈ e.source ⊆ s`; `e.source` is the `U` of the
  specification (open because `e` is an `OpenPartialHomeomorph`); the target is a product of two open balls of one
  radius; the first component of `e` is `ρ` (at every point, not only on the source); `ρ`, `e` are C¹ on the source
  and `e.symm` on the target.
- Does not cover: any normal form for `e` beyond its first component. The second component is
  `P (x − θ)`, `P` a continuous projection onto the kernel chosen by Mathlib (`Classical.choose`); the statement does
  not say so.
- Added to the specification: the shrink parameter `s`, `e θ = (ρ θ, 0)`, and the three regularity clauses.
- Mathlib: `HasStrictFDerivAt.implicitFunctionDataOfComplemented`, `ImplicitFunctionData.toOpenPartialHomeomorph`,
  `ContinuousLinearMap.ker_closedComplemented_of_finiteDimensional_range`, `OpenPartialHomeomorph.contDiffAt_symm`,
  `ContDiffAt.eventually`, `OpenPartialHomeomorph.restrOpen`.
- Compiled under `set_option backward.isDefEq.respectTransparency false` (as Mathlib's own lemmas on this chart are).
  Observed without it: Lean does not find `CompleteSpace` on the kernel. The cause was not traced further.

### A1 to A5 on one neighbourhood: `submersion_local_fibres`

```lean
theorem submersion_local_fibres (ρ : E → F) (θ : E) (hρ : ContDiffAt ℝ 1 ρ θ)
    (hsurj : Function.Surjective (fderiv ℝ ρ θ)) (s : Set E) (hs : s ∈ 𝓝 θ) :
    ∃ U : Set E, IsOpen U ∧ θ ∈ U ∧ U ⊆ s ∧
      (∀ x ∈ U, ContDiffAt ℝ 1 ρ x ∧ Function.Surjective (fderiv ℝ ρ x)) ∧
      (∃ (e : OpenPartialHomeomorph E (F × (fderiv ℝ ρ θ).ker)) (r : ℝ),
        0 < r ∧ e.source = U ∧
        e.target = ball (ρ θ) r ×ˢ ball (0 : (fderiv ℝ ρ θ).ker) r ∧ ∀ x, (e x).1 = ρ x) ∧
      (∀ c : F, IsPreconnected {x | x ∈ U ∧ ρ x = c}) ∧
      (∀ (G : Type*) [NormedAddCommGroup G] [NormedSpace ℝ G] (g : E → G),
        DifferentiableOn ℝ g U →
          ((∀ x ∈ U, ∀ v, fderiv ℝ ρ x v = 0 → fderiv ℝ g x v = 0) ↔
            (∀ x ∈ U, ∀ y ∈ U, ρ x = ρ y → g x = g y)) ∧
          ((∀ x ∈ U, ∀ y ∈ U, ρ x = ρ y → g x = g y) →
            ∃ g' : F → G, (∀ x ∈ U, g x = g' (ρ x)) ∧ ∀ x ∈ U, DifferentiableAt ℝ g' (ρ x))) ∧
      (∀ x ∈ U, ∀ v : E, fderiv ℝ ρ x v = 0 ↔
        ∃ γ : ℝ → E, γ 0 = x ∧ HasDerivAt γ v 0 ∧ ∀ᶠ t in 𝓝 (0 : ℝ), ρ (γ t) = ρ x)
```

Clauses, in order: `U` open, `θ ∈ U ⊆ s`; `ρ` C¹ with surjective derivative at every point of `U`; A1 (`U` is the
source of a chart onto a product of balls with first component `ρ`); A2; for every `G` and `g` differentiable on `U`,
A3 and A4; A5.

- Totalised `fderiv`: `fderiv ℝ ρ x` at `x ∈ U` is the true derivative by the second clause; `fderiv ℝ g x` by
  `DifferentiableOn ℝ g U`, `U` open. A5 uses `HasDerivAt`.
- A4 as stated starts from the fibre side; from the derivative side it follows through A3. The `g'` produced is
  `c ↦ g (e.symm (c, 0))`; it is differentiable at every point of `ρ '' U` (added to the specification).
- A5 differs from the specification: the curve is not claimed differentiable on all of `ℝ`. It has a derivative at
  `0` and lies in the fibre for `t` near `0`; `chart_curve` adds that for `t` near `0` it stays in `U` and is
  differentiable at `t`. Reason: the curve is `t ↦ e.symm (e x + t • De(x) v)`, and `e.symm` means nothing outside
  the target.
- `G` ranges over one universe (`Type u_3`, a universe parameter of the theorem), so `U` does not depend on `G`
  within a universe.

### A3 as the paper states it: `submersion_sorting_germ`

```lean
theorem submersion_sorting_germ {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G]
    (ρ : E → F) (θ : E) (hρ : ContDiffAt ℝ 1 ρ θ)
    (hsurj : Function.Surjective (fderiv ℝ ρ θ)) (g : E → G)
    (hg : ∀ᶠ x in 𝓝 θ, DifferentiableAt ℝ g x) :
    (∀ᶠ x in 𝓝 θ, ∀ v, fderiv ℝ ρ x v = 0 → fderiv ℝ g x v = 0) ↔
      (∃ U ∈ 𝓝 θ, ∀ x ∈ U, ∀ y ∈ U, ρ x = ρ y → g x = g y)
```

- Covers: `Dg` vanishes on `ker Dρ` at every point near `θ` iff `g` is constant on the fibres of `ρ` within some
  neighbourhood of `θ`. The two neighbourhoods need not be equal; each direction passes through a chart domain inside
  the given one.
- Does not cover: "identified by reduced observables" (the step through `Λ` injective is
  `LocalIdentification.identifiedOn_iff_const_on_slices` and T2 there); the paper's second sentence on
  `[Dρ; Dg]` of constant rank.

### A2 to A5 for any chart

```lean
theorem chart_fibre_isPreconnected (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (B₁ : Set F) (B₂ : Set K)
    (htgt : e.target = B₁ ×ˢ B₂) (hB₂ : Convex ℝ B₂) (c : F) :
    IsPreconnected {x | x ∈ e.source ∧ ρ x = c}
```

```lean
theorem chart_sorting (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (B₁ : Set F) (B₂ : Set K)
    (htgt : e.target = B₁ ×ˢ B₂) (hB₂ : Convex ℝ B₂)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    (g : E → G) (hg : ∀ x ∈ e.source, DifferentiableAt ℝ g x) :
    (∀ x ∈ e.source, ∀ v, fderiv ℝ ρ x v = 0 → fderiv ℝ g x v = 0) ↔
      (∀ x ∈ e.source, ∀ y ∈ e.source, ρ x = ρ y → g x = g y)
```

```lean
theorem chart_factorisation (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (B₁ : Set F) (B₂ : Set K)
    (htgt : e.target = B₁ ×ˢ B₂) (g : E → G) {k₀ : K} (hk₀ : k₀ ∈ B₂)
    (hconst : ∀ x ∈ e.source, ∀ y ∈ e.source, ρ x = ρ y → g x = g y) :
    ∀ x ∈ e.source, g x = g (e.symm (ρ x, k₀))
```

```lean
theorem chart_curve (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    {x : E} (hx : x ∈ e.source) (v : E) (hv : fderiv ℝ ρ x v = 0) :
    ∃ γ : ℝ → E, γ 0 = x ∧ HasDerivAt γ v 0 ∧
      ∀ᶠ t in 𝓝 (0 : ℝ), γ t ∈ e.source ∧ ρ (γ t) = ρ x ∧ DifferentiableAt ℝ γ t
```

```lean
theorem chart_ker_iff_curve (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    {x : E} (hx : x ∈ e.source) (v : E) :
    fderiv ℝ ρ x v = 0 ↔
      ∃ γ : ℝ → E, γ 0 = x ∧ HasDerivAt γ v 0 ∧ ∀ᶠ t in 𝓝 (0 : ℝ), ρ (γ t) = ρ x
```

- These hold for any `OpenPartialHomeomorph` with the stated properties, in any real normed spaces; no completeness,
  no finite dimension, no hypothesis on where the chart comes from.
- `chart_sorting` is the conjunction of `chart_const_on_fibres_of_null` (→; needs the convex second factor) and
  `chart_null_of_const_on_fibres` (←; needs no hypothesis on the target).
- Helpers: `chart_rho_symm`, `chart_hasFDerivAt_rho`, `chart_fderiv_rho_apply`, `chart_fderiv_symm_comp`,
  `chart_fderiv_comp_symm`, `chart_fderiv_rho_surjective`.

### Axioms (Part A)

Each of the 16 theorems: `[propext, Classical.choice, Quot.sound]`, pinned with `#guard_msgs` in the two-line form at
the end of the file.

### Compile (Part A), from the project directory

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 1200 lake env lean \
  -DrelaxedAutoImplicit=false -Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3 QuerySystem/LocalFibres.lean
```

Output: exit 0, nothing printed apart from lake's "repository has local changes" warnings for its packages (the
guards pass, so `#print axioms` prints nothing). That the run is real: the same command on the same file with the
guards replaced by bare `#print axioms` printed the 16 lines "depends on axioms: [propext, Classical.choice,
Quot.sound]". Linter: no "unused variable" warning.

## Part B landed (2026-12-07): constant rank, B1 and B2

5 theorems (B3 is recorded below), no `sorry`, no project axiom. Variables: `E` a real Banach space, `F` finite-dimensional.
`(fderiv ℝ f x).range` is `LinearMap.range` of the derivative; `(fderiv ℝ f x₀).range` is used as a type.

### B1 with its chart: `constantRank_reduction`

```lean
theorem constantRank_reduction (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ (π : F →L[ℝ] (fderiv ℝ f x₀).range)
      (e : OpenPartialHomeomorph E ((fderiv ℝ f x₀).range × (fderiv ℝ (π ∘ f) x₀).ker))
      (δ : ℝ),
      (∀ y : (fderiv ℝ f x₀).range, π y = y) ∧ 0 < δ ∧ x₀ ∈ e.source ∧ e.source ⊆ s ∧
      e.target = ball (π (f x₀)) δ ×ˢ ball (0 : (fderiv ℝ (π ∘ f) x₀).ker) δ ∧
      (∀ x, (e x).1 = π (f x)) ∧
      (∀ x ∈ e.source, ContDiffAt ℝ 1 f x ∧ Module.finrank ℝ (fderiv ℝ f x).range = r) ∧
      (∀ x ∈ e.source, ContDiffAt ℝ 1 e x) ∧
      (∀ p ∈ e.target, ContDiffAt ℝ 1 e.symm p) ∧
      (∀ x ∈ e.source, (fderiv ℝ (π ∘ f) x).ker = (fderiv ℝ f x).ker) ∧
      (∀ x ∈ e.source, ∀ y ∈ e.source, π (f x) = π (f y) → f x = f y)
```

- Covers: a continuous projection `π` of `F` onto the range of `Df(x₀)`; a chart `e` of `π ∘ f` as in A1, with
  source inside any given neighbourhood; on the source `f` is C¹ of rank `r`, `ker D(π∘f) = ker Df`, and `f` is
  constant on the fibres of `π ∘ f` (last clause). This is the one statement in which everything shares one `V`
  (`e.source`).
- Does not cover: a chart on the side of `F`.
- Compiled under `set_option backward.isDefEq.respectTransparency false`. Observed without it: Lean does not find
  `ContinuousSMul ℝ` on the range. The cause was not traced further (a guess, unverified: the projection given by
  Mathlib carries the subtype topology on the range, the calculus lemmas the norm topology).

### B1: `constantRank_factor`

```lean
theorem constantRank_factor (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ (π : F →L[ℝ] (fderiv ℝ f x₀).range) (V : Set E) (Ft : (fderiv ℝ f x₀).range → F),
      (∀ y : (fderiv ℝ f x₀).range, π y = y) ∧ IsOpen V ∧ x₀ ∈ V ∧ V ⊆ s ∧
      (∀ x ∈ V, f x = Ft (π (f x))) ∧
      (∀ x ∈ V, Function.Surjective (fderiv ℝ (π ∘ f) x)) ∧
      (∀ x ∈ V, (fderiv ℝ (π ∘ f) x).ker = (fderiv ℝ f x).ker) ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 Ft (π (f x)))
```

- As the specification, with `R` the range of `fderiv ℝ f x₀`. Added: `π` fixes the range; `V ⊆ s`; `Ft` is C¹ at
  each point of `π (f '' V)`. `Ft u = f (e.symm (u, 0))`.
- The hand sketch of the specification (split `E` and `F`, invert `x ↦ (π (f x), π_K x)`, show `∂_k (f ∘ φ⁻¹) = 0`
  by rank–nullity) is not followed step by step. Same argument through Part A: the kernel equality comes from `π`
  being injective on the range of `Df(x)` (onto a space of equal dimension; `ker_comp_eq_ker_of_finrank`), and the
  independence of `k` is A3 (→) applied to `g := f`. No step of the sketch was found wrong.

### B2: `constantRank_local_fibres`

```lean
theorem constantRank_local_fibres (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ V : Set E, IsOpen V ∧ x₀ ∈ V ∧ V ⊆ s ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 f x ∧ Module.finrank ℝ (fderiv ℝ f x).range = r) ∧
      (∀ c : F, IsPreconnected {x | x ∈ V ∧ f x = c}) ∧
      (∀ (G : Type*) [NormedAddCommGroup G] [NormedSpace ℝ G] (g : E → G),
        DifferentiableOn ℝ g V →
          ((∀ x ∈ V, ∀ v, fderiv ℝ f x v = 0 → fderiv ℝ g x v = 0) ↔
            (∀ x ∈ V, ∀ y ∈ V, f x = f y → g x = g y)) ∧
          ((∀ x ∈ V, ∀ y ∈ V, f x = f y → g x = g y) →
            ∃ g' : F → G, (∀ x ∈ V, g x = g' (f x)) ∧ ∀ x ∈ V, DifferentiableAt ℝ g' (f x))) ∧
      (∀ x ∈ V, ∀ v : E, fderiv ℝ f x v = 0 ↔
        ∃ γ : ℝ → E, γ 0 = x ∧ HasDerivAt γ v 0 ∧ ∀ᶠ t in 𝓝 (0 : ℝ), f (γ t) = f x)
```

- A2, A3, A4, A5 with `f` in place of `ρ`, under constant rank, on one `V`. The clause after `V ⊆ s` says `f` is C¹ of
  rank `r` at every point of `V`, which makes each `fderiv ℝ f x` a true derivative.
- Preconnected fibres: a fibre of `f` in `V` is a fibre of `π ∘ f` in `V` (or empty).
- A4: `g' c = g (e.symm (π c, 0))`.

### The paper's sentence: `constantRank_sorting_germ`

```lean
theorem constantRank_sorting_germ {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G]
    (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r) (g : E → G)
    (hg : ∀ᶠ x in 𝓝 x₀, DifferentiableAt ℝ g x) :
    (∀ᶠ x in 𝓝 x₀, ∀ v, fderiv ℝ f x v = 0 → fderiv ℝ g x v = 0) ↔
      (∃ V ∈ 𝓝 x₀, ∀ x ∈ V, ∀ y ∈ V, f x = f y → g x = g y)
```

- This is "Locally" in Proposition 2 and the display of H5, with `f` the reduction `ρ`: `Dg` vanishes on `ker Dρ` near
  `θ` iff `g` is constant on the fibres of `ρ` within a neighbourhood of `θ`.
- Not covered: the step from observational equivalence to equal `ρ` (`Λ` injective); the sentence on `[Dρ; Dg]`.

### Linear algebra

```lean
theorem ker_comp_eq_ker_of_finrank {E F R : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] [FiniteDimensional ℝ F]
    [NormedAddCommGroup R] [NormedSpace ℝ R] [FiniteDimensional ℝ R]
    (L : E →L[ℝ] F) (π : F →L[ℝ] R) (hsurj : Function.Surjective (π.comp L))
    (hrank : Module.finrank ℝ L.range = Module.finrank ℝ R) :
    (π.comp L).ker = L.ker
```

### What constant rank is doing ⟦HAND, unverified⟧

Not in Lean. Two examples by hand of how each direction of the sorting statement fails at a point where the rank
drops. (←) `f(x) = x³`, `g(x) = x` at `0`: fibres are points, so `g` is constant on them, but `Dg(0)` does not vanish on
`ker Df(0) = ℝ`. (→) `f(x, y) = (x, y²)`, `g(x, y) = y³` at `0`: `Dg` vanishes on `ker Df` everywhere, but
`g(x, y) ≠ g(x, −y)` on the fibre `{(x, ±y)}`.

### Axioms (Part B)

Each of the 5 theorems: `[propext, Classical.choice, Quot.sound]`, pinned as in Part A.

### Compile (Parts A and B)

Same command as for Part A. Output: exit 0, nothing printed apart from lake's package warnings. With bare
`#print axioms` in place of the guards the same command printed 21 lines, each ending
`depends on axioms: [propext, Classical.choice, Quot.sound]`. No linter warning; no "unused variable".

## Part B3 landed (2026-12-07): the normal form

1 theorem, no `sorry`, no project axiom.

```lean
theorem constantRank_normal_form (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r) :
    ∃ (π : F →L[ℝ] (fderiv ℝ f x₀).range)
      (φ : OpenPartialHomeomorph E ((fderiv ℝ f x₀).range × (fderiv ℝ (π ∘ f) x₀).ker))
      (ψ : OpenPartialHomeomorph F ((fderiv ℝ f x₀).range × π.ker)),
      x₀ ∈ φ.source ∧ f x₀ ∈ ψ.source ∧ (∀ x ∈ φ.source, f x ∈ ψ.source) ∧
      (∀ x ∈ φ.source, ContDiffAt ℝ 1 φ x) ∧ (∀ p ∈ φ.target, ContDiffAt ℝ 1 φ.symm p) ∧
      ContDiffAt ℝ 1 ψ (f x₀) ∧ ContDiffAt ℝ 1 ψ.symm (ψ (f x₀)) ∧
      (∀ p ∈ φ.target, ψ (f (φ.symm p)) = (p.1, 0))
```

- Covers: a chart `φ` of `E` at `x₀` and a chart `ψ` of `F` at `f x₀`, `f` mapping the source of `φ` into the source of
  `ψ`, with `ψ ∘ f ∘ φ⁻¹ = (u, k) ↦ (u, 0)` on the whole target of `φ`. `φ` and `φ.symm` are C¹ on source and target.
  `ψ y = (π y, q (y − Ft (π y)))`, `q` the projection of `F` onto `ker π` along the range of `Df(x₀)`, `Ft` as in B1;
  it is a chart by the inverse function theorem (`ContDiffAt.toOpenPartialHomeomorph`).
- Differences from the specification and from Lee's Thm 4.12: `ψ` and `ψ.symm` are C¹ at `f x₀` and `ψ (f x₀)`
  (so near them), not stated on all of the source and target of `ψ`; C¹, not smooth; the model spaces are
  `range Df(x₀)`, `ker D(π∘f)(x₀)` and `ker π`, with no bases; the target of `φ` is an open set, not a product of balls
  (the B1 chart is cut down so that `f` maps its source into the source of `ψ`). The equation holds on all of
  `φ.target`, which is more than "near `φ x₀`".
- Compiled under `set_option backward.isDefEq.respectTransparency false`. Observed without it: one rewrite in the
  proof fails.
- Axioms: `[propext, Classical.choice, Quot.sound]`, pinned.

## Final compile and build (2026-12-07)

Check of one file, from the project directory:

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 1200 lake env lean \
  -DrelaxedAutoImplicit=false -Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3 QuerySystem/LocalFibres.lean
```

Output: exit 0; nothing printed apart from lake's ten "repository … has local changes" warnings for its packages. The
22 guards pass silently. With bare `#print axioms` in place of the guards (scratch copy, same command) the output
was 22 lines, each `'LocalFibres.<name>' depends on axioms: [propext, Classical.choice, Quot.sound]`. No error, no
linter warning, no "unused variable".

Build of record (that module only):

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 1500 lake build QuerySystem.LocalFibres
```

Output (last run, after the final header edit): `✔ [2327/2327] Built QuerySystem.LocalFibres (33s)`, `Build completed successfully (2327 jobs).`
`.lake/build/lib/lean/QuerySystem/LocalFibres.olean` exists (3.2 MB). The whole library was not built; the aggregator
`QuerySystem.lean` now imports `QuerySystem.LocalFibres` and has not been rebuilt.

## All names (22)

Part A, any chart: `chart_rho_symm`, `chart_hasFDerivAt_rho`, `chart_fderiv_rho_apply`, `chart_fderiv_symm_comp`,
`chart_fderiv_comp_symm`, `chart_fibre_isPreconnected` (A2), `chart_const_on_fibres_of_null` (A3 →), `chart_curve`,
`chart_null_of_const_on_fibres` (A3 ←), `chart_sorting` (A3), `chart_factorisation` (A4), `chart_ker_iff_curve` (A5),
`chart_fderiv_rho_surjective`.
Part A, the submersion: `exists_chart` (A1), `submersion_local_fibres` (A1 to A5 on one `U`),
`submersion_sorting_germ`.
Part B: `ker_comp_eq_ker_of_finrank`, `constantRank_reduction`, `constantRank_factor` (B1),
`constantRank_local_fibres` (B2), `constantRank_sorting_germ`, `constantRank_normal_form` (B3).

## The remaining statements, verbatim (Part A, any chart)

The two halves of A3, then the surjectivity of `Dρ` on the source, then the five helpers.

```lean
theorem chart_const_on_fibres_of_null (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (B₁ : Set F) (B₂ : Set K)
    (htgt : e.target = B₁ ×ˢ B₂) (hB₂ : Convex ℝ B₂)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    (g : E → G) (hg : ∀ x ∈ e.source, DifferentiableAt ℝ g x)
    (hnull : ∀ x ∈ e.source, ∀ v, fderiv ℝ ρ x v = 0 → fderiv ℝ g x v = 0) :
    ∀ x ∈ e.source, ∀ y ∈ e.source, ρ x = ρ y → g x = g y
```

```lean
theorem chart_null_of_const_on_fibres (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    (g : E → G) (hg : ∀ x ∈ e.source, DifferentiableAt ℝ g x)
    (hconst : ∀ x ∈ e.source, ∀ y ∈ e.source, ρ x = ρ y → g x = g y) :
    ∀ x ∈ e.source, ∀ v, fderiv ℝ ρ x v = 0 → fderiv ℝ g x v = 0
```

```lean
theorem chart_fderiv_rho_surjective (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    {x : E} (hx : x ∈ e.source) :
    Function.Surjective (fderiv ℝ ρ x)
```

```lean
theorem chart_rho_symm (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) {p : F × K} (hp : p ∈ e.target) :
    ρ (e.symm p) = p.1
```

```lean
theorem chart_hasFDerivAt_rho (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    {x : E} (hx : x ∈ e.source) :
    HasFDerivAt ρ ((ContinuousLinearMap.fst ℝ F K).comp (fderiv ℝ e x)) x
```

```lean
theorem chart_fderiv_rho_apply (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    {x : E} (hx : x ∈ e.source) (v : E) :
    fderiv ℝ ρ x v = (fderiv ℝ e x v).1
```

```lean
theorem chart_fderiv_symm_comp (e : OpenPartialHomeomorph E (F × K))
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    {x : E} (hx : x ∈ e.source) (v : E) :
    fderiv ℝ e.symm (e x) (fderiv ℝ e x v) = v
```

```lean
theorem chart_fderiv_comp_symm (e : OpenPartialHomeomorph E (F × K))
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    {p : F × K} (hp : p ∈ e.target) (w : F × K) :
    fderiv ℝ e (e.symm p) (fderiv ℝ e.symm p w) = w
```

## Against the specification

- Nothing in the specification was found false, and no hypothesis had to be added.
- A5: the curve is differentiable at `0` and near `0`, not on all of `ℝ`.
- A4 is stated from the fibre side (the derivative side reaches it through A3); `g'` is in addition differentiable on
  the image of `U`.
- B1's hand sketch was checked by hand and is correct ⟦HAND⟧ (for `E` of finite dimension, where it uses
  rank–nullity); the Lean proof reaches the same conclusion through Part A and does not need `E` finite-dimensional.
- B3: regularity of `ψ` at the base points only; see above.
- More general than asked: `E` a Banach space; `G` any real normed space. `F` finite-dimensional throughout.
- Every existence statement except B3 takes a neighbourhood `s` and returns `U ⊆ s` (or `V ⊆ s`).
- Mathlib names in the specification that do not exist in this Mathlib (v4.29.0): `implicitToPartialHomeomorph`,
  `ContDiffAt.toPartialHomeomorph`, `PartialHomeomorph.contDiffAt_symm`. They are now `…OpenPartialHomeomorph…`.
- Kernel and range are written `(fderiv ℝ ρ θ).ker`, `(fderiv ℝ f x).range`.
- B1 and B2 each have their own `∃ V`; the one statement with a single `V` for both is `constantRank_reduction`.
- B2 carries a fourth clause not asked for: A5 for `f` (kernel of `Df` = velocities of curves in the fibre).
- In the two `…_local_fibres` theorems `G` is quantified inside the statement, within one universe.
- Added beyond the specification: `submersion_sorting_germ`, `constantRank_sorting_germ`, `constantRank_reduction`,
  `ker_comp_eq_ker_of_finrank`, and the lemmas for any chart.
- Three theorems are compiled under `set_option backward.isDefEq.respectTransparency false` (`exists_chart`,
  `constantRank_reduction`, `constantRank_normal_form`); what fails without it is recorded at each.

## What this does and does not change for the paper and the hub

- H5 and Proposition 2 "Locally": the sentence "g is constant on the local fibres ⟺ Dg vanishes on N near θ" is now
  `constantRank_sorting_germ` (and, for a submersion, `submersion_sorting_germ`), with the chart constructed, not
  assumed. `LocalIdentification.identifiedOn_iff_const_on_slices` (T4) still takes its chart as a hypothesis; no
  theorem here feeds it, and that file was not edited.
- Not formalised: H12 (the bound); the step through `Λ`; the sentence on `[Dρ; Dg]` of constant rank.
- Not edited: `notes/HUB_2026-12-07.md`. Its H5 line still reads "constant rank theorem … cited, not formalised" and
  its H12 line "Not formalised (it uses the constant rank chart)"; the first is now out of date, the second still
  holds. `LocalIdentification.lean`'s header ("The constant rank theorem … is not in this Mathlib. In T4 its
  conclusion is a hypothesis") is likewise unchanged.
- The statements have not been read by the user against the paper. Until then the readings above are the LLM's.

## State

- 2026-12-07: A1 to A5 and B1 to B3 are in the project file, compile and build. Nothing is left in a partial state.
  Not committed. Scratch: `~/.claude/jobs/898b1db8/tmp/lean_wip/` holds the pieces the project file was assembled
  from (`header.txt`, `imports.lean`, `body_A.lean`, `body_B.lean`, `body_B3.lean`, `pins.txt`, `assemble.py`); the
  project file is the record, the pieces are not.

## Extension to a Banach target and the Fisher information (2026-12-07)

Same file, same namespace. Written by the LLM later the same day; the user has not read these statements against
the sentences they are for. Nothing here is new mathematics. Running record: a part not listed below as landed is
not in the file. The sections above describe the file as it was before the extension; where the extension changed
something there, it is said here.

Aim. For a model θ ↦ P_θ with root density s(θ) = √p_θ in H = L²(μ), the information is
I(θ)(v, w) = 4⟨Ds(θ)v, Ds(θ)w⟩. To be checked: where s is C¹ and rank I is constant near θ₀, the local fibres of s
are connected slices, and g is locally constant on them exactly when Dg vanishes on the null space of I near θ₀.
Part B could not say this: it asked for a finite-dimensional target.

### Part C landed (2026-12-07): constant finite rank into any normed space

5 new theorems; the 4 theorems of Part B (B1, B2, germ) re-derived from them; 1 lemma generalised in place. No
`sorry`, no project axiom. 27 theorems in the file at this point.

What was done to the existing theorems.

- Not generalised in place, with one exception. `constantRank_reduction`, `constantRank_factor`,
  `constantRank_local_fibres`, `constantRank_sorting_germ` keep their statements word for word (the statements
  recorded above still hold as printed). Their proofs moved to new theorems `constantFiniteRank_…`, and each old
  theorem is now a corollary: `hfin` is supplied by `F` finite-dimensional.
- The exception: `ker_comp_eq_ker_of_finrank`. Its hypothesis `[FiniteDimensional ℝ F]` became
  `[FiniteDimensional ℝ L.range]`. The statement recorded above under "Linear algebra" is therefore no longer the
  statement in the file; for `F` finite-dimensional Lean supplies the new hypothesis itself, so the old statement is
  an instance of the new one. New statement:

```lean
theorem ker_comp_eq_ker_of_finrank {E F R : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F]
    [NormedAddCommGroup R] [NormedSpace ℝ R] [FiniteDimensional ℝ R]
    (L : E →L[ℝ] F) [FiniteDimensional ℝ L.range] (π : F →L[ℝ] R)
    (hsurj : Function.Surjective (π.comp L))
    (hrank : Module.finrank ℝ L.range = Module.finrank ℝ R) :
    (π.comp L).ker = L.ker
```

- `constantRank_reduction` no longer needs `set_option backward.isDefEq.respectTransparency false` (it is a
  corollary); `constantFiniteRank_reduction` carries the option instead.

Setting. `E` a real Banach space (`[CompleteSpace E]`). `F` any real normed space: not assumed finite-dimensional,
not assumed complete. `hfin`: the range of `fderiv ℝ f x` is finite-dimensional for `x` near `x₀`. `hrank`: its
dimension is `r` for `x` near `x₀`.

Difference from the specification. Asked: `E` finite-dimensional, `F` Banach. Proved: `E` Banach, `F` normed,
ranges finite-dimensional near `x₀`, which the specification offered as the better form. The asked case is the
instance `hfin := .of_forall fun _ => inferInstance` with `haveI := FiniteDimensional.complete ℝ E`; Part D is to use
it that way. Completeness of `F` is not assumed because no proof uses it.

`hfin` cannot be dropped when `r = 0` ⟦HAND, unverified⟧. On `E = F = ℝ² × ℓ²` let `f(x, y, z) = (x, y², z)`,
`g(x, y, z) = y³`. Every range of `Df` contains `0 × 0 × ℓ²`, so `Module.finrank` is `0` at every point (its default
on a space of infinite dimension) and `hrank` holds with `r = 0`. `Dg = 3y² dy` vanishes on `ker Df` at every point
(`ker Df` is `0` for `y ≠ 0`, the `y`-axis for `y = 0`). But `f(x, y, z) = f(x, −y, z)` and `g` takes two values
there. For `r ≥ 1`, `hfin` follows from `hrank` (Lean: `finiteDimensional_range_of_finrank_pos`).

#### C1 with its chart: `constantFiniteRank_reduction`

```lean
theorem constantFiniteRank_reduction (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ (π : F →L[ℝ] (fderiv ℝ f x₀).range)
      (e : OpenPartialHomeomorph E ((fderiv ℝ f x₀).range × (fderiv ℝ (π ∘ f) x₀).ker))
      (δ : ℝ),
      (∀ y : (fderiv ℝ f x₀).range, π y = y) ∧ 0 < δ ∧ x₀ ∈ e.source ∧ e.source ⊆ s ∧
      e.target = ball (π (f x₀)) δ ×ˢ ball (0 : (fderiv ℝ (π ∘ f) x₀).ker) δ ∧
      (∀ x, (e x).1 = π (f x)) ∧
      (∀ x ∈ e.source, ContDiffAt ℝ 1 f x ∧ FiniteDimensional ℝ (fderiv ℝ f x).range ∧
        Module.finrank ℝ (fderiv ℝ f x).range = r) ∧
      (∀ x ∈ e.source, ContDiffAt ℝ 1 e x) ∧
      (∀ p ∈ e.target, ContDiffAt ℝ 1 e.symm p) ∧
      (∀ x ∈ e.source, (fderiv ℝ (π ∘ f) x).ker = (fderiv ℝ f x).ker) ∧
      (∀ x ∈ e.source, ∀ y ∈ e.source, π (f x) = π (f y) → f x = f y)
```

- Covers: as `constantRank_reduction`, for any normed `F`. The continuous projection `π` onto the range of `Df(x₀)`
  exists because that range is finite-dimensional (Mathlib: `Submodule.ClosedComplemented.of_finiteDimensional`, by
  Hahn–Banach). `π ∘ f` has a finite-dimensional target, so Part A gives its chart.
- Differs from the Part B statement in: `hfin`; the per-point clause also says the range is finite-dimensional.
- Does not cover: a chart on the side of `F`.

#### C1: `constantFiniteRank_factor`

```lean
theorem constantFiniteRank_factor (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ (π : F →L[ℝ] (fderiv ℝ f x₀).range) (V : Set E) (Ft : (fderiv ℝ f x₀).range → F),
      (∀ y : (fderiv ℝ f x₀).range, π y = y) ∧ IsOpen V ∧ x₀ ∈ V ∧ V ⊆ s ∧
      (∀ x ∈ V, f x = Ft (π (f x))) ∧
      (∀ x ∈ V, Function.Surjective (fderiv ℝ (π ∘ f) x)) ∧
      (∀ x ∈ V, (fderiv ℝ (π ∘ f) x).ker = (fderiv ℝ f x).ker) ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 Ft (π (f x)))
```

- Covers: `f` factors near `x₀` through the submersion `π ∘ f`, whose derivative has the kernel of `Df` at every
  point of `V`. `Ft u = f (e.symm (u, 0))`, C¹ at each point of `π (f '' V)`.

#### C2: `constantFiniteRank_local_fibres`

```lean
theorem constantFiniteRank_local_fibres (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ V : Set E, IsOpen V ∧ x₀ ∈ V ∧ V ⊆ s ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 f x ∧ FiniteDimensional ℝ (fderiv ℝ f x).range ∧
        Module.finrank ℝ (fderiv ℝ f x).range = r) ∧
      (∀ c : F, IsPreconnected {x | x ∈ V ∧ f x = c}) ∧
      (∀ (G : Type*) [NormedAddCommGroup G] [NormedSpace ℝ G] (g : E → G),
        DifferentiableOn ℝ g V →
          ((∀ x ∈ V, ∀ v, fderiv ℝ f x v = 0 → fderiv ℝ g x v = 0) ↔
            (∀ x ∈ V, ∀ y ∈ V, f x = f y → g x = g y)) ∧
          ((∀ x ∈ V, ∀ y ∈ V, f x = f y → g x = g y) →
            ∃ g' : F → G, (∀ x ∈ V, g x = g' (f x)) ∧ ∀ x ∈ V, DifferentiableAt ℝ g' (f x))) ∧
      (∀ x ∈ V, ∀ v : E, fderiv ℝ f x v = 0 ↔
        ∃ γ : ℝ → E, γ 0 = x ∧ HasDerivAt γ v 0 ∧ ∀ᶠ t in 𝓝 (0 : ℝ), f (γ t) = f x)
```

- Covers, on one open `V` with `x₀ ∈ V ⊆ s`: preconnected fibres `{x ∈ V | f x = c}`, `c : F`; for `g` differentiable
  on `V`, the sorting equivalence and the factorisation `g = g' ∘ f` on `V` (`g' c = g (e.symm (π c, 0))`,
  differentiable at each point of `f '' V`); kernel vectors of `Df(x)` are exactly the velocities at `0` of curves
  through `x` that stay in the fibre for `t` near `0`.
- Totalised operations: `fderiv ℝ f x` at `x ∈ V` is a true derivative and `finrank` there is a true dimension, by
  the per-point clause; `fderiv ℝ g x` by `DifferentiableOn ℝ g V`, `V` open.
- Does not cover: a curve differentiable on all of `ℝ`; anything outside `V`.

#### C3, the germ form: `constantFiniteRank_sorting_germ`

```lean
theorem constantFiniteRank_sorting_germ {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G]
    (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r) (g : E → G)
    (hg : ∀ᶠ x in 𝓝 x₀, DifferentiableAt ℝ g x) :
    (∀ᶠ x in 𝓝 x₀, ∀ v, fderiv ℝ f x v = 0 → fderiv ℝ g x v = 0) ↔
      (∃ V ∈ 𝓝 x₀, ∀ x ∈ V, ∀ y ∈ V, f x = f y → g x = g y)
```

- H5's sentence with the target any normed space. The two neighbourhoods need not be equal.

#### Helper

```lean
theorem finiteDimensional_range_of_finrank_pos (f : E → F) (x₀ : E) (r : ℕ)
    (hr : 0 < r) (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r) :
    ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range
```

No hypothesis on `f` beyond `hrank`; `E`, `F` any real normed spaces.

#### Axioms and compile (Part C)

Each of the 27 theorems (22 earlier, 5 new): `[propext, Classical.choice, Quot.sound]`, pinned in the two-line
form. The 22 earlier guards pass unchanged.

Compile, same command as above, on a scratch copy byte-identical to the project file (`cmp`): exit 0, nothing
printed apart from lake's package warnings.
That the run is real: the same command on a scratch copy with bare `#print axioms` printed one line per theorem,
each ending `depends on axioms: [propext, Classical.choice, Quot.sound]` (26 lines, before the helper was added);
and a first guarded run failed on the helper under a longer name, because Lean wrapped its line past 120
characters and the guard compares text exactly. The helper was renamed; names here stay under 48 characters for
that reason. No linter warning; no "unused variable".

### Part D landed (2026-12-07): the information form, D1 to D3

4 theorems (D1 and its second form, D2, D3), plus the form of E1 for the information (recorded under Part E). No
`sorry`, no project axiom.

Setting. `E` a real normed space, finite-dimensional from D2 on (`[FiniteDimensional ℝ E]`). `H` a real inner
product space (`[InnerProductSpace ℝ H]`). `s : E → H`. `⟪x, y⟫_ℝ` is the inner product of `H`
(`open scoped InnerProductSpace`). The information form is written out as
`4 * ⟪fderiv ℝ s θ v, fderiv ℝ s θ w⟫_ℝ` in every statement. No definition and no notation is introduced.

What nothing here says. `H` is an abstract inner product space. Nothing identifies it with L² of a measure, `s` with
a root density θ ↦ √p_θ, or the form with the Fisher information of a model. No measure, density or model appears in
the file. `ContDiffAt ℝ 1 s θ₀` is continuous differentiability of `s` into `H` near `θ₀`; whether a model's root
density has it is not addressed, and it is more than differentiability in quadratic mean at the one point.

Differences from the specification. Completeness of `H` is not assumed (no proof uses it; L² is complete, so it is
covered). The rank hypothesis is on `Ds`, not yet on the form (D4 is not landed at this point). Added:
`information_radical_iff`.

#### D1: `information_null_iff`, `information_radical_iff`

```lean
theorem information_null_iff (s : E → H) (θ v : E) :
    4 * ⟪fderiv ℝ s θ v, fderiv ℝ s θ v⟫_ℝ = 0 ↔ fderiv ℝ s θ v = 0
```

```lean
theorem information_radical_iff (s : E → H) (θ v : E) :
    (∀ w, 4 * ⟪fderiv ℝ s θ v, fderiv ℝ s θ w⟫_ℝ = 0) ↔ fderiv ℝ s θ v = 0
```

- Covers: the null vectors of the form, in either sense (`I(v, v) = 0`, or `I(v, w) = 0` for all `w`), are the kernel
  of `Ds(θ)`. No hypothesis on `s` or `θ`; `E` any real normed space.
- Totalised `fderiv`: stated for `fderiv` as it stands. Where `s` is not differentiable at `θ`, both sides read
  `0 = 0`.

#### D2, the headline: `information_sorting_germ`

```lean
theorem information_sorting_germ {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G]
    (s : E → H) (θ₀ : E) (r : ℕ) (hs : ContDiffAt ℝ 1 s θ₀)
    (hrank : ∀ᶠ x in 𝓝 θ₀, Module.finrank ℝ (fderiv ℝ s x).range = r) (g : E → G)
    (hg : ∀ᶠ x in 𝓝 θ₀, DifferentiableAt ℝ g x) :
    (∀ᶠ x in 𝓝 θ₀, ∀ v, 4 * ⟪fderiv ℝ s x v, fderiv ℝ s x v⟫_ℝ = 0 → fderiv ℝ g x v = 0) ↔
      (∃ V ∈ 𝓝 θ₀, ∀ x ∈ V, ∀ y ∈ V, s x = s y → g x = g y)
```

- The statement of the specification, word for word, with `H` not assumed complete. `G` any real normed space.
- Proof: C3 (`constantFiniteRank_sorting_germ`) with the null condition rewritten by D1; `hfin` holds because `E` is
  finite-dimensional.
- Totalised operations: `finrank` is a true dimension (ranges of maps on a finite-dimensional space); `Ds(x)` is a
  true derivative near `θ₀` by `hs`, `Dg(x)` by `hg`.
- Gap to the sentence: "same law" is read as `s x = s y`; "locally constant on the fibres" as one value on each
  fibre within a neighbourhood; the two neighbourhoods need not be equal.

#### D3: `information_local_fibres`

```lean
theorem information_local_fibres (s : E → H) (θ₀ : E) (r : ℕ) (hs : ContDiffAt ℝ 1 s θ₀)
    (hrank : ∀ᶠ x in 𝓝 θ₀, Module.finrank ℝ (fderiv ℝ s x).range = r)
    (U : Set E) (hU : U ∈ 𝓝 θ₀) :
    ∃ V : Set E, IsOpen V ∧ θ₀ ∈ V ∧ V ⊆ U ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 s x ∧ Module.finrank ℝ (fderiv ℝ s x).range = r) ∧
      (∀ c : H, IsPreconnected {x | x ∈ V ∧ s x = c}) ∧
      (∀ (G : Type*) [NormedAddCommGroup G] [NormedSpace ℝ G] (g : E → G),
        DifferentiableOn ℝ g V →
          ((∀ x ∈ V, ∀ v, 4 * ⟪fderiv ℝ s x v, fderiv ℝ s x v⟫_ℝ = 0 → fderiv ℝ g x v = 0) ↔
            (∀ x ∈ V, ∀ y ∈ V, s x = s y → g x = g y)) ∧
          ((∀ x ∈ V, ∀ y ∈ V, s x = s y → g x = g y) →
            ∃ g' : H → G, (∀ x ∈ V, g x = g' (s x)) ∧ ∀ x ∈ V, DifferentiableAt ℝ g' (s x))) ∧
      (∀ x ∈ V, ∀ v : E, 4 * ⟪fderiv ℝ s x v, fderiv ℝ s x v⟫_ℝ = 0 ↔
        ∃ γ : ℝ → E, γ 0 = x ∧ HasDerivAt γ v 0 ∧ ∀ᶠ t in 𝓝 (0 : ℝ), s (γ t) = s x)
```

- Covers, on one open `V` with `θ₀ ∈ V ⊆ U`: preconnected fibres of `s`; sorting; factorisation `g = g' ∘ s` on `V`
  with `g'` differentiable at each point of `s '' V`; null vectors of the form at `x` are exactly the velocities at
  `0` of curves through `x` that stay in the fibre of `s` for `t` near `0`.
- Does not cover: "slices" as a chart (that is `constantFiniteRank_reduction`, not restated for `s`); connectedness
  beyond preconnectedness of each fibre within `V`; curves differentiable on all of `ℝ`.

### Part E1 landed (2026-12-07): same kernels, same local fibres

3 theorems. No `sorry`, no project axiom.

```lean
theorem same_fibres_of_same_kernels (f₁ : E → F₁) (f₂ : E → F₂) (x₀ : E) (r : ℕ)
    (hf₁ : ContDiffAt ℝ 1 f₁ x₀) (hf₂ : ContDiffAt ℝ 1 f₂ x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f₁ x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f₁ x).range = r)
    (hker : ∀ᶠ x in 𝓝 x₀, (fderiv ℝ f₁ x).ker = (fderiv ℝ f₂ x).ker) :
    ∃ V ∈ 𝓝 x₀, ∀ x ∈ V, ∀ y ∈ V, f₁ x = f₁ y ↔ f₂ x = f₂ y
```

- Setting: `E` a real Banach space, `F₁`, `F₂` real normed spaces.
- Difference from the specification: constant rank is asked of `f₁` only. For `f₂` it follows from the equal kernels
  (next lemma), so the specification's second rank hypothesis is not needed.
- Proof: C3 twice, each time with `g` the other map; `V` is the intersection of the two neighbourhoods.
- Does not cover: that `f₂ = h ∘ f₁` with `h` C¹; anything outside `V`.

```lean
theorem finrank_range_eq_of_ker_eq {E F₁ F₂ : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F₁] [NormedSpace ℝ F₁] [NormedAddCommGroup F₂] [NormedSpace ℝ F₂]
    (L₁ : E →L[ℝ] F₁) (L₂ : E →L[ℝ] F₂) (h : L₁.ker = L₂.ker) :
    (FiniteDimensional ℝ L₁.range → FiniteDimensional ℝ L₂.range) ∧
      Module.finrank ℝ L₂.range = Module.finrank ℝ L₁.range
```

- Linear algebra: both ranges are linearly isomorphic to the quotient of `E` by the common kernel. The equality of
  `finrank` holds also when the ranges are infinite-dimensional (both sides are then `0`).

```lean
theorem information_same_fibres {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (s : E → H) (ρ : E → F) (θ₀ : E) (r : ℕ) (hs : ContDiffAt ℝ 1 s θ₀)
    (hρ : ContDiffAt ℝ 1 ρ θ₀)
    (hrank : ∀ᶠ x in 𝓝 θ₀, Module.finrank ℝ (fderiv ℝ s x).range = r)
    (hnull : ∀ᶠ x in 𝓝 θ₀, ∀ v,
      4 * ⟪fderiv ℝ s x v, fderiv ℝ s x v⟫_ℝ = 0 ↔ fderiv ℝ ρ x v = 0) :
    ∃ V ∈ 𝓝 θ₀, ∀ x ∈ V, ∀ y ∈ V, s x = s y ↔ ρ x = ρ y
```

- E1 in the setting of Part D (`E` finite-dimensional, `H` an inner product space, `F` any normed space): if near
  `θ₀` the null vectors of the form are exactly the vectors killed by `Dρ`, then within a neighbourhood of `θ₀` two
  parameters have the same `s` iff they have the same `ρ`. No rank hypothesis on `ρ`.
- Gap: `ρ` is any C¹ map; nothing says it is a reduction in the paper's sense.

#### Axioms and compile (Parts D and E1)

Each of the 34 theorems in the file at this point: `[propext, Classical.choice, Quot.sound]`, pinned in the two-line
form. Compile, same command, on the project file: exit 0, nothing printed apart from lake's package warnings (34
guards pass). An earlier run of the same command on the scratch copy printed errors (the notation `⟪x, y⟫_ℝ` needs
`open scoped InnerProductSpace`, not `RealInnerProductSpace`), which shows the command reports failures. No linter
warning; no "unused variable".

### Part E2 landed (2026-12-07): two points of a local fibre are joined by a curve in it

4 theorems (chart, submersion, constant finite rank, and the form for the information). No `sorry`, no project
axiom.

Changed after first landing, the same day: the last three statements gained a clause saying the map is C¹ on the
open set (with its rank, where there is one). Without it nothing in those statements said that `fderiv` at `γ t` is
a true derivative. The statements below are the final ones.

```lean
theorem chart_fibre_path {E F K : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup K] [NormedSpace ℝ K]
    (ρ : E → F) (e : OpenPartialHomeomorph E (F × K))
    (hfst : ∀ x ∈ e.source, (e x).1 = ρ x) (B₁ : Set F) (B₂ : Set K)
    (htgt : e.target = B₁ ×ˢ B₂) (hB₂ : Convex ℝ B₂)
    (he : ∀ x ∈ e.source, DifferentiableAt ℝ e x)
    (hesymm : ∀ p ∈ e.target, DifferentiableAt ℝ e.symm p)
    {x y : E} (hx : x ∈ e.source) (hy : y ∈ e.source) (hxy : ρ x = ρ y) :
    ∃ γ : ℝ → E, γ 0 = x ∧ γ 1 = y ∧
      ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ e.source ∧ ρ (γ t) = ρ x ∧ DifferentiableAt ℝ γ t ∧
        fderiv ℝ ρ (γ t) (deriv γ t) = 0
```

- Setting: any real normed spaces `E`, `F`, `K`; any chart as in Part A whose target is `B₁ ×ˢ B₂` with `B₂` convex.
- Covers: for `x`, `y` in the source with `ρ x = ρ y`, a curve `γ` with `γ 0 = x`, `γ 1 = y` such that at every
  `t ∈ [0, 1]`: `γ t` is in the source and in the fibre of `ρ` through `x`, `γ` is differentiable at `t`, and its
  velocity is in `ker Dρ(γ t)`. The curve is `γ t = e.symm (ρ x, k_x + t (k_y − k_x))`, `k_x`, `k_y` the second chart
  coordinates.
- Totalised operations: `deriv γ t` is the true velocity by `DifferentiableAt ℝ γ t`; `fderiv ℝ ρ (γ t)` is a true
  derivative because `γ t` is in the source and `ρ` is the first component of the chart there (`he`).
- Does not cover: any `t` outside `[0, 1]` (there `e.symm` may be evaluated off the target; the function is still
  defined, nothing is said of it). The derivative at `t = 0` and `t = 1` is two-sided.

```lean
theorem submersion_fibre_path [FiniteDimensional ℝ F] (ρ : E → F) (θ : E)
    (hρ : ContDiffAt ℝ 1 ρ θ) (hsurj : Function.Surjective (fderiv ℝ ρ θ))
    (s : Set E) (hs : s ∈ 𝓝 θ) :
    ∃ U : Set E, IsOpen U ∧ θ ∈ U ∧ U ⊆ s ∧ (∀ x ∈ U, ContDiffAt ℝ 1 ρ x) ∧
      ∀ x ∈ U, ∀ y ∈ U, ρ x = ρ y →
        ∃ γ : ℝ → E, γ 0 = x ∧ γ 1 = y ∧
          ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ U ∧ ρ (γ t) = ρ x ∧ DifferentiableAt ℝ γ t ∧
            fderiv ℝ ρ (γ t) (deriv γ t) = 0
```

- `E` Banach, `F` finite-dimensional (Part A's setting). `U` is the source of the chart of `exists_chart`. `ρ` is C¹
  at every point of `U`, so `fderiv ℝ ρ (γ t)` is a true derivative.

```lean
theorem constantFiniteRank_fibre_path (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r)
    (s : Set E) (hs : s ∈ 𝓝 x₀) :
    ∃ V : Set E, IsOpen V ∧ x₀ ∈ V ∧ V ⊆ s ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 f x ∧ FiniteDimensional ℝ (fderiv ℝ f x).range ∧
        Module.finrank ℝ (fderiv ℝ f x).range = r) ∧
      ∀ x ∈ V, ∀ y ∈ V, f x = f y →
        ∃ γ : ℝ → E, γ 0 = x ∧ γ 1 = y ∧
          ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ V ∧ f (γ t) = f x ∧ DifferentiableAt ℝ γ t ∧
            fderiv ℝ f (γ t) (deriv γ t) = 0
```

- `E` Banach, `F` any normed space (Part C's setting). The curve is the one of the chart of `π ∘ f`; it stays in the
  fibre of `f` because `f` takes one value on each fibre of `π ∘ f` in the source, and its velocity is in `ker Df`
  because `ker D(π ∘ f) = ker Df` there.
- `V` has its own `∃`. It is the source of the chart of `constantFiniteRank_reduction`, as the `V` of C2 is, but the
  two statements do not say they share it.
- Totalised operations: on `V`, `f` is C¹ with range of `Df` finite-dimensional of dimension `r` (the clause after
  `V ⊆ s`), so `fderiv ℝ f (γ t)` is a true derivative.

```lean
theorem information_fibre_path (s : E → H) (θ₀ : E) (r : ℕ) (hs : ContDiffAt ℝ 1 s θ₀)
    (hrank : ∀ᶠ x in 𝓝 θ₀, Module.finrank ℝ (fderiv ℝ s x).range = r)
    (U : Set E) (hU : U ∈ 𝓝 θ₀) :
    ∃ V : Set E, IsOpen V ∧ θ₀ ∈ V ∧ V ⊆ U ∧
      (∀ x ∈ V, ContDiffAt ℝ 1 s x ∧ Module.finrank ℝ (fderiv ℝ s x).range = r) ∧
      ∀ x ∈ V, ∀ y ∈ V, s x = s y →
        ∃ γ : ℝ → E, γ 0 = x ∧ γ 1 = y ∧
          ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ V ∧ s (γ t) = s x ∧ DifferentiableAt ℝ γ t ∧
            4 * ⟪fderiv ℝ s (γ t) (deriv γ t), fderiv ℝ s (γ t) (deriv γ t)⟫_ℝ = 0
```

- Part D's setting. Two parameters near `θ₀` with the same `s` are joined, inside `V`, by a curve that keeps `s`
  fixed and whose velocity is a null vector of the information form at every time of `[0, 1]`. On `V`, `s` is C¹ of
  rank `r`.

Reading of "leaves lie in orbits". What is proved is the existence of the curve. No vector field, flow or group
orbit appears. The converse (a curve with velocity in `ker Df` keeps `f` constant) is H4,
`ReductionHub.const_along_null_curve`. Putting the two together, that within `V` the fibre through `x` is the set of
points reached from `x` along such curves inside `V`, is ⟦HAND⟧ and not a Lean theorem.

### Part D4 landed (2026-12-07): the rank read on the information matrix

2 theorems. No `sorry`, no project axiom.

```lean
theorem information_matrix_rank {ι : Type*} [Fintype ι] (b : Module.Basis ι ℝ E)
    (L : E →L[ℝ] H) :
    (Matrix.of fun i j => 4 * ⟪L (b i), L (b j)⟫_ℝ).rank = Module.finrank ℝ L.range
```

- Setting: `E` a real normed space with a basis `b` indexed by a finite type `ι` (so `E` is finite-dimensional); `H`
  a real inner product space; `L` any continuous linear map. `Matrix.rank M` is Mathlib's: the dimension of the range
  of `v ↦ M *ᵥ v`.
- Covers: the matrix `(4⟨L bᵢ, L bⱼ⟩)` has the rank of `L`. With `L = fderiv ℝ s x` this is "rank I(x) = rank Ds(x)".
- Proof: the kernel of the matrix is the kernel of `c ↦ L (Σ cᵢ bᵢ)` (if the matrix kills `c` then
  `⟨L x_c, L x_c⟩ = 0`), then rank–nullity on `ι → ℝ` twice.
- Not in Mathlib as a lemma: a search for a rank statement about `Matrix.gram` found none.

```lean
theorem information_sorting_germ_of_matrix_rank {G : Type*} [NormedAddCommGroup G]
    [NormedSpace ℝ G] {ι : Type*} [Fintype ι] (b : Module.Basis ι ℝ E)
    (s : E → H) (θ₀ : E) (r : ℕ) (hs : ContDiffAt ℝ 1 s θ₀)
    (hrank : ∀ᶠ x in 𝓝 θ₀,
      (Matrix.of fun i j => 4 * ⟪fderiv ℝ s x (b i), fderiv ℝ s x (b j)⟫_ℝ).rank = r)
    (g : E → G) (hg : ∀ᶠ x in 𝓝 θ₀, DifferentiableAt ℝ g x) :
    (∀ᶠ x in 𝓝 θ₀, ∀ v, 4 * ⟪fderiv ℝ s x v, fderiv ℝ s x v⟫_ℝ = 0 → fderiv ℝ g x v = 0) ↔
      (∃ V ∈ 𝓝 θ₀, ∀ x ∈ V, ∀ y ∈ V, s x = s y → g x = g y)
```

- D2 with the hypothesis "rank I constant" stated on the information matrix in a basis. No
  `[FiniteDimensional ℝ E]`: the basis gives it.
- Carried into D2 only. D3, `information_same_fibres` and `information_fibre_path` keep the hypothesis on `Ds`;
  `information_matrix_rank` converts one into the other.

### Part C4 landed (2026-12-07): the normal form for a Banach target

1 new theorem; `constantRank_normal_form` (B3) re-derived from it, statement unchanged. No `sorry`, no project axiom.

```lean
theorem constantFiniteRank_normal_form (f : E → F) (x₀ : E) (r : ℕ) (hf : ContDiffAt ℝ 1 f x₀)
    (hfin : ∀ᶠ x in 𝓝 x₀, FiniteDimensional ℝ (fderiv ℝ f x).range)
    (hrank : ∀ᶠ x in 𝓝 x₀, Module.finrank ℝ (fderiv ℝ f x).range = r) :
    ∃ (π : F →L[ℝ] (fderiv ℝ f x₀).range)
      (φ : OpenPartialHomeomorph E ((fderiv ℝ f x₀).range × (fderiv ℝ (π ∘ f) x₀).ker))
      (ψ : OpenPartialHomeomorph F ((fderiv ℝ f x₀).range × π.ker)),
      x₀ ∈ φ.source ∧ f x₀ ∈ ψ.source ∧ (∀ x ∈ φ.source, f x ∈ ψ.source) ∧
      (∀ x ∈ φ.source, ContDiffAt ℝ 1 φ x) ∧ (∀ p ∈ φ.target, ContDiffAt ℝ 1 φ.symm p) ∧
      ContDiffAt ℝ 1 ψ (f x₀) ∧ ContDiffAt ℝ 1 ψ.symm (ψ (f x₀)) ∧
      (∀ p ∈ φ.target, ψ (f (φ.symm p)) = (p.1, 0))
```

- Setting: `E` and `F` real Banach spaces (`[CompleteSpace F]` is needed here and only here in Part C: the inverse
  function theorem is applied in `F`), `hfin` and `hrank` as in Part C.
- Covers: as B3, with `ker π` now infinite-dimensional in general. `ψ y = (π y, q (y − Ft (π y)))`.
- Change in the proof: B3 showed the derivative of `ψ` at `f x₀` invertible by counting dimensions. Here it is
  inverted explicitly, as `h ↦ (π h, q h)` (Mathlib: `ContinuousLinearEquiv.equivOfRightInverse`) followed by the
  shear `(u, k) ↦ (u, k − q (A u))` (`ContinuousLinearEquiv.skewProd`).
- Limits: those recorded for B3 above (C¹; `ψ`, `ψ.symm` C¹ at the base points only; no bases).
- `set_option backward.isDefEq.respectTransparency false` moved from `constantRank_normal_form` to this theorem.
  Re-observed after the move, on a scratch copy with the option removed from this theorem and from
  `constantFiniteRank_reduction`: the first fails on a rewrite, the second does not find `ContinuousSMul ℝ` on the
  range. The two corollaries compile without the option.

## Extension: final compile and build (2026-12-07)

Check of the project file, from the project directory:

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 1200 lake env lean \
  -DrelaxedAutoImplicit=false -Dweak.linter.mathlibStandardSet=true -DmaxSynthPendingDepth=3 QuerySystem/LocalFibres.lean
```

Output: exit 0; ten lines, all lake's "repository … has local changes" warnings for its packages; nothing else. The
41 guards pass silently. No error, no linter warning, no "unused variable". That the run is real: the same command
on a scratch copy equal to the project file up to the axiom block (checked with `diff`), with bare `#print axioms`
in place of the guards, printed 41 lines, each `'LocalFibres.<name>' depends on axioms: [propext, Classical.choice,
Quot.sound]`, and no other line apart from lake's ten warnings. Runs of the same command on intermediate scratch copies printed errors when there
were errors (the notation scope; a guard whose expected line Lean had wrapped).

Build of record (that module only):

```
PATH=$HOME/.elan/bin:$PATH perl -e 'alarm shift; exec @ARGV or die "exec failed: $!"' 1500 lake build QuerySystem.LocalFibres
```

Output: `✔ [2342/2342] Built QuerySystem.LocalFibres (48s)`, `Build completed successfully (2342 jobs).` Exit 0.
`.lake/build/lib/lean/QuerySystem/LocalFibres.olean` rewritten 2026-12-07 18:13 (4.5 MB). Both the check and the
build were run on the final bytes of the file (after the last header and statement edits). The whole library was not
built; the aggregator `QuerySystem.lean` was not rebuilt.

`grep` for `sorry`, `admit` and `^axiom` in the project file: no match.

## Extension: all names (41 in the file; 19 new)

Unchanged statements (21): the 16 of Part A; `constantRank_reduction`, `constantRank_factor`,
`constantRank_local_fibres`, `constantRank_sorting_germ`, `constantRank_normal_form` (now corollaries).
Statement generalised in place (1): `ker_comp_eq_ker_of_finrank`.
New, Part C: `finiteDimensional_range_of_finrank_pos`, `constantFiniteRank_reduction` (C1 with its chart),
`constantFiniteRank_factor` (C1), `constantFiniteRank_local_fibres` (C2), `constantFiniteRank_sorting_germ` (C3),
`constantFiniteRank_normal_form` (C4).
New, Part D: `information_null_iff` (D1), `information_radical_iff` (D1, second form), `information_sorting_germ`
(D2), `information_local_fibres` (D3), `information_matrix_rank` (D4), `information_sorting_germ_of_matrix_rank` (D2
with the rank on the matrix).
New, Part E: `finrank_range_eq_of_ker_eq`, `same_fibres_of_same_kernels` (E1), `information_same_fibres` (E1 for the
form), `chart_fibre_path`, `submersion_fibre_path`, `constantFiniteRank_fibre_path` (E2), `information_fibre_path` (E2
for the form).

Imports added (Mathlib only): `Mathlib.Analysis.InnerProductSpace.Basic`, `Mathlib.LinearAlgebra.Isomorphisms`,
`Mathlib.LinearAlgebra.Matrix.Rank`, `Mathlib.LinearAlgebra.FreeModule.Finite.Basic`. No project file is imported. No
definition and no notation is introduced.

## Extension: against its specification

- Nothing in the specification was found false.
- Part C: proved for `E` Banach and `F` any normed space with the ranges finite-dimensional near `x₀` (`hfin`), not
  only for `E` finite-dimensional. `hfin` is a hypothesis the specification's own setting makes automatic; outside
  that setting it is needed when `r = 0` (hand example above, ⟦HAND, unverified⟧). `F` complete is assumed in C4 only.
- Existing theorems: paralleled, then re-derived. The five constant-rank statements of Part B are unchanged and are
  corollaries of the new theorems; only `ker_comp_eq_ker_of_finrank` was generalised in place.
- Part D: `H` an inner product space, completeness not assumed. D4 is for the matrix of the form in a basis, and
  the rank-on-the-form hypothesis is carried into D2 only.
- E1: constant rank asked of one map, not both; the other follows.
- E2: the curve is claimed for `t ∈ [0, 1]`, differentiable there with velocity in the kernel; not a curve given by
  a flow.
- Added beyond the specification: `information_radical_iff`, `information_same_fibres`, `information_fibre_path`,
  `information_sorting_germ_of_matrix_rank`, `finiteDimensional_range_of_finrank_pos`, `finrank_range_eq_of_ker_eq`,
  `chart_fibre_path`.

## Extension: what this does and does not change for the paper and the hub

- The sentence "where s is C¹ and rank I is constant near θ₀, g is locally constant on the local fibres of s exactly
  when Dg vanishes on the null space of I near θ₀" is `information_sorting_germ` (rank on `Ds`) and
  `information_sorting_germ_of_matrix_rank` (rank on the matrix of `I`), for an abstract `s : E → H`.
- Not formalised, and still the gap between these statements and a statistical model: that `H` is L²(μ) and
  `s(θ) = √p_θ`; that equal root densities are equal laws; that a model's root density is C¹ into L²; the chain rule
  `I = Dρᵀ I_𝒞 Dρ` of H7; H12.
- Not edited: `notes/HUB_2026-12-07.md`. Its H5 scope line ("the target is finite-dimensional … the whole record,
  whose root density lies in L², is not [covered]") is now out of date: a C¹ map of constant finite rank into any
  normed space is covered. Its line under "Lean" ("22 theorems") is also out of date. `LocalIdentification.lean`
  and every other Lean file: not edited.
- The statements have not been read by the user against the sentences. Until then the readings are the LLM's.

## State (extension)

- 2026-12-07: C1 to C4, D1 to D4, E1 and E2 are in the project file, which compiles and builds. Nothing is left in a
  partial state. Not committed. Scratch: `~/.claude/jobs/898b1db8/tmp/lean_wip/` now also holds `header2.txt`,
  `imports2.lean`, `body_BC.lean`, `body_C4.lean`, `body_E1.lean`, `body_E2.lean`, `body_D.lean`, `assemble2.py` and
  the compile outputs; the project file is the record, the pieces are not.
