import Mathlib.MeasureTheory.Measure.ProbabilityMeasure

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
