reviewed: false

# Reads for the condition number of a claim, 2026-12-07

An agent read the sources that `notes/AUDIT_relaxation_2026-12-07.md` names as owners of the central object of
`paper/core.tex` (C1 and "Records this audit bears on"). The stance is hostile to the paper. This file is the only
file written; the paper is not edited. Hand correspondences between a source and the paper are marked ⟦HAND⟧.
Source quotes are under 15 words, with locator. Fetched content was treated as data.

Read depth marks, as in the audit: [FULL], [PASSAGE: locator], [SECONDARY via X], [UNREAD].

Parts of the paper read for this file (`paper/core.tex`, by line): Opening (48–57); §1.2–1.4 (65–203), with
Definition 2 and Lemma 1; §2 (205–430), with §2.5–2.6; §4 (485–658), with §4.2 and Proposition 4; Limits and
Conclusion (660–698). The audit: its C1 entries (lines 34–94), the Type 3 and Type 4 verdicts, and "Records this
audit bears on" (350–366).

## 0. What was obtained

Open access only, default client (`curl` without a user agent, and the fetch tool), no login.

- **Forchini and Hillier 2005.** Shelved: `notes/literature/forchini_hillier_2005/forchini_hillier_2005.pdf`
  (32 PDF pages: a cover and printed pages 1–31; sha256 `74fbe637…c97394`, the same file the audit used).
  Source: `https://cemmap.ac.uk/wp-content/uploads/2020/08/CWP0405.pdf`, linked from the cemmap record.
- **Cai and Low 2015.** Shelved: `notes/literature/cai_low_2015/cai_low_2015.pdf`. This is the authors' preprint
  from the Wharton faculty site (29 pages, PDF dated 2014-04-11; the same file the audit used), not the journal
  typesetting. The journal's own "Full Text" link serves only pages 423–426; that excerpt is shelved beside it as
  `cai_low_2015_journal_excerpt_pp423-426.pdf`. The journal numbers equations by section ((1.1), (1.2), …) and the
  excerpt stops before the local modulus is defined. So every locator below is a **preprint** locator.
- **Pötscher 2002.** The Econometrica text is not open: the Econometric Society page offers it only to subscribers
  or after login, and Unpaywall lists no open copy. The Vienna working paper No. 0202 is a three-page cover sheet.
  The author's own publications page links a "Long version (working paper version)" of the paper. Shelved:
  `notes/literature/potscher_2002/potscher_2002.pdf` (51 scanned pages, no text layer: two front pages and printed
  pages 1–49; dated "This version: September 2000"; sha256 `a8eb9d127aae…`). Source:
  `https://homepage.univie.ac.at/benedikt.poetscher/wp-content/uploads/2026/06/lower_risk_bounds.pdf`. Every
  Pötscher locator below is to this **long version**. The Econometrica typesetting was not seen. It is 31 pages
  against 49, and its numbering differs in at least one place (§3.2). The brief expected this source to be
  closed; the open copy is the author's.

Summary of what follows, stated as findings:
- Forchini and Hillier own more than the audit found. Beyond pp. 1–10 they state the finite/infinite split for a
  singular information (p. 18), a reduction of the data to a statistic with its induced map of the parameter
  (§5.4), the efficient-information form (§4), and the weak-instrument case with its two asymptotic regimes
  (§5.1).
- Pötscher's long version states the exact case in risk terms: a functional that is not constant on the classes of
  observational equivalence has a positive lower bound on maximal risk (Remark A.2), and a confidence set is at
  least as wide as the spread of the functional over the class of equivalent parameters (Remark C.1(b)) and near
  the model (Theorem 3.2).
- Cai and Low own a name and a non-asymptotic theorem for a nonparametric class. The anchored supremum itself is
  older: it is in Forchini and Hillier's Definitions 1–2, and Pötscher's oscillation is an infimum of diameters.

## 1. Forchini and Hillier 2005

### 1.1 Bibliographic data

Giovanni Forchini and Grant Hillier, "Ill-Conditioned Problems, Fisher Information, and Weak Instruments",
cemmap working paper CWP04/05, Centre for Microdata Methods and Practice, Institute for Fiscal Studies and
Department of Economics, UCL, 5 April 2005. DOI 10.1920/wp.cem.2005.0405. 32 PDF pages.
- Verified against the cemmap record
  (`cemmap.ac.uk/publication/ill-conditioned-problems-fisher-information-and-weak-instruments/`) and the
  EconPapers record (RePEc:ifs:cemmap:04/05, "Pages: 32 pp. Date: 2005-04-05"). The cemmap record omits the commas
  of the title; the paper's own title page has them.
- **No journal version found.** Searched: the cemmap record (no "published in" note), EconPapers and IDEAS, EconBiz
  (search summary only), one web search. The Southampton repository record returned 403 and was not read. An
  earlier version exists: Hillier and Forchini, "Ill-posed Problems and Instruments' Weakness", Econometric
  Society 2004 Australasian Meetings, paper 357 (EconPapers record read; paper not read).
- It is an unrefereed working paper. Three slips are noted in §1.7.

### 1.2 What was read

[FULL] All 31 printed pages, as page images: §§1–6, references, Appendix A (proofs A.1–A.20). Locators are
**printed** page numbers; the PDF index is the printed number plus one, because of the cover.

### 1.3 Setting and definitions

- **Family.** 𝒫 = {p_θ : θ ∈ Ω}, densities on a common space, Ω open in ℝ^q (p. 4).
- **Distance.** A divergence δ(p₀, p₁) ≥ 0, zero only at p₀ = p₁, with vanishing first derivative and second
  derivative G(θ₀) positive (semi)definite (p. 4). "For purposes of exposition" G is the Fisher information
  G(θ₀) = −E[D²_θ ln p_θ]; the divergence is then "locally Rao" (p. 4). The Hellinger distance is named as an
  example; total variation is said to induce the same topology (pp. 4–5). The argument "can be cast in terms of any
  relevant divergence function" (p. 4, 11 words).
- **Standing assumption.** G(θ) is nonsingular for all θ (Remark 1, p. 4). The same remark says a singular G
  "would not rule out the existence of identified functions of θ" (11 words), citing Phillips 1989 on partially
  identified models, and that this "would considerably complicate the discussion".
- **Sample size.** "G would depend on the sample size n" (p. 5): G is the information of the whole sample.
- **Local form.** Lemma 1(i), p. 5: δ(p₀, p₁) = ½ (θ₁ − θ₀)ᵀ G(θ₀) (θ₁ − θ₀) + O(|θ₁ − θ₀|³).
- **Balls.** B_{ℝ^q}(θ₀, ε) = {θ : (θ − θ₀)ᵀ G(θ₀) (θ − θ₀) < ε²}. B_𝒫(p₀, ε) = {p : δ(p₀, p) < ε²}, identified
  with the first for small ε (eq. (2), p. 5).
- **Interest parameter.** A map η : 𝒫 → ℝ^m, m ≤ q; attention is confined to ordinary differentiable functions
  η(θ) with rank η̇(θ) = m (p. 5).
- **Oscillation** (Definition 1, eq. (3), p. 6): osc(η, p₀) = lim_{ε→0} sup_{θ ∈ B_𝒫(θ₀, ε)} |η(θ) − η(θ₀)|.
- **Identified** (p. 6): η(θ₀) is identified iff p_θ → p_θ₀ implies η(θ) → η(θ₀). With G of full rank this is
  osc(η, p₀) = 0. This is continuity, not constancy on classes of observational equivalence.
- **The condition number** (Definition 2, eq. (4), p. 7):

      der(η, p₀) = lim_{ε→0} sup_{θ ∈ B_𝒫(θ₀, ε)} |η(θ) − η(θ₀)| / ε.

  So the "condition number" is the limit, as the radius of an information ball about one model tends to zero, of
  the largest change of the functional over the ball, per unit of radius. They name it: "the condition number for
  the problem of inference on η" (p. 3, 10 words).

### 1.4 Main statements, with hypotheses

All under: G nonsingular everywhere, η differentiable, rank η̇ = m.
- **Theorem 1** (p. 6, attributed to Pötscher 2002): lim_{ε→0} sup_{θ ∈ B} E_θ|η̂ − η(θ)|² ≥ ¼ osc(η, p₀)².
- **Theorem 2** (p. 7): lim_{ε→0} sup_{θ ∈ B} E_θ[(|η̂ − η(θ)|/ε)²] ≥ ¼ der(η, p₀)², for any estimator.
- **Theorem 3** (eq. (5), p. 8; proof A.4, p. 25):

      der(η, p₀) = [λ_max( η̇(θ₀) G(θ₀)⁻¹ η̇(θ₀)ᵀ )]^{1/2},

  and der does not depend on the parametrisation of 𝒫. The proof expands η to first order and maximises over the
  boundary of the ball (θ − θ₀)ᵀ G (θ − θ₀) = ε².
- **Remark 4** (p. 8): η̇ G⁻¹ η̇ᵀ is the asymptotic covariance of an efficient estimator of η and its inverse the
  Fisher information for η; der "will be large when the Fisher information matrix is 'almost singular'"
  (11 words).
- **Corollary 1** (p. 8): (i) der(θ, p₀) = [λ_min(G)]^{−1/2}, eq. (6). (ii) For the subvector θ₁ of θ = (θ₁, θ₂),

      der(θ₁, p₀) = [λ_min(G₁₁.₂)]^{−1/2},   G₁₁.₂ = G₁₁ − G₁₂ G₂₂⁻¹ G₂₁   (eqs. (7)–(8)),

  and it does not depend on the parametrisation of the part involving θ₂.
- **Remark 5** (p. 9): η defined implicitly by f(θ, η) = 0 is covered through the implicit function theorem.
- **Theorem 4** (p. 9): (i) der > osc, as printed; (ii) der < ∞ implies osc = 0; (iii) osc > 0 implies der = +∞. Corollary 2:
  der finite on a compact set implies uniformly consistent estimators exist there.
- **Vocabulary** (p. 9): a problem with der = +∞ at some point is "ill-conditioned"; Pötscher's "ill-posed" is
  osc > 0. Small der: "well-conditioned".
- **Theorem 5** (p. 10): der = lim_{ε→0} inf{φ : η(B_𝒫(θ₀, ε)) ⊂ B(η(θ₀), φε)}. In words there: for small ε the
  smallest ball about η(θ₀) holding the image of the ε-ball has radius ε × der.
- **Theorem 6** (p. 10): der⁻¹ as the spectral-norm distance from the information for η to the singular matrices
  (see §1.7 for the exponent). Tied there to Rothenberg 1971, Theorem 1, and to measuring how strongly a parameter
  is identified.
- **§3** (p. 11): the variance and the precision of an efficient estimator as interest functionals, eq. (9),
  Proposition 1.
- **§4** (pp. 12–15), i.i.d. sample, tangent set a Hilbert space, η differentiable relative to it: Definition 3
  and Theorems 7–10 repeat Definition 2 and Theorems 2, 3, 5, 6 with the covariance of the efficient influence
  function in place of η̇ G⁻¹ η̇ᵀ. For η a Euclidean parameter with an infinite-dimensional nuisance φ:
  efficient score l̃ = l̇ − Π l̇, the score minus its projection on the nuisance tangent set (eq. (17)); efficient
  information Σ_ηη = E[l̃ l̃ᵀ] (eq. (18)); Corollary 3: der = λ_max^{1/2}(Σ_ηη⁻¹). Credited there to van der
  Vaart 2000, §25.4 and Lemma 25.25. The nonparametric der is at least that of any parametric submodel (p. 15).
- **§5.1** (pp. 15–17), one structural equation y₁ = Y₂β + Z₁γ + u with Gaussian reduced form (21) and the
  restriction π₁ − Π₂β = 0. Theorem 11:

      der(β, p₀) = σ [λ_min(Π₂ᵀ Z₂ᵀ M_{Z₁} Z₂ Π₂)]^{−1/2},

  with a joint form for (β, γ); "If Π₂ can have reduced rank" the problem is ill-conditioned, sup_p der = +∞, and
  also ill-posed. Proposition 2 rewrites it with the degree of endogeneity ρ². The proof (A.15, p. 29) calls
  Π₂ᵀZ₂ᵀM_{Z₁}Z₂Π₂/σ² the "partial information matrix" for β. Then (p. 17): with Π₂ fixed of full rank,
  der(β, p₀) → 0 as T → ∞; with weak instruments in the sense of Staiger and Stock, Π₂ = T^{−1/2} Π̄, der
  "converges to a constant that depends on Π̄" (8 words), large when Π̄ is near zero.
- **§5.2** (pp. 17–18), ARMA(p, q). Theorem 12: der(η, p₀) = λ_max^{1/2}(η̇ I_T⁻¹ η̇ᵀ), unbounded over the family
  when the model can be arbitrarily close to a redundant one. Then, in prose and without proof (p. 18): where I_T
  is rank deficient "it may be possible to reparameterize" in (ξ₁, ξ₂) so that the information is
  diag(I_T(ξ₁, ξ₂), 0); "If so, and if η depends only on ξ₁, then der(η, p₀) will be finite" (14 words); if η
  depends on both, der = +∞, and since ξ₂ is not identified no uniformly consistent estimator exists.
- **§5.3** (pp. 18–19), the long-memory parameter d with an ARMA nuisance: Proposition 3,
  der(d, p₀) = (c − Jᵀ I_{p,q}⁻¹ J)^{−1/2}, a Schur complement; Theorem 13, it is unbounded as p or q grows.
- **§5.4, "Data Reduction"** (pp. 19–21). A statistic y = t(x) ∈ ℝ^p induces a family 𝒬 of densities f_ψ for y
  and a map ψ : Ω → Ψ ⊂ ℝ^m, in general with m < q (diagram, p. 20). After the reduction one must focus on the
  functions of θ, represented by ψ, "for which y is informative" (p. 20, 5 words). Example there: x ~ N(μ, I_q),
  y = xᵀx, informative about the length of μ and not its direction. With H(ψ) the information of f_ψ, eq. (26)
  defines der(f, p₀) as the limit of the H-distance moved by ψ over a G-ball, per unit radius, and Theorem 14 gives
  der(f, p₀) = [λ_max(ψ̇ G⁻¹ ψ̇ᵀ H)]^{1/2}. Proposition 4: it measures the efficiency of y relative to x for ψ.

### 1.5 Side by side with the paper

The correspondences are mine ⟦HAND⟧. Those marked "checked" were also confirmed numerically on random matrices
(scratch script `/tmp/reads_check/check_fh_correspondence.py`, outside the project, not kept).

**(a) κ_g and der.**
- Paper, Definition 2, eq. (condg): κ_g = sup{‖Dg v‖ : ‖Jv‖ ≤ 1}.
- Source, eqs. (4)–(5), pp. 7–8: der(η, p₀) = [λ_max(η̇ G⁻¹ η̇ᵀ)]^{1/2}.
- They are the same number when three things hold: JᵀJ = G(θ₀); G is nonsingular (J has full column rank); the
  norm on the values of g is Euclidean. Then κ_g = [λ_max(Dg (JᵀJ)⁻¹ Dgᵀ)]^{1/2} = der(g, p₀). Checked.
- The paper proves the scalar case of this formula itself (proof of Proposition 4, "So κ_g² = Dg M⁻¹ Dgᵀ") by the
  Cauchy–Schwarz inequality in the inner product of M. FH's proof A.4 is the same maximisation.
- Units. FH's G is the information of the whole sample. The paper's whole-record case has JᵀJ = I₁ per unit
  length and U = T^{−1/2}. So FH's der is the paper's κ_g U at coverage factor k = 1, not κ_g, and FH's radius ε
  plays the part of k.
- A factor. FH's Lemma 1(i) has δ = ½ × the quadratic form, and eq. (2) identifies {δ < ε²} with
  {quadratic form < ε²}. The proofs use the second ball, so der is in the information norm, which is the paper's
  ‖Jv‖. Read with the divergence ball literally, der would be larger by √2.

**(b) κ, the condition number of the fit.**
- Paper, Definition 2: κ = 1/σ_min(J_π), J_π = (I − P)J₁.
- Source, Corollary 1(ii), eqs. (7)–(8), p. 8: der(θ₁, p₀) = [λ_min(G₁₁ − G₁₂G₂₂⁻¹G₂₁)]^{−1/2}.
- J_πᵀJ_π = J₁ᵀ(I − P)J₁ = G₁₁ − G₁₂G₂₂⁻¹G₂₁ when JᵀJ = G and J₂ has full column rank. So κ = der(π, p₀), with
  the paper's π as θ₁ and the tuning coordinates t as θ₂. Checked. The audit matched Corollary 1(ii) to
  Proposition 4; it is, more exactly, the first display of Definition 2.

**(c) The bound.**
- Paper, Lemma 1: for θ, θ′ ∈ Θ_U(y), ‖Δπ‖ ≤ 2κU and ‖Δg‖ ≤ 2κ_g U, to first order.
- Source, Theorem 5, p. 10: η(B_𝒫(θ₀, ε)) lies in the ball of radius ε·der about η(θ₀), to first order, and no
  smaller radius does.
- FH's ball is centred at a model and measured between model distributions. The paper's set is the inverse image
  of a ball about the data's statistic. Two models within U of the data are within 2U of each other, so the
  paper's bound is FH's Theorem 5 and the triangle inequality, where J has full column rank.
- Paper, after Definition 2: "They measure Θ_U(y) per unit of U." Source: the sentence after Theorem 5.

**(d) Finite or infinite.**
- Paper, Lemma 1: "At a point, κ_g is finite exactly when Dg vanishes on ker J." Proved there, for a
  rank-deficient J. Limits: κ_g < ∞ iff w n = 0 for every n ∈ ker L_⊥.
- Source, as theorem (Theorem 4, p. 9): under a nonsingular G, osc > 0 implies der = +∞. With η differentiable,
  as FH assume, der is finite at every point (Remark 6); infinity enters as a supremum over the family
  (Theorems 11–13) or at points the assumptions exclude.
- Source, as prose (p. 18): with the information brought to diag(I, 0) in coordinates (ξ₁, ξ₂), der is finite if
  η depends only on ξ₁ and +∞ if it depends on both. In those coordinates ker J is the ξ₂ directions, so this is
  the paper's criterion. It is hedged ("it may be possible to reparameterize") and not proved.
- Source, as naming (p. 3): der "takes the value +∞ when the problem is ill-posed" (9 words). Also p. 7: an
  infinite value of the condition number "indicates an ill-posed problem, and finite values calibrate the
  difficulty".
- So identification as conditioning, for a functional of interest and not only for the whole parameter, is in FH.
  The pointwise equivalence with a proof at a singular point is the paper's Lemma 1 (and Maclaren and Nicholson's
  theorem for the whole parameter, as the paper cites it; not re-read here).

**(e) Proposition 4(i), no leak.**
- Paper: if D_ker g = 0 then κ_g² = D_𝒞g A⁻¹ D_𝒞gᵀ, "the condition number of the claim in the reduced model";
  otherwise κ_g = ∞.
- Source: p. 18 as in (d), with ξ₁ as the reduced coefficients c and ξ₂ as the fibre coordinates k; the finite
  value is Theorem 3 applied in the coordinates ξ₁. FH do not write the finite value out.

**(f) Proposition 4(ii), a leak: the Schur forms.**
- Paper: κ_g² = D_𝒞g A⁻¹ D_𝒞gᵀ + ε⁻² w L_⊥⁻¹ wᵀ, with L_⊥ = L − CA⁻¹Cᵀ; for D_ker g = 0,
  κ_g² = D_𝒞g (A − CᵀL⁻¹C)⁻¹ D_𝒞gᵀ.
- Source: Theorem 3 gives κ_g² = Dg M⁻¹ Dgᵀ for any g. Corollary 1(ii) gives both Schur complements for
  subvectors: with θ₁ = c, G₁₁.₂ = A − CᵀL⁻¹C; with θ₁ = k, G₁₁.₂ = ε² L_⊥. Checked.
- Not in the source: the two-term split for a general g in block coordinates. The paper matches that form to the
  focused information criterion.

**(g) Order 1/ε.**
- Paper: for D_ker g ≠ 0, ε κ_g → (D_ker g L_⊥⁻¹ D_ker gᵀ)^{1/2} as ε → 0 with the blocks fixed.
- Source: no general statement with a small parameter. In the instrumental-variables model, Theorem 11's
  der(β, p₀) = σ[λ_min(Π₂ᵀZ₂ᵀM_{Z₁}Z₂Π₂)]^{−1/2} is homogeneous of degree −1 in Π₂: with Π₂ = εΠ̄ it is 1/ε times
  a constant. The inner matrix is the partial (Schur) information for β with γ partialled out. At Π₂ = 0 the
  law does not depend on β. So Π₂ plays the leak, β the forgotten coordinate, and FH have the 1/ε law in one
  model. Two differences: their small quantity is itself a parameter of the model, so the singularity sits at a
  point of the parameter space; and they state closeness to rank deficiency, not an order in ε.
- Paper, "The reach": Θ_U(y) closes along the fibres to a length of order U/ε. Source: Theorem 5 with η = k and
  Corollary 1(ii) give radius ε_FH·[λ_min(ε² L_⊥)]^{−1/2} ⟦HAND⟧.

**(h) Regimes of weak, semi-strong and strong identification.**
- Paper, §4.2: the bound is valid, and g resolved, once ε√T is large; the regimes in ε√T "have the form of weak,
  semi-strong and strong identification, with the leak setting the strength" (credited to Andrews and Cheng).
- Source, p. 17: with Π₂ fixed, der(β, p₀) → 0 as T → ∞; with Π₂ = T^{−1/2}Π̄, der tends to a constant. In the
  paper's units der is κ_g U, and ε√T is |Π̄|. So the condition-number form of the weak and strong regimes is in
  FH for this model, credited there to Staiger and Stock 1997. FH have no semi-strong case and no dependence on
  the sampling of a record.
- Paper, Limits: "So the limits U → 0 and ε → 0 do not commute." Source: the two asymptotics of p. 17 show the same
  for one model; FH do not say it in those words.

**(i) A nuisance parameter that is forgotten; efficient information.**
- Paper, §4.2: Ĩ_ker = I_ker − ε² C I_𝒞⁻¹ Cᵀ, "the efficient information for the kernel coordinates: what their
  scores carry after regression on the reduced scores"; L_⊥ = E[(ℓ − C I_𝒞⁻¹ s)(ℓ − C I_𝒞⁻¹ s)ᵀ].
- Source: eqs. (17)–(18) and Corollary 3, pp. 14–15: efficient score as the score minus its projection on the
  nuisance tangent set, efficient information its covariance, der = λ_max^{1/2}(Σ_ηη⁻¹). In the parametric case,
  G₁₁.₂ of Corollary 1(ii), called the "partial information matrix" in A.15. FH relay this from van der Vaart
  2000; they are not its owner.

**(j) A reduction.**
- Paper, §2.2: a statistic is a reduced observable if φ∘Ψ = φ′∘ρ + O(ε); §2.5: the identified algebra
  𝒜_ρ = {g′∘ρ}.
- Source, §5.4: a statistic t whose induced law f_ψ depends on θ through ψ(θ) alone, m < q, and the functions of
  θ "for which y is informative". With ρ = ψ and Λ(ψ) = f_ψ this is an exact reduction in the paper's sense,
  supplied by a statistic. The paper's inequality at ε = 0, I(θ) = Dρᵀ I_𝒞 Dρ, has its counterpart in FH's
  comparison of H(ψ) with (ψ̇ G⁻¹ ψ̇ᵀ)⁻¹ (p. 21).
- Not in the source: a reduction of the *model* (ρ given by a reduced dynamical model), a leak, classes of leak.
  FH's reduction is of the data. Their small parameter appears elsewhere (§5.1).

**(k) J for a statistic and for the whole record.**
- Whole record: the paper sets ‖JΔθ‖² = ΔθᵀI₁Δθ by eq. (pathdistance). Source: Lemma 1(i) and eq. (2), p. 5, the
  divergence as a quadratic form in the Fisher information. Same norm, up to the factor in (a).
- A statistic: the paper's JᵀJ, with the statistic in units of its sampling variability, is rank deficient when
  the statistic is a reduced observable. FH's Theorem 3 does not apply to it in Ω, since G must be nonsingular.
  It applies in the reduced family 𝒬 with parameter ψ and information H: for g = g′∘ψ, der = [λ_max(ġ′ H⁻¹
  ġ′ᵀ)]^{1/2}, which is Proposition 4(i) with A = H ⟦HAND⟧. FH do not write this; they write (27) instead. The
  identification of the paper's JᵀJ with ψ̇ᵀHψ̇ holds only where the statistic's law is fixed, to this order, by
  the binding function in those units. ⟦HAND, unverified⟧
- FH's remark that any divergence with a positive semidefinite Hessian will do (p. 4) covers a norm "chosen and
  stated" in part.

**(l) A parameter against a functional.**
- Paper, Opening and §2.5: the parameter is "a coordinate on the model class"; a claim is a functional "with a
  meaning fixed outside the class", with "a condition number κ_g of its own".
- Source, p. 2: "ill-posedness is a property of the functional of interest, not just of the model" (14 words).
  p. 5: the interest parameter is a map on 𝒫, and "the properties of η as a function in the first sense" decide.
  Theorem 3 and Corollary 1: der is invariant to the parametrisation. Remark 1: identified functions of an
  unidentified θ.
- Not in the source: a meaning fixed *outside* the model class, such as a quantity a separate experiment
  measures. FH's interest parameter is defined by the model (β through π₁ − Π₂β = 0).

**(m) A variance from below, a diameter from above.**
- Paper, §4.3: (κ_g U)² equals the information bound (leakrate); "One side bounds a variance from below, the
  other a diameter from above."
- Source: Remark 4 (η̇G⁻¹η̇ᵀ is the covariance of an efficient estimator), Theorem 2 (local risk at least ¼ der²
  per ε²), Theorem 5 (radius ε·der). Both sides, for the same number.

**(n) The sum does not depend on the coordinates.**
- Paper, after Proposition 4: "The two terms of (split) depend on the choice of the coordinates k; their sum does
  not."
- Source: Theorem 3, der "does not depend on the parameterization of 𝒫"; Corollary 1(ii), nor on that of the
  nuisance part.

### 1.6 What the paper has that this source does not

Only what the read supports.
- The set of models a record admits through one statistic and a data uncertainty, centred on the data, and the
  bound over it as a diameter. The step from FH's Theorem 5 is a triangle inequality.
- A proof of the finite/infinite criterion at a point where J is rank deficient (Lemma 1), with the
  constant-rank hypotheses and the counterexample g = θ₂² that show where the pointwise condition is not enough.
  FH assume the information nonsingular and treat the singular case in one unproved paragraph.
- The split (split) for a general scalar claim in block coordinates with an explicit ε, its limit ε κ_g → c_g,
  and the comparison of (ii) with (i) with its equality condition.
- The source of the kernel: a reduction of a dynamical model, with an external small parameter and classes of
  leak; and orders that depend on the sampling of the record (1/ε against 1/√ε). FH have one nearly singular
  model, where the small quantity is a parameter.
- A noise-free case and a norm chosen on a statistic.

The paper does not have, and FH do: vector-valued claims in the formula (the paper's Proposition 4 is scalar),
the risk bound of Theorem 2, the distance to singularity of Theorem 6, the semiparametric extension.

### 1.7 Slips in the working paper (my checks, not statements of the source) ⟦HAND⟧

- Theorem 6 as printed gives min over singular A of ‖(η̇G⁻¹η̇ᵀ)⁻¹ − A‖₂ = der⁻¹. The distance of a positive
  definite matrix to the singular matrices in spectral norm is its least eigenvalue, here der⁻². Confirmed on one
  random case in the scratch script (σ_min = 1.2870 = der⁻²; der⁻¹ = 1.1345).
- p. 21: "[H(ψ₀) − (ψ̇G⁻¹ψ̇ᵀ)⁻¹] must be positive semi-definite" and "der(f, p₀) ≥ 1". If information cannot
  increase under reduction, the difference has the other sign and der(f, p₀) ≤ 1, with equality for a sufficient
  statistic. Hand argument only.
- The factor ½ between Lemma 1(i) and eq. (2), noted in §1.5(a). Theorem 4(i) prints a strict inequality where
  the proof gives ≥.

## 2. Cai and Low 2015

### 2.1 Bibliographic data

T. Tony Cai and Mark G. Low, "A framework for estimation of convex functions", Statistica Sinica 25 (2015), no. 2,
423–456. DOI 10.5705/ss.2013.279.
- Verified against the journal's article page (`www3.stat.sinica.edu.tw/statistica/j25n2/J25N21/J25N21.html`:
  "Vol. 25, No. 2, 423-456") and the header of the journal's open excerpt. The Crossref record for the DOI has
  the title and authors but no volume or pages, and was not used.
- The copy read is the authors' preprint (29 pp.). The audit's "eq. (5), p. 4" is preprint numbering. In the
  journal the equation is presumably (1.5); the open excerpt ends at p. 426, before it. Not verified.

### 2.2 What was read

Preprint, as extracted text: pp. 1–24 in full (§§1–6; §7.1; the proofs of Propositions 1–3, Lemmas 1–3 and
Theorem 1) and the reference list. The proofs of Theorems 2–4 (pp. 24–27) were searched by keyword and not read.
The journal excerpt pp. 423–426 was read; its text agrees with the preprint's §1–§1.1.

### 2.3 Setting and definitions

- **Model.** White noise with drift, dY(t) = f(t) dt + n^{−1/2} dW(t) on [−½, ½] (eq. (1)); ℱ_c the convex
  functions on that interval. Convex regression in §5.
- **Target.** f(0), a linear functional of the function f, which is itself the parameter. Squared-error risk.
- **Distance.** The L² norm ‖g − f‖₂ between drifts. In this model it is the distance that governs testing
  between the two laws: the proof of Theorem 1 reduces a pair to N(±γ_n, 1) with γ_n = ½√n‖h₁ − h₋₁‖₂ (p. 23),
  and the chi-square distance is exp(n‖g − f‖₂²) − 1 (eq. (73), p. 21).
- **Benchmark** (eq. (4), p. 4): R_n(f) = sup_{g ∈ ℱ_c} inf_T max{R(T, f), R(T, g)}, the two-point risk against the
  hardest local alternative.
- **Local modulus of continuity** (eq. (5), p. 4):

      ω(ε, f) = sup{ |g(0) − f(0)| : ‖g − f‖₂ ≤ ε, g ∈ ℱ_c }.

  It "can be regarded as an analogue of Fisher Information in regular parametric models" (p. 4, 13 words).
- **No condition number and no limit.** ε is set at a constant over √n. The framework is non-asymptotic.

### 2.4 Main statements

- Proposition 1 (eq. (19), p. 8): K(2ε/3) ≤ ω(ε, f) ≤ K(√(10/3) ε), with K a function computed from f alone.
- **Theorem 1** (eq. (20), p. 8), for every f ∈ ℱ_c and every n:
  (1/9) ω²(2/√n, f) ≤ R_n(f) ≤ (1/4) ω²(2√(2/e)/√n, f).
- Remark 1 (p. 8): the global modulus of Donoho and Liu 1991, ω*(ε, ℱ) = sup over pairs f, g ∈ ℱ with
  ‖g − f‖₂ ≤ ε of |g(0) − f(0)|, equals sup_f ω(ε, f); for a convex class the minimax risk lies between
  (1/8) ω*²(1/√n) and ω*²(1/√n).
- Examples (pp. 8–10): for a linear f, ω(ε, f) is of order ε and the rate is parametric; for f = |t|^r, ω is of
  order ε^{2r/(2r+1)}.
- Theorem 2 and Corollary 1 (pp. 11–12): an estimator that beats the benchmark at one f pays at another.
  Theorems 3–5: a data-driven estimator within a constant factor of R_n(f) for every f.
- §6 (p. 16): without a shape constraint R_n(f) is of the same order for every f, and the framework says nothing.

### 2.5 Side by side with the paper

- Paper, eq. (diam): diam g(S) = sup{‖g(θ′) − g(θ″)‖ : θ′, θ″ ∈ S}, taken over Θ_U(y).
  Source, eq. (5) and Remark 1: the largest change of the functional over the models within ε, of one model (local)
  or of each other (global). Two models of Θ_U(y) are within 2U of each other in the statistic's norm, so
  diam g(Θ_U(y)) is at most a global modulus at 2U, for that pseudo-distance ⟦HAND⟧.
- Paper, Lemma 1, eq. (forwardg): ‖Δg‖ ≤ 2κ_g U to first order. Source: none; this is the first-order value of
  such a modulus in a smooth parametric model, which is Forchini and Hillier's Theorem 5.
- Paper, §4.3: (κ_g U)² equals the information bound. Source, Theorem 1: the benchmark risk lies within
  constants of the squared modulus at 2/√n. Same relation between a modulus and a risk, in a nonparametric class.
- Absent from the source: identification, a condition number, a finite/infinite split, a Schur complement, a
  reduction, a nuisance parameter, a nearly singular case, a rate of blow-up, a parameter set against a
  functional. It does not cite Pötscher (reference list read).
- The powers below one bear on the audit's C1(ii), not on a statement of `core.tex`.

### 2.6 What the paper has that this source does not

Everything parametric. The comparison is not informative beyond §2.5.

## 3. Pötscher 2002

### 3.1 Bibliographic data

Benedikt M. Pötscher, "Lower Risk Bounds and Properties of Confidence Sets for Ill-Posed Estimation Problems with
Applications to Spectral Density and Persistence Estimation, Unit Roots, and Estimation of Long Memory
Parameters", Econometrica 70 (3), May 2002, 1035–1065. DOI 10.1111/1468-0262.00318.
- Verified against the Econometric Society's article page and the author's publications list (item 51:
  "Econometrica 70, 2002, 1035-1065", with the link "Long version (working paper version)").
- Read: that long version. Title page: Department of Statistics, University of Vienna; "This version: September
  2000".

### 3.2 What was read

[FULL] Long version, printed pp. 1–49, as page images: abstract, §§1–6, Appendices A–E, references, endnotes.
The Econometrica text: [UNREAD]. The journal article has 31 pages against 49 here. So a passage of the long
version, the remarks of the appendices above all, may be absent from the journal and not only renumbered.

Numbering. Forchini and Hillier cite "Theorem 2.1" and "Corollary 2.2" (their A.2), which agree with the long
version. They cite "Theorem 4.2 (d)" for the spectral density at zero (their p. 18); in the long version that is
Theorem 4.1(d), and 4.2 is about persistence. So the journal's numbering differs, or their citation is off.

### 3.3 Setting and definitions

- **Experiment** (pp. 6–7): a set 𝒫 of probability measures indexed by ℋ through a map h ↦ P_h onto 𝒫, not
  assumed injective. A function θ : ℋ → M to be estimated, which "describes the aspects of h we are interested
  in" (p. 6, 9 words). A loss ℓ that is symmetric and satisfies ℓ(a, b) ≤ κ[ℓ(a, c) + ℓ(c, b)] ("proper").
- **Distance.** Total variation, ‖P₁ − P₂‖_TV = sup_A |P₁(A) − P₂(A)|. A first countable topology τ on ℋ for which
  h ↦ P_h is continuous into (𝒫, TV).
- **Oscillation** (Corollary 2.2, p. 9; Theorem A.1(iii), p. 33):

      osc(θ, h₀) = inf{ sup_{f, g ∈ W} d(θ(f), θ(g)) : h₀ ∈ W ⊆ ℋ, W τ-open }.

  It is an infimum over neighbourhoods of a **diameter**, not a supremum anchored at h₀. Forchini and Hillier's
  Definition 1 replaces it by the anchored supremum over divergence balls.
- **Ill-posed** (p. 8): the lower bound of (2.4) is positive.
- No derivative, no information matrix, no condition number.

### 3.4 Main statements

- **Theorem 2.1** (p. 7): with c(θ, ℓ, ℋ, τ, h₀) = (2κ(ℓ))⁻¹ inf{sup_{f,g ∈ W} ℓ(θ(f), θ(g)) : h₀ ∈ W, W τ-open},
  every estimator has sup_{h ∈ U(h₀)} E_h ℓ(θ̂, θ(h)) ≥ c on every neighbourhood U(h₀). The bound does not depend
  on the sample size when ℋ and τ do not (p. 8).
- **Corollary 2.2** (p. 9): for the loss min(α, ‖a − b‖_p^p), the bound is positive iff θ is discontinuous at h₀,
  and for p ≥ 1 it equals 2^{−p} min(α, osc_p(θ, h₀)^p). For squared error: ¼ osc², the constant of Forchini and
  Hillier's Theorem 1.
- **Corollary 2.3** (p. 9): if θ is discontinuous somewhere, no sequence of estimators is uniformly consistent.
- **Theorem 3.2** (p. 12): with Θ(h₀, ℋ*) the set of values θ takes in every neighbourhood of h₀, a confidence
  set C of coverage 1 − α has P_{h₀}(diam C ≥ diam Θ(h₀, ℋ*)) ≥ 1 − 2α (eq. (3.4)); to within ε the same holds
  at nearby h (part (v)). **Theorem 3.3** (p. 14): its expected volume is at least (1 − α) μ(Θ(h₀, ℋ*)).
- **Remark A.1** (pp. 28–29): a weaker topology gives larger bounds; the weakest one that makes h ↦ P_h
  continuous is optimal for (2.4). The formulation allows non-identified parametrisations.
- **Remark A.2, "Non-identifiability"** (pp. 29–30): the theorem "allows for non-identifiable parameterizations".
  A good choice is "a topology that does not separate observationally equivalent parameters" (p. 29, 9 words);
  then every neighbourhood of h₀ holds every parameter equivalent to it. For two equivalent points h₀, h₁ and any
  set A holding both, with no assumption on the map,

      sup_{h ∈ A} E_h ℓ(θ̂, θ(h)) ≥ (2κ(ℓ))⁻¹ ℓ(θ(h₀), θ(h₁)),

  positive "except if θ is constant on the observational equivalence classes" (p. 30, 10 words).
- **Remark A.3** (pp. 30–31): nuisance parameters, by enlarging the parameter or restricting to a subfamily.
- **Remark C.1** (pp. 39–40). (a) §3 too allows non-identifiable parametrisations: in a topology that does not
  separate equivalent parameters, with G₀ the set of parameters observationally equivalent to h₀, "the entire
  image θ(G₀) is contained in Θ(h₀, ℋ*)" (9 words). (b) Without any continuity of h ↦ P_h: a confidence set C of
  coverage 1 − α has P_{h₀}(θ(h) ∈ C) ≥ 1 − α for every h ∈ G₀, hence P_{h₀}(diam C ≥ diam G₀) ≥ 1 − 2α and
  E_{h₀} μ(C) ≥ (1 − α) μ(G₀) (as printed; the diameter and the measure are of the image θ(G₀)).
- **Endnote 1** (p. 49): parametric problems "where identifiability issues arise", the simultaneous equations
  model and ARMA among them, show features of ill-posed problems.
- **Proof of Theorem 2.1** (p. 35): two parameters near h₀ whose laws are close in total variation and whose
  values of θ are far apart; the generalised triangle inequality.
- **Applications.** §4: the spectral density at zero and persistence; the minimax risk is infinite at every sample
  size even over Gaussian ARMA(1,1) (Theorems 4.1–4.3). §5: the long-memory parameter (Theorems 5.1–5.2).
- **Near the ill-posed case**, in remarks only: under a uniform bound M on the derivative the minimax risk tends
  to zero, yet at a fixed sample size it "will still be large if M is large" (p. 18); subsets of ARMA(1,1) whose
  AR and MA parameters differ by more than ε are well-posed (p. 19). No rate is given.
- **Change the functional** (p. 28; §4.3(iv), p. 25): give up f(0) for a band average that "can be estimated
  more reliably", or accept strong prior assumptions.

### 3.5 Side by side with the paper

- Paper, §2.5: g is identified by reduced observables if it is equal at observationally equivalent parameters;
  Proposition 3: iff g ∈ 𝒜_ρ. Source, Remark A.2: the risk bound is positive unless θ is constant on the classes
  of observational equivalence. At ε = 0 with Λ injective the classes are the fibres. So for squared error, over
  any set holding a fibre, every estimator of g has maximal risk at least ¼ (diam g(fibre))² ⟦HAND⟧, from A.2
  with κ(ℓ) = 2.
- Paper, §2.6: "By (algebra) the diameter (diam) of g is zero over every fibre exactly when g ∈ 𝒜_ρ", and the
  allowance, diam g(ρ⁻¹(ρ(θ))) ≤ m. Source, Remark C.1(b), p. 40, stated there outright: a confidence set of
  coverage 1 − α is at least as wide as the functional's spread over the class of parameters equivalent to h₀,
  with probability 1 − 2α. With the fibre for that class this is the paper's display read as a bound: an
  allowance below the fibre's spread cannot be certified from the record. Theorem 3.2(ii) with Remark C.1(a)
  gives the same for the larger set Θ(h₀, ℋ*).
- Paper, §1.4, eq. (diam): a diameter over a set of admitted models. Source: the oscillation is an infimum of
  diameters. Pötscher has no U; his bounds are the limit of small neighbourhoods. The spread at a finite U is
  nearer Forchini and Hillier's Theorem 5 and the moduli of §2.
- Paper, Opening: an exact reduction leaves such a claim unfixed. Source: Remark A.2.
- Paper, tuning coordinates t and the fibre coordinates k. Source: Remark A.3, loosely.
- Paper, eq. (sort) and the Conclusion's "Is the reduced model enough?". Source: the advice to change the
  functional, loosely.
- Absent from the source: any first-order quantity. No κ_g, no bound in U, no Schur complement, no rate in a small
  parameter, no reduction. The nearly singular case is two remarks.

### 3.6 What the two other sources relay of Pötscher

- Forchini and Hillier: the abstract and p. 2 (ill-posed means the oscillation does not vanish everywhere; then
  no uniformly consistent estimator exists); Definition 1 and Theorem 1, p. 6, their restatement with divergence
  balls and squared error, with the note that Pötscher uses more general risks and the total-variation topology;
  A.2, pp. 24–25, which names Theorem 2.1 and Corollary 2.2; p. 18, which names Theorem 4.2(d). Their relay is
  accurate for the long version, apart from the change from a diameter to an anchored supremum and that theorem
  number. They do not relay Remarks A.2 and C.1 or §3 on confidence sets, the passages nearest the paper.
- Cai and Low: nothing. Pötscher is not in their reference list.

## 4. Credits the paper owes, by place

Each is one sentence in the paper's style, with the place in `paper/core.tex` by line. FH is Forchini and Hillier
2005. A `\CHECK` text is given where the citation rests on a source not read at that level. These are raw
material, not text for the paper.

- **K1. Opening, ¶4, at "it has a condition number κ_g of its own" (l. 55).**
  Condition number of a functional of interest, by Fisher information: FH (Def. 2 and Thm 3, pp. 7–8), who call
  it "the condition number for the problem of inference on η" (p. 3); it is infinite where the functional is
  discontinuous on the set of distributions (Thm 4(iii), p. 9), large where the information is nearly singular
  (Remark 4, p. 8) and, where the information is singular, finite if the functional depends only on the
  identified coordinates and infinite otherwise (p. 18, without proof).
- **K2. Opening, ¶2, after "is the subject of identifiability analysis" (l. 51).**
  What the data fix about a functional of the parameter: as continuity of the functional on the set of
  distributions, with lower bounds on risk, Pötscher (2002; long version of September 2000, Thm 2.1, p. 7); as
  its condition number, FH.
  `\CHECK{Pötscher (2002): read in the long version on the author's page; the Econometrica text not read.
  Forchini and Hillier cite the journal's Theorem 2.1 for the same bound.}`
- **K3. Definition 2, footnote to κ (l. 156).**
  For a subvector with the rest as nuisance, [λ_min(G₁₁ − G₁₂G₂₂⁻¹G₂₁)]^{−1/2}: FH (Cor. 1(ii), (7)–(8), p. 8);
  with JᵀJ for the information G this is κ.
- **K4. Definition 2, footnote to κ_g (l. 161).**
  In statistics: the largest change of a functional η over an information ball about a model, per unit of its
  radius as the radius tends to zero, is [λ_max(η̇G⁻¹η̇ᵀ)]^{1/2} for a nonsingular Fisher information G (FH,
  Def. 2 and Thm 3, pp. 7–8); with JᵀJ for G, κ_g is that number.
- **K5. "They measure Θ_U(y) per unit of U" (l. 167), and Lemma 1, eq. (forwardg).**
  The image under η of an information ball of radius ε lies, to first order, in a ball of radius ε times that
  number, and in none smaller: FH (Thm 5, p. 10); (forwardg) follows, since two models of Θ_U(y) are within 2U of
  each other.
- **K6. "Every backward error, not the smallest", at eq. (diam) (ll. 148–152).**
  Spread of a functional over models close in distribution: as an oscillation, the infimum over neighbourhoods of
  a model of the diameter of the functional's values, Pötscher (2002; long version, Cor. 2.2, p. 9); as a modulus
  of continuity over a class, Donoho and Liu (1991); at one point of a class, the local modulus of Cai and Low
  (2015; preprint, (5), p. 4).
  `\CHECK{Pötscher: the long version; Forchini and Hillier cite the journal's Corollary 2.2. Donoho and Liu: as
  quoted by Cai and Low, Remark 1. Cai and Low: the journal numbers its equations by section.}`
- **K7. Lemma 1, footnote to its last sentence (l. 183).** In place of "with the condition number of the whole
  parameter and not of a claim":
  Identifiability as conditioning: Maclaren and Nicholson (Thm 25), for the whole parameter; for a functional of
  interest FH, whose condition number is infinite where the functional is discontinuous on the set of
  distributions (Thm 4(iii), p. 9) and, where the information is singular, finite if the functional depends only
  on the identified coordinates and infinite otherwise (p. 18, without proof).
  This also covers the caption of Figure 2 (l. 320), l. 416, the proof of Proposition 4 (l. 584) and the
  criterion for a singular L_⊥ in Limits (l. 670).
- **K8. §2.5, first paragraph (l. 371).**
  A functional of interest against the parameter: "ill-posedness is a property of the functional of interest, not
  just of the model" (FH, p. 2); an unidentified parameter can have identified functions (their Remark 1, p. 4,
  after Phillips 1989). `\CHECK{Phillips (1989): through Forchini and Hillier.}`
- **K9. §2.5, the definition of 𝒜_ρ and "which is standard" (ll. 374–398).**
  For two observationally equivalent parameters every estimator has maximal risk at least a multiple of the loss
  between the functional's two values, positive "except if θ is constant on the observational equivalence
  classes": Pötscher (2002; long version, Remark A.2, pp. 29–30). For a statistic, the functions of the parameter
  "for which y is informative" are those of the parameter ψ(θ) the statistic induces: FH (§5.4, p. 20).
  `\CHECK{Pötscher: the long version only; whether Remark A.2 is in the Econometrica text is not known.}`
- **K10. §2.6, the allowance (ll. 427–430).**
  A confidence set for a functional, of coverage 1 − α, has with probability at least 1 − 2α a diameter no less
  than the functional's spread over the parameters observationally equivalent to the true one: Pötscher (2002;
  long version, Remark C.1(b), p. 40, and Thm 3.2(ii), p. 12, for the values taken in every neighbourhood).
  `\CHECK{Pötscher: the long version only; whether Remark C.1 is in the Econometrica text is not known.}`
- **K11. §4, first sentence (l. 486), Proposition 4's footnote (l. 581) and the Conclusion (l. 687).**
  κ_g² = Dg M⁻¹Dgᵀ: FH (Thm 3, p. 8). Case (i): their p. 18. The Schur complements of case (ii), for a subvector:
  their Cor. 1(ii), p. 8. A condition number inversely proportional to a small quantity: in the linear
  instrumental-variables model der(β) = σ[λ_min(Π₂ᵀZ₂ᵀM_{Z₁}Z₂Π₂)]^{−1/2} (their Thm 11, p. 16), with the
  strength of the instruments Π₂ in the place of ε.
- **K12. §4.2, the efficient information (l. 510).**
  Efficient score and efficient information: van der Vaart (2000, §25.4), as used for a condition number by FH
  ((17)–(18) and Cor. 3, pp. 14–15); for a nuisance of finite dimension, the partial information of their
  Cor. 1(ii). `\CHECK{van der Vaart (2000): through Forchini and Hillier.}`
- **K13. §4.2, footnote on the regimes (l. 550), and Limits (l. 667).**
  For a condition number: with instruments of fixed strength der(β) tends to zero as the sample grows, and with
  strength of order T^{−1/2} it tends to a constant (FH, p. 17, after Staiger and Stock 1997).
  `\CHECK{Staiger and Stock (1997): through Forchini and Hillier.}`
- **K14. §4.3, "The whole record" (ll. 608–613).**
  The same number on both sides: η̇G⁻¹η̇ᵀ is the covariance of an efficient estimator (FH, Remark 4, p. 8), a
  quarter of its largest eigenvalue bounds the local maximal risk from below per unit of squared radius (Thm 2,
  p. 7), and its square root times ε is the radius of the image of an ε-ball (Thm 5, p. 10). For a convex class of
  functions the risk lies within constants of the squared local modulus at 2/√n: Cai and Low (2015, Thm 1).
  `\CHECK{Cai and Low: the authors' preprint, (20), p. 8.}`
- **K15. After Proposition 4, "their sum does not" (l. 606).**
  Invariance of the condition number to the parametrisation, and to that of the nuisance part: FH (Thm 3 and
  Cor. 1(ii), p. 8).
- **K16. §4.3, the vocabulary paragraph (l. 633). Optional.**
  FH (p. 9) call a problem ill-conditioned where the condition number is infinite at some point, and keep
  ill-posed for a positive oscillation in the sense of Pötscher (2002).

Bibliography entries needed: Forchini and Hillier 2005 (as a working paper, with the DOI); Pötscher 2002; Cai and
Low 2015; and, if K6, K8, K12, K13 are used, Donoho and Liu 1991, Phillips 1989, van der Vaart 2000, Staiger and
Stock 1997, none of which was read here.

## 5. Sentences of the paper that state, without that credit, what a source states

The paper claims nothing ("nothing is claimed"; "None of Proposition 4 is new"; "All of this is assembled from
known pieces"). The list is of sentences that carry no credit to a source that states the same. Line numbers are
those of `paper/core.tex`. LaTeX is rendered as text.

**The source states it.**
- l. 53: "When a direction the reduction forgets changes which full model one has, that number is infinite for an
  exact reduction and at best large for an approximate one." FH, Cor. 1, (6)–(7), p. 8, with Remark 4, p. 8, and
  Remark 1, p. 4.
- l. 55: "Stated about the full parameter this says too much. The parameter is a coordinate on the model class. A
  claim is a functional g of it with a meaning fixed outside the class, and it has a condition number κ_g of its
  own." FH, p. 2 (a property of the functional of interest), p. 3 (the name), Def. 2, p. 7. Not in FH: "fixed
  outside the class".
- l. 55: "What decides κ_g is whether the claim changes along the directions the reduction forgets." FH, p. 18.
- l. 55: "If it does, an exact reduction leaves it unfixed, and an approximate one fixes it only through its
  error, the leak, and the more poorly the smaller the leak." Exact case: Pötscher, Remark A.2, long version
  pp. 29–30; FH, p. 18. Approximate case, in one model: FH, Thm 11 and Prop. 2, pp. 16–17.
- l. 148: "So the record fixes a claim only to within its spread over Θ_U(y)." Pötscher, Thm 3.2(ii), long
  version p. 12; FH, Thm 5, p. 10.
- ll. 155–165, Definition 2: "The condition number of the fit is κ = 1/σ_min(J_π)" and "For a differentiable
  functional g of the parameters …, the condition number is κ_g = sup{‖Dg v‖ : ‖Jv‖ ≤ 1}." FH, Cor. 1(ii) and
  Def. 2 with Thm 3, pp. 7–8. The footnotes there credit numerical linear algebra (Arioli and co-authors) and
  goal-oriented inference (Spantini and co-authors) only.
- l. 160: "To first order J_π Δπ is the part of the change in the statistic that no retuning Δt can undo." FH,
  Cor. 1(ii), p. 8; "partial information matrix", A.15, p. 29.
- l. 167: "They measure Θ_U(y) per unit of U." FH, Thm 5 and the sentence after it, p. 10.
- l. 183: "At a point, κ_g is finite exactly when Dg vanishes on ker J." With its footnote: "… who put it as
  well-posedness and conditioning, with the condition number of the whole parameter and not of a claim." FH, p. 3,
  Thm 4, p. 9, and p. 18. The footnote's last clause reads as a statement that the literature lacks the number
  for a claim.
- l. 320, caption of Figure 2: "… so such a claim varies along Θ_U(y); at ε = 0 its condition number is
  infinite." FH, p. 18; Pötscher, Remark A.2.
- l. 371: "Proposition 2 concerns θ, a coordinate on the model class. A claim concerns a functional g(θ) fixed
  outside the model's own chart, …" FH, p. 2 and p. 5; Pötscher, long version p. 6.
- ll. 374–379: "It is identified by reduced observables if g(θ) = g(θ′) whenever θ and θ′ are observationally
  equivalent with respect to every reduced observable", and the identified algebra, "the functionals that factor
  through the reduction". Pötscher, Remark A.2, p. 30; FH, §5.4, p. 20, and p. 18.
- l. 398: "With Λ injective Proposition 3 says only that an identified functional is constant on the fibres of Ψ,
  which is standard." No owner is named. One: Pötscher, Remark A.2. (The audit names Rothenberg 1971 for the local
  form; not re-read here.)
- l. 403: "The reduced coefficients are enough for it exactly when it lies in 𝒜_ρ, and at ε = 0, by
  Proposition 3, the record fixes no other." FH, p. 20; Pötscher, Remark A.2.
- l. 416: "With equality on a neighbourhood the local condition of Proposition 3 says that κ_g of (condg) is
  finite on a neighbourhood." FH, p. 18.
- l. 427: "By (algebra) the diameter (diam) of g is zero over every fibre exactly when g ∈ 𝒜_ρ", and the
  allowance diam g(ρ⁻¹(ρ(θ))) ≤ m that follows it. Pötscher, long version: Remark A.2, pp. 29–30; Remark C.1(b),
  p. 40; Thm 3.2(ii), p. 12; the oscillation as an infimum of diameters, Cor. 2.2, p. 9.
- l. 510: "with Ĩ_ker the efficient information for the kernel coordinates: what their scores carry after
  regression on the reduced scores." FH, (17)–(18), pp. 14–15, who credit van der Vaart 2000. The paper gives no
  citation.
- l. 563, Proposition 4(i): "If D_ker g = 0 then κ_g² = D_𝒞g A⁻¹ D_𝒞gᵀ, the condition number of the claim in
  the reduced model. Otherwise κ_g = ∞." FH, p. 18, with Thm 3.
- l. 581, footnote: "None of Proposition 4 is new. The bound (forwardrho): the standard one for the fit …, taken
  for the diameter of a set." Owners are named for the bound only. For the formula, the split into finite and
  infinite and the Schur complements none is named: FH, Thm 3, p. 18, Cor. 1(ii), Thm 5.
- ll. 584 and 588, proof: "So for a scalar g, κ_g is finite if and only if Dg vanishes on ker J" and "So
  κ_g² = Dg M⁻¹ Dgᵀ." FH, p. 18; Thm 3, (5), with the same maximisation in A.4.
- l. 606: "The two terms of (split) depend on the choice of the coordinates k; their sum does not." FH, Thm 3 and
  Cor. 1(ii), p. 8.
- ll. 610–613: κ_g² = Dg I₁⁻¹ Dgᵀ, (κ_g U)² equal to the bound (leakrate), and "One side bounds a variance from
  below, the other a diameter from above." FH, Remark 4, Thm 2, Thm 5; Cai and Low, Thm 1.
- l. 670, Limits: "κ_g < ∞ ⟺ w n = 0 for every n ∈ ker L_⊥." FH, p. 18, in coordinates where the information is
  diag(I, 0).
- l. 686, Conclusion: "For g ∈ 𝒜_ρ and for no other claim: at ε = 0 with Λ injective the record identifies
  exactly these." Pötscher, Remark A.2; FH, p. 18 and p. 20.

**The source states an instance or a neighbouring form.**
- l. 49: "Fitting a full dynamical model through a reduced one is a computation with a forward error and a
  condition number. Those two decide what the fit establishes." The frame, inference on a functional as a problem
  with a condition number, is FH's (pp. 3, 7, 9). The reduced model is the note's setting.
- l. 55: "If it does not, the record fixes it no better than the reduced model does, and as well for an exact
  reduction." FH, p. 18 (finite), and p. 21 (information cannot increase under a reduction of the data).
- l. 153: "A claim is the same across Θ_0(y) to first order exactly when Dg vanishes on ker J." FH, p. 18, in block
  coordinates.
- l. 330: "… and κ = ∞ at ε = 0 when some v ∈ ker Dρ moves π." FH, Cor. 1 with Remark 1.
- l. 486: "Where a leak reaches a claim the reduction forgets, the claim has a finite condition number, of an
  order set by the leak and by the sampling of the record." FH, Thm 11 and Prop. 2: an order set by the strength
  of the instruments. Nothing in the sources on sampling.
- l. 550: "The regimes in ε√T … have the form of weak, semi-strong and strong identification, with the leak
  setting the strength." Credited to Andrews and Cheng for the estimator's limits. For the condition number in the
  weak and the strong regime: FH, p. 17.
- ll. 619–630, the reach of order U/ε. FH, Thm 5 with Cor. 1(ii), and Thm 11 ⟦HAND⟧.
- l. 633: "… case (ii) with D_ker g ≠ 0 is not structural: a long enough record resolves g." FH, p. 6
  ("technically identified" yet "close to being discontinuous") and p. 17 (der → 0 as T → ∞).
- l. 667, Limits: "So the limits U → 0 and ε → 0 do not commute", and "Between lie the regimes of weak,
  semi-strong and strong identification." FH, p. 17: two limits for one model.
- l. 687, Conclusion: "… the claim has the finite condition number (split), of order 1/ε for a statistic with the
  blocks fixed." FH, Thm 11, in one model.

## 6. Does the Opening still describe the literature fairly?

No, in one respect, and yes in the rest. The test is whether ¶3–4 attribute to anyone a condition number of a
claim tied to information and to identification. They do not. ¶3 attributes backward error analysis to Corless
and Fillion and to Fillion and Moir. ¶4 then moves from the parameter to a claim ("Stated about the full
parameter this says too much"), gives the claim "a condition number κ_g of its own", says what decides it, and
ends on the note's own Propositions 3 and 4, with no source. ¶2 says that what the data fix about the full model
"is the subject of identifiability analysis" and that for a reduction it is worked out "along directions of
parameter space". Later, the footnote to Lemma 1 says the literature has identifiability as conditioning "with
the condition number of the whole parameter and not of a claim", and the footnotes to Definition 2 place κ_g in
numerical linear algebra. A reader would conclude that the passage from the parameter to a functional, and the
tie of its condition number to identification, are the note's step. They are in print in econometrics: Pötscher
(2002) makes ill-posedness a property of the functional to be estimated, allows non-identifiable
parametrisations and bounds risk and confidence sets by the functional's spread near a model; Forchini and
Hillier (2005) turn this into a condition number of the functional, computed from the Fisher information,
infinite where the functional is discontinuous on the set of distributions, large near a singular information
and, under a singular one, finite or infinite as the functional does or does not depend on the unidentified
coordinates (this last in one unproved paragraph), with the partial information for a subvector, a reduction of
the data to a statistic, and weak instruments as the worked nearly singular case. So ¶2 omits a third literature that treats exactly ¶4's question, and ¶4 and the footnote to
Lemma 1 misdescribe what exists. What still stands: the account of inverse problems and of sloppiness; the
sentence "Here the full model is the one fitted, and the three questions are asked of a claim about it" as a
description of what the note does; and the note's setting, since neither source has a reduction of a dynamical
model, a leak with an external small parameter, or orders that depend on the sampling of a record. Cai and Low
do not change the Opening; they bear only on the credit for the spread (K6, K14).

## 7. Bearing on the audit's entries (listed, not edited)

- C1(ii), "The object", credited to Cai and Low 2015. The supremum of a functional's change over a ball about one
  model, in a distance between distributions, is already Forchini and Hillier's Definitions 1 and 2 (2005).
  Pötscher's oscillation (2002) is an infimum of diameters over neighbourhoods. Cai and Low own the name "local
  modulus of continuity" and a non-asymptotic two-sided risk bound in a convex nonparametric class.
- C1(ii), Corollary 1(ii) matched to Proposition 4. It is also, and more exactly, Definition 2's κ.
- Forchini and Hillier were read at pp. 1–10. Beyond them: p. 18 (finite or infinite under a singular
  information), §5.1 with p. 17 (the nearly singular case and its two regimes), §5.4 (reduction to a statistic),
  §4 (efficient information). Their Theorem 6 has a wrong exponent as printed (§1.7).
- "No journal version was located": confirmed by this search too. Added: the 2004 conference version.
- Pötscher, relied on at second hand: now read in full in the long version. Theorem 2.1 is as the audit states
  it. Added: Remarks A.2 and C.1 on non-identifiable parametrisations and §3 on confidence sets.
- "Owed records" names Donoho and Liu 1987, §9.4. Cai and Low cite Donoho and Liu 1991 (Geometrizing rates of
  convergence III) for the global modulus. Neither was read here.

## 8. Checks, and what is not validated

- **Scratch check** (`/tmp/reads_check/check_fh_correspondence.py`, outside the project, not kept; run once,
  2026-12-07). On random matrices: a brute-force supremum of ‖Dg v‖ over ‖Jv‖ = 1 agreed with FH's (5) to five
  digits in 5 trials (7 × 4 Jacobians, claims of dimension 2); 1/σ_min((I − P)J₁) agreed with FH's (7)–(8) to
  nine digits in the same 5 trials; on one block matrix at ε = 0.1, 0.01, 0.001, Dg M⁻¹ Dgᵀ agreed with the
  paper's split to eight digits, ε κ_g approached its stated limit (2.2452, 2.2569, 2.2582 against 2.2583), and
  ε·[λ_min of the Schur complement]^{−1/2} was constant at 1.1651. The script checks matrix identities, not the
  sources' theorems.
- **Not validated.** One reader read each source; no second reader. Every ⟦HAND⟧ correspondence other than the
  three above. The correspondence for a statistic in §1.5(k). The three slips in §1.7 (one numeric case for the
  first; hand argument for the second). Pötscher's Econometrica text: every Pötscher locator is to the long
  version, and whether Remarks A.2 and C.1 and Appendix A exist in the journal article (31 pages against 49) is
  not known. Cai and Low's journal numbering, and their proofs of Theorems 2–4, which were not read. Donoho and
  Liu 1991, van der Vaart 2000, Staiger and Stock
  1997, Phillips 1989 and Maclaren and Nicholson's Theorem 25 were not read here. The absence of a journal
  version of Forchini and Hillier rests on four records and one search.

## 9. Bearing on the why

The paper's question is what a view through a reduction fixes about the whole. These sources show that the
claim-level form of that question, with its condition number, its infinite case and its nearly singular case, is
the econometricians' theory of ill-posed and ill-conditioned inference. What the note adds to it is the source of
the fibres, a reduction of a dynamical model, and nothing in the three sources bears on that. Whether that
addition is more than an instance is a question for the audit, not answered here.
