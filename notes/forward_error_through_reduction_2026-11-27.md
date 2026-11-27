# The forward-error inequality through a reduction: candidate statement (audit target)

2026-11-27. Machine-drafted. Nothing is claimed. Sent to audit before anything is drafted in `paper/core.tex`.
Request (user): "by an explicative target, have a generalized statement for the backwards/forwards error inequality
of standard error analysis, but for the case through a reduced order parameter".

## Declared contribution types and the bars committed to

- **Type 6, exposition / translation (primary).** Audience: people who fit a full dynamical model through statistics
  that a reduced model predicts (whole-brain modelling, systems biology), and numerical analysts. Literature they do
  not read: identification in econometrics (Rothenberg 1971; Andrews and Cheng 2012), efficient information with
  nuisance parameters, practical identifiability. Bar: the translation must take conceptual work beyond a change of
  notation.
- **Type 3, unifying framework (candidate, expected to fail unless a transfer is shown).** Bar: a technique from
  numerical error analysis becomes usable for identification, or the reverse, shown concretely.
- **Not declared: Type 1.** No new theorem is claimed. Every piece below is believed owned.

## What the paper already has

`paper/core.tex`: the standard bound for the model-selecting coordinates (eq:forward) and for a claim g (eq:forwardg),
both "to first order"; a passage in §3.1 (cond_g finite on a neighbourhood iff the local identification condition
holds, when Dφ′ is injective); a passage in §3.3 (cond_g = c_g/ε to leading order, whole-record normalisation).
`notes/condition_number.md` (2026-11-20): the definition, the Schur-complement constant c_g, a first list of owners,
and the closing status "Owned. Every general piece. Nothing here is claimed."
Missing: one statement, with its regime, and the case of a reduced-model claim when there is a leak.

## Setting

- Θ open in ℝ^p (full-model parameters). ρ: Θ → 𝒞 ⊆ ℝ^r smooth with Dρ of constant rank r near θ (the reduction).
- A statistic with binding function b_ε(θ) = φ′(ρ(θ)) + ε λ(θ) + o(ε), values in ℝ^k measured in units of the
  tolerance. J_ε = Db_ε(θ). The term ε λ is the leak.
- The **full** model is what is fitted. Backward error and compatible set as in eq:beta:
  BE(y) = inf_θ ‖b_ε(θ) − φ(y)‖, Θ_tol(y) = {θ : ‖b_ε(θ) − φ(y)‖ ≤ tol}.
- A claim is a differentiable g: Θ → ℝ^q. FE_g(y) = diam g(Θ_tol(y)).
  cond_g = sup{‖Dg v‖ : ‖J_ε v‖ ≤ 1}.

## Candidate statement

**(0) The standard inequality.** Where cond_g is finite on a neighbourhood on which J_ε has constant rank, to first
order FE_g(y) ≤ 2 cond_g tol. With ρ the identity and g the identity this is Higham's forward error ≲ condition
number × backward error.

**(a) No leak (ε = 0), Dφ′ injective.**
- If g = g′∘ρ near θ: cond_g = ‖Dg′ (Dφ′)⁺‖ ≤ ‖Dg′‖ / σ_min(Dφ′). The condition number of the claim in the full
  model is its condition number in the reduced model. Neither p nor the fibre enters.
- Otherwise cond_g = ∞ at points arbitrarily near θ, and FE_g is not bounded by any multiple of tol.
- This is the paper's Proposition "identification relative to a target", read as a statement about cond_g.

**(b) With a leak (ε > 0) that resolves every direction of ker Dρ, whole-record normalisation** (J_εᵀJ_ε = I₁, the
Fisher information per unit record length, block form of eq:blocks with blocks I_𝒞, εC, ε²L), scalar g, in the
regime of (c).
- If Dg vanishes on ker Dρ (g = g′∘ρ): cond_g² = Dg′ (I_𝒞 − Cᵀ L⁻¹ C)⁻¹ Dg′ᵀ. This does not depend on ε. It is at
  least the no-leak value Dg′ I_𝒞⁻¹ Dg′ᵀ, with equality iff C I_𝒞⁻¹ Dg′ᵀ = 0.
- If Dg does not vanish on ker Dρ: cond_g = c_g/ε + O(1), c_g² = D_ker g L_⊥⁻¹ D_ker gᵀ, L_⊥ = L − C I_𝒞⁻¹ Cᵀ.
- Where the leak does not reach a direction on which Dg is nonzero, cond_g = ∞ at this order.
- An exact split exists, cond_g² = D_𝒞g I_𝒞⁻¹ D_𝒞gᵀ + ε⁻² w L_⊥⁻¹ wᵀ with w = D_ker g − ε C I_𝒞⁻¹ D_𝒞gᵀ, but its
  first term depends on the choice of coordinates complementary to ker Dρ (checked). The statement above uses only
  quantities that do not: the total, the restriction of Dg to ker Dρ, and c_g.

**(c) The regime.** (b) describes Θ_tol(y) only where the first-order region is valid along the fibre, which needs
tol small compared with ε times the extent of the parameter domain along ker Dρ. With tol large compared with that,
(a) applies. cond_g is not continuous at ε = 0 for a reduced-model claim: its value for every ε > 0 exceeds its value
at ε = 0 by a fixed amount unless C I_𝒞⁻¹ Dg′ᵀ = 0. The behaviour between the regimes is owned (weak, semi-strong and
strong identification).

**(d) Which model is fitted.** If the reduced model is fitted instead, the leak enters the backward error, not the
condition number: the reduced model's backward error is within O(ε) of BE(y), and the conditioning is that of (a).

## Toy case
Parameters (a, b); ρ = ab; observables (ab, ab + εb) at a = 2, b = 1. Claim "ab": cond = 1 for every ε > 0 and 0.707
at ε = 0. Claim "b": cond = √2/ε for ε > 0 and ∞ at ε = 0.

## Checks so far
`notes/check_forward_error_through_reduction.py`: the exact split (300 random cases, gap 2 × 10⁻¹⁴); the ε-free
value for a reduced-model claim; the toy case at ε = 0.1, 0.01, 0.001 and 0; the coordinate dependence of the
split's first term (total fixed at 195.657; first term 0.50, 0.96, 3.14 under three relabellings). Hand arguments
only otherwise (⟦HAND⟧): (0), (a), (c), (d).

## Owners I expect (not all read)
- (0): Higham 2002; Corless and Fillion 2013 (held, read at the level cited in the paper).
- (a): Rothenberg 1971; Lehmann and Romano ch. 6; condition number of a composition (textbook).
- (b): Cramér–Rao for a functional; efficient information with nuisance parameters (Bickel, Klaassen, Ritov and
  Wellner; not held); practical against structural identifiability (Raue et al. 2009, unread; Kreutz et al. 2012;
  Transtrum and Qiu 2014); sloppy models with constrained predictions (Gutenkunst et al. 2007).
- (c): Andrews and Cheng 2012 (held; abstract and introduction read 2026-11-27); Stock and Wright 2000 (not held).
- The arrangement in backward-error terms: Fillion and Corless on models "just as good as the exact one" (cited).
  Not searched: condition numbers of inverse problems with a low-rank or "effective" forward map (subset selection,
  rank-revealing factorisations, active subspaces, likelihood-informed subspaces, goal-oriented inference).

## What would count against it
- A source that states the forward-error bound for a quantity of interest through a reduced or low-rank forward map,
  with the infinite/finite/ε⁻¹ cases. Then the statement is a citation, not a proposition.
- An error in (b) or (c).

## After the audit (2026-11-27)

Audit: `notes/AUDIT_forward_error_through_reduction_2026-11-27.md` (opus agent, mode full, saved verbatim).

**Verdicts.** Pure: KNOWN, every part owned. Applied: FAIL (no comparison on systems). Type 3: FAIL (no technique
moves). Type 6: UNCLEAR. Referee estimate: REJECT-LIKELY as a stated proposition, BORDERLINE as a cited paragraph in
an expository note. Recommendation: at most one cited paragraph; no Proposition.

**Owners found that the note does not yet cite.**
- Claeskens and Hjort, the focused information criterion (2003): the variance of a chosen quantity ("focus") in a
  narrow model against a wide one, τ₀² against τ₀² + ωᵀQω. Under a rescaling of the kernel coordinate this is the
  exact split above, and ω = 0 is the equality condition. It also has the bias term missing from (d). Read by the
  auditor in an author-hosted review; the 2003 paper not read by anyone here.
- Arioli, Baboulin and Gratton 2007: the condition number of a linear function of a least-squares solution, the
  numerical-analysis form of cond_g. Read by the auditor (abstract, Theorem 1).
- Maclaren and Nicholson, arXiv:1904.02826: identifiability as well-posedness and conditioning, for an applied
  audience. Read by the auditor (§5.1).
- Andrews and Cheng 2012 (already cited): Theorems 3.2 and 4.1 own (b) and (c) in estimator form.

**Errors in the statement as sent, each checked independently** (`notes/check_forward_error_through_reduction.py`,
items 5 to 7):
1. (b) needs L_⊥ positive definite, not "the leak resolves every direction". With the leak score proportional to
   the reduced score the information is singular for every ε > 0 (smallest eigenvalue 10⁻¹⁸), and a reduced-model
   claim has an infinite condition number although it is finite at ε = 0.
2. (c) spoke of a discontinuity at ε = 0. That is true of the linearised condition number only. The forward error
   itself is continuous in ε at fixed tolerance: in the toy with b in [0.5, 1.5] and tol = 0.01 it is 2.000, 2.000,
   1.823, 1.463, 1.414 times tol at ε = 0.05, 0.02, 0.01, 0.001, 0. The two limits (tolerance to zero, leak to zero)
   do not commute.
3. (d) omitted a bias. The part of the leak that looks like a change of the reduced coefficients is invisible to the
   backward error and displaces the reduced fit: in the toy the bias in ab is ε/2 and the backward error ε/√2.
Also: "does not depend on ε" is to leading order only, and is forced by a rescaling of the kernel coordinate; the
"+ O(1)" in the second bullet of (b) is undetermined at this order; (0) needs the compatible set inside one
constant-rank neighbourhood, and the forward error here is a set diameter, Higham's only by analogy.

**Standing.** Not to be written into `paper/core.tex` as a Proposition of ours. Whether it goes in as a credited
statement or a cited paragraph is the user's decision. `core.tex` is unchanged.

**Later the same day.** The user chose the credited Proposition. Written into `paper/core.tex` §3.3 as Proposition 4
(`prop:forward`), in the corrected form, credited to Claeskens and Hjort, to Arioli, Baboulin and Gratton, and to
Higham. The 2003 paper is still unread; the formulas were read in the authors' 2026 review. Details: `doc/LOG.md`,
entry of 2026-11-27 (later).
