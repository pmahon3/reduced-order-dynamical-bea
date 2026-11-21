# Identification through a reduction (domain-free core)

Context file for this folder. Compass area: `inn-science` (`~/Compass/areas/inn-science/STATUS.md`).
Created 2026-11-19 by splitting the SFM theory essay (`../critique-fousek2024-sfm/essay/v4_theory/`, v4) into a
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
- Finite-sample resolution: leak block of Fisher information grows as O(Tε²); in the small case I_γ ≈ (T/σ²γ⁴)E[(2abx²ẋ₀+abσ²x)²], concentrated where the slow flow is fast; T ≳ σ²/β_v² heuristic.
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

## Status and next steps
1. SEED (2026-11-19): text derived from v4 §3–5 with neuro stripped; every sentence a draft; 3 residual domain mentions kept deliberately as examples (Haken/Jirsa as "a theory that counts the many-to-one a virtue").
2. NEXT: hostile cross-field prior-art pass (sonnet scout + opus audit) aimed at (a) the identified-algebra framing vs structural identifiability / sloppy-models (Transtrum–Machta–Sethna; Chis et al.; Rothenberg), (b) the BEA reading of reductions (Corless–Fillion; Fillion–Moir), (c) the FDT-gap statement (Crooks 2007; Harada–Sasa 2005; Ruppeiner; Lynn et al. 2021 for the nonequilibrium-brain measurement). Expected: (a),(b) owned or framework-level; (c) is the only candidate for a new statement.
3. Then: formalise (c) or label the note a framework note (Type 3/6 under the programme's bars). Only after that: resume the SFM application.

## Rules carried over
- Nothing shared outside until the user has rewritten it in their own words.
- ⟦HAND⟧ marks hand proofs; \CHECK{} marks unverified sources/quotations; no invented DOIs (unverified bib entries carry `note = {details unverified}` until a scout confirms).
- One heavy job at a time; timeouts; ≲2 GB (compute rules from the SFM folder apply if any numerics are run here).
