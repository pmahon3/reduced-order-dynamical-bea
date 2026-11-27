# Prior-art pass on the projection criterion (Proposition "projection criterion", `paper/core.tex` §4, label prop:projection)

reviewed: false. Pass requested by the user 2026-11-21 ("run the pass"). The proposition was written 2026-11-20, after the
hostile pass of 2026-11-19 (`AUDIT_pure_2026-11-19.md`, `SCOUT_prior_art_2026-11-19.md`), so it inherits nothing from it.

## Target, verbatim in substance
Full model: Markov dynamics, generator L_θ, unique mixing stationary law π_θ on (x, z), x recorded, z hidden. An intervention d
perturbs the generator to L_θ + hK_d. Score of d: B_d = K_d*π_θ/π_θ. For a recorded observable A,

  ⟨A, P_θ d⟩ = ∫₀^∞ E_θ[A(X_t) B̂_d] dt,   B̂_d = E_θ[B_d(X₀, Z₀) | X_[0,∞)],

i.e. the response of A is the time-integrated correlation of A with the score projected onto the recorded path. If the pair
(law of the recorded path, B̂_d as a functional of it) is constant on the fibre of the reduction ρ, the response is identified
from the record (P_θ d ∈ 𝒜_ρ). A change of hidden coordinates leaves the pair unchanged for an intervention that commutes with it.
Proof in the paper: Agarwal's 1972 response formula, then the tower property (A(X_t) is measurable w.r.t. the recorded path).
The paper glosses it: "the record fixes the response exactly to the extent that it fixes the projection of the score onto the
recorded path", and treats equilibrium, ε = 0 slow–fast and recorded pushes as specialisations.

## Pre-registered before any agent ran
- **Hand reading (compute → explain).** The proof is three lines: response = correlation with a score, then condition on what is
  observed. A three-line proof from two standard identities is weak evidence of novelty. Candidate owners I suspect, to be
  checked and not assumed: (i) likelihood-ratio / score-function sensitivity (d/dh E_h[A] = E[A · ∂_h log p_h]) combined with
  Fisher's identity / the missing-information principle (observed-data score = conditional expectation of the complete-data
  score given the observed data; Fisher 1925, Dempster–Laird–Rubin 1977, Louis 1982); (ii) coarse-grained or partially observed
  response theory (e.g. Basu–Helden–Krüger 2018, flagged in the 2026-11-19 scout); (iii) Mori–Zwanzig projection response;
  (iv) causal identification of interventional effects from observational marginals.
- **Prior:** P(formula owned in print) ≈ 0.8; P(the fibre-constancy / identification reading also owned) ≈ 0.5.
- **Verdict rule.** OWNED if the identity (response of an observed functional = correlation with the conditional expectation of
  the full score given the observations) is in print in any field, in any notation, stationary or not. PARTLY OWNED if the
  identity is owned but its use as an identification criterion relative to a reduction is not found. NOT FOUND only after the
  fields above and response theory, filtering/HMM sensitivity, Malliavin/Girsanov sensitivity and causal inference are searched;
  NOT FOUND is a weak negative and is never upgraded to "novel" without the nearest neighbour read past the abstract.

## Agents
- Scout (sonnet, literature-scout brief): `SCOUT_projection_2026-11-21.md`.
- Audit (opus, /audit pure v2.1, independent; not given the hand reading above): `AUDIT_projection_2026-11-21.md`.

## Outcome
### Scout (sonnet): PARTLY OWNED (`SCOUT_projection_2026-11-21.md`)
### My check of the scout's two strongest owners (arXiv PDFs read at the cited equations, 2026-11-21; in `literature/`)
- **Müller–Basu–Sollich–Krüger 2020, arXiv:2005.05169** [section: pp. 3–4, Eqs. (5)–(11)]. Eq. (8): coarse-grained entropy
  production S'_h(Ω) = (1/P_eq(Ω)) ∫_Ω s'_h(ω) p_eq(ω) Dω, i.e. the conditional average of the micro action over micropaths in
  the coarse path Ω; Eq. (9): ⟨O⟩^(1) = ⟨S'_h O⟩_eq. Eq. (11) does the same for the time-symmetric part D'. **Scope:** for
  Eq. (8)–(9) they assume the perturbation acts on coarse variables (ν(x) = V(X)), so at linear order the conditioning is
  trivial there; the conditional-average device is used non-trivially at second order. The scout's "owns the identity in
  equilibrium" is right about the device, slightly generous about the linear case of this paper.
- **Basu–Helden–Krüger 2018, arXiv:1707.00932** [section: Eqs. (3)–(6) and the closing discussion]. Eq. (4): first-order
  response of a macro-observable = Σ_ij S'_ij P^eq_ij O(j), with S'_ij the average of the micro action over micropaths
  connecting macrostates i → j (Eq. 3), for a general perturbation (Fig. 1 perturbs a link inside a merged macrostate).
  That is the projection identity at linear order, equilibrium start, two-time coarse paths. They also state the
  identification-type corollary in its simplest case: "V = V(X) is a sufficient condition" for predicting responses from
  coarse transition rates, and note it is "not necessary".
- **Reading.** The identity is owned in equilibrium, including perturbations on hidden degrees of freedom (BHK 2018). Its
  stationary non-equilibrium form follows by replacing the equilibrium action with Agarwal's formula: a routine step. The
  "response computable from coarse data" corollary is owned in its sufficient-condition form (V coarse). What remains not
  found is only the phrasing relative to a reduction: "constant on the fibre of ρ ⇒ in 𝒜_ρ". That is a restatement of the
  same sufficient condition in the note's vocabulary, so it does not count as a separate result. Registered prior
  (0.8 formula owned) held.
### Audit (opus, independent): KNOWN / PARTLY OWNED with no substantive residual; REJECT-LIKELY (`AUDIT_projection_2026-11-21.md`)
- Owners at equation level: Hairer–Majda 2010 Thm 2.3, (2.4)–(2.5); Glynn–Olvera-Cravioto 2019 (1.2)–(1.5), Thm 2.10;
  Basu–Helden–Krüger 2018 (2)–(6), full text. Fisher/Louis identity via secondary sources. Agarwal 1972 unread.
- **Correctness findings (reversal candidates, NOT yet propagated):** (a) the gloss "exactly to the extent" asserts an "only
  if" the proof does not give; counterexample claimed on Example C's α–δ fibre (pair differs, response equal);
  (b) the equilibrium sentence after prop:eq names the static score β(V − EV) where the proposition's score is −βLV;
  (c) an exact iff follows from Fisher's identity on the stationary law. Hypotheses: "mixing" too weak (needs a solvable
  Poisson equation, B ∈ L², differentiable stationary law).
- My hand check (2026-11-21): (a) the map from projected score to response is a time integral and is many-to-one, so the
  "only if" fails in general; counterexample numbers not yet checked. (b) For overdamped Langevin with U → U − hV,
  K_d = ∇V·∇ and K_d*π = −βπLV, so B_d = −βLV; β(V − EV) is the static score. Agreed.
- **Reversal check: CONFIRMED on (a), (b), (c)** (`PROJECTION_REVERSAL_CHECK.md`, own scripts; counterexample reproduced:
  response −1.085648148 at 7 trade points, projected-score kernel 0.505608 vs 0.489112). Repair PINNED by the user;
  proposed text in `projection_repair_proposal.md`; paper not edited.
### Verdict on the pass
Not novel. The formula is owned (BHK 2018 in equilibrium; Hairer–Majda and Glynn–Olvera-Cravioto for the response formula;
Fisher/Louis for the conditioning). Registered prior held. Do not claim.
