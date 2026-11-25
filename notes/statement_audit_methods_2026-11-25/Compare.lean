import QuerySystem.IdentifiedAlgebra
import Mathlib.MeasureTheory.Measure.ProbabilityMeasure
import Mathlib.MeasureTheory.Measure.Dirac

/-!
Blind formalisation of "identification relative to a target", global part.
Worked only from the excerpt.
-/

open MeasureTheory

namespace Blind

universe u v w x

variable {Θ : Type u} {Y : Type v} [MeasurableSpace Y] {C : Type w} {G : Type x}

/-- Record law: `Ψ : Θ → 𝒫(Y)` takes a parameter to the law of the record it generates. -/
abbrev RecordLaw (Θ : Type u) (Y : Type v) [MeasurableSpace Y] : Type (max u v) :=
  Θ → ProbabilityMeasure Y

/-- A statistic is a measurable `φ : Y → ℝ^k`. -/
def IsStatistic {k : ℕ} (φ : Y → (Fin k → ℝ)) : Prop :=
  Measurable φ

/-- The law of the statistic `φ` under the parameter `θ`: the pushforward of `Ψ θ` along `φ`. -/
noncomputable def statLaw (Ψ : RecordLaw Θ Y) {k : ℕ} (φ : Y → (Fin k → ℝ)) (θ : Θ) :
    Measure (Fin k → ℝ) :=
  (Ψ θ : Measure Y).map φ

/-- A reduction `ρ : Θ → 𝒞`, `Λ : 𝒞 → 𝒫(Y)` with `Ψ = Λ ∘ ρ + O(ε)`, rendered at `ε = 0`:
the factorisation is exact. -/
def IsExactReduction (Ψ : RecordLaw Θ Y) (ρ : Θ → C) (Λ : C → ProbabilityMeasure Y) : Prop :=
  Ψ = Λ ∘ ρ

/-- The "fixed functional of the law of `φ`" (for instance its mean), one for each `k`. -/
abbrev LawFunctional : Type :=
  ∀ k : ℕ, Measure (Fin k → ℝ) → (Fin k → ℝ)

/-- `φ ∘ Ψ` in the paper's sense: `θ ↦ T (law of φ under Ψ θ)`. -/
noncomputable def binding (T : LawFunctional) (Ψ : RecordLaw Θ Y) {k : ℕ}
    (φ : Y → (Fin k → ℝ)) : Θ → (Fin k → ℝ) :=
  fun θ => T k (statLaw Ψ φ θ)

/-- Reduced observable at `ε = 0`: a statistic `φ` such that there is `φ' : 𝒞 → ℝ^k`
with `φ ∘ Ψ = φ' ∘ ρ`. -/
def IsReducedObservable (T : LawFunctional) (Ψ : RecordLaw Θ Y) (ρ : Θ → C) {k : ℕ}
    (φ : Y → (Fin k → ℝ)) : Prop :=
  IsStatistic φ ∧ ∃ φ' : C → (Fin k → ℝ), binding T Ψ φ = φ' ∘ ρ

/-- Observational equivalence with respect to a statistic `φ`: equality of the laws of `φ(Y)`. -/
def ObsEquivWrt (Ψ : RecordLaw Θ Y) {k : ℕ} (φ : Y → (Fin k → ℝ)) (θ θ' : Θ) : Prop :=
  statLaw Ψ φ θ = statLaw Ψ φ θ'

/-- Observational equivalence with respect to every reduced observable (every dimension `k`). -/
def ObsEquivReduced (T : LawFunctional) (Ψ : RecordLaw Θ Y) (ρ : Θ → C) (θ θ' : Θ) : Prop :=
  ∀ (k : ℕ) (φ : Y → (Fin k → ℝ)), IsReducedObservable T Ψ ρ φ → ObsEquivWrt Ψ φ θ θ'

/-- A target functional is a map `g : Θ → G`. -/
abbrev TargetFunctional (Θ : Type u) (G : Type x) : Type (max u x) := Θ → G

/-- `g` is identified by reduced observables if `g θ = g θ'` whenever `θ, θ'` are
observationally equivalent with respect to every reduced observable. -/
def IdentifiedByReducedObservables (T : LawFunctional) (Ψ : RecordLaw Θ Y) (ρ : Θ → C)
    (g : TargetFunctional Θ G) : Prop :=
  ∀ θ θ', ObsEquivReduced T Ψ ρ θ θ' → g θ = g θ'

/-- The identified algebra `𝒜_ρ = { g = g' ∘ ρ : g' : 𝒞 → G }`. -/
def identifiedAlgebra (ρ : Θ → C) (G : Type x) : Set (TargetFunctional Θ G) :=
  {g | ∃ g' : C → G, g = g' ∘ ρ}

/-- The parenthetical remark: at `ε = 0` every statistic is a reduced observable. -/
theorem isReducedObservable_of_exact (T : LawFunctional) {Ψ : RecordLaw Θ Y} {ρ : Θ → C}
    {Λ : C → ProbabilityMeasure Y} (hred : IsExactReduction Ψ ρ Λ) {k : ℕ}
    {φ : Y → (Fin k → ℝ)} (hφ : IsStatistic φ) : IsReducedObservable T Ψ ρ φ := by
  unfold IsExactReduction at hred
  subst hred
  refine ⟨hφ, fun c => T k ((Λ c : Measure Y).map φ), ?_⟩
  funext θ
  simp [binding, statLaw]

/-- Proposition (identification relative to a target), global part.
Extra hypothesis `[Nonempty G]`: without it the statement fails when `Θ` and `G` are empty
and `C` is not (then `g` is vacuously identified but no `g' : 𝒞 → G` exists). -/
theorem identified_iff_mem_identifiedAlgebra [Nonempty G] (T : LawFunctional)
    (Ψ : RecordLaw Θ Y) (ρ : Θ → C) (Λ : C → ProbabilityMeasure Y)
    (hred : IsExactReduction Ψ ρ Λ) (hΛ : Function.Injective Λ) (g : TargetFunctional Θ G) :
    IdentifiedByReducedObservables T Ψ ρ g ↔ g ∈ identifiedAlgebra ρ G := by
  classical
  have hred' := hred
  unfold IsExactReduction at hred'
  subst hred'
  constructor
  · -- identified ⇒ factors through ρ (uses only the exact factorisation)
    intro hid
    have hfib : ∀ θ θ', ρ θ = ρ θ' → g θ = g θ' := by
      intro θ θ' h
      apply hid
      intro k φ _
      simp [ObsEquivWrt, statLaw, h]
    refine ⟨fun c => if h : ∃ θ, ρ θ = c then g h.choose else Classical.arbitrary G, ?_⟩
    funext θ
    have h : ∃ θ', ρ θ' = ρ θ := ⟨θ, rfl⟩
    simp only [Function.comp_apply, dif_pos h]
    exact hfib _ _ h.choose_spec.symm
  · -- factors through ρ ⇒ identified (uses injectivity of Λ)
    rintro ⟨g', rfl⟩ θ θ' hobs
    -- statistics separate laws: test with the indicator of each measurable set
    have hlaw : (Λ ∘ ρ) θ = (Λ ∘ ρ) θ' := by
      apply ProbabilityMeasure.toMeasure_injective
      apply Measure.ext
      intro A hA
      let φ : Y → (Fin 1 → ℝ) := fun y _ => A.indicator (fun _ => (1 : ℝ)) y
      have hφ : IsStatistic φ :=
        measurable_pi_lambda _ (fun _ => measurable_const.indicator hA)
      have hS : MeasurableSet {f : Fin 1 → ℝ | f 0 = 1} :=
        measurable_pi_apply 0 (measurableSet_singleton 1)
      have hpre : φ ⁻¹' {f : Fin 1 → ℝ | f 0 = 1} = A := by
        ext y
        by_cases hy : y ∈ A <;> simp [φ, hy]
      have h := hobs 1 φ (isReducedObservable_of_exact T hred hφ)
      have h2 := congrArg (fun μ : Measure (Fin 1 → ℝ) => μ {f | f 0 = 1}) h
      simp only [statLaw] at h2
      rwa [Measure.map_apply hφ hS, Measure.map_apply hφ hS, hpre] at h2
    have hρ : ρ θ = ρ θ' := hΛ hlaw
    simp [hρ]

end Blind

/-! # Comparison by proof: the blind definitions against the existing ones, and against mutant M1 -/

namespace Mut1
/-- The planted definition M1: observational equivalence also demands equal reduced coefficients. -/
def ObsEquiv {Θ C P : Type*} (ρ : Θ → C) (Λ : C → P) (θ θ' : Θ) : Prop :=
  Λ (ρ θ) = Λ (ρ θ') ∧ ρ θ = ρ θ'
end Mut1

namespace Compare
open Blind MeasureTheory

universe u v w x
variable {Θ : Type u} {Y : Type v} [MeasurableSpace Y] {C : Type w} {G : Type x}

/-- The paper's "observationally equivalent with respect to every reduced observable" (blind reading)
is the existing Lean's `ObsEquiv` (equal record laws), once the reduction is exact. -/
theorem obsEquiv_iff (T : LawFunctional) (Ψ : RecordLaw Θ Y) (ρ : Θ → C)
    (Λ : C → ProbabilityMeasure Y) (hred : IsExactReduction Ψ ρ Λ) (θ θ' : Θ) :
    ObsEquivReduced T Ψ ρ θ θ' ↔ IdentifiedAlgebra.ObsEquiv ρ Λ θ θ' := by
  have hred' := hred
  unfold IsExactReduction at hred'
  subst hred'
  constructor
  · intro hobs
    show (Λ ∘ ρ) θ = (Λ ∘ ρ) θ'
    apply ProbabilityMeasure.toMeasure_injective
    apply Measure.ext
    intro A hA
    let φ : Y → (Fin 1 → ℝ) := fun y _ => A.indicator (fun _ => (1 : ℝ)) y
    have hφ : IsStatistic φ :=
      measurable_pi_lambda _ (fun _ => measurable_const.indicator hA)
    have hS : MeasurableSet {f : Fin 1 → ℝ | f 0 = 1} :=
      measurable_pi_apply 0 (measurableSet_singleton 1)
    have hpre : φ ⁻¹' {f : Fin 1 → ℝ | f 0 = 1} = A := by
      ext y
      by_cases hy : y ∈ A <;> simp [φ, hy]
    have h := hobs 1 φ (isReducedObservable_of_exact T hred hφ)
    have h2 := congrArg (fun μ : Measure (Fin 1 → ℝ) => μ {f | f 0 = 1}) h
    simp only [statLaw] at h2
    rwa [Measure.map_apply hφ hS, Measure.map_apply hφ hS, hpre] at h2
  · intro h k φ _
    have h' : Λ (ρ θ) = Λ (ρ θ') := h
    simp [ObsEquivWrt, statLaw, h']

/-- So the two notions of "identified" agree for an exact reduction. No injectivity is needed. -/
theorem identified_iff (T : LawFunctional) (Ψ : RecordLaw Θ Y) (ρ : Θ → C)
    (Λ : C → ProbabilityMeasure Y) (hred : IsExactReduction Ψ ρ Λ) (g : Θ → G) :
    IdentifiedByReducedObservables T Ψ ρ g ↔ IdentifiedAlgebra.Identified ρ Λ g := by
  constructor
  · intro h θ θ' hobs
    exact h θ θ' ((obsEquiv_iff T Ψ ρ Λ hred θ θ').mpr hobs)
  · intro h θ θ' hobs
    exact h θ θ' ((obsEquiv_iff T Ψ ρ Λ hred θ θ').mp hobs)

/-- The two identified algebras are the same by definition. -/
theorem algebra_iff (ρ : Θ → C) (g : Θ → G) :
    g ∈ identifiedAlgebra ρ G ↔ IdentifiedAlgebra.InIdentifiedAlgebra ρ g := Iff.rfl

/-- Against the planted definition the comparison goes through only with injectivity of `Λ`... -/
theorem obsEquiv_iff_mut (T : LawFunctional) (Ψ : RecordLaw Θ Y) (ρ : Θ → C)
    (Λ : C → ProbabilityMeasure Y) (hred : IsExactReduction Ψ ρ Λ) (hΛ : Function.Injective Λ)
    (θ θ' : Θ) : ObsEquivReduced T Ψ ρ θ θ' ↔ Mut1.ObsEquiv ρ Λ θ θ' := by
  rw [obsEquiv_iff T Ψ ρ Λ hred θ θ']
  constructor
  · intro h
    exact And.intro h (hΛ h)
  · intro h
    exact And.left h

/-- ...and without injectivity it fails: one record law for both parameters. -/
theorem obsEquiv_ne_mut (T : LawFunctional) :
    ∃ (Ψ : RecordLaw Bool Unit) (Λ : Bool → ProbabilityMeasure Unit),
      IsExactReduction Ψ (id : Bool → Bool) Λ ∧ ObsEquivReduced T Ψ (id : Bool → Bool) true false ∧
        ¬ Mut1.ObsEquiv (id : Bool → Bool) Λ true false := by
  refine ⟨fun _ => ⟨Measure.dirac (), inferInstance⟩, fun _ => ⟨Measure.dirac (), inferInstance⟩,
    rfl, ?_, ?_⟩
  · intro k φ _
    rfl
  · intro h
    exact absurd (And.right h) (by decide)

end Compare

#check @Compare.obsEquiv_iff
#check @Compare.identified_iff
#check @Compare.obsEquiv_iff_mut
#check @Compare.obsEquiv_ne_mut
#print axioms Compare.obsEquiv_iff
#print axioms Compare.identified_iff
#print axioms Compare.obsEquiv_ne_mut
#print axioms Blind.identified_iff_mem_identifiedAlgebra
