import QuerySystem.IdentifiedAlgebra
import QuerySystem.ReductionExamples
import Lean

open Lean Elab Command

namespace StatementClosure

/-- Is `n` declared in this project (or in the current file)? -/
def isProject (env : Environment) (n : Name) : Bool :=
  match env.getModuleIdxFor? n with
  | some idx => (env.header.moduleNames[idx.toNat]!).getRoot == `QuerySystem
  | none => true

/-- Collect the project constants an expression mentions, following definition bodies and the
types of constructors, never proofs. -/
partial def visit (env : Environment) (e : Expr) : StateM NameSet Unit := do
  for c in e.getUsedConstants do
    if isProject env c && !(← get).contains c then
      modify (·.insert c)
      match env.find? c with
      | some (.defnInfo d) => visit env d.type; visit env d.value
      | some (.inductInfo i) =>
          visit env i.type
          for k in i.ctors do
            if let some ci := env.find? k then visit env ci.type
      | some ci => visit env ci.type
      | none => pure ()

/-- `#statement_closure thm` lists every project definition the statement of `thm` unfolds to. -/
elab "#statement_closure " id:ident : command => do
  let env ← getEnv
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let some ci := env.find? n | throwError "unknown constant {n}"
  let (_, s) := (visit env ci.type).run {}
  let names := (s.toList.filter (!·.isInternal)).map toString |>.toArray.qsort (· < ·)
  logInfo m!"{n}: {names.toList}"

end StatementClosure

open MeasureTheory Real

/-! ## Closures of the 26 cited statements -/
#statement_closure IdentifiedAlgebra.identifiedOn_iff_factorsOn
#statement_closure IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra
#statement_closure ReductionExamples.averaged_drift_hasDerivAt
#statement_closure ReductionExamples.comp_eq_zero_iff_range
#statement_closure ReductionExamples.conditional_mean_of_recorded
#statement_closure ReductionExamples.const_on_fibre_iff_fderiv_comp_zero
#statement_closure ReductionExamples.effective_potential_hasDerivAt
#statement_closure ReductionExamples.exampleC_response_x
#statement_closure ReductionExamples.exampleC_scaling_invariants
#statement_closure ReductionExamples.landau_conditional_mean
#statement_closure ReductionExamples.landau_marginal
#statement_closure ReductionExamples.response_decomposition
#statement_closure ReductionExamples.response_sq_le_var_mul_info
#statement_closure ReductionExamples.reversible_inverse
#statement_closure ReductionExamples.tilt_integral_hasDerivAt
#statement_closure exampleB_hidden_rescaling
#statement_closure exampleC_fast_sector_points
#statement_closure leaky_condition_number_limit
#statement_closure local_mean_velocity_matrix
#statement_closure response_split
#statement_closure response_split_noinv
#statement_closure drift_deriv_gamma_noise
#statement_closure exampleA_hidden_rescaling
#statement_closure exampleA_leaky_effect
#statement_closure integrated_autocov_symmetric_part
#statement_closure leaky_condition_number

/-! ## Printed forms, to build the pins from -/
#check @IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra
#print IdentifiedAlgebra.Identified
#print IdentifiedAlgebra.ObsEquiv
#print IdentifiedAlgebra.InIdentifiedAlgebra

/-! ## Planted differences. Each is proved from the original, so each is a true statement. -/
namespace Mut

/-- M1, definition level: observational equivalence also demands equal reduced coefficients.
The theorem's text is the original's. -/
def ObsEquiv {Θ C P : Type*} (ρ : Θ → C) (Λ : C → P) (θ θ' : Θ) : Prop :=
  Λ (ρ θ) = Λ (ρ θ') ∧ ρ θ = ρ θ'

def Identified {Θ C P G : Type*} (ρ : Θ → C) (Λ : C → P) (g : Θ → G) : Prop :=
  ∀ θ θ', ObsEquiv ρ Λ θ θ' → g θ = g θ'

theorem identified_iff_inIdentifiedAlgebra {Θ C P G : Type*} [Nonempty G] (ρ : Θ → C) (Λ : C → P)
    (hΛ : Function.Injective Λ) (g : Θ → G) :
    Identified ρ Λ g ↔ IdentifiedAlgebra.InIdentifiedAlgebra ρ g := by
  have key : Identified ρ Λ g ↔ IdentifiedAlgebra.Identified ρ Λ g := by
    constructor
    · intro h θ θ' hobs
      exact h θ θ' (And.intro hobs (hΛ hobs))
    · intro h θ θ' hobs
      exact h θ θ' (And.left hobs)
  rw [key]
  exact IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra ρ Λ hΛ g

/-- M1 is weaker in a checkable way: it holds with no hypothesis on `Λ` at all. -/
theorem identified_iff_inIdentifiedAlgebra_noInj {Θ C P G : Type*} [Nonempty G] (ρ : Θ → C)
    (Λ : C → P) (g : Θ → G) :
    Identified ρ Λ g ↔ IdentifiedAlgebra.InIdentifiedAlgebra ρ g := by
  have key : Identified ρ Λ g ↔ IdentifiedAlgebra.Identified ρ (id : C → C) g := by
    constructor
    · intro h θ θ' hobs
      exact h θ θ' (And.intro (congrArg Λ hobs) hobs)
    · intro h θ θ' hobs
      exact h θ θ' (And.right hobs)
  rw [key]
  exact IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra ρ id Function.injective_id g

/-- M2, conclusion weakened: one direction of the equivalence. -/
theorem identifiedOn_iff_factorsOn {Θ G K : Type*} {Cf Pf : K → Type*} [Nonempty G] (A : Set Θ)
    (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (hΛ : ∀ k, Function.Injective (Λ k)) (g : Θ → G) :
    IdentifiedAlgebra.IdentifiedOn A ρ Λ g → IdentifiedAlgebra.FactorsOn A ρ g :=
  (IdentifiedAlgebra.identifiedOn_iff_factorsOn A ρ Λ hΛ g).mp

/-- M3, type narrowed: the parametrising set lies in `ℝ` (a curve), not in a normed space. -/
theorem const_on_fibre_iff_fderiv_comp_zero {Θ G : Type*} [NormedAddCommGroup Θ] [NormedSpace ℝ Θ]
    [NormedAddCommGroup G] [NormedSpace ℝ G] (W : Set ℝ) (hW : IsOpen W) (hWc : IsPreconnected W)
    (γ : ℝ → Θ) (hγ : ∀ x ∈ W, DifferentiableAt ℝ γ x) (g : Θ → G)
    (hg : ∀ x ∈ W, DifferentiableAt ℝ g (γ x)) :
    (∀ x ∈ W, ∀ y ∈ W, g (γ x) = g (γ y)) ↔
      ∀ x ∈ W, (fderiv ℝ g (γ x)).comp (fderiv ℝ γ x) = 0 :=
  ReductionExamples.const_on_fibre_iff_fderiv_comp_zero W hW hWc γ hγ g hg

/-- M4, specialised: one fixed weight, the Gaussian. -/
theorem conditional_mean_of_recorded (c : ℝ) :
    (∫ y : ℝ, c * exp (-1 * y ^ 2)) / ∫ y : ℝ, exp (-1 * y ^ 2) = c := by
  have hint : Integrable (fun y : ℝ => exp (-1 * y ^ 2)) := integrable_exp_neg_mul_sq one_pos
  exact ReductionExamples.conditional_mean_of_recorded (fun y => exp (-1 * y ^ 2)) c
    (integral_exp_pos hint).ne'

/-- M5, conclusion weakened: differentiable, with no value for the derivative. -/
theorem averaged_drift_hasDerivAt (β : ℝ) (hβ : 0 < β) (U V F : ℝ → ℝ) (hU : Measurable U)
    (hV : Measurable V) (hF : Measurable F) (ε : ℝ) (hε : 0 < ε)
    (hint : Integrable (fun y => exp (-β * U y)))
    (hintF : Integrable (fun y => F y * exp (-β * U y)))
    (hbound : Integrable (fun y => β * |V y| * exp (-β * U y) * exp (β * ε * |V y|)))
    (hboundF : Integrable (fun y => |F y| * (β * |V y| * exp (-β * U y) * exp (β * ε * |V y|)))) :
    DifferentiableAt ℝ
      (fun h : ℝ => (∫ y, F y * exp (-β * (U y - h * V y))) / ∫ y, exp (-β * (U y - h * V y))) 0 :=
  (ReductionExamples.averaged_drift_hasDerivAt β hβ U V F hU hV hF ε hε hint hintF hbound
    hboundF).differentiableAt

end Mut

#check @Mut.identified_iff_inIdentifiedAlgebra
#check @Mut.identifiedOn_iff_factorsOn
#check @Mut.const_on_fibre_iff_fderiv_comp_zero
#check @Mut.conditional_mean_of_recorded
#check @Mut.averaged_drift_hasDerivAt
#statement_closure Mut.identified_iff_inIdentifiedAlgebra
