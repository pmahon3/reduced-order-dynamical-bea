# Working backwards: which interventions test the reduced law and which locate on the fibre (probe, 2026-11-23)

reviewed: false. User: "lets probe the issue further to see if it is well formed, audit, then reassess". Origin: the
"two kinds of test" table given in session 2026-11-23 (fit → fibre → intervention that maximises disagreement → run).
Everything below is ⟦HAND⟧ unless marked.

## Setting
Θ full parameters; record family Ψ_obs: Θ → laws of the record; reduction ρ with Ψ_obs = Λ∘ρ (exact) or Λ∘ρ + leak.
Fibre F(θ) = ρ⁻¹(ρ(θ)), relative to the FIXED record family. An intervention d is a second family Ψ_d: Θ → laws of the
outcome under d. Local analysis under constant rank; I_obs, I_d the Fisher informations of the two families.

## Probe 1: is the table's dichotomy well formed? NO, as stated. Refined.
The table said: (row 1) Ψ_d constant on fibres → the reduced model predicts the outcome, the experiment tests the
reduced law; (row 2) Ψ_d varies on the fibre → the model "can't predict it", the experiment locates.
Defect: row 2 overclaims. Every d has a **prediction set** Ψ_d(F(θ̂)). The fitted model predicts that the outcome lies in
it. Row 1 is the case where that set is a point. In row 2 it has positive dimension, and the experiment does both: an
outcome outside the set falsifies the whole fibre; an outcome inside it locates. So the split is not two kinds of
experiment but two roles of one experiment, with a dial: the rank of DΨ_d restricted to the tangent of the fibre.
- C1 (refined). Every intervention tests "outcome ∈ Ψ_d(F(θ̂))". It locates in exactly the fibre directions
  ker I_obs \ ker I_d (the paper's eq:gap). It is a pure test iff ker I_obs ⊆ ker I_d (Ψ_d locally factors through ρ).

## Probe 2: the design target. Corrected.
Session text said "choose d to make I_d large on the gap set". Wrong object. After running d alongside the record, the
information left for fibre directions v (with the reduced coordinates r as nuisance) is the Schur complement
  I_eff = I_d,vv − I_d,vr (I_obs,rr + I_d,rr)⁻¹ I_d,rv   (exact reduction, so I_obs,vv = I_obs,vr = 0).
A d that moves fibre directions only together with reduced directions can have I_d,vv > 0 and I_eff ≈ 0.
- C2. The discriminating design maximises a criterion (D-, A-, or T-optimal) of I_eff over admissible d. This is
  standard optimal design with nuisance parameters; the only specific content is that the nuisance block is the
  reduced coordinates fixed by the record.

## Probe 3: a well-formedness condition. The actuator must be known.
Ψ_d is defined only if the way d acts on the full model is given (which coordinates the stimulus enters, with what
gain). Zheng–Lu 2026 make the same point for records: "An embedding of the unperturbed path distribution does not
specify how a laboratory control acts on the hidden or auxiliary coordinates." If the actuator map is itself uncertain,
(θ, actuator) is a joint parameter and the design can trade fibre position against actuator error.
- C5. The backwards problem is well formed only relative to a known (or separately identified) actuator model.
  Otherwise "which pushes locate" is not defined. In neuroscience, "stimulate region k" presupposes a forward model of
  the stimulation (TMS/DBS field, which neurons it recruits).

## Probe 4: the concrete case (Pillai–Jirsa linear-embedding networks, record ξ = Pq)
Forced by linearity, so not evidence for anything general: a stimulus u·c on the nodes adds P c u to ξ̇.
- c = w e (pattern along the embedding): adds e·u for every (P, w) on the fibre. Pure test.
- c = e_k (single node): adds p_k u, column k of P. Locates; N single-node stimulations recover P, after which lesion
  effects M_k = p_k w_kᵀ are predictions.
- With node-level records (w fixed; P free only in Y): single-node stimulation off range(w) reads Y; noise does the
  same at the rate seen in the readout run (Q1–Q2 held, Q3–Q4 failed in detail; `~/Research/Neuroscience/critique-fousek2024-sfm/README.md`).

## Probe 5: degenerate and finite cases
- d = no intervention: Ψ_d = Ψ_obs, pure test of nothing new. Consistent.
- With a leak (ε > 0): I_obs,vv = O(ε²) and the record already locates weakly (rate √T ε, Andrews–Cheng); d raises it
  to O(1) per unit effort. The "pure test" row then means: d adds no information beyond the leak's.
- Off detailed balance: a push on a recorded coordinate is row 1 iff the hidden-current term is fibre-constant; else it
  locates along the current. So the out-of-equilibrium failure of the FDT is, read backwards, an opportunity: the push
  that the record cannot predict is the experiment that reads the hidden circulation.

## Claims for audit and declared contribution types (declared before the audit)
- C1 (prediction set + locate directions = ker I_obs \ ker I_d): **Type 4** (vocabulary: test/locate as two roles of one
  experiment, with the fibre-rank dial). Bar: three statements cleanly stated in it and not in standard OED vocabulary,
  one non-trivial.
- C2 (design = optimal design on the Schur complement with the reduced block as nuisance): expected KNOWN; declared only
  as part of **Type 6**.
- C5 (actuator condition): **Type 6** (translation for neuroscience modelling: Jirsa–McIntosh / TVB, Hashemi-style
  stimulation). Bar: name the audience, the literature they lack, and non-trivial translation work.
- Probe 4 and the off-equilibrium reading: illustrations of Type 6.
**Priors:** C1 owned (OED model discrimination, Box–Hill 1967; Atkinson–Fedorov T-optimality; Bayesian design;
active causal discovery): 0.75. C2 owned: 0.95. C5 owned in some field (control theory: actuator identifiability;
experimental design with uncertain inputs): 0.7. Type 6 passes for the neuroscience audience: 0.4 (Hashemi et al. 2024
already show stimulation resolving non-identifiability in virtual brain models).
**Defeat:** C1 fails Type 4 if test/locate with a prediction set is standard in OED or causal-design vocabulary
(e.g., "model discrimination" vs "parameter estimation" designs). Type 6 fails if TVB / whole-brain modelling already
has the design-for-stimulation translation with actuator caveats.

## Audit outcome and reassessment (2026-11-23; `AUDIT_intervention_design_2026-11-23.md`, opus, full mode)
- **Verdict: KNOWN; every declared type FAILS; referee estimate REJECT-LIKELY.** Strongest owner, read at body level:
  Kreutz, Raue & Timmer 2012, arXiv:1107.0013: "such a setting which is appropriate for validating the whole model is not
  informative for improving the model parameters" (the test/locate split). C2 = D_s-optimality / Bayesian D_s with the
  record as prior precision (Chaloner–Verdinelli 1995). C5 owned (Zheng–Lu 2026; Villaverde 2019; Daunizeau 2011 for DCM,
  TMS gain "strongly dependent upon its physiological effects, which are still not fully known"). Priors: all held except
  "Type 6 passes" (0.4), which failed.
- **Internal errors, checked by hand and accepted:**
  1. Probe 2 overstated its own correction. With I_obs = diag(a, 0) and a rank-one I_d = ssᵀ, I_eff = s_v²·a/(a + s_r²).
     I_eff ≈ 0 only when the record knows little about r; for a long record I_eff → I_d,vv, so the session's first
     target ("make I_d large on the fibre directions") was right to first order.
  2. Probe 4, c = w·e is not a fixed design under a ξ-record: w moves along the fibre {(P, w): P w = I}.
  3. Probe 4, "N single-node stimulations recover P, after which lesion effects are predictions": WRONG for a ξ-record.
     P does not fix w_k, so M_k = p_k w_kᵀ is predicted only with node-level records (which fix w) plus stimulation
     (which fixes P). The same sentence was said in session; this corrects it.
  4. "T-optimal of I_eff" is a category error (T-optimality is Atkinson–Fedorov model discrimination).
  5. "ker I_obs \ ker I_d" should be read as a quotient; "pure test iff" needs constant rank of [Dρ; DΨ_d] and I_𝒞 nonsingular.
- **Reassessment: PARKED.** Nothing claimable. What stays useful: the Pillai–Jirsa instance, corrected (item 3), as an
  illustration for the critique; the Kreutz–Raue–Timmer and Daunizeau owners for any future text.
