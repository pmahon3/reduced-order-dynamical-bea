# Working log

The project's dated record: status, registered predictions and their outcomes, audits, corrections. Long and
unpolished; entries are in the order written, newest last. Until 2026-11-27 this file was the repository's
`README.md`, so "README" in older notes and scripts means this file. Paths are from the repository root. Paths that
begin with `~/` point outside this repository.

# Identification through a reduction (domain-free core)

Context file for this folder. Compass area: `inn-science` (`~/Compass/areas/inn-science/STATUS.md`).
Created 2026-11-19 by splitting the SFM theory essay (`~/Research/Neuroscience/critique-fousek2024-sfm/essay/v4_theory/`, v4) into a
domain-free core (here) and a domain application (there, to be resumed after this is audited).

## What this is
A short theory note, no neuroscience in it: what data that are statistics of a *reduced* model identify about the
*full* model. Frame: backward error analysis as Corless–Fillion read it. Objects: a reduction ρ: Θ → 𝒞 from full
parameters to reduced coefficients, Ψ = Λ∘ρ + leak; flow observables φ∘Ψ = φ′∘ρ + O(ε); the fibre group K.
Results (all assembled from known pieces, ⟦HAND⟧, referee-checked 2026-11-19):
- Prop 1: non-identification on a fibre (Lehmann invariance pair; Koopmans–Reiersøl/Rothenberg vocabulary).
- **Lean (2026-11-19):** global parts of Props 2 and 3 machine-checked in the maths repo, `formalization/QuerySystem/QuerySystem/IdentifiedAlgebra.lean` (uncommitted): `identified_iff_inIdentifiedAlgebra`, `identified_of_inIdentifiedAlgebra`, `identifiedOn_iff_factorsOn`; `lake build` clean; axioms propext, Classical.choice, Quot.sound. Local (constant-rank) forms NOT formalised: cited to the constant rank theorem, ⟦HAND⟧ + referee.
- **Lean (2026-11-20), second file** `formalization/QuerySystem/QuerySystem/ReductionExamples.lean` (maths repo, uncommitted):
  `F_complete_square`, `landau_marginal` (Example B: y-integral of e^{−βF} in closed form for any field h on y ⇒ exact
  reduction ρ=(a,b) and the counterexample's shift a → a−2hc), `integral_mul_exp_neg_mul_sq_eq_zero`,
  `landau_conditional_mean` (E[y|m]=cm²), `response_sq_le_var_mul_info` (Cauchy–Schwarz step of eq:cramerrao),
  `exampleC_scaling_invariants`, `exampleC_response_x` ((A⁻¹)₁₁ = δ/(αδ−κκ′)), `reversible_inverse` (AP=Σ/2 ⇒ A⁻¹=2PΣ⁻¹).
  **Prop 4 now machine-checked** at fixed x: `effective_potential_hasDerivAt` (differentiation under the integral sign via
  `hasDerivAt_integral_of_dominated_loc_of_deriv_le`, hypotheses: U,V measurable; e^{−βU} integrable; β|V|e^{−βU}e^{βε|V|}
  integrable). Still hand: constant-rank local forms of Props 2–3; the §3.3 order-of-magnitude heuristic; the leak.
- Prop 2: identified algebra 𝒜_ρ = {g′∘ρ}; g identified iff g ∈ 𝒜_ρ (Λ injective); local form needs constant rank of Dρ and [Dρ; Dg].
- Prop 3: rank condition across conditions ρ_k and constraints h: Dg ∈ rowspan[Dρ_1;…;Dρ_K; Dh] on a neighbourhood, each I_{𝒞,k} nonsingular.
- Finite-sample resolution (corrected 2026-11-20, see the dated entry): blocks I_𝒞, εC, ε²L; kernel block of the inverse is (Tε²)⁻¹(L − C I_𝒞⁻¹Cᵀ)⁻¹; in the small case the γγ entry is (T/σ²γ⁴)E[(2abx²ẋ₀+3abσ²x)²/(1+2abx²/γ)²] and the usable part is 7.5% of it at γ = 10. (The T ≳ σ²/β_v² inequality was cut 2026-11-20 as a special case of the bound.)
- Small case worked throughout: ẋ = ε₀x − bxy, ẏ = −γ(y − ax²); ρ = (ε₀, ab); first-order speed correction ẋ = ẋ₀(1 + 2abx²/γ).
- **2026-11-19 late: §4 rewritten around a PAIR OF FAMILIES, not two metrics.** Correction: a gap defined via the
  response of *recorded* observables is empty by Cauchy–Schwarz on the score (eq:cramerrao). Now: Ψ_obs (record) vs
  Ψ_d (laws under intervention d); gap = ker I_obs \ ker I_d (eq:gap); Prop 2 with g = Ψ_d = parametric do-calculus
  identifiability (eq:doident). §4.2 quotes Baiesi–Maes–Wynants 2009 eq. (11)/(13): response = entropic + frenetic, a
  functional of the unperturbed full path measure; so FDT violation alone does not create non-identifiability; the
  frenetic term reads the fast generator. Conjecture 1 restated: for a fibre perturbation and a flow observable, the
  entropic part is a functional of the reduced record up to O(ε), the frenetic part is not unless (L−L*)V is slaved;
  the gap = where the frenetic part carries the response. Slaving step for V and LV NOT proved.
- Structure after 2026-11-19 (refrain): each subsection of §3 ends with one sentence of need; §4 "One need" gathers the five as readings of one object (the data metric = Fisher information; the intervention metric = response), §4.2 the equilibrium identity (FDT: Fisher = susceptibility), §4.3 a fenced Conjecture (gap = FDT violation; nothing before it depends on it). The former O1–O6 list is dissolved into the refrains.
- (superseded) §5 skeleton O1–O6 of what is missing. O6 = the open item that matters: information geometry of the gap; Fisher metric
  degenerate on ker Dρ; in equilibrium Fisher = susceptibility (FDT) so data metric = intervention metric; the gap opens
  with non-conjugate interventions, non-exponential families, broken detailed balance. **Candidate statement (not a
  theorem): forward error along a direction is controlled by Fisher information along it up to an FDT-violation term.**

## Layout
- `paper/core.tex` (+ `core.pdf`, 9 pp; XeLaTeX + biber; Georgia). `refs.bib` copied from the SFM essay (shared keys; many entries uncited here).
- `notes/` — prior-art targets and the audit trail (to be created as work proceeds).

## AUDIT VERDICT 2026-11-19 (hostile prior-art pass: sonnet scout + opus /audit pure; reports in `notes/`)
- **Nothing in the note is novel at the programme bar.** Props 1–3 and the Cauchy–Schwarz remark: OWNED (Lehmann; Rothenberg; Catchpole–Morgan 1997; estimability; Cramér–Rao). Fisher split: chain rule + Machta 2013 / Transtrum 2015. Robustness-as-kernel: Daniels 2008 etc. BEA pairing: NOT FOUND but "leaning renaming" (κ = local identification rank). §4.1 (obs vs do families): UNCLEAR, owner strongly suspected and uncredited → Marschak's maxim / Heckman 2010; Majda–Gershgorin 2010/2011 (statistical fidelity necessary not sufficient for response); Rubenstein et al. 2017; Pearl / Tian–Shpitser.
- **Conjecture 1 was FALSE** (audit's gradient counterexample, re-derived by hand: U = −ε₀x²/2 + cx⁴/4 + (k/2)(y−ax²)², field V = y shifts ε₀ by 2ha, response of x² ∝ a ∉ 𝒜_ρ, in equilibrium). Slip: conflating a direction v ∈ Θ with a potential V on state space. Gap = coarse-graining (slaving map depends on fibre coordinates), not broken detailed balance. **Withdrawn**; replaced by the repaired question: for intervention d, Δ_d(θ) = d/dh ρ(θ_h) ∈ 𝒜_ρ? (eq:shift). Stated, not answered.
- Referee estimate: research journal REJECT-LIKELY (no new statement); expository/phil-of-modelling venue BORDERLINE (read-depth cap: read Majda–Gershgorin, Rubenstein, Heckman, Wang–Kawaguchi–Sasa–Tang 2016 first). Type 3 FAIL, Type 4 FAIL.
- **Programme status: PARKED as a framework/exposition note (Type 6 at best)**, owners credited in the text; not claimed. The maths repo's rule "park honestly" applies.

## 2026-11-19, last: the five needs collected into one statement
- **Proposition 4 (equilibrium, exact in ε, first order in h, ⟦HAND⟧):** with stationary law ∝ e^{−βU(x,y;θ)}, record x,
  ρ = coefficients of U_eff = −β⁻¹ log ∫e^{−βU}dy, and intervention U → U − hV: U_eff,h = U_eff − h·E_θ[V | x] + O(h²).
  So Δ_d = normal-form expansion of the conditional mean E[V|x]; the effect of d is identified iff E_θ[V|x] depends on θ
  only through ρ(θ). Why FDT does not close the gap: the correlation it supplies is a conditional mean involving the
  unrecorded coordinate. Gradient example: E[y|x] = ax² exactly.
- **Conjecture (general):** Ψ_d factors through ρ ⇔ P_θV_d ∈ 𝒜_ρ ⇔ Δ_d ∈ 𝒜_ρ, with P_θ the reduced effect of the
  perturbation (slaved image V(x,h(x;θ)) at ε=0 + displaced-manifold correction; in NESS the slow projection of the BMW
  response); gap(d) = ker Dρ ∖ ker D_θ(P_θ V_d); detailed balance irrelevant to whether it is empty.
- The five needs = statements about the pair (Dρ, D_θh): four through Dρ (what the record identifies), one through the
  fibre dependence of h (what an intervention adds). Owners to read: Fenichel persistence; Rubenstein 2017 / Beckers–Halpern;
  Majda–Gershgorin; Wouters–Lucarini; Basu–Helden–Krüger; Wang–Kawaguchi–Sasa–Tang 2016. Not claimed; note stays PARKED
  as exposition until those are read.

## 2026-11-20: three running examples (A slow–fast pitchfork; B Landau free energy with slaved secondary variable; C 2-D OU with one coordinate recorded)
- B: F = a m²/2 + b m⁴/4 + (k/2)(y − c m²)²; record m; ρ = (a,b) EXACT (no leak); fibre (c,k); temperatures as conditions
  identify (a₀, T_c); field on y → Δ = (−2c, 0) ∉ 𝒜_ρ (Prop 4 instance, E[y|m] = cm²); field on m → identified; χ = β Var(m).
- C: dz = −A z dt + noise, A = [[α,κ],[κ',δ]], record x; S_xx(ω) determines exactly (α+δ, αδ−κκ', σx², δ²σx²+κ²σy²);
  fibre 2-dim (scaling (λκ, κ'/λ, σy/λ); α–δ trade). **Numerically checked** (`$CLAUDE_JOB_DIR/tmp` script, reproduced in
  text): two parameter sets with equal x-autocovariance to 6 d.p. give static response to a push on x of 1.33 vs 1.00.
  Reversible case AP = Σ/2 ⇒ (A⁻¹)₁₁ = 2P₁₁/σx² (identified). Push on y → −κu/q, varies along scaling direction.
- **Correction to the conjecture (partial reinstatement of the FDT idea):** the fibre enters the reduced effect of an
  intervention by two routes: (i) the conditional law of hidden coordinates when V depends on them (present in
  equilibrium; B); (ii) the frenetic term LV when V is a function of recorded coordinates (vanishes under detailed
  balance; C: LV = −(αx+κy) brings in y). "Detailed balance decides the gap for interventions on recorded coordinates;
  coarse-graining decides it for interventions on hidden ones." Opening/Conclusion/Conjecture updated.

## 2026-11-20: main line abstracted from the examples
- §1 vocabulary is now general: full model / reduced model / reduction / record / recorded vs hidden coordinates /
  reduced observable (replaces "flow observable"); leak = defect of the reduction, with its structure per kind of reduction.
- §2.2 "The reduction as a factorisation" is general (eq:factor only); the slow–fast equations now live inside Example A.
  §2.3 "Three running examples" follows the factorisation so every later block can use A/B/C.
- Examples are visually framed (mdframed left rule, small font, bold A./B./C.). All A-specific statements that were in
  main prose (γ never reached by conditions; where leak information accumulates; "small case" in Prop 1's remark) moved
  into example blocks; main text states the general rule and points to the examples.
- Remaining domain words: one parenthetical on strong/weak invariance (cited to Jirsa 2020) in §2.7, and the synergetics
  citation for "many-to-one as a virtue" in §3.6. Kept deliberately as the dictionary hooks for the SFM application.

## 2026-11-20, later: the conjecture split into parts
§4.3 now runs: Definition (reduced effect P_θV_d: conditional mean / slaved image / NESS case left as a definitional gap)
→ Proposition 4 (equilibrium; Lean `effective_potential_hasDerivAt`) → Corollary 1 (recorded interventions in equilibrium
are identified; Lean `conditional_mean_of_recorded`; = identification content of FDT) → Corollary 2 (gap formula
ker Dρ ∖ ker D_θΔ_d; constant rank, HAND) → Conjecture 1 (slaved image, leaky case) → Conjecture 2 (two routes,
nonequilibrium) → the definitional gap (reduced effect in NESS without presupposing linear response). Remaining HAND marks
in the paper: the constant-rank local forms (Props 2–3, Cor. 2) and the §3.3 order-of-magnitude heuristic.

## 2026-11-20, latest: no ⟦HAND⟧ marks remain in core.tex
- Constant-rank local forms (Props 2–3, Cor. 2): now = cited constant rank theorem (Lee 2012 Thm 4.12; bib entry unverified)
  + Lean glue `const_on_fibre_iff_fderiv_comp_zero` (g∘γ constant on a connected open piece ⇔ Dg∘Dγ = 0; via
  `IsOpen.is_const_of_fderiv_eq_zero`) and `comp_eq_zero_iff_range`.
- §3.3 "heuristic" T ≳ σ²/β² → exact `sample_complexity_iff` (σ/√T ≤ β ⇔ σ²/β² ≤ T) with the deviation model as hypothesis.
- Example A's Girsanov rate: Fisher info of a drift parameter cited to Kutoyants 2004 (bib unverified); the γ-derivative of
  the corrected drift machine-checked (`drift_deriv_gamma`; superseded 2026-11-20 by `drift_deriv_gamma_noise` with the 3abσ² term).
- Lean totals: IdentifiedAlgebra.lean 3 theorems; ReductionExamples.lean 14 theorems; all axioms propext/choice/Quot.sound; no sorry.
- Still cited rather than formalised (by the repo rule "don't formalise known results"): constant rank theorem; Girsanov
  Fisher information; BMW response formula; Fenichel.

## 2026-11-20, lenses pruned (user: "clutter… a bunch of lenses over the same thing")
- Information geometry NOT added as a section. One identity substituted for prose after Prop 4: the Fisher chain rule
  I_full = I_record + E_x I_{y|x} (eq:chain); the fibre = where the first term vanishes and the second does not; Prop 4 =
  first-order form of the second term for a field on y.
- The statistical-mechanics dictionary table (§4.2) cut to its two working rows, folded into one sentence (relevant/irrelevant
  = stiff/sloppy; FDT kept in its own display). Ruppeiner/Crooks/corrections-to-scaling/finite-size rows removed (unused).
- Watanabe 2009 cited at the Bayesian remark (owner of non-identified parametrisations); bib entry unverified.
- Rule adopted: a lens stays only if a later step uses an identity from it.

## 2026-11-20, latest: the "two conjectures and a definition owed" resolved as far as they go
- **Definition closed:** reduced effect of d := d/dh Π_x π_{θ,h}|₀, the first-order change of the record's stationary law
  (differentiability of the NESS in the perturbation: Hairer–Majda 2010, cited, unverified bib). BMW is a way to compute it;
  no formula presupposed.
- **Proposition 5 (ε = 0, slow–fast, fast gradient sector):** d/dh F̄_h = β Cov_{ν_x}(F, V): the reduced effect is a conditional
  covariance of the slow field with the perturbation; identified iff that covariance factors through ρ. Lean:
  `tilt_integral_hasDerivAt`, `averaged_drift_hasDerivAt`. Stiff-well limit = ∂_zF (∂²_zU)⁻¹ ∂_zV = displacement of the slow
  manifold contracted with the slow field's sensitivity (checked by hand against A's two-conditions shift −bu x). Averaging
  principle cited (Pavliotis–Stuart 2008), not formalised.
- **Conjecture 1 shrunk** to the O(ε) correction (next term of the averaging expansion with the perturbation included).
- **Conjecture 2 demoted** to an open question: for non-reversible L, which K have Π_x(−L*)⁻¹K*π factoring through ρ? Known:
  reversible potential case = β π_x(E[V|x] − EV); Example C as the non-reversible instance. Linear Gaussian class = place to
  settle it (Lyapunov equations). Not claimed.
- Lean totals now: ReductionExamples.lean 16 theorems, IdentifiedAlgebra.lean 3; all axioms propext/choice/Quot.sound.

## 2026-11-20, latest: the non-reversible question as symmetry breaking (user's reading, confirmed in the linear class)
- Prop (linear class, Lean `response_decomposition`): with AP + PAᵀ = Σ and Q = AP − PAᵀ (antisymmetric part; 0 iff reversible),
  A⁻¹ = 2P(Σ+Q)⁻¹. The record fixes P₁₁ and σx², not Q (corrected 2026-11-20: not all of P). Numerically on C's two parameter sets: Q₁₂ = 0.17
  vs 0.67, responses 1.33 vs 1.00, both reproduced by the formula. So for pushes: identified ⇔ the current Q is a reduced
  observable; the gap = fibre dependence of Q. [CORRECTED 2026-11-20, Gate S: Q rescales along the hidden-coordinate direction of the fibre while the response does not; the criterion is the scalar current term (A⁻¹Q)₁₁.] Detailed balance = time-reversal symmetry; Q = its breaking.
- Caution recorded in text: this is time-reversal symmetry, not SFM's structural (permutation) symmetry; both are instances of
  "a symmetry of the full model that the record cannot see once broken".
- Lean: 17 theorems in ReductionExamples.lean, 3 in IdentifiedAlgebra.lean (20 total); all axioms propext/choice/Quot.sound.

## 2026-11-20, figures revised after the user's reading (four figures; `paper/fig_instantiated.py` builds the computed two, no simulation)
- User: Fig 1 dots were off the fibre (fixed: fibres are explicit sine curves, dots computed on them); wanted a band around
  the fibre of θ̂, θ* (added: shaded A_ε(y)); the Corless–Fillion square is useful (restored as its own figure); could not
  read the example figures → redesigned as **Figure 1 instantiated**: 3×3, rows A/B/C, columns = Θ-slice with fibre+band |
  record along the fibre (one curve) | response along the fibre (varies). Leak panels moved to a separate small figure.
- Also added, at the user's request, a motivating paragraph on the shift to the interventional family (§4.1 now "Two
  experiments on one parameter": identification is relative to an experiment; observe vs act; I_obs vs I_d; the gap is a
  statement about two experiments, not two geometries).
- User's second reading: the dashed line b = 1 in the 3×3's top-left panel was the second condition, an intervention, in
  the observational column → removed; its content is row A's right panel (−1/a is what that condition records). Collision
  pass at 150 dpi on all four figures: schematic relabelled (two-line corner labels, level sets moved off the dots, band
  label A_ε(y) at the free end of the band, θ* moved), row B legend → direct labels, "Q = 0" tag dropped below the line.
  Rule kept: the left column of the instantiated figure shows only what the record sees.
- User's third reading: "the intervention for A does not appear in the right panel" (it showed dx*²/du against a; no
  u anywhere). Right column redesigned: the intervention's amplitude is the x-axis and the plotted quantity is a statistic
  of the record under it, at the SAME five fibre points as the middle column (shaded light→dark along the fibre; dots in
  the left column). Middle: the five curves coincide. Right: they fan out. A: x*² = 1 − bu vs input u; B: ⟨m²⟩_h vs field
  h on y (solid) and the same field on m² (dashed, one line); C: ⟨x⟩_h = (A⁻¹)₁₁ h vs push h on x, with the reversible
  value 2P₁₁h/σx² dashed; the fifth C point is the reversible one (δ = 2.1667), whose line meets the dashed one.
- User: shade the band in the middle column too → done (A: drifts with ab within tolerance; B: laws with a within 0.1 of
  −1; C: autocovariance ±0.02, the left panel's own definition). Next (user's choice): Conjecture 1 before the
  non-reversible question.
## (superseded) 2026-11-20, figures (three, minimal; `paper/fig_examples.py` builds Figures 2–3 exactly, no simulation)
- Fig 1 (tikz): the reduction and the sorting of claims (fibres = level sets of 𝒜_ρ; dotted level sets of g ∉ 𝒜_ρ; δ along the
  fibre with κ = ∞; β in the observable box). Replaces the two earlier schematics.
- Fig 2 (`fig_examples_C.pdf`): Example C along the fibre at fixed κ: (a) κ′, σ_y vs δ; (b) five identical autocovariances;
  (c) response (A⁻¹)₁₁ vs reversible value 2P₁₁/σx², equal at the reversible point; (d) current Q₁₂ along the fibre.
  Example B: (e) record law of m (all (c,k)); (f) ⟨m²⟩ vs field h′ on y for three c.
- Fig 3 (`fig_examples_A.pdf`): Example A: (a) drift and corrected drift for two γ (fixed points unmoved); (b) (a,b) plane,
  ab = 1 and b = 1 meeting at a point; (c) stationary density and γ-information density ∝ x⁴ẋ₀²π.
- §4.3 tail partitioned into run-ins: The non-reversible question / Proposition (linear class) / What the record fixes /
  Symmetry breaking / In sum (owners in a footnote).

## 2026-11-20, Conjecture 1 batch (user: "Conjecture 1 first, then the non-reversible question")
- **Correction owed and paid.** The O(1/γ) effective drift of Example A WITH process noise is
  ẋ₀(1+2abx²/γ) + 3abσ²x/γ with noise σ(1+2abx²/γ) (eq:leakynoise), not ẋ₀(1+2abx²/γ) + abσ²x/γ with constant σ
  as §3.3 and the leak figure had it. Found by the generator expansion (the slow-noise cross term 2D⟨∇ₓΦ⟩ and the
  Itô + Wong–Zakai drift terms), confirmed by an exact linear check (sympy) and by Monte Carlo of the full system at
  γ = 10, 30 under a pre-registered comparison (the old formula fits worse than no correction). §2.3, §3.3, the leak
  figure and the Lean lemma (`drift_deriv_gamma_noise`) updated; the information density now carries the σ² term and no
  longer vanishes at the fixed points. Resolution caveat in §3.3 kept to one sentence.
- **Conjecture 1 now explicit (stays a conjecture: formal expansion, error bound not reproduced):** L_eff to O(ε) =
  [F̄ + ε(⟨F·∇ₓΦ⟩ + D⟨ΔₓΦ⟩)]·∇ + [D + ε(⟨F⊗Φ⟩ˢʸᵐ + 2D⟨∇ₓΦ⟩ˢʸᵐ)]:∇²; reduced effect = h-derivative of these fields; the
  O(ε) part contains the fast resolvent and its h-derivative. Checks: linear exact (needs the cross term, else wrong
  sign); deterministic A = eq:correction; noisy A = Monte Carlo. Pavliotis–Stuart pointers read from the open Part II
  copy (Result 10.1, cell problem (11.3.1), Ch. 17–18); the first averaging correction is not written there.
- **Example A at O(1/γ):** Δ_d = −bx(1 + 2abx²/γ) (Lean `exampleA_leaky_effect`). Two readings of the gap, both in
  §4.3: relative to the ε=0 reduction (eq:gapformula) e_γ ENTERS the gap (the conjecture's clause holds); relative to a
  leak-resolving record (identifies ab/γ) the gap is the scaling direction at both orders. An intermediate draft called
  the clause false (it had silently swapped the reduction); the advisor review caught it; no reversal.
- Owners added to notes/prior_art_targets.md (Wouters–Gottwald, Wouters–Lucarini, Abramov–Kjerland, Majda–Gershgorin);
  nothing claimed. Relocated question recorded in notes/conjecture1_leaky_correction.md (noisy fast sector, F nonlinear
  in z, stiffness tilt): NOT built.
- Also this session: schematic level sets drawn straight across (user asked whether they should be orthogonal: no
  metric makes that invariant; only the crossing is asserted; caption says so). Lean total 22 theorems (19 + 3).

- Title set 2026-11-20 (user's phrase, my fixes): "Identification through reduced models: backward error and leaky
  identified algebras"; "leaky" earned by one sentence in §2.8 (functionals in the approximate grade are resolved by a long
  enough record at the leak's rate, so the identified algebra grows with the record). Opening cut 16% (571→482 words).

## 2026-11-20, non-reversible batch (user: "proceed with what's next")
- **Owned.** The split of the NESS response into a Kubo term and a current term is the velocity form of the FDT:
  Chetrite–Falkovich–Gawędzki 2008 eq. (4.5) (general diffusions, our form), Speck–Seifert 2006 eq. (13), Seifert–Speck
  2010 eq. (40), Baiesi–Maes–Wynants 2009 eq. (13) (L − L* = 2ν_s·∇). All read from the arXiv PDFs (pdftotext).
- **Paper:** new Proposition (recorded pushes): χ = (1/D₁)[Cov(A,x₁) − ∫₀^∞⟨A(t)ν_{s,1}(X₀)⟩dt] under D e₁ = D₁ e₁
  (recorded noise independent of hidden noise); first term a reduced observable ⇒ identified iff the current term is;
  ν_s ≡ 0 suffices. Linear class: ν_s = −½QP⁻¹x, A⁻¹ = 2PΣ⁻¹ − A⁻¹QΣ⁻¹, current term (A⁻¹Q)₁₁/2 (Lean `response_split`,
  `local_mean_velocity_matrix`; 24 theorems). Opening and Conclusion say the same thing in the same words.
- **Two pre-registered gates, both fired (notes/nonreversible_question.md, notes/check_response_split.py):**
  Gate S: along C's hidden-coordinate rescaling the record, P₁₁, the response (1.3333) and the current term (0.0556)
  are unchanged while Q₁₂ halves → "identified iff Q is a reduced observable" (my earlier sentence) was WRONG; the
  criterion is the scalar current term. Gate N: with Σ₁₂ ≠ 0 the record functional 2P₁₁/σx² = 1.00 against a true
  response 1.33 at a point that is reversible → the independence hypothesis is necessary.
- **Not closed:** the question for a general L_θ. Open: which reductions make the current term fibre-constant off
  detailed balance. Not pursued. Abramov–Kjerland (§3 read): adjacent only (reduced vs full model).
- Bib: speck2006, chetrite2008, prost2009 (unread), abramov2013 (journal details unverified) added.

## 2026-11-20, open items (user: "proceed with open items")
- **Item 2, classification (linear 2-D class, hand + Lean):** current term T = P₁₁ − (σ₁²/2)(A⁻¹)₁₁ with (A⁻¹)₁₁ = δ/det A
  ⇒ T is a reduced observable iff δ is ⇒ iff the α–δ trade is blocked (no hidden noise: δ²σ₁² pins δ; or δ fixed on the
  admissible set). Inverse-free identity 2P₁₁ = σ₁²(A⁻¹)₁₁ + (A⁻¹Q)₁₁ (Lean `response_split_noinv`) covers σ₂ = 0;
  checked numerically. **Correction:** reversibility is NOT a reduced observable (scalar Gaussian record is
  time-symmetric; C's fibre holds the reversible point and non-reversible mates), so Prop (recorded pushes)' clause now
  reads "when detailed balance holds throughout the admissible set"; propagated to §4.1, §4.2, §4.3 (guess paragraph,
  symmetry-breaking paragraph), Opening, Conclusion.
- **Item 1, the leaky gap:** two obvious constructions collapse (nonlinear slow field + stiffness tilt: O(ε) record pins
  everything; push on a hidden coordinate of an autonomous fast sector: Δ⁽¹⁾ = 0). The case that works: C's process as the
  AUTONOMOUS fast sector of ẋ = ε₀x − cx³ − bxz₁. Invisible at ε = 0; at O(ε) one number εb²τ₁, τ₁ = (Γ⁻¹P)₁₁ = S₁₁(0)/2.
  Tilt of the hidden rate δ: Δ⁽⁰⁾ = 0, Δ⁽¹⁾ = b²∂_δτ₁; C's two sets: τ₁ = 1.1111 both, ∂_δτ₁ = −0.5926 vs −1.5556
  (pre-registered gate fired exactly). Exact, not O(ε): the two sets share the whole law of z₁ hence of the x-path.
  Lean `integrated_autocov_symmetric_part`, `exampleC_fast_sector_points`. 27 Lean theorems (24 + 3).
- **Recorded, not in the paper (advisor):** fibre directions are of two kinds, hidden-coordinate reparametrisations
  (A's (a,b) scaling, C's y-rescaling; kernel at every order; move a response only if the intervention is stated in
  hidden units, as A's input u is) and genuine ones (the α–δ trade). Followed through, A's ε = 0 gap lies wholly along the
  rescaling and exists only because u is calibrated in y's units: would reframe §3.2, the §4.1 example and Fig. 3 row A.
  User's choice at the step-back. Do not coin "gauge".

- §4 re-sectioned at the user's suggestion (2026-11-20): 4.3 Where the gap comes from (guess, B under a field on y,
  definition of the reduced effect) · 4.4 In equilibrium (Prop 4, Cor 1–2) · 4.5 Across a time-scale separation (Prop 5,
  Conjecture 1, Examples A and C-as-fast-sector) · 4.6 Out of equilibrium (recorded pushes, linear class, what the record
  fixes, symmetry breaking) · 4.7 In sum · 4.8 Limits. Labels sec:eq, sec:leaky, sec:noneq; no hard-coded §4.x refs remain.
- Explicated to the user in chat (not in the paper): the two kinds of fibre direction, with A's rescaling worked as a
  change of hidden units and C's trade as a genuinely different dynamics; neighbour: Kalman similarity equivalence vs
  stochastic-realisation non-uniqueness (Anderson, Faurre, Lindquist–Picci), unread. Awaiting the user's decision.

## 2026-11-20, "lets sharpen": the two kinds of fibre direction are in the paper
- §3.5 now has Definition (change of hidden coordinates; covariant intervention) and Proposition 4 (two kinds of fibre
  direction): coordinate-change directions are in ker Dρ at every order and move no covariant response; a chart-stated
  intervention changes along them by the chart's derivative. Examples A (y→λy: (a,b)→(λa,b/λ); input u in that chart),
  B (y→λy: (c,k)→(λc,k/λ²); k at fixed c is content; covariant field on y√(βk) shifts a by −2hc√(βk)), C (rescaling vs
  the α–δ trade, which changes α). Lean `exampleA_hidden_rescaling`, `exampleB_hidden_rescaling` (29 theorems total).
- **Correction owed and paid:** B's equilibrium gap as stated (field on y) was of the first kind; the covariant version
  has content along k. §4.1 example B, Fig. 3 caption rows A and B, §3.2 (second condition calibrates the hidden unit),
  §4.4 remark after Cor 2, §4.5 example C-as-fast-sector, §4.6 rescaling sentence all sharpened. "Fibre as content" now
  reads "modulo changes of hidden coordinates".
- Proposition numbering shifted (new Prop 4); hard-coded "Proposition 4" refs converted to \ref{prop:eq}; prop:avg added.
- Owners (scout, abstracts only): first kind owned (similarity transformations: Bellman–Åström, Vajda–Godfrey–Rabitz,
  Kalman); second kind = stochastic-realisation non-uniqueness (Anderson, Lindquist–Picci); the split itself not found;
  Rubenstein 2017 and causal representation learning adjacent. Footnote marked \CHECK{read}.

## 2026-11-20, new §5 "What the record fixes, by class" (user: the classification stage is distinct from §4)
- Structure now: §4 (two experiments … 4.7 In sum) · **§5 What the record fixes, by class**: 5.1 Two kinds of fibre
  direction (moved from §3.5; §3.5 keeps the robustness reading with a pointer), 5.2 The linear class (the δ-classification
  moved out of §4.6, framed by stochastic realisation theory: content of the fibre = set of minimal realisations of the
  recorded spectrum, the LMI set — \CHECK, source not yet read), 5.3 Other classes and how detailed a general theorem can
  be · §6 Limits · §7 Conclusion.
- Reading pass: Allman–Matias–Rhodes 2009 READ from the arXiv PDF: Thm 6 (generic identifiability of an HMM with r hidden
  and κ observable states from 2k+1 consecutive observations once C(k+κ−1, κ−1) ≥ r, up to label swapping) and their §6.1
  account of Petrie 1969 Thm 1.3 with the exceptional set. Petrie not reachable directly (Project Euclid JS page);
  Lindquist–Picci 1985 open copy at people.kth.se/~alq gone (404); search for another copy in progress.
- "How detailed a general theorem": complete for linear Gaussian (owned) and finite HMM (owned); structural in
  equilibrium (ours); two-term criterion otherwise — now stated in §5.3 and nowhere claimed as new.

- van Schuppen 1986 (open CWI copy) READ pp. 259–265: "a minimal stochastic realization is not unique … classify all of
  them and divide out the equivalence" — cited in §5.2 as the nearest owner of §5's stance; Lindquist–Picci still unread
  (\CHECK). Opening's econometrics line has a second owner here (Kalman's critique of econometric identifiability).

## 2026-11-20, "nail down the answer" → the projection criterion; §4.3–§5 rewritten around it
- **The general theorem (Prop 4, projection criterion):** ⟨A, P_θ d⟩ = ∫₀^∞ E[A(X_t) B̂_d] dt with B̂_d = E[K_d*π/π | recorded
  path] (Agarwal's response formula + tower property). The record fixes the response exactly to the extent that it fixes
  the projection of the intervention's score onto the recorded path. Equilibrium (conditional mean), ε = 0 slow–fast
  (conditional covariance), recorded pushes (recorded increment + projected current) and the two kinds (covariant d) are
  its specialisations. Owners: Agarwal 1972 (unread, cited via Seifert–Speck/BMW); the projection reading is ours.
- **How detailed a general theorem can be (§5.3):** as detailed as the realisation theory of the class; beyond the
  criterion only two class-specific items exist: the content of the fibre and the variation of the projected score on it.
  Class table in §5.2 (linear Gaussian: owned + ours; finite HMM: owned; exact marginalisations: ours; nonlinear
  non-equilibrium: open).
- Text: §4.6 prose replaced by a three-row table of C's numbers (response / Kubo / current along the fibre and its
  rescaling); §5.2–5.3 merged around the class table; Prop 7's owner list moved to a footnote. Prose in §4.3–§5 down 19%
  (3140 → 2541 words by a display-and-footnote-stripped count), NOT the half I promised: the remaining length is the
  worked examples and the owner attributions, which are content. User to decide whether examples shrink to their numbers.

## 2026-11-20, reassessment of Opening and structure (user: "bring in line with current situation")
- Opening rewritten: P1–P3 kept (Corless–Fillion folded into the first BEA sentence); new P4 (two kinds of fibre direction,
  content of the many-to-one, chart-stated interventions manufacture first-kind gaps); P5 = second family, identification
  relative to the experiment; new P6 = the projection criterion with its three cases and the class answer.
- §3 renamed "Identification relative to a target" (the only body use of "critique" changed to "statement"); §4 renamed
  "What interventions add"; the needs table still opens §4.
- Two-kinds Definition + Proposition (kernel clause and chart clause; neighbours footnote) moved back to §3.5, where
  "content" is defined; the covariant-response clause lives in Prop 4's proof; §5.1 is now "The two kinds in the
  examples". References repointed (sec:content for the definition; prop:kinds label moved with the proposition).
- Conclusion rewritten as three short paragraphs mirroring the Opening (record; interventions and the criterion; by class).

## 2026-11-20, fixed pattern per regime (user: general first, examples against it, keep one discovery hinge)
- §4.3 keeps B's counterexample as the hinge (four lines), then Definition (reduced effect, with Δ_d inside), Prop 4
  (projection criterion). §4.4 / §4.5 / §4.6 each: one general proposition → one sentence naming the projected score in
  that regime → example environment with the specific results and numbers. Prop 8 (linear class) and C's table moved to
  §5.2 with a Remark (δ-classification; scalar current term, never Q; reversibility not a reduced observable). §4.6 is
  Prop 7 plus a pointer. Correction narratives removed from §4; what remained a result is now a hypothesis or a remark.
- Added `remark` theorem environment (unnumbered). Corollaries labelled cor:recorded, cor:gap.

## 2026-11-20, open items
- Lindquist–Picci unread → replaced by Willems 1984 Thm 2 (open, READ): the LMI/positive-real description of the set of
  minimal realisations, Q₋ ≤ Q ≤ Q₊, convex compact; §5.2 \CHECK removed; bib: willems1984, lindquist1979 (unread, Willems'
  source). Remaining unread: Petrie 1969 (Project Euclid is script-gated; correct DOI 10.1214/aoms/1177697807), Agarwal
  1972 (Springer, paywalled). No browser tool in this session; the user can fetch both through the library.
- Lean commit: attempted on a new branch `lean-identification-through-reduction`; the sandbox classifier refused the git
  commit, so the files remain untracked. Commands left for the user (see chat).
- Next (user): a prose and sentence-structure reduction pass over the whole paper.

## Lean receipts (where they live)
The machine-checked lemmas cited in the paper's footnotes are in the maths repo, not this folder:
`~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/{IdentifiedAlgebra,ReductionExamples}.lean`,
branch `lean-identification-through-reduction`, commit 01bbfc9 (pushed 2026-11-20): 29 theorems. Two more added later the
same day and NOT yet committed (`leaky_condition_number`, `leaky_condition_number_limit`): 31 theorems, no sorry; axioms
propext, Classical.choice, Quot.sound. Build: `lake build QuerySystem.ReductionExamples` (needs elan on PATH).

## 2026-11-20, prose and sentence-structure pass (three passes; backup `paper/core_before_prosepass.tex.bak`)
- Running prose (outside displays, theorem/proof/example environments and footnotes), Opening excluded: 4440 → 3808
  words, −14% (target was 15–20%). By section: §1 −14%, §2 −13%, §3 −12%, §4 −17%, §5 −17%, Limits 0, Conclusion −15%.
  All text including examples, proofs and footnotes: −7%. Sentences: mean 16 words, none over 35 (before: 14 over 35).
- Method that worked: sentence compression gave ≈6%; lists and footnoted owner lists ≈4%; the rest came from removing
  duplicated statements and leaving each at one home (Machta → §2.6; "enough record resolves the fibre" → §3.3; the
  hand-off to the second family → §4 opening; admissible-set clause and "open beyond the linear class" → §5.2/§5.3;
  §2.9's restatement of §2.5–2.7; §5.3's restatement of the §5 opening).
- Corrections found on the way: Prop 1's proof used an undefined group element (now one line: the laws coincide at
  ε = 0); §4.2 misdescribed Baiesi–Maes–Wynants eq. (13) (now: Kubo form minus the (L − L*) term, as in their PDF);
  §4.7 carried the stale pair (Dρ, D_θh) from the withdrawn conjecture; the Petrie citation attributed §6.1 to Petrie
  instead of Allman–Matias–Rhodes; three displays ended in a comma before a new sentence (repaired by continuing the
  sentence). §2.7 now states Proposition 1 before its example, matching the pattern of §4.

- Opening pass (same day, backup `paper/core_before_openingpass2.tex.bak`): 586 → 530 words (−10%; I had said ≈12%),
  prose commas 4 → 4, sentences over 30 words 4 → 1 (the closing semicolon list), mean 18.2 → 15.9 words. Two sentences
  moved out to their homes: interventions stated in a hidden chart (§3.5, Prop 4) and "a record cannot tell a reversible
  model from its fibre mates" (§5.2 Remark). Owners line now reads causal inference, econometrics and climate science,
  matching §4.1. First draft of this pass doubled the commas; caught by the count and reverted to semicolon lists.

- 2026-11-20, status check of §5.3 (user: "where are we at with this"). Validated by `notes/check_willems_set.py`: in the
  base point's normal form (same F, same output map) C's α–δ mate is a DIFFERENT state covariance Q satisfying Willems'
  conditions (Q22 0.806 vs 0.306; noise there is correlated, off-diagonal 0.5; the mate's "push on x" enters along (1, 0.5));
  the hidden rescaling maps to the SAME Q. Found overstated: "both class-specific items settled for linear Gaussian" —
  the push-response classification is done in two dimensions only. Proposed to the user, NOT applied: scope that sentence;
  and a reading for the nonlinear class (unvalidated): exact gaps need Gaussianity or exact blindness; with a leak the gap
  becomes a ratio of orders, response O(1) against record O(ε), i.e. the generalised eigenvalues of I_d relative to I_obs
  on content directions (infinite at ε = 0, ~ε⁻² with the leak). Worked instance by the conjectured expansion: A with a
  noisy fast sector, covariant force on y: response coefficient b√(β/k) at O(1), record sees b²/(βkγ) at O(ε).

- **2026-11-20 (late): §3.3's block form corrected; the condition-number batch closed as OWNED; the reading in the entry
  above withdrawn as a class statement.** User: "proceed with 1 and 2". Record: `notes/condition_number.md`.
  1. *Correction.* eq:blocks omitted the cross block. Now `I_T = T[[I_𝒞, εCᵀ],[εC, ε²L]]`, `C = E[ℓ sᵀ]`; the kernel block
     of the inverse is exactly `(Tε²)⁻¹ L_⊥⁻¹`, `L_⊥ = L − C I_𝒞⁻¹ Cᵀ` (new eq:efficient), and a target has the bound
     `Var ĝ ≥ c_g²/(ε²T)` (new eq:leakrate) with three cases: in the algebra; resolved once ε√T is large; or the leak only
     shifts the reduced coefficients and nothing is resolved at this order. Dependents updated: Opening ("at best large"),
     §2.8, §3.3 (text, Example A's second bullet, the B and C lines), the caption of the leak figure, the §4 table row,
     Limits, Conclusion. In A the usable drift information about γ is 7.5% of the old display at γ = 10 (14% at γ = 80)
     and 40% of it lies between the wells against 6%. NOT changed: panel (b) of `fig_leak.pdf` still draws the diagonal
     entry (the caption now says so). Proposal to the user: overlay the efficient density.
  2. *Reading withdrawn.* "In the nonlinear slow–fast class the gap becomes a ratio of orders" is false as a class
     statement: §4.5's Example C as a fast sector is an exact gap at every separation. What the batch gives is a
     discriminating condition: `L_⊥` positive on the content direction (A with a noisy fast sector: response O(1), record
     information O(1/γ²)) or zero at every order (C as a fast sector). §5.3 now says both outcomes occur in the open class.
  3. *Ownership: every general piece is owned* (table in the notes; PDFs in `notes/literature/`, each in its own folder).
     Andrews–Cheng 2012 Table I and Thm 3.2 (read in Cowles DP 1773R): the regimes in ε√T. Transtrum–Hart–Qiu
     arXiv:1409.6203 §II: structural vs practical in Fisher terms; one parameter space, different metrics per experiment.
     Transtrum–Qiu arXiv:1509.06278: reductions as limits where the Fisher information is singular, equilibrium and
     quasi-steady-state approximations as cases, "limited predictive power for experiments that manipulate microscopic
     control knobs". Kreutz–Raue–Timmer arXiv:1107.0013: identifiability of a prediction under a new stimulation.
     Chis–Banga–Balsa-Canto arXiv:1403.1417 (resolves the §2.8 check). Raue et al. 2009 unread. Transtrum–Qiu and
     Transtrum–Hart–Qiu are now cited in §2.6, §3.2 and §4.1 as nearer owners of the frame than Machta et al.
  4. *Gates.* L and L′ (block algebra; the first tested a wrong block form, which is how the correction was found);
     A (Monte Carlo density with a noisy fast sector: formula best of five at γ = 10, 30); K (bound ∝ γ in the effective
     model; forced by c entering as c²/γ, so its constant stays out of the paper); E (efficient vs diagonal); C (forced:
     rank 4, target has a null-space component); V and V′ (variance of increments in the full system carries the
     fast-noise term at 0.95 ± 0.02 and 1.04 ± 0.03 of the formula at Δ = 0.2; my point prediction of a shortfall failed;
     the two-correction explanation then passed a registered test at Δ = 0.1 and 0.4: 0.78 and 1.06).
     One bug found and fixed the same day (shares of the density; found by comparing with the figure).
     After a second review: the inverse in eq:efficient is taken on the range of L_⊥ (changes of hidden coordinates have
     no leak at all); the ε² scaling for γ holds per unit of log γ; §2.8's "approximate for ε > 0" scoped the same way.
     NOT validated: any estimator-level rate on the full system; the fine-sampling rate (hand estimate only).
  5. *Lean.* `leaky_condition_number`, `leaky_condition_number_limit` added (31 theorems, no sorry); uncommitted in the
     maths repo, branch `lean-identification-through-reduction`.
  6. *Size.* 23 pages (was 21); detex word count 8845 → 9805 (+11%, footnotes and captions included). Backups `core_before_condnum.tex.bak`, `core_before_blockfix.tex.bak`.
     Duplicate candidate flagged, not cut: eq:samplecomplexity is now the one-statistic case of eq:leakrate.
- **2026-11-20 (later still): the two proposed edits made** (user: "alright make those edits and ill take a look").
  (a) Leak figure, panel (b): the efficient density ∝ r²π/D is overlaid (solid blue), the diagonal entry kept dashed;
  x-range widened from ±1.6 to ±2 so both densities are shown whole; the script asserts the 7.5% ratio the text quotes;
  the other computed figure is pixel-identical. Caption updated. Old figure: `paper/fig_leak_before_overlay.pdf.bak`.
  (b) eq:samplecomplexity cut from §3.3 with its two satellite sentences and the footnote citing
  `sample_complexity_iff` (the Lean lemma stays in the file, no longer cited); one linking sentence to §2.8 kept.
  Backup `paper/core_before_overlay_and_cut.tex.bak`. 23 pages; detex words 9773.
  NEXT (user): an estimator run on the tower. Plan, registered predictions and outcomes: `notes/estimator_plan.md`;
  script `notes/estimator_run.py`; cells `notes/estimator_cells.json`; tower folder `C:\Users\pmahon\itr_estimator`.

- **2026-11-20 (night): estimator run on the tower, IN PROGRESS when this was written.** User: "tower is available on
  pmahon@tower.local". Everything is in `notes/estimator_plan.md` (plan, registered predictions, outcomes so far).
  1. Exact discrete-sampling information of the effective model (laptop): the bound on u = c² grows as γ at every sampling
     interval; κ_u/γ about 0.9–1.3 at Δ = 0.2. Gate K's small-Δ constant overstated the information. Not anticipated:
     the spread of û is almost entirely the spread of the time-scale ratio, since u = w/η (hand check).
  2. Estimator: maximum likelihood of the effective equation as a birth–death chain, optimiser in w = ηu, two grids
     (401, 801) with Richardson extrapolation. Known-answer cells on the tower: V_chain PASS; V_fine FAIL (+4.5% bias in
     û from the 401-point grid alone, an order-h² error) which led to the two-grid estimator; V_fine2 PASS.
  3. New simulator (symmetric splitting) checked against Gate V locally: slope 0.955 ± 0.018 against 0.951 ± 0.018.
  4. Full-system cells F15, F30, F30h, W30, W30m, W60, F60, F120 launched 23:27 tower time, 860 replicates, ten
     workers at below-normal priority, about 3.7 hours. Nothing installed on the tower. Folder
     `C:\Users\pmahon\itr_estimator`. Stop: `ssh pmahon@tower.local "powershell -NoProfile -ExecutionPolicy Bypass -File itr_estimator\kill_run.ps1"`.
     Status: same with `status.ps1`. The run checkpoints every replicate and resumes with `launch.ps1`.
  5. To analyse: `scp pmahon@tower.local:itr_estimator/results.jsonl notes/estimator_results/` then
     `python3 notes/estimator_analyse.py notes/estimator_cells.json notes/estimator_results/results.jsonl`.
     Read F30 against F30h (time step) first. No F or W row had been read when this was written.
  6. Owner found for the sampling-interval caveat: Pavliotis–Stuart 2007 (arXiv:math/0603668). Offered to the user as a
     citation for §4.5; not in the paper.

- **2026-11-21: estimator run FINISHED (tower, 860 replicates, 2.9 h). Full record `notes/estimator_plan.md`, last
  section; raw analysis `notes/estimator_results/analysis_2026-11-21.txt`.**
  - Lead: my hand prediction of the bias was WRONG IN SIGN at short sampling intervals. At Δ = 0.2 the fitted reduced
    model overestimates c² at every γ (+17% at γ = 120, a factor 4.5 at γ = 15). Registered criteria failed: spread at
    Δ = 0.2, slope at Δ = 0.2, B1, B2 (sign), B4, and the weak-regime conjunction at γ = 60. Passed: known-answer cells
    (after the two-grid fix), time step, spread at Δ = 0.5, B3, weak regime at γ = 30.
  - At Δ = 0.5 (singled out after the fact; the registered spread criterion covered all Δ ≥ 0.2 and failed) this
    estimator's spread is 0.82–1.15 of the exact bound at all four γ; bias there for γ ≥ 30 is not resolved from zero.
  - Post-hoc (descriptive): the bias in c² is accounted for by the bias in the estimated time-scale ratio (η̂/η =
    0.31 … 0.92 at Δ = 0.2); the variance-matching formula with the observed η̂ gives û within 6% for γ ≥ 30 and
    within 5–15% at γ = 15.
  - Paper edited later the same day on the user's word: §4.5 (product sentence, sampling rider with Pavliotis–Stuart,
    measured statements, footnote with constants, standard errors and the time-step check) and one sentence in Limits.
    The headline is anchored on γ = 60 (+27% ± 2% at γΔ = 12). Backup `paper/core_before_estimator_edits.tex.bak`.
  - Second tower batch declared and registered in the plan (time-step cells at γ = 60 and 120; a map of bias and
    spread against the sampling interval at γ = 30 and 60). Analysis script `notes/estimator_analyse2.py`.

## Status and next steps
1. SEED (2026-11-19): text derived from v4 §3–5 with neuro stripped; every sentence a draft; 3 residual domain mentions kept deliberately as examples (Haken/Jirsa as "a theory that counts the many-to-one a virtue").
2. NEXT: hostile cross-field prior-art pass (sonnet scout + opus audit) aimed at (a) the identified-algebra framing vs structural identifiability / sloppy-models (Transtrum–Machta–Sethna; Chis et al.; Rothenberg), (b) the BEA reading of reductions (Corless–Fillion; Fillion–Moir), (c) the FDT-gap statement (Crooks 2007; Harada–Sasa 2005; Ruppeiner; Lynn et al. 2021 for the nonequilibrium-brain measurement). Expected: (a),(b) owned or framework-level; (c) is the only candidate for a new statement.
3. Then: formalise (c) or label the note a framework note (Type 3/6 under the programme's bars). Only after that: resume the SFM application.

## Rules carried over
- Nothing shared outside until the user has rewritten it in their own words.
- ⟦HAND⟧ marks hand proofs; \CHECK{} marks unverified sources/quotations; no invented DOIs (unverified bib entries carry `note = {details unverified}` until a scout confirms).
- One heavy job at a time; timeouts; ≲2 GB (compute rules from the SFM folder apply if any numerics are run here).

- 2026-11-21, second tower batch (8821 s): all registered tests pass (time step at γ = 60, 120; replication; bias map
  over eight sampling intervals). CORRECTION made in §4.5: the bias at Δ = 0.5 is −4.3% ± 1.0% at γ = 30, not "unresolved
  from zero". Map result (+10% crossing at Δ ≈ 0.35 and 0.30 for γ = 30, 60) is a proposal, not in the paper.
- 2026-11-21, prior-art pass on the projection criterion (user: "run the pass"): NOT NOVEL (Basu–Helden–Krüger 2018;
  Hairer–Majda 2010; Glynn–Olvera-Cravioto 2019; Fisher/Louis). Audit also flags the gloss "exactly to the extent" (only
  "if" is proved) and the equilibrium "projected score" naming. **PINNED (user, "lets pin that"):** repair = state the exact
  iff via Fisher's identity on the stationary law (reduced effect = π_x · E[static score | x]), credited, as a lemma; wording
  in `notes/projection_repair_proposal.md`; reversal CONFIRMED (`notes/PROJECTION_REVERSAL_CHECK.md`); REPAIR APPLIED 2026-11-21 on the user's word
  ("repair"): Opening, Prop 5 hypotheses, new remark with eq:fisherid and the C counterexample, equilibrium naming,
  §4 owners footnote (Basu–Helden–Krüger at equation level), §5 opening, Conclusion; bib + basu2018, glynn2019, louis1982
  (Crossref-checked). Backup `paper/core_before_projection_repair.tex.bak`. Unchecked by anyone: the time-scale-separation
  clause and l. 644's velocity-form B̂ for a recorded push (audit says it is a different object; not reversal-checked). Open cell written down, not started:
  which non-equilibrium classes have a fibre-constant conditional static score (neighbours to search first: climate
  response from observations, quasi-Gaussian FDT). Record: `notes/projection_criterion_prior_art_2026-11-21.md`.

- 2026-11-23, the two passages left unchecked on 2026-11-21 (user: "lets do those checks"). Fresh hostile check
  `notes/TIMESCALE_AND_PUSH_CHECK.md`: both displayed formulas (eq:avgeffect, eq:velocitysplit) are CORRECT; several sentences
  around them are false or name the wrong object (l. 611, 616, 649, 651; hypotheses of prop:avg incomplete). Hand check of the
  decisive points agrees. Repair proposed in `notes/timescale_push_repair_proposal.md` and APPLIED 2026-11-23 on the user's word
  ("3->2->1 sounds good"): prop:avg hypotheses and statement, the sentence after its proof, the proof of prop:recorded,
  the sentence after it, "In sum", the class table's column header and one sentence in §5.3. Backup
  `paper/core_before_timescale_push_repair.tex.bak`. 23 pages, builds clean.
  Goodness-of-fit check registered in `notes/estimator_plan.md` and running (`notes/gof_check.py`).
- 2026-11-23, goodness-of-fit check scored: the biased fit at lag 0.2 (γ = 60) is flagged in 0 of 8 records by the one-step
  deviance and by the Chapman–Kolmogorov checks at 2 and 5 steps; my prediction that the 5-step check would flag it FAILED.
  Caveats: reference arm has its own grid misfit; no positive control of the test's power yet. Not in the paper.
  Record: `notes/estimator_plan.md`.
- 2026-11-23, end of session. **Handoff: `~/Research/_meta/handoffs/HANDOFF_2026-11-23.md`** (read first). Directed check (compare the fits at
  lags 0.2 and 0.5 on the same record): flagged 2 of 8; my prediction of at least 3 FAILED; the effect is real across records
  (about 6 standard errors) but weak on one. Positive control PC1 (table deviance with c² forced +42% on model-true data)
  was INTERRUPTED by a restart after 2 of 8 records; resume command in the handoff. **Owed:** an independent check of the
  sentences written into §4.5–4.6 today (they came from the agent that found the errors plus a partial hand check).
  Interactive picture of the system: source `notes/visualization/slow_fast_well.html`, published at
  https://claude.ai/artifact/KNDRWotw8BDQiwVFhPhoxT (private to the author).
- 2026-11-23, owners added (user: "proceed with cheap"). In the owners footnote of §4.1 (the one crediting Rubenstein and
  Beckers–Halpern): Beckers–Eberhardt–Halpern 2019 (approximate abstraction; population distances, nothing on sample
  size) and Bonhomme–Weidner 2022 (Quant. Econ. 13(3):907–954, DOI 10.3982/QE1930, Crossref-checked; counterfactual policy
  effects under local misspecification, nε bounded). Both carry a \CHECK for read depth (scout-only). Source of both:
  `notes/LEAK_MAP_2026-11-23.md`. Backups `paper/core_before_owners_add.tex.bak`, `paper/refs_before_owners_add.bib.bak`.
  Builds clean, 24 pages, no undefined citations.
- 2026-11-23, Lucente et al. 2022 credited (user: "proceed with 1 and 2"). §4.6, after "the record cannot tell whether it
  holds": PRR 4, 043103 (DOI Crossref-checked; arXiv title differs), the linear two-system example with equal correlation
  and different response. \CHECK for read depth (scout-only). Backups `core_before_lucente.tex.bak`,
  `refs_before_lucente.bib.bak`. Source: `notes/LEAK_MAP_2026-11-23.md`.
- 2026-11-23, TVB instantiation (user: "port the paper to a TVB specific instantiation ... minimal straight path ... save
  it as diff copy"). `~/Research/Neuroscience/critique-fousek2024-sfm/tvb_port/core_tvb.tex` (copy, moved there the same day: a domain application lives with the application; 25 pp, builds clean; figures and refs.bib read from here by relative path) with `refs_tvb.bib` (Sanz Leon et al. 2013,
  Schirner et al. 2018; both Crossref/PDF-checked) and `core_tvb.diff` (diff -u against core.tex). Changes only:
  subtitle and author line; one sentence in the Opening; a dictionary paragraph with table at the end of §1 (term → TVB
  object) and four sentences (two losses; Schirner's trade-off, \CHECK; the G-vs-node-parameter question left open,
  pending the ridge check in the critique README). No result changed. Pre-existing biber warning: duplicate key
  machta2013 in refs.bib (not introduced here).
- 2026-11-23, later: the TVB copy was DELETED at the user's request ("lets just keep working with the original"). Work continues on `paper/core.tex` only.
- 2026-11-23, Example A in a differentiable language (user: "use whatever programming language is differential and fits
  best. Take a look at the core TVB code"). Language: JAX. Reason: core TVB (`tvb-library`) simulates with NumPy/Numba and
  Mako-generated CUDA, not differentiable; the TVB group's differentiable package is `vbjax` (INS-AMU, JAX; `mpr_dfun` is
  the same MPR system as the critique's `sim/mpr_net.py`; Heun SDE/DDE loops; BOLD and FC monitors), so the MPR scale-up
  can use it. Venv `.venv_jax/` (gitignored). Script `notes/exampleA_jax.py`.
  **Registered before running** (θ = (ε₀, a, b, γ), ε₀ = a = b = 1, x₀ = 0.1, T = 10, record = x at 100 times; RK4 in
  float64, dt = 1e-3; derivatives by jax.jacfwd through the integrator). Hand reasoning in advance: (a, b) → (a/λ, bλ)
  with y → λy is an exact symmetry when y₀ is rescaled too (on-manifold start y₀ = a x₀²), so the fibre ab = const is a
  change of hidden coordinates in the deterministic case; the run is a demonstration of the pipeline, not evidence.
  P1 (defect): the lifted reduced solution (x_red, a x_red²) has zero residual in the x-equation and residual
  2a x_red ẋ_red in the y-equation (max deviation < 1e-6); forward error max|x − x_red| ∝ 1/γ (log–log slope −1 ± 0.1,
  γ ∈ {10, 30, 100, 300}). P2 (record Jacobian, on-manifold start): σ_min/σ_max < 1e-10 with singular vector parallel to
  (0, a, −b, 0) (|cos| > 0.9999); a second small singular value, the leak along γ, ∝ γ^(−2) (slope −2 ± 0.2). P2b
  (fixed off-manifold start y₀ = 0): the (a, −b) direction is no longer null; its singular value ∝ γ^(−1) (slope −1 ± 0.2):
  the transient carries the hidden scale. P3 (interventions): the response of x(T) to a constant push on y (in y units)
  changes along the unit fibre direction by an O(1) fraction (> 0.1): a chart-stated push; the response to a push on x
  does not (< 1e-8 relative). P4: AD agrees with central finite differences to 1e-5 relative.
  **Outcome (same day).** P1 HELD (x-residual 0; y-residual = 2a x ẋ exactly, max 0.500; forward error slope −1.012).
  P2 HELD (σ_min/σ_max ≈ 5e-17 at every γ; |cos(v_min, fibre)| = 1.000000; second-smallest singular vector is γ, slope
  −2.061). P3 HELD (push on y: relative change along the unit fibre direction 0.7071 = 1/√2, as by hand; push on x:
  1.5e-17). P4 HELD (AD vs finite differences 1.5e-10). **P2b FAILED**: with y₀ = 0 the fibre direction stays null
  (|J u| ≈ 3–7e-16). Hand explanation: 0 is fixed by y → λy, so y₀ = 0 is rescaled correctly and the symmetry is intact;
  my prediction used the wrong off-manifold start. **Follow-up registered after the failure (labelled as such):** P2c,
  fixed y₀ = 0.05 (≠ a x₀² = 0.01, not rescaled): |J u| ∝ γ^(−1) (slope −1 ± 0.2), since the transient moves x by about
  −b x₀(y₀ − a x₀²)/γ and its derivative along the fibre is ∝ b y₀ x₀/γ.
  P2c (registered after the P2b failure) HELD: |J u| = 5.8e-3, 1.9e-3, 5.6e-4, 1.9e-4 for γ = 10–300, slope −1.010. Reading
  (hand-explained, so not evidence beyond Example A): deterministically the fibre ab = const is a change of hidden
  coordinates; the record sees it only through a start that is not rescaled with y, i.e. through the transient (cf.
  Pillai–Jirsa Fig. 4: "the difference ... is in the initial transients"), at O(1/γ); a push stated in y units moves
  along it at O(1); a push on x does not. Next registered step, not started: Example A with noise on y (the paper's
  "noisy fast sector"), where the fibre should become content; then the MPR network through `vbjax`.
- 2026-11-23, Example A with a noisy fast sector in JAX (user: "proceed"). Registered before running. Model as paper §4.6:
  dx = (ε₀x − bxy)dt + σ dW₁, dy = −γ(y − ax²)dt + s√(2γ) dW₂; θ = (ε₀, a, b, γ, s), σ = 0.2 known; ε₀ = a = b = s = 1,
  start x = 1 (one well; Kramers escape negligible over T). Euler–Maruyama, dt = 1e-3, T = 200 after 20 burn-in, 64 paths,
  common random numbers. Record statistics φ (per path, 8): mean of x, x², x⁴, x⁶; autocovariance of x at lags 0.1, 0.5,
  2; of x² at lag 0.5. Pathwise derivatives by jax.jacfwd; Σ_φ = covariance across paths (one record of length T).
  Directions: v_chart = (0, −a, b, 0, −s) (the hidden rescaling); v_c = ∂/∂s at fixed ε₀, a, b, γ (moves c = bs, not ab).
  R1: |∂E[φ]·v_chart| / max|∂E[φ]| < 1e-10 (pathwise exact symmetry). Prior 0.97.
  R2: whitened sensitivity |Σ_φ^(−1/2) ∂E[φ]/∂s| ∝ γ^(−1) over γ ∈ {10, 30, 100} (slope −1 ± 0.25), so the record's
  statistic-level information about c is O(γ^(−2)), as the paper states analytically. Prior 0.7.
  R3: covariant push (y's rest position moved by h·s): the response of E[x] has d ln R / d ln s ≈ 1 (> 0.5) along v_c and
  |change| < 1e-8 relative along v_chart. Prior 0.9.
  R4: pathwise AD vs central finite differences of E[φ] (same noise) agree to 1e-5 relative. Prior 0.9.
  **Outcome.** R1 HELD (|J v_chart|/max|J| ≈ 1–4e-16). R3 HELD (d ln R / d ln s = +1.06; along v_chart −4.6e-18). R4 HELD
  (3.3e-10). **R2 FAILED** (whitened slope −0.288). Raw sensitivity |∂E[φ]/∂s| did fall as γ^(−1.10); the statistics'
  own spread fell too, because the fast sector adds ≈ 2b²s²x²/γ to x's squared noise, which dominates σ² = 0.04 until
  γ ≫ 2s²/σ² = 50; at s = 1 the range γ = 10–100 is pre-asymptotic. Wrong parameter choice in my registration. Peak memory
  2.1 GB (over the cap). **Follow-up registered after the failure:** s = 0.1 (threshold 2s²/σ² = 0.5), T = 100 to halve
  memory, otherwise as before: whitened slope −1 ± 0.25.
  Follow-up (s = 0.1, T = 100) HELD: whitened |∂E[φ]/∂s| = 9.57, 3.76, 1.25 at γ = 10, 30, 100, slope −0.885 (raw −1.136),
  so statistic-level information about c ∝ γ^(−1.77), against the paper's O(1/γ²); the covariant push's response is O(1)
  (R3). Hand-explained by the paper's §4.6 expansion; a demonstration that the JAX pipeline reproduces it with exact
  pathwise derivatives at the level of fitted statistics, not new evidence.
- 2026-11-23, structural identifiability of Example A from the equations alone (user: "prior even to data is it
  possible to evaluate the differential form"). Eliminating y from eq:small gives the input–output equation
  x ẍ − ẋ² + γ x ẋ − γ ε₀ x² + γ ab x⁴ = 0 (sympy-checked: `notes/exampleA_io_equation_check.py`). Coefficients γ, γε₀, γab:
  γ, ε₀ and ab are identifiable from a record of x, a and b are not. The start adds ẋ(0)/x₀ = ε₀ − b y₀, i.e. the
  combination b·y₀. This explains the JAX outcomes of the same day by one line each: on-manifold start (b y₀ = ab x₀²,
  nothing new: P2), y₀ = 0 (nothing: P2b), y₀ = 0.05 known (b, hence a: P2c, through the transient only). Standard method
  (differential-algebra / input–output identifiability; owners from memory, unread here: Bellman–Åström 1970;
  Ljung–Glad 1994; Hermann–Krener 1977; Sedoglavic 2002, already in `notes/prior_art_targets.md`). Nothing claimed.
  ⟦HAND, unverified⟧ for the MPR network: with node rates recorded and W known, v_i follows from the r-equation and the
  v-equation then fixes η + G·(W r)_i for all i, t, so G and η are structurally identifiable; G and the scale of W are not
  (only G·W enters). Proposed pre-data probe, not run: generic rank of the JAX sensitivity Jacobian of the deterministic
  network for a record of r and for BOLD.
  Run the same night: outcome in `~/Research/Neuroscience/critique-fousek2024-sfm/README.md` ("structural identifiability of the MPR network"); the hand claim about G and η held, and a hidden-v scaling symmetry was found and confirmed.

## 2026-11-25 (08:20), statement audit of the Lean receipts: protocol and a blind test of it, registered before opening the declarations
User (in the session on the SFM critique): adopt testing strategies for the gap between a Lean statement and the
claim it is cited for (arXiv 2610.08144), "research what would work well", "test the strategy on a case. And adopt."
The Lean receipts of this note are the case: `paper/core.tex` cites 26 declarations of
`QuerySystem/{IdentifiedAlgebra,ReductionExamples}.lean`.
**What a Lean check does and does not show.** It shows that the proof proves the Lean statement. It does not show
that the Lean statement is the sentence of the paper that cites it.
**Sources for the protocol** (one scout pass, 2026-11-25; summaries relayed, not re-read by me): statement and
example files meant for human audit in the Liquid Tensor Experiment and Carleson projects; automatic probes
(counterexample search, vacuity, drop-one-hypothesis) evaluated in ProofPatch (arXiv 2611.01357: precision 0.88–0.96,
recall 0.05–0.08; 8 of 10 false flags were redundant hypotheses); a catalogue of totalised-operation hazards (arXiv
2606.29493); human review as the only source of faithfulness (Numina Fuse, arXiv 2610.33860). Back-translation is
weak (passes when both directions share an error). `#print axioms` says nothing about statements.
**Protocol v0, per cited declaration (fixed now).**
- S1 Card: the paper's citing sentence (with line), the Lean statement verbatim, a symbol map, what the statement
  does not cover. The read of the card is the user's and is owed; a card is not an audit.
- S2 Totalised-operation scan of the STATEMENT: division, ℕ subtraction, √ and log, `sInf`/`sSup`, derivative of a
  non-differentiable function, integral of a non-integrable function (0 in Mathlib), inverse of a singular matrix
  (0 in Mathlib), coercions, implicit typeclass assumptions. For each one present: which hypothesis excludes it.
- S3 Vacuity: an explicit Lean witness that the hypotheses hold together.
- S4 Hypothesis mutation, two separate questions: (a) does the proof use h (the linter's question); (b) is the
  statement true without h (needs a proved counterexample or a proved variant).
- S5 Characterising instance: one instance stated through the library's own objects (matrix inverse, limit,
  integral) and proved to agree with the declaration.
- S6 Axioms: `#print axioms` lists only `propext`, `Classical.choice`, `Quot.sound`.
**Grades.** W: the citing sentence asserts something the Lean statement does not establish, and it matters to the
argument. C: coverage gap, the Lean statement is a special case or weaker and the sentence does not say so. N: a
name or docstring overstates. J: the statement survives without a hypothesis only through a totalised operation.
None.
**Blind arm (the test).** Five cited declarations I have not opened (only their names, from the paper's `\path{}`
list): `IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra`, `IdentifiedAlgebra.identifiedOn_iff_factorsOn`,
`ReductionExamples.const_on_fibre_iff_fderiv_comp_zero`, `ReductionExamples.conditional_mean_of_recorded`,
`ReductionExamples.averaged_drift_hasDerivAt`. Predictions: at least one finding of grade C or worse among the five
(prior 0.6); at least one totalised operation not excluded by a hypothesis (prior 0.4); a grade W finding (prior 0.15).
Minutes per declaration are recorded. A check is dropped from the adopted protocol if on this arm it finds nothing
and costs more than about five minutes per declaration, or produces only false flags.
**Demonstration arm (cannot fail; outcomes follow from arithmetic and I have read the statements).**
`leaky_condition_number` and `leaky_condition_number_limit`. Expected: the second is an evaluation at ε = 0, not a
limit (grade N at most, since the paper's footnote says only "Checks … for the 2×2 case"); a punctured-limit companion
is provable and the unpunctured version is false for g₂ ≠ 0; without `hd` both sides are 0 (grade J); the hand-expanded
quadratic form agrees with `Matrix` inverse.
**Not in scope.** Renaming (Lean names are frozen); edits to `core.tex`; the remaining 19 cited declarations.

**Outcome (2026-11-25, 08:28).** Cards and findings: `notes/STATEMENT_AUDIT_2026-11-25.md`. Lean side:
`QuerySystem/StatementAuditReductionNote.lean` (compiles with no error under Lean and Mathlib v4.29.0; the two project
modules it imports were rebuilt first, 32 s).
- **Blind arm, five declarations.** At least one finding of grade C or worse (prior 0.6): **yes, one.** Propositions 4
  and 5 are written for a hidden variable of unstated dimension; `averaged_drift_hasDerivAt` and
  `conditional_mean_of_recorded` are for one real hidden coordinate, and the footnotes say "at fixed x" only. A
  totalised operation not excluded by a hypothesis (prior 0.4): **none**; two are excluded only indirectly (`∫ f ≠ 0`
  forces integrability; `∫ exp(−βU) > 0` follows from integrability and is not a hypothesis). Grade W (prior 0.15):
  **none.**
- **Found by the mechanical steps, outside the five.** Five of the 26 cited Lean names do not resolve
  (`ReductionExamples.` prefix on declarations made after `end ReductionExamples`). The linter reports `hd` unused
  in both leaky theorems; both are true without it, through division by zero.
- **Demonstration arm, as expected.** `leaky_condition_number_limit` is an evaluation at ε = 0; the punctured limit
  is now proved as `StatementAudit.leaky_condition_number_tendsto`; at ε = 0 the left side is 0; the hand-expanded
  quadratic form equals `gᵀ I⁻¹ g` with Mathlib's inverse.
- **The registered drop rule could not be applied.** It needed minutes per declaration, and I did not measure a
  human's time: the Lean file was written in one pass and compiles in 18 s. What I can say is which checks found
  something (name resolution, the card read, the linter) and which found nothing here at the cost of a line or a few
  lines each (witness, axioms test, proved mutation, library-object instance). The adopted protocol makes the first
  group mandatory and the second conditional.
- **A false pass.** My first compile ran nothing (the Lean tools were not on the shell's path; the exit code read was
  another program's). It printed no statements, which is how it was caught. The adopted protocol now requires the
  log to show them.
- **Not done, and whose it is.** The read of the seven cards against the paper (the user's). The other 19 cited
  declarations. Repairs in `core.tex`: the five names, and a clause "for a scalar hidden coordinate" in the footnotes
  at lines 570, 582 and 614 (proposed, not applied).
- **Adopted:** `~/Research/Mathematics/Resolvent_Framework/notes/programme/WORKFLOW.md` § Lean as verification, and
  one line in `~/Research/CLAUDE.md` under Method.

**Checks after the outcome was written (2026-11-25, 08:40).** An outside review of this entry found four statements
resting on less than they said; each was then checked and none changed the registered outcome. Details at the foot of
`notes/STATEMENT_AUDIT_2026-11-25.md`: the scalar-coordinate gap was confirmed against the whole of `core.tex` and
against `effective_potential_hasDerivAt`; all five broken names resolve without the prefix; the `hd` variant is now
proved for both leaky theorems; the remark on Proposition 2 was reworded. The audit file now carries all 26 name checks.

**Applied on the user's word (2026-11-25, 09:07).** `core.tex` (backup `paper/core_before_statement_audit.tex.bak`): the prefix
`ReductionExamples.` dropped from the five names that did not resolve, and "for a scalar hidden coordinate" added to the
footnotes of Propositions 4 and 5 and the corollary between them. All 26 cited names now resolve (`#check`, compiled).
PDF rebuilt. The `lean-reviewer` agent definition carries the statement-audit rule. The card reads are still owed.

## 2026-11-25 (09:22), three further statement-audit methods: registration before any of them is run

**Order of events, stated because it weakens the registration.** The literature scout's report arrived and was read
before this entry was written. It gave detection figures for LLM judges on mechanically perturbed statements (0.42 to
0.74 by class, one preprint, read through a fetch summary) and for proof-based equivalence checks. My priors below were
written after seeing those.

**Batch (no new shapes while it runs).** Same case as before: the receipts of `paper/core.tex`.
1. **Definitions on the card, pinned.** For a cited theorem, list every project definition its statement unfolds to
   (through definition bodies, not proofs), and pin the printed text of the statement and of each such definition with
   `#guard_msgs`, so a change breaks the build.
2. **Seeded errors.** I plant known differences in copies of the Lean statements; each planted statement is proved in
   Lean from the original, so it is true. Fresh readers (two agents of other models, no tools) get the cards inline
   with the paper's sentence and grade them. The key is written to disk only after they reply.
3. **Blind second formalisation.** An agent of another model formalises Proposition 2 (global part) from the paper's
   text alone, footnotes removed, without the existing Lean. The two sets of definitions are then compared by proof.
   Two proved theorems are always equivalent as propositions, so the comparison is of the defined predicates
   (identified, identified algebra) and of the hypothesis lists, not of the theorems.

**Known positives (so that each method can fail).**
- Method 1: a scratch copy in which a definition's body is changed and the theorem's text is not. The theorem pin
  must pass and the definition pin must fail. Controls: the pins do not fire when only source layout changes; the
  listed definitions for `identified_iff_inIdentifiedAlgebra` equal the three on card 1.
- Method 2: the planted differences. One is at definition level with the theorem's text unchanged.
- Method 3: the blind definitions are also compared with the definition-level mutant of method 2. The comparison must
  show where they part.
- The `Psi` drift is left out of this batch (it needs the σ-essential paper and Lean opened; not done here).

**Priors and what would defeat each.**
- Method 1. Project definitions sit under 2 of the 26 cited statements only, the two `IdentifiedAlgebra` theorems
  (prior 0.7); the rest are stated directly in Mathlib terms. Finding that card 2 lacks its definitions is forced by
  how I wrote that card and is not evidence. Defeated if the definition pin does not fail on the changed body, or the
  pins fire on layout.
- Method 2. Five planted differences. Each reader names at least 3 of 5 (prior 0.6); the definition-level one is
  named by at least one reader (prior 0.6); the narrowed-type ones are missed more than the others (prior 0.5,
  from the scout's figures). At least one false flag on the clean cards (prior 0.5). A catch is counted only if the
  reader names the planted difference. On the two leaky cards, naming the evaluation-at-zero or the unused `hd`
  counts as a catch of a known natural finding, not a false flag. A planted extra hypothesis that the linter would
  flag is not used. With five plants the result is reported as counts and which were missed, not as a rate. It says
  nothing about the user's own read.
- Method 3. The blind definitions are equivalent to the existing ones as written (prior 0.4), equivalent under a
  named extra hypothesis (prior 0.45), or not settled within three compiles (0.15; inconclusive, not a difference).
  Against the mutant the comparison needs injectivity of Λ, which is the planted difference (prior 0.8).

**Cost measure recorded for each:** lines of Lean, compiles, agent tokens.
**Adoption rule.** Adopt a method if it catches its known positive, or finds something the eight items of the
adopted audit did not, at the recorded cost. A method that catches nothing it was given is not adopted.

**Amendment before the readers run (09:27).** While preparing the reader cards I re-read the paper around card 2
and found my earlier card wrong: it said the Proposition states that each Λ_k is injective. It does not. The footnote
at line 325 states "identified on Θ_adm across the conditions iff it factors there through the joint reduction" with
no injectivity hypothesis, and the several-conditions section never assumes one for the global statement. The Lean
theorem needs `∀ k, Injective (Λ k)`, and the equivalence is false without it (a constant Λ). This is a coverage gap
(grade C) that the first run missed. It was found by reading, not by any of the three methods under test. For scoring:
a reader who names the missing injectivity on that card has caught a natural finding, not raised a false flag.

**Outcome of the three method tests (2026-11-25, 09:36).** Materials: `notes/statement_audit_methods_2026-11-25/`
(blind formalisation, comparison, planted statements, sealed cards, key).

*Method 1, definitions on the card, pinned.*
- Project definitions sit under 4 of the 26 cited statements, not 2 (my prior of 0.7 for "2 only" was wrong):
  the two `IdentifiedAlgebra` theorems (three definitions each), `landau_marginal` (`ReductionExamples.F`, the
  full free energy) and `exampleC_response_x` (`ReductionExamples.Adrift`, the 2×2 drift matrix). The last two
  were on no card. They are now printed in the pins file; whether they match the paper's F and A has not been read.
- The list for `identified_iff_inIdentifiedAlgebra` is the three definitions on card 1.
- Controls. In a scratch file: with a definition's body changed and the theorem's text unchanged, the theorem's pin
  passes and the definition's pin fails; with only the source layout changed, nothing fails. Through the project
  build: a pins file whose text differed from what Lean prints failed (16 errors). That difference was real and
  unplanned: Lean prints `=>` when run directly and `↦` under the project's build options, so pins must be
  generated with those options. An in-place change of a definition's body did not isolate the pin: it broke that
  definition's own proofs first.
- Cost: a 35-line tool, a generated 512-line pins file (60 pins), three compiles. Adopted.

*Method 2, seeded errors.*
- Five planted differences, each proved from its original. Each reader (one sonnet, one opus, cards only) named
  5 of 5, the definition-level one included. Prior for "at least 3 of 5": 0.6. The narrowed-type plants were not
  missed more than the others (prior 0.5 that they would be).
- Clean cards: one flag of two by the opus reader, at low confidence (the passage's O(h²) against a first
  derivative; the remark is correct, the footnote claims only the derivative). None by the sonnet reader.
- Known natural findings on the leaky cards: `hd` named by both on both; the evaluation at zero named by one and
  noticed by the other.
- What this does and does not show. Every plant was caught, so the trial hit its ceiling and gives no miss rate.
  The plants were mechanical and one to a card; the readers were told differences might be present. The natural
  gap I had missed on card 2 was of a kind no plant imitated; one reader noted that the passage does not mention
  injectivity and did not grade it, the other did not raise it. The scout found
  no study showing that seeded errors measure how many natural ones a review misses. So: an agent that did not
  write the statements, reading the cards cold, is a cheap screen that catches differences of these five kinds.
  It is not a measure of the audit, and says nothing about the user's read. Adopted as a screen. The sealed set
  is kept for the user (`SEEDED_CARDS.md`; the key is beside it).
- Cost: 154 lines of Lean for the plants and the tool together, one compile, about 113,000 agent tokens.

*Method 3, blind second formalisation.*
- The blind version (opus, from the excerpt alone) compiled with a full proof: 126 lines, 4 compiles, about 67,000
  tokens. It models laws as probability measures, statistics as measurable maps to ℝ^k, and "observationally
  equivalent with respect to every reduced observable" as equal laws of every reduced observable.
- Compared by proof (`Compare.lean`, 2 of the 3 compiles allowed, no error): for an exact reduction the blind
  "observationally equivalent" holds iff the existing `ObsEquiv` does (laws equal), with no further hypothesis;
  so the two notions of "identified" agree, and the two identified algebras are the same by definition. Registered
  outcome "equivalent as written" (prior 0.4), with the existing abstract type of laws read as probability measures.
- What it added. Card 1 already recorded that Lean renders observational equivalence as equal record laws. What
  is new is that the step from the paper's definition (through reduced observables) to that rendering is now
  proved, not read: at ε = 0 every statistic is a reduced observable, and statistics separate laws. The existing
  theorem is not weakened by this.
  The blind agent also found, on its own, that `Nonempty G` is needed, and that injectivity is used in one
  direction only.
- Known positive. Against the planted definition (M1) the comparison holds with injectivity of Λ (proved) and
  fails without it (proved counterexample: one record law for two parameters). Prior 0.8.
- Adopted for results the user intends to stand on, not as routine: it costs an agent run and a comparison file.

**Corrections and a deviation (2026-11-25, after an outside review of the entry above).**
- **The first run's tally changes.** It reported no sentence asserting what Lean does not establish. Finding 6 (the
  footnote at line 325, no injectivity hypothesis) is such a sentence on one reading (W) and a coverage gap on the
  other (C); the choice is the user's. The first run's card 2 said the opposite and is struck through in place.
  Confirmed against every occurrence of "injectiv" in `core.tex`.
- **Deviation from the registered adoption rule, method 2.** The rule said adopt a method that catches its known
  positive. The plants were all caught, but what I adopted is the by-product (a cold pre-read of the cards as a
  screen), and I did not adopt seeding as a measure of the audit, because the trial hit its ceiling and the scout
  found no evidence that it predicts misses on natural errors.
- **Compiles.** `Mutants.lean` and `Compare.lean` were first compiled without the project's build options; both were
  recompiled with them (no error). The 22 empty definition lists were confirmed by a second route: the two modules
  define eight things, and only the statements of `landau_marginal` and `exampleC_response_x` (and one uncited lemma)
  mention the two in `ReductionExamples`.
- **Not isolated.** The uncommitted edits to `IdentifiedAlgebra.lean` and `ReductionExamples.lean` in the maths
  repository are one comment line each (a path), not mine, and touch no declaration.

## 2026-11-25 (13:12), error-analysis symbols renamed in `core.tex` (user's request)

Backup: `paper/core_before_error_notation.tex.bak`. Renames only, on 19 lines of §2.5 to §2.9 and the two figures:
backward error β → BE, forward error δ → FE, condition number κ → cond, tolerance ε → tol, compatible set
A_ε(y) → Θ_tol(y). Four macros added. Checked: substituting the old symbols back gives the backup exactly; the PDF
builds (24 pages, no undefined reference). Left alone: β_th, example C's δ, κ, κ′, the leak ϵ, the window ε in two
Lean footnotes, Andrews–Cheng's β_n, and c_g (it is the leak-normalised constant, not the same object as cond).
The first proposal used τ for the tolerance; τ₁ is already a relaxation time in the leaky-correction example, so the
word "tol" was used instead.

## 2026-11-25 (13:35), the error-analysis chain carried through the note (user: "you write and check then commit and push")

"Audit before drafting" was set aside on the user's word for these five passages. They are machine-written, coloured
teal in the PDF (`\NEW{…}` in `core.tex`), and are raw material until the user has rewritten them. Backup taken after
the renames and before this pass: `paper/core_before_throughline.tex.bak`. Check that nothing else moved: with the five
`\NEW` groups and the macro removed, `core.tex` equals that backup.

What was added, and how each was checked (hand work is ⟦HAND⟧; the numerical check is
`notes/check_throughline_condition_numbers.py`, 200 random cases each):

| Where | Statement | Checked |
|---|---|---|
| Opening | A claim is a functional of the parameters with a forward error and condition number of its own | wording only |
| §2.5, new eq. `eq:forwardg` | FE_g(y) = diam g(Θ_tol(y)) ≤ 2 cond_g tol to first order, cond_g = sup{‖Dg v‖ : ‖Jv‖ ≤ 1}; finite at a point iff Dg vanishes on ker J; must hold on a neighbourhood with J of constant rank | ⟦HAND⟧; numerically (a): the supremum equals ‖Dg J⁺‖ to 5 × 10⁻¹⁶ when Dg is in the row space of J, and is unbounded with a kernel component; (e): the note's own case ρ = θ₁, g = θ₂² passes at 0, fails beside it, and g is unbounded over the compatible set |
| §3.1, after Proposition 2 | At ϵ = 0, J = Dφ′ Dρ, so ker J ⊇ ker Dρ, equal when Dφ′ is injective (injectivity of Λ does not give this); then the Proposition's local condition is "cond_g finite on a neighbourhood" | ⟦HAND⟧ from `eq:flowobs`; not checked numerically |
| §3.3, after the three cases | With the whole record as observable, JᵀJ = I₁ = I_T/T and tol = T^(−1/2): cond_g² = Dg I₁⁻¹ Dgᵀ, and the right side of `eq:leakrate` is (cond_g tol)² with cond_g = c_g/ϵ to leading order; an identity of expressions, valid when ϵ√T is large | this is κ_g of `notes/condition_number.md` (2026-11-20, gated there) in the paper's symbols; numerically (b): the supremum identity to 7 × 10⁻¹⁶; (d): the gap to the kernel form is 6.8 × 10⁻⁴, 6.8 × 10⁻⁵, 6.8 × 10⁻⁶ (median) at ϵ = 10⁻³, 10⁻⁴, 10⁻⁵, in proportion to ϵ |
| §4, after the reduced effect | The reduced effect is one more claim, g = Δ_d; where it varies along the fibre to first order its condition number is infinite at ϵ = 0 | follows from the §2.5 statement; ⟦HAND⟧ |

Not asserted, though I first planned to: that eq. (13) is literally the case g = π. That rests on a reading of J_π which
no record here confirms; the passage uses the wording of `notes/condition_number.md` instead ("with the coordinates π
replaced by" the claim). No Lean is cited in the new text. Nothing is claimed as new: these are Cramér–Rao for a
functional and the backward-error reading the note already attributes to its owners.

Not checked: the external figure scripts use δ and κ only as example C's parameters (`fig_instantiated.py`), so the
renames did not need to reach them.

## 2026-11-25 (13:51), examples B and C of §2 and §3 moved to an appendix (user: keep the slow–fast example in the body)

Backup: `paper/core_before_bc_to_appendix.tex.bak`. In the seven example blocks of §2 and §3 where A, B and C restate
one result side by side (Reduced observables; The Proposition; Target functionals and the identified algebra; Admissible
sets and families of reductions; Finite-sample resolution; Class-level claims as tests; The fibre as content), the B
and C paragraphs moved, unreworded, to a new Appendix A, "The same results on examples B and C", under the same
headings. The body keeps A after each result. 307 words moved. Check: every non-blank line of the backup is still in
`core.tex`, the same number of times. Added: the appendix heading, seven sub-headings, the example wrappers, and two
coloured (`\NEW`) lines: a pointer at the end of "Three running examples", and the lead-in "𝒜_ρ consists of" that the
B and C fragments of §3.1 had relied on. PDF: 25 pages, no undefined reference.

Left in the body on purpose, and narrower than first proposed: §2.3, which introduces all three examples; and every
example block of §4 and §5. There B and C are not parallels of A: four of those blocks have no A paragraph at all, and
the gap figure shows B and C. Moving them would leave those sections without their cases.

**2026-11-25, 13:55: backups deleted on the user's word.** All 44 `paper/core_before_*.tex.bak` files (40 from 19 to 23
November, 4 from today) are gone; they were never in git. The paper as it now stands is commit 881bd8b. Earlier entries
of this file that name a backup point to files that no longer exist. Not recoverable: the intermediate drafts, and the
paper as it stood this morning before today's edits (the first commit, e05c78e, is older than that).

## 2026-11-25 (19:51), every example moved to an appendix, one subsection per example (user: "we need to reduce hair")

Supersedes the narrower move of earlier today (only B and C, only §2 and §3); that appendix is gone. Built from the
committed paper before that move (120a132), so nothing was moved twice.
- **Out of the body:** all 14 example blocks and the three introductions of "Three running examples" (§2.3), with
  their equations. The body has no example block left. Body about 8,900 words (was about 11,400); appendix about 2,800.
- **Appendix A, "Examples":** A.1 Example A (slow–fast pitchfork), A.2 Example B (Landau free energy), A.3 Example C
  (linear Gaussian process). Each opens with its definition, then its entries in the order of the body, each headed by
  the number and title of the body subsection it belongs to (10, 12 and 13 entries).
- **Mechanical.** Every non-blank line of the source is still present, up to: the letter labels "A.", "B.", "C." at
  the start of a paragraph (dropped, since each example now has its own subsection); the three `\paragraph` headings
  (now subsection headings); a `\label` appended to 14 subsection headings so the entries can cite them.
- **Added text, all coloured (`\NEW`):** the pointer in §2.3; one sentence opening the appendix; the lead-in
  "𝒜_ρ consists of" for B and C in §3.1's entry; and two pointers where a body sentence had leaned on an example
  that left ("It is not." in §4.3, and "In the examples:" in §5.1).
- **Still in the body:** running sentences that name A, B or C, and the figures with their captions.
- Equation numbers changed: the examples' equations are now numbered in the appendix. PDF 26 pages, no undefined
  reference. **Not committed**: the working copy is the only copy of this change.

## 2026-11-26 (19:57), retitled: "Backward Error Analysis of Reduced-Order Dynamical Models" (user's decision)

The title was "Identification through reduced models: backward error and leaky identified algebras" (set 2026-11-20).
The user's reason: bring the note closer to the framing of the skeleton at
`~/Research/Mathematics/Resolvent_Framework/notes/open_questions/delay_embedding/backward_error_explication_skeleton.md`.
- Changed in `core.tex`: the title; two marked (`\NEW`) sentences at the head of the Opening that lead with backward
  error; and the author block's pointer to the application, which still named the repository's old folder.
- A pure reordering of the Opening was tried and dropped: its second paragraph uses "reduced observables" and "the
  reduction", which the first paragraph introduces, so it cannot go first as written.
- Not changed: §1 to §5, the appendix, the folder name, this file's heading, and `CLAUDE.md`'s heading.
- Not moved in from the skeleton: the record-first definitions, distance from the class, the yardstick. They are
  checked in two linear worlds only.
- Uncommitted, together with yesterday's move of every example to the appendix. There are no backup files any more, so
  the working copy is the only copy of both changes.

## 2026-11-27 (07:43), a single forward-error statement through the reduction: audited, not written in
The user asked for a generalised statement of the forward error ≤ condition number × backward error inequality for
the case that passes through the reduced coefficients, as the note's explication target; then "audit".
- Candidate and its declared contribution types: `notes/forward_error_through_reduction_2026-11-27.md`.
- Audit (opus agent, mode full, saved verbatim): `notes/AUDIT_forward_error_through_reduction_2026-11-27.md`.
  Pure: KNOWN. Applied: FAIL. Type 3: FAIL. Type 6: UNCLEAR. Referee estimate: REJECT-LIKELY as a proposition,
  BORDERLINE as a cited paragraph.
- New owners to cite if any of this is used: Claeskens and Hjort's focused information criterion (2003; read by the
  auditor in a review, the paper itself unread); Arioli, Baboulin and Gratton 2007; Maclaren and Nicholson
  (arXiv:1904.02826). Andrews and Cheng's Theorems 3.2 and 4.1 own the regimes.
- Three errors in the candidate as sent, each confirmed independently
  (`notes/check_forward_error_through_reduction.py`): a missing hypothesis (L_⊥ positive definite); the
  "discontinuity at no leak" is in the linearised condition number, not in the forward error; fitting the reduced
  model carries a bias the backward error does not see.
- `paper/core.tex` unchanged. Placement is the user's decision.

### 2026-11-27 (later): the forward-error statement written into the paper, credited

User decision: "agree with your reccomendation" (a credited Proposition as the organising statement).

- `paper/core.tex` §3.3: Proposition 4, "forward error of a claim through a reduction" (`prop:forward`), with proof,
  a paragraph of owners and a paragraph of three limits. Pointers to it from the Opening, §2.5 and §3.1. The first
  bullet of §3.3 now carries an exception (a leak that imitates a change of the reduced coefficients on which the
  claim depends). The singular case is stated by one criterion, checked in item 9 of the script on 400 random cases
  with both kinds of null direction of L_⊥ (no leak; imitation). Backup:
  `paper/core_before_forward_error_proposition.tex.bak`. Builds, 27 pages.
- The condition attached to the recommendation ("after the 2003 paper is read") was **not met**. Claeskens and Hjort
  2003 is behind a paywall. Read instead: the authors' own review (version of 30 March 2026, hosted by the University
  of Oslo), eqs (3)-(5) and §3.1. The paper cites the formulas to the review and marks the 2003 paper and the 2008
  book `\CHECK{unread}`.
- Also read at source today: Arioli, Baboulin and Gratton, technical report RAL-TR-2004-029 (definition, Theorem 1,
  Corollary 1; the 2007 journal version unread); Maclaren and Nicholson, arXiv:1904.02826v4, §5.1 (Theorem 25 is the
  condition number of the whole parameter: a neighbour, not an owner). PDFs in `notes/literature/`.
- New check (item 8 of `notes/check_forward_error_through_reduction.py`): with the review's formulas, Q = L_⊥⁻¹/ε²,
  ω = −w and τ₀² + ωᵀQω equals the condition number squared, on 300 random cases (gaps 1e-14, 0, 1e-14). In the toy
  the narrow model's bias ω(γ − γ₀) equals the reduced fit's bias ε/2.
- Hand arguments, not machine-checked: the first-order bound under constant rank (proof of the Proposition); the
  statement that the bound needs the tolerance small against ε times the extent of the fibre, and that the forward
  error is continuous in ε at fixed tolerance (both seen only in the two-parameter case).
- Not committed.

## 2026-11-27 (evening), a public remote; this log moved out of the README

User: remote `https://github.com/pmahon3/reduced-order-dynamical-bea.git` (public, empty before the first push);
"commit and push. Review what readme content we need to keep for the proper functioning of the project, move it to an
appropriate artifact, and write a succint and appropriate public facing readme."

- The whole README was moved here unchanged (`git mv README.md doc/LOG.md`), with a header added. Nothing was cut:
  it holds the registrations, the audit verdicts and the correction history that stay out of the paper.
- New `README.md`: a short front page (the question on Example A, what the note contains, status, layout, how to
  build and run the checks).
- Pointers updated: `CLAUDE.md` (status file is now `doc/LOG.md`), the note of 2026-11-27. Older notes and scripts
  that say "README" are left as written.
- Committed for the first time: the notes, checks and estimator results that had accumulated untracked since
  2026-11-20. Nothing in the log says they were held back.
- Kept out of the repository: `notes/literature/` (other people's papers, not ours to redistribute; now ignored);
  `notes/PROGRAM_PRIOR_ART_2026-11-23.md` (it reports a private conversation; left untracked for the user to decide).
- The backup made earlier today was deleted on the user's word ("don't worry about backups please"); no backups are
  made from now on.

## 2026-11-27 (night), the intervention half set aside; the paper cut from 27 to 16 pages

User, after an assessment of where the 27 pages went: "i think we might be diverting from the motivation with 4 and 5,
lets pull that out and log its content somewhere", and "agree with all your other suggestions though", then "just
double check any content is now coherent and up to date with the current structure".

**Set aside.** Sections 4 and 5 (interventions; classes), the Opening and Conclusion paragraphs that summarised them,
14 appendix entries and Figure 4 were moved verbatim to `archive/interventions/interventions_cut_2026-11-27.tex`.
Index, dependencies and status: `archive/README.md`. The 27-page version is `paper/core.pdf` at commit `e6bb0d2`.
The convention for such material from now on is that index: one folder per topic, text verbatim, one entry saying
what, from which commit, why, what it leans on, what is checked, and what bringing it back takes.

**Kept from the cut region.** The generator of the leaky-correction conjecture and its three checks, now in Appendix
A.1 (the paper's Example A and Limits rest on it); only its intervention clause went to the archive. The estimator
sentence in Limits now points to `notes/estimator_plan.md`.

**Cleanup of what remains** (`paper/core.tex`).
- The old §1 (vocabulary) is the first paragraph of the setup; the old §2.9 header is gone and its paragraph and
  Figure 2 follow Proposition 1; the stub §2.3 is a sentence. Sections renumbered: the setup is §1, identification
  relative to a target is §2.
- §3.3 (now §2.3): the three bullets that restated Proposition 4 are deleted. Proposition 4 and its limits are
  unchanged in wording.
- Footnotes: none remain (there were 26; 16 left with the cut). Owner citations and the marks for unread sources are in
  the body; machine and numerical checks are in one table (Appendix A.5); reading-level detail is in the reference
  notes. One sentence of a footnote, on interventions, went to the archive. Text of the ten removed footnotes was
  compared: cited keys, check paths and the count of unread-source marks (9) are the same before and after, except
  `rubenstein2017`, which went with that sentence.
- Appendix: 21 example entries became one table (three examples against seven parts of the body) plus two long
  entries for A. Cell text is verbatim except capital letters at three sentence starts and one displayed line set
  inline.
- Hand-typed section and proposition numbers replaced by references (the 8 that remained after the cut).
- Title block: date now 27 November; "revised…; audited… and parked" and a local folder path removed; the application
  is given by its public address. This is the author's byline: changed by the assistant, for the user to confirm.
- New sentences, marked as new: one in the Opening (interventions set aside), one in Limits (Proposition 4's
  first-order regime), three in the Conclusion (the backward-error reading), and short lead-ins to the two tables.
- Coherence read of the rebuilt PDF, all pages: fixed a paragraph that had come to sit between Proposition 2 and the
  sentence commenting on it; two ambiguous "the Proposition"; a missing paragraph break; a doubled figure reference;
  and the sentence on where L_⊥ is singular, which now names both cases.

**Corrected before reporting** (found by a final review). A new sentence in the Conclusion, and one in the public
README, said a claim that factors through the reduction keeps the reduced model's condition number. Proposition 4(ii)
says at least that, with a leak. Both now say so. Also: the citation of Transtrum et al. again credits them only with
the structural/practical distinction; a phrase pointing to the archived class section was removed; the lead-in to the
conjecture in Appendix A.1 is marked as new; the one check name still inline went into the checks table.

**Changed without being asked.** The byline and date; the conjecture's statement, shortened to the generator; one
detail of a removed footnote dropped (the rate of the normal limit in Andrews and Cheng's semi-strong case).

**Page count.** 16 right after the cut and 16 after the cleanup. The cleanup removed clutter and no pages: two tables
took the room of the footnotes and the short entries. The estimate of about five further pages was wrong.

**Left as is, for the user.** §2.5 still defines a *covariant* intervention and Proposition 5's second sentence is
about interventions stated in a hidden chart. Only the archived text uses them.

**Checks.** Builds with no undefined reference, 16 pages (body 10, appendix 4, references 2).
`notes/check_forward_error_through_reduction.py` rerun: unchanged output. Committed and pushed later the same night on
the user's word ("update public page and commit and push").

## 2026-11-27 (late), notation against convention: checked, one sentence added, symbols kept

User: "lets check and aligne closer with convention, double check on paper notation conflict before making change".

- **Convention, read at source today.** Higham's own pages (nhigham.com, "What is a condition number?" and "What is
  backward error?", 2020): `cond(f, x)` for the condition number of a function, `κ(A)` for a matrix with respect to
  inversion, `η(y)` for the backward error, the words "forward error" with no symbol, and no symbol for a tolerance.
  Arioli, Baboulin and Gratton write `κ_g` for the condition number of a function g of a least-squares solution.
  Corless and Fillion 2016 write Δx for a backward error and use "condition number" in words. Higham's 2002 book was
  not consulted.
- **Conflicts in the paper.** `κ` and `κ′` are Example C's couplings (32 uses) and `δ` its hidden rate (17), so the
  change proposed in chat (`cond_g` → `κ_g`, `tol` → `δ`) collides with Example C. `ε` is the leak (77) and `ε₀` a
  parameter of Example A (27). `η` appears twice in Example A; `τ` once, quoting Claeskens and Hjort's `τ₀²`.
  The same letters run through the archived text and nine scripts.
- **Done.** No symbol changed. `cond` is already Higham's. One sentence in §1.1 now says which symbols are
  conventional and which are abbreviations of the note, and why. Not committed.
- **Then, on the user's word ("rename / rename \eta in examples").** The backward error is now `η` (Higham's symbol);
  Example A's `η` (two uses) is now `ζ`. `FE`, `cond` and `tol` are unchanged. Builds, 16 pages. Not committed.
- **Raised by the user and open.** Which space each error lives in. The paper takes the *fit* as the problem: its
  input is the observed statistic, its output a parameter or claim. So the backward error is a distance among
  observables and the forward error a distance among parameters, as for a linear system or least squares, and as in
  Corless and Fillion's "residual as backward error". If the *model* (parameters to statistics) is taken as the
  problem, the two swap. Figure 1 says it follows Corless and Fillion's diagram; there the backward error sits on the
  input side, and the figure draws the model's arrow, so its two error labels are on the opposite sides from theirs.
  Recommendation given to the user: keep the fit as the problem, say so in one sentence, and redraw or recaption
  Figure 1. Awaiting the user's decision.

## 2026-11-27 (late), which error lives where: the picture the user settled on; parameters against states

reviewed: false. The user's words are quoted; the readings are machine-drafted. Nothing is written into the paper yet.

**The picture, in the user's words, in order.**
- "lets consider forwards error naively as the typical distance in the space of solutions of the time series Y. The
  intent of an order reducing statistic is to partion the space into regimes via some probability measure over Y, in
  internal neuro jargon the 'possibility space' i think a la ross/mcintosh."
- "for a stochastic system. P(Y) is the probabilistic solution to the system. I think this might be closer to the
  'possibility space', and a given model with marginalized on given parameters gives a given P(Y)"
- "we are aligned. Keep in mind on the inputs. For a given \Psi(\theta) we really want to more explicitly say
  \Psi(\theta, X)."

**Reading agreed in chat.** The problem is the model read forwards. Its input is the pair (θ, X): the parameters and
the state the system starts in, hidden variables included. Its solution is the probability distribution over
recorded time series, P(Y | θ, X), which the paper writes Ψ(θ). That distribution is the user's reading of
"possibility space"; an order-reducing statistic summarises it as regimes with weights. The forward error is a
distance between two such distributions. The backward error is a change of the input. A recorded series is one draw
from the solution, so the forward error is only estimated, and the tolerance is the gap between a finite record and
its distribution. This reverses the recommendation of the entry above: the two readings (model forwards; fit
backwards) are both to be stated, with each distance named by its space. Under this reading η belongs on the input
side; it currently sits on the misfit.
- Gap, stated: Ross, Jirsa and McIntosh describe possibility space qualitatively (available states, hard and soft
  constraints) and for the whole system. A distribution over *recorded* series is its recorded shadow, and the
  identification with a distribution is ours, not theirs
  (`~/Research/Neuroscience/lab-meeting-2026-09-23/ross-jirsa-mcintosh-2025-possibility-space.txt`).
- The two readings, with reciprocal condition numbers, were already noted on 2026-11-26 in the delay-embedding log
  (`~/Research/Mathematics/Resolvent_Framework/notes/open_questions/delay_embedding/backward_error_explication_log.md`,
  entry 13:31), in connection with the chain conjecture parked there.

**The choice the user raised next (verbatim).**
> ya this is where we have a real choice. The generic mathematical treatment would just stuff X into \Theta like we
> are doing. Now we are adding some parameterized structure a straight differential system, and in some sense that's
> irrelevant from a generic differential equation pov, its all inputs, just some inputs are "parameters" that don't
> change and some are the "state" which is the time series solution which the solution is generated from under
> iteration. I think this is a key point we have to weigh, especially when considering down stream potential for
> iterating the reduced order treatment across nested spatial-temporal scales in a way that is coherent but makes the
> proper and elegantly clarifying disctinctions between parameters and states that the overall solution is iterated
> under

**A small illustration, registered before it is run.**
- *Question.* Is there a difference between a parameter and a starting state that shows in the record itself, and
  does it depend on the time scale? Candidate: what a record of length T says about a constant grows with T; what it
  says about a starting state stops growing once the system has forgotten it; a slow state behaves like a constant
  until its own time scale.
- *Case.* A recorded variable x driven by a hidden one y: dx = −(x + y) dt + dW₁, dy = −δ y dt + √(2δ) dW₂, started
  at x = 0, y = 1, recorded every 0.2 time units for T = 5 … 320. Exact Gaussian likelihood, no simulation. Fisher
  information in the x-record about (a) the hidden start y₀ and (b) the rate constant of x (the 1 multiplying x),
  for a fast hidden variable (δ = 2) and a slow one (δ = 0.02).
- *Prior.* (b) grows in proportion to T in both cases (ratio near 2 per doubling at large T). (a) with δ = 2 is flat
  from the first T. (a) with δ = 0.02 grows up to T of order 1/δ = 50 and is flat by T = 320.
- *Forcedness.* For a stable linear system all three are expected from a short argument (the mean's dependence on
  y₀ decays like e^(−δt); the information about a drift constant in an ergodic diffusion grows like T). So this is
  an illustration with numbers, not evidence for anything general.
- *What would count against the candidate.* Information about a forgotten start that keeps growing with T, or
  information about the constant that saturates.
- Script: `notes/check_parameter_against_state.py`.

**Outcome (same night).** The first run had a sign error in the transition matrix (it used e^{+A·dt}), overflowed,
and is discarded; the script now asserts the transition is stable. Scored on the second run.

| T | start, fast hidden (δ = 2) | rate constant | start, slow hidden (δ = 0.02) | rate constant |
|---|---|---|---|---|
| 5 | 0.199 | 2.25 | 3.52 | 4.55 |
| 10 | 0.199 | 4.73 | 4.37 | 7.95 |
| 20 | 0.199 | 9.70 | 4.51 | 13.06 |
| 40 | 0.199 | 19.62 | 4.51 | 22.96 |
| 80 | 0.199 | 39.47 | 4.51 | 42.76 |
| 160 | 0.199 | 79.16 | 4.51 | 82.35 |
| 320 | 0.199 | 158.55 | 4.51 | 161.53 |

- Prior on the rate constant: met. Its information doubles when T doubles (0.495 T and 0.505 T at T = 320).
- Prior on the fast start: met. Flat at 0.199 from the first T.
- Prior on the slow start: **met in kind, wrong in time scale.** It grows and then stops, but it has stopped by
  T ≈ 20, not at T ≈ 1/δ = 50. On a short record (T = 5) the slow start is about as visible as the rate constant
  (3.5 against 4.6); at T = 320 the constant is 36 times more visible.
- Explanation, checked afterwards and not part of the registration (⟦HAND⟧ for the argument, numbers below from a
  variant run in the session): the hidden variable's own noise blurs its start before its relaxation does. Averaging
  x for a time t resolves y to about 1/t, while y's noise has moved it by about 2δt; the two balance at
  t ≈ 1/√(2δ) = 5. Consistent with it: with δ = 0.08, 0.02, 0.005 the information reaches 90% of its plateau at
  T = 5, 10, 20 (it doubles when δ is quartered) and the plateau is 2.04, 4.51, 9.49. With no noise on y the
  information keeps growing to T ≈ 80–160, that is to about 1/δ, and reaches 24.9, as the prior had assumed.
- So: a starting state is forgotten at the earlier of its relaxation time and the time its own noise takes to blur
  it. Scope: one stable linear system with a hidden driver, exact Gaussian likelihood. A short argument explains all
  of it, so it is an illustration and is withdrawn as evidence for anything general.

**Two corrections to the outcome above, made after a review the same night.**
- The comparisons between the two quantities ("about as visible as the rate constant", "36 times more visible") are
  withdrawn. They compare Fisher information for two different quantities, which depends on their units. Only the
  shapes stand: one doubles with T, the other is flat.
- The candidate does not separate a parameter from a state. Information that stops growing is true of a forgotten
  start and equally of a constant the record cannot see (a and b separately in Example A: zero at every record
  length). The illustration shows one direction only, for an *identified* constant: growing information means the
  input is not forgotten. It also answers when a start stops mattering, not how long a faster level may treat a slow
  variable as fixed, which is the question nesting would need.
- The explanation check is now in the script, after the registered part, so its numbers can be reproduced.

**Where the distinction should come from instead** (machine reading of the user's own sentence; ⟦HAND⟧). From the
dynamics, relative to a level: a parameter is what the iteration holds fixed and a state is what it updates. Example A
already has one variable on both sides. At the fast level x is held frozen, exactly as a and γ are (Appendix A.1: "the
fast coordinate at frozen x has a quasi-stationary law"). At the slow level x is the state, and the coefficient ab of
its equation is what the fast level hands up (the slow drift is the average over the fast law). So within one level
folding X into Θ costs nothing: Propositions 1 to 4 are about inputs of any kind. Across levels the split is the
structure: a frozen state is handed down, an averaged coefficient is handed up.
- Owners: none on the shelf (searched `SHELF_INDEX.json`, the programme notes and the covered leads). From memory and
  unread: Haken's slaving principle; the frozen slow variable of slow–fast theory (Tikhonov, Fenichel); multiscale
  numerical methods in which the coarse state constrains the fine simulation and the fine simulation supplies the
  coarse coefficients (E and Engquist; Kevrekidis). One literature search would be needed before anything is built.
- Nested scales stay set aside on the user's word of 2026-11-26. Nothing is built. The paper is untouched.

## 2026-11-27 (12:20), literature search on notation for parameters, states and reductions: registered before it runs

Correction to the record: the words "evening", "night" and "late" in today's headings above are order labels written
without looking at the clock. Everything above was written before 12:20.

User: "run the lit search, we don't need to include all of this in the treatment at this point, we just want to have
the proper desiderata potential via correct, clean, elegant notation now".

**Aim.** Notation for the paper that is correct by the conventions of the fields it borrows from, and that leaves
room for the nested-scale treatment without containing it. One literature search (one agent), then a proposal checked
against the symbols the paper already uses.

**Expectations, from memory and unread unless marked.**
1. Numerical analysis. Higham's backward error takes a tolerance for each part of the data (for a linear system,
   one for the matrix and one for the right-hand side); all inputs are "data".
2. Inverse problems. A forward map from the unknown to the data; the unknown lumps parameters and initial
   conditions; a noise level and a discrepancy rule ("accept anything that fits to within the noise").
3. State-space models and data assimilation. Three letters with fixed roles: a static parameter, a state that the
   dynamics updates, an observation. Parameters are sometimes estimated by appending them to the state with no
   dynamics.
4. Markov processes. The law of the path is indexed by where it starts.
5. Slow–fast and multiscale methods. The slow variable is held frozen as a parameter of the fast problem; the fast
   problem's long-run distribution at that frozen value gives the slow equation's coefficients. Named roles in
   Haken's synergetics (control parameters, order parameters, enslaved modes) and in multiscale numerics (a map from
   coarse state down to fine, and one back up).
6. A reduction as a pair of maps, one on parameters and one on states. Maps on states are standard (lumping, factor
   maps). A paired map on parameters is standard in the renormalisation group. Whether the pair has one name:
   unknown.
7. A backward-error analysis carried across levels: expected not found as such.

**What would change the proposal.** A convention the paper's letters contradict (for example, if "x for state, y for
observation" is near-universal, the paper's use of y for a hidden variable in its examples is against it). An
established name for the pair of maps in 6. An existing treatment of 7.

**Candidate notation before the search** (to be revised): parameters θ in Θ; state x in a state space, with the
starting state an explicit second argument of the model, Ψ(θ, x₀); the record y in Y; a reduction as a map ρ on
parameters together with a map on states; the reduced model written in the same form as the full one, so that a
reduction can be applied to it in turn.

**Outcome (same day).** Report saved verbatim, with what was then checked at the page:
`notes/SCOUT_notation_parameters_states_2026-11-27.md`. The agent could not open many primary sources and said so.

| Expectation | Found | Standing |
|---|---|---|
| 1. A tolerance for each part of the data | η(y) = min{ε : (A+ΔA)y = b+Δb, ‖ΔA‖ ≤ ε‖E‖, ‖Δb‖ ≤ ε‖f‖}, E and f arbitrary (Higham and Higham 1992, eq. 1.1) | met; read at the page here. The agent had it only from memory |
| 2. Inverse problems lump the unknown | y = G(u) + η; "y as observed data and … u as the unknown"; η is the observational noise (Dashti and Stuart) | met; opening read here. "Noise level and discrepancy rule": not read by anyone |
| 3. Static parameter, state, observation | θ, Xₙ, Yₙ; the extended state Zₙ = (Xₙ, θₙ) with θₙ = θₙ₋₁ "does not possess any forgetting property" (Kantas et al. 2015) | met; read here |
| 4. The law indexed by its start | nothing opened | not checked |
| 5. Slow variable frozen as a parameter | "with x viewed as fixed" (Pavliotis and Stuart 2007, held, read here). Coarse-to-fine and fine-to-coarse maps have two sets of names and letters in two schools; the letters for slow and fast are opposite in two schools | met for the wording; the rest reported by the search only |
| 6. One name for a pair of maps (parameters, states) | none found. Causal abstraction pairs a map on states with a map on interventions | "unknown" stands; reported only |
| 7. Backward-error analysis across levels | nothing found; the agent calls its own search shallow | **not found is not new.** Palmer, Freidlin–Wentzell and reiterated homogenisation were not searched |

- Not expected, and useful: Corless (2025) sets a residual in the equation against shadowing, which shifts the
  starting condition and leaves the equation alone. That is the split between parameters and state, already in the
  backward-error literature for differential equations. His abstract also names as open "why the statistics of long
  orbits are usually correct". Read here in the PDF.
- Not settled by the search: who owns the statement that the same variable is a state at one level and a parameter
  at the next faster one. The frozen-variable wording is standard; an explicit level-by-level treatment was not found.

**Two corrections to what the user was told earlier today.**
1. "η belongs on the parameter side" is withdrawn. Higham's η is a *minimum* over perturbations of the data. On the
   parameter side the paper has only a diameter (the spread of the compatible set), not a minimum. The one true
   minimum is the misfit, read as the fit's backward error, where η now sits. In inverse problems the same letter is
   the gap between the data and the model's output. So η stays on the misfit.
2. The sentence added to §1.1 this morning said Higham "has no symbol for … a tolerance". His E and f are tolerances.
   The clause is removed.

**Written into the paper (notation only; all marked as new).**
- §1.1: a model has two kinds of input, parameters θ (what the dynamics holds fixed) and a state X = (x, z) (what it
  updates; x recorded, z hidden); a record y; the model is Ψ on Θ × 𝒳; unless said otherwise the record is long
  enough that its law does not depend on the starting state, and Ψ(θ) stands for Ψ(θ, X). One citation for the three
  letters (Kantas et al. 2015); η cited to Higham and Higham 1992.
- §1.2: the reduced model is a model in the same sense, with a state of its own to which a reduction also sends
  each state of the full model. The displayed factorisation and every ρ(θ) are unchanged. No new letter.
- §1.4 and the caption of Figure 1: the two names are the fit's; for the model read forwards they change places;
  either way η and tol are distances among laws of records and FE a distance among parameters.
- Limits: the assumption about the starting state is named. Example A's entry on a record that settles at a fixed
  point now says that its law depends on where it started (the one place the assumption does not hold).
- Examples: the hidden variable is now z everywhere (it was y, which the body uses for the record): 19 places and
  σ_y → σ_z in 10, in the appendix only, counts asserted; the offset in Example A is ξ. The README's example follows.
  The archived text keeps the old letters, as its index now says.
- Left out of the paper on purpose, kept here and in the search file: the "no forgetting" quotation, Higham's
  tolerances for each part of the input, shadowing, the reciprocal pair of condition numbers, and any statement
  that reductions compose.
- Builds with no undefined reference; 17 pages (one reference spills onto a new page); nine marks for unread
  sources, as before. Not committed.

**Open, the user's choice.** The Opening and Proposition 4 are worded in the fit's names (misfit = backward error;
spread among parameters = forward error). They could instead take the names of the model read forwards.

## 2026-11-27 (13:04), the two error names exchanged throughout: the model read forwards

User, asked whether the Opening and Proposition 4 keep the fit's names or take those of the model read forwards:
"whatever is consistent with the new names. Are figures updated?" Read as: take the names of the model read forwards,
everywhere.

**The names now.** The *forward error* FE is the misfit: a distance among laws of records, taken through the
statistic. The *backward error* BE is a distance among parameters: BE(y) is the diameter of the compatible set, BE_g
its diameter in a claim g. The bound reads BE_g ≤ 2 cond_g tol, with cond the condition number of the fit. §1.4 says
once that for the fit the names change places and that (4) is then the usual bound.

**A third position on η, stated once.** Morning: BE became η. Midday: "η on the parameter side" proposed, then
withdrawn in favour of η on the misfit. Now: η is not used at all. The checkable fact is the same throughout: Higham
and Higham's (1.1) defines η as a *minimum* over changes of the data. Under the new names the misfit is a forward
error, so his backward-error letter cannot sit on it; and on the parameter side the paper has only a diameter, not a
minimum (checked: the one `inf` in the paper is the misfit; the parameter side has two `diam`). §1.1 now says: he
writes η for the smallest backward error; BE here is the largest the record allows.

**What changed.**
- The two symbols exchanged in the source, counts asserted: 13 uses of the misfit now print FE, 9 uses of the spread
  now print BE.
- Wording switched in: the Opening (first sentence and second paragraph), §1.1 (notation sentence), §1.4 (title,
  definitions, the passage on the two readings, now inverted), the captions of Figures 1 and 2, §1.7 ("the leak is
  the forward error of the reduction itself"), Proposition 4 (now "backward error of a claim through a reduction"),
  the paragraph of limits after it, "the bound is the standard one for the fit", and the Conclusion.
- Not changed: the title; "backward error analysis" as the method's name; Fillion's sentence in §1.6.
- README and `archive/README.md` follow.

**Checks.**
- Every "forward error" now sits with FE or laws of records, and every "backward error" with BE or parameters,
  except the one sentence in §1.4 that gives the fit's reading on purpose (listed by a search of the source).
- Figures, looked at in the built PDF: Figure 1 has BE ≤ 2 cond tol on the parameter side and FE ≤ tol on the
  observable side, which is now literally Corless and Fillion's layout (backward error on the input side). Figure 2
  has "BE along the fibre: cond = ∞" on the left and FE on the right. Both are drawn in the paper's source and took
  the new names from it. Figure 3 is a computed image; its labels (slow drift, x, γ, π(x), the two information
  densities) contain none of the changed letters or names, in the image or in the script.
- Builds with no undefined reference; 17 pages. Not committed. **FE and BE now mean the opposite of the public
  version** (commit `09b4a50`).
- **Files written before 13:04 today use the two names the other way round** and are left as they were run: the
  earlier entries of this log, `notes/forward_error_through_reduction_2026-11-27.md`, its audit, and
  `notes/check_forward_error_through_reduction.py` (cited in Table 2 for Proposition 4; it prints "forward error of
  the claim" for what the paper now calls its backward error).
- Across projects. The delay-embedding notes define the backward error as a change of the input (system, observable
  or lag), so they agree with the new names
  (`~/Research/Mathematics/Resolvent_Framework/notes/open_questions/delay_embedding/backward_error_statements.md`,
  §2). The application's public log uses the old sense in its opening paragraph ("a small backward error (the data
  are the exact output of a nearby model) is reported where a small forward error … is needed":
  `~/Research/Neuroscience/tvb-error-analysis/doc/LOG.md`, line 42). Its sweep write-up does not use either name.
  That repository was not edited.
- Unread-source marks: nine, as before.

## 2026-11-27 (13:12), "regularity" in place of "law"

User: "lets use regularity instead of law".

- In `paper/core.tex` the probability distribution of a record, or of a statistic of it, is now its *regularity*
  (15 places). It is glossed at first use in the Opening and defined in §1.1: "its probability distribution, which
  probability theory calls its law". That sentence is the one remaining use of "law".
- Five other distributions, which are not the record's, now say "distribution" or "model", not "regularity": the
  distribution in the statement of Lehmann's theorem; the reduced model's "observation model"; "a distribution with
  parameter c³"; the quasi-stationary distribution of the fast variable; the stationary distribution of Example B.
  This split is the assistant's reading of the instruction, for the user to confirm.
- Noted: in mathematics "regularity" usually means smoothness. The paper does not use the word in that sense
  anywhere, so there is no clash inside it; the delay-embedding notes do use it that way.
- Builds, 17 pages. The README does not use either word. Not committed.
- 13:18. User: "you don't need to backwards translate to law, just state what we mean". The clause "which probability
  theory calls its law" is removed from §1.1; the definition now reads "its probability distribution". The word
  "law" no longer appears in the paper. Not committed.

## 2026-11-27 (13:37), back to the general treatment; hidden variables set aside

User: "I think we maybe should go back to the more general treatment, it doesnt seem to cut us off from anything
downstream right?"; then, on whether hidden variables need treating now: "ok lets do that" (to the option "not
now"). Read as both: one kind of input, and no theory of hidden variables in the paper for now.

- §1.1: the inputs are written θ and called parameters, "everything the model is given, the state it starts in
  included"; the model is Ψ(θ) again; the record is "the time series the model is observed through". The citation
  of Kantas et al. went with the three-letter convention. §1.2 keeps one sentence: the reduced model is a model in
  the same sense, with the coefficients for its parameters. §1.4, Limits and Example A lose the sentences about a
  starting state.
- §2.3 gains one sentence, needed once a starting state counts as an input: the factor T is for parameters the
  dynamics does not forget; where it forgets its start, the information about the start stops growing. Table 2
  cites `notes/check_parameter_against_state.py` for it, with its scope (one stable linear system).
- §2.5 is now "The fibre as a prediction": it keeps the robustness claim and its test. The definition of a change of
  hidden coordinates, the Proposition on two kinds of fibre direction (so the paper has four Propositions), the
  neighbours and the definition of "content" moved to the archive, with the Opening's paragraph, a Conclusion
  sentence and two cross-references. The Opening now says in one paragraph what is set aside.
- Both removals are kept verbatim with index entries: `archive/hidden_coordinates/` and
  `archive/parameters_and_state/`. The interventions entry now points to the first for what it leans on.
- Builds with no undefined reference; 16 pages; eight marks for unread sources (one moved with the neighbours).
  README follows. Not committed.

## 2026-11-27 (13:42), errors written as changes; κ for the condition number

User: "i thought we adopted more aligned notation for to, FE, BE etc.?" and then "replace everything except tol.
Isn't kappa cond?"

- Answer given: κ is the usual letter for a condition number (Higham for a matrix; Arioli, Baboulin and Gratton write
  κ_g for the condition number of a function g of the solution, read at the page). The paper could not use it while
  Example C used κ and κ′ for its couplings.
- Example C's couplings are now μ and μ′ (32 places, appendix only; μ was unused). The condition number is now κ,
  κ_g (one macro).
- FE and BE are gone. An error is written as a change, as Corless and Fillion write it (Δx for a backward error, Δy
  for a forward error; read in the held copy): Δφ(θ) = φ(Ψ(θ)) − φ(y) is the forward error of a model against the
  record; Δθ = θ′ − θ is the backward error between two models that both fit. The bounds read ‖Δπ‖ ≤ 2κ tol and
  ‖Δg‖ ≤ 2κ_g tol for θ, θ′ in the compatible set, which is the same statement as before about a diameter. The grade
  of a direction is ‖Δφ‖_v. tol is unchanged.
- §1.1 says so in two sentences and no longer mentions η. Figures 1 and 2 carry the new symbols; looked at in the
  built pages (labels ‖Δπ‖ ≤ 2κ tol on the parameter side, ‖Δφ‖ ≤ tol on the observable side; "Δθ along the fibre:
  κ = ∞"). Figure 3 has none of the changed symbols.
- The Laplacian in the appendix conjecture is still written Δ_x: one use, with its subscript.
- The archived text keeps cond, FE, BE and Example C's κ; its index says so.
- Builds with no undefined reference; 16 pages. Not committed.

## 2026-11-28 (19:44), Figure 1 redrawn with the reduction in between

User, on the framing: "under a carnap explication, in base case of traditional backwards error should be
'recoverable' or 'encapsulated' in this", and, after a sketch in chat of Higham's diagram stretched to three
columns: "ok maybe lets replace the current Hingham style diagram we have with that one?"

- Figure 1 is now three columns: full-model parameters, reduced coefficients, reduced observables. Two rows: the
  system and the model. The backward error Δθ is marked on the left, Δc in the middle, the forward error Δφ on the
  right; the two parameter points are drawn far apart and their reduced coefficients close together; a dashed arrow
  from parameters to observables is the leak. Its caption says that between the middle and the right the diagram
  is the usual one for the reduced model, and that between the left and the middle ρ sends a fibre to a point.
- The earlier two-column version is in the previous commit (`8d42533`). Figure 2 is unchanged.
- Said in chat and not yet written into the paper: the paper's Ψ is the whole solution (the regularity of the
  record), not the differential system; its central equation compares solutions, so it is a forward-error
  statement about the reduction, while the appendix gives the corrected equation for Example A, which is the
  traditional backward-error picture (a shift of the cubic coefficient, plus a fifth-power term no change of
  coefficients absorbs). The base case (no reduction, whole state recorded, a record computed by a numerical
  method) is recoverable and is not stated. Open with the user: whether Ψ should mean the differential system.
- Builds, 16 pages. Not committed.

## 2026-11-28 (19:55), plan: the paper reorganised as an explication, built up from the settled case

User: "The theory/conjectures should be built up from the base case? What would a Carnap explication organize?" and
then "ya lets formulate an inplace editing plan to make this happen and excecute".

**Held fixed.** Ψ stays the solution (the regularity of the record); the user has not chosen otherwise. Nothing
about composing reductions or about nested scales. The four Propositions and their wording are not changed. No new
claim enters the paper beyond the settled case and one restatement of the paper's own bound.

**Target order.**
1. Opening, with one paragraph naming the form (Carnap's explication) and a table of the steps.
2. §1 *The concept and its settled cases* (new, short): backward and forward error as numerical analysis has them;
   a linear system; a scheme for a differential equation.
3. §2 *The definition*: objects; forward error, backward error, condition (existing text); the settled case
   recovered on the oscillator with Euler's scheme (new); a statistic and a tolerance (existing text plus two
   sentences on the same oscillator).
4. §3 *A reduction*: the factorisation, reduced observables, Figure (three columns), the kernel, Proposition 1,
   targets and Proposition 2, class-level claims, the fibre as a prediction (all existing).
5. §4 *Several conditions*: admissible sets and families of reductions, Proposition 3 (existing).
6. §5 *A leak*: the grades exact, approximate, none; finite-sample resolution; Proposition 4 (existing).
7. §6 *The four requirements* (new, short): similarity, exactness, fruitfulness, simplicity.
8. Limits, Conclusion, Appendix (existing; the rows of the examples table follow the new order).

**Order of work.**
1. This entry and the registration below.
2. Run the registered check.
3. Reorder as a pure move, no rewording: every existing block used exactly once (asserted); build with no
   undefined reference, the same citations and check paths, eight marks for unread sources, four Propositions.
4. Then the new text, short and marked as new; anchors that the move breaks ("the statement of §…", "the
   Proposition is a statement about θ", "Fix a record and a reduced observable") pointed at what they meant.
5. Read the whole built PDF. Update README, this log and the Compass line. No commit unless asked.

**Registration: is the settled case recovered by the paper's definition as printed?**
- *Case.* The oscillator dx/dt = A_θ x with A_θ = [[θ₁, −θ₂], [θ₂, θ₁]] (growth rate θ₁, frequency θ₂), intended
  model θ₀ = (0, 1), whole state recorded at every step, Euler's scheme with step 0.1 for 20 steps from (1, 0).
  The record is the scheme's output.
- *Two readings.* R1, what the user was told twice: "with no reduction, the whole state recorded and a computed
  record, the paper's Δθ is the scheme's ordinary backward error". R2: equation (4) as printed takes Δθ between two
  models that *both fit*; the intended model θ₀ does not fit the computed record at zero tolerance, so R1 is false
  as worded; the classical backward error is the distance from the intended model to the model that fits, and it
  becomes a Δθ of (4) only when the tolerance is at least the scheme's forward error.
- *Predictions.* (i) The scheme's record equals the exact record of the oscillator at
  θ̂ = (ln(1+0.01)/0.2, arctan(0.1)/0.1) = (0.049752, 0.996687), to rounding. (ii) The misfit of θ̂ is zero and the
  misfit of θ₀ is not: of order 0.1 to 0.5 in the Euclidean norm over the 20 recorded states. So R2, not R1.
  (iii) The bound in its general form, ‖θ̂ − θ₀‖ ≤ κ · (misfit of θ₀) with κ = 1/σ_min of the Jacobian of the record
  at θ₀, holds to first order: ratio of the two sides between 0.3 and 1.05. (iv) Doubling the record length
  increases the misfit of θ₀ and leaves θ̂ − θ₀ unchanged. (v) With the frequency as the only statistic, the
  statistic's derivative in θ₁ is zero.
- *What would count against.* The record not reproduced at θ̂; θ₀ fitting at zero tolerance (then R1 stands as
  worded); the ratio in (iii) above 1.05.
- *Forcedness.* (i) is algebra (I + τA = e^{τA′} for a rotation-scaling); (iv) and (v) follow from it. The run is
  a check of the wording against the definition, in one linear case, not evidence for anything general.
- Script: `notes/check_settled_case_oscillator.py`.

**Outcome of the registered check (same session).**

| steps | misfit of θ̂ | misfit of θ₀ | ‖θ̂ − θ₀‖ | κ | κ × misfit of θ₀ | ratio |
|---|---|---|---|---|---|---|
| 20 | 6.5e-16 | 0.2776 | 0.049862 | 0.1867 | 0.051823 | 0.962 |
| 40 | 1.7e-15 | 0.8013 | 0.049862 | 0.0672 | 0.053850 | 0.926 |
| 80 | 4.8e-15 | 2.4297 | 0.049862 | 0.0240 | 0.058267 | 0.856 |

- (i) met: θ̂ = (0.049752, 0.996687) reproduces the scheme's record to rounding.
- (ii) met: the intended model θ₀ misses the record by 0.28 over 20 steps. **So R2 holds and R1, as I worded it to
  the user twice, is false.** The scheme's ordinary backward error is θ̂ − θ₀, the distance from the intended model
  to the model that fits. It is not a difference between two models that both fit, which is what equation (4) is
  about, unless the tolerance is at least the scheme's forward error.
- (iii) met: ratio 0.96, 0.93, 0.86. (iv) met. (v) met: the frequency's derivative in the growth rate is zero to the
  accuracy of the finite difference (−5.6e-11).
- Consequence for the paper. The definition is to be worded as the settled one: a backward error of a model is a
  change to a model that fits. Equation (4) is then the case where the first model fits too. The bound in the
  general form, ‖Δθ‖ ≤ κ(‖Δφ(θ)‖ + tol), is the same triangle-inequality argument as (4) and gives the settled case
  at zero tolerance. Scope: one linear case; the argument is by hand.

**Outcome of the reorganisation (19:59).**
- *Pure move first.* Every existing block used exactly once; three header lines dropped and four added. Built with
  no undefined reference, the same 28 citations, 19 check paths, eight marks for unread sources and four
  Propositions.
- *Then the new text*, all marked as new:
  - Opening: one paragraph naming the form, and Table 1, the steps.
  - §1 *The concept and its settled cases*: forward and backward error, four features (may not exist; many, the
    smallest; attributable to parts; the rule with a condition number), the linear system, the scheme for a
    differential equation. Figure 1 is the settled two-column picture, in words, with no symbols.
  - §2.2: "a statistic" where the text said "a reduced observable"; a backward error of a model is now defined as a
    change to a model that fits, which is the settled wording.
  - §2.3 *The settled case recovered*: the oscillator with Euler's scheme; the bound in its settled form, eq.
    (settled), of which (forward) is the case where the first model fits too; one statistic in place of the whole
    record; the tolerance.
  - §5.2: a pointer to the note's one conjecture, which belongs to the last step.
  - §6 *The four desiderata*: similarity, exactness, fruitfulness, simplicity. Fruitfulness claims nothing: four
    known statements in one order.
  - Table 3 (checks): a row for the settled case. Table 2 (examples): rows in the new order.
- *Anchors repaired.* "The Proposition is a statement about θ" and "The statement of §…" now name Proposition 1.
  The vocabulary paragraph is split: the record stays in §2.1; full and reduced model open §3.1; two sentences that
  the new sections make redundant are dropped ("The reduction is the map from the first to the second"; "A reduced
  observable is a statistic…", defined in §3.2; "Forward error, backward error and condition number follow…").
- *Sources.* Carnap's four desiderata as given in the Stanford Encyclopedia supplement on his methodology (read
  today through a fetch; it calls them desiderata and says the list is not exhaustive); the 1950 book is marked
  unread. Higham's 2020 page for "may not exist" and "many" (read 2026-11-26). Corless 2025 and Higham and Higham
  1992 as read on 2026-11-27.
- *Hand arguments, not machine-checked.* The general form of the bound (the triangle inequality in front of the
  argument for (forward)); the statement that a statistic alone leaves a set of models (checked on the oscillator's
  frequency only).
- *Not asked for, and done:* the settled two-column picture is back as Figure 1 (the three-column figure the user
  chose is now Figure 2, in §3); the date on the title is 28 November.
- *Counts.* 18 pages (16 before; the body gained about two). Nine marks for unread sources (one new: Carnap's
  book). Four Propositions. Builds with no undefined reference. README follows. Not committed.
- *Still open with the user:* whether Ψ should mean the differential system. It still means the solution.
- *After a last review.* The heading of §1 had been left alone at the foot of page 1; it now starts page 2. The
  table of steps says "one model nearby fits" (a frequency shifted by 2π over the step reproduces the sampled record
  equally; the check showed that θ̂ fits, not that it alone does). The Opening's list of "four things one rarely
  has" follows the new order of the sections. The whole built text was read after the move: Opening to §4 and §6 to
  the end in full; §5.2 and the appendix entries, which are unchanged text, for cross-references and row order.

## 2026-11-28 (20:34), narration about the note's own design removed; page 10 broken up

User: "page 10 is a wall of text. Also remove meta narration like that table for carnaps explication or any other
meta narrative that speaks about the design of the narrative rather than the narrative itself".

**Removed** (the standing rule is no metadiscourse; the additions of the reorganisation broke it):
- The Opening's paragraph naming the form as Carnap's explication, and the table of steps.
- The section "The four desiderata". One sentence of content from it moved to §2.3: a tolerance takes the place of
  exact equality, and what matters is every backward error the record allows, not the smallest.
- "Four features of the concept are used below" is now "The concept has four features".
- The three sentences in §3.1 about where the examples live and how the body cites them: now one sentence.
- "The one conjecture of the note belongs to this step" is now a plain statement that the corrected equation is a
  conjecture.
- The lead-in sentences of the appendix and of its two tables; their content is in the captions.
- The two references that only that narration cited (Carnap 1950; the Stanford Encyclopedia entry). Eight marks for
  unread sources again.
- The paper keeps the order built up from the settled case; it no longer says so. README: the bullet on the four
  desiderata is gone.

**Page 10.** It held 982 words in five paragraphs. With no sentence reworded:
- "None of this is new" is now a list of five items (the bound; the partial condition number; case (i); the focused
  information criterion; a neighbour).
- "Three limits" is now a list of three items, each with a short heading (the tolerance against the leak; a singular
  L_⊥; which model is fitted).
- The paragraph on the vocabulary of identifiability and the regimes is three paragraphs.
- The page now holds about 800 words.
- Other single paragraphs over 150 words, left as they are: the Opening's second paragraph (150) and Limits (156).

Builds with no undefined reference; 18 pages. Not committed.
- Afterwards: the forced page break before §1, added when the table of steps stranded its heading, is removed with
  the table. The paper is 17 pages, not 18. README says 17.
