reviewed: false

# Reads for the leak geometry: de Sá 2026, Amari and Kawanabe 1993, Cox and Reid 1987 pp. 1–18 (2026-12-07)

Checked against `notes/COLLAPSE_2026-12-07.md`. Written by an agent; appended as the work went. Hand mathematics is
⟦HAND⟧. Quotes are under 15 words with a locator. Scripts: `~/.claude/jobs/898b1db8/tmp/desa/` (session folder, not
kept in the project).

## The statements of the note, numbered for the verdicts below

- **N1** Horizontal directions: the M-orthogonal complement of V is H = {(u, −ε⁻¹L⁻¹C u)} (§1).
- **N2** Base form: a lifted u has squared length uᵀ(A − CᵀL⁻¹C)u, free of ε (§1).
- **N3** Two splits of κ_g² = dg M⁻¹ dgᵀ, and for d_k = 0, κ_g² = d_c (A − CᵀL⁻¹C)⁻¹ d_cᵀ (§1).
- **N4** The reading as two efficient informations; H as the direction of the efficient score (§1).
- **N5** All of N1–N3 is forced for any positive definite M and any splitting (§1).
- **N6** Condition (B): the base form is constant along each fibre; not forced; fails in general (§1).
- **N7** Condition (F): H is integrable (flat connection) ⟺ fibre coordinates orthogonal to all reduced coefficients
  at once; always true for one coefficient, a condition for two or more; the obstruction is Cox and Reid's (§1).
- **N8** With a leak the new objects are the connection H and its curvature; round a loop of reduced coefficients
  along H the fibre position does not return (§2).
- **N9** The formula F = ∂_κ a_D − ∂_D a_κ − a_κ ∂_k a_D + a_D ∂_k a_κ with a = M_kk⁻¹M_kc, and its nonzero values, with
  b = ‖∂_k S‖/‖S‖ nonzero, for the linear slow–fast pair (§§3–4).
- **N10** The rest of §2: the metric thin along fibres and collapsing as ε → 0; the scale {g : κ_g ≤ K}; the cost on
  fibre-preserving maps.

## Source 1. de Sá 2026, arXiv 2608.15312v1 (shelf: `notes/literature/desa_2026_profile_geometry/`)

**Read.** All 15 pages (pdftotext), abstract to appendix A. Pages 4–5 also as page images for eqs. (13)–(27); the
images agree with the text extraction.

### What it defines and proves

- **Bundle.** π : P → M, π(θ, η) = θ, base the parameters of interest, fibres the nuisance values (eq. 6, p. 3).
  V_z = ker dπ_z (eq. 7).
- **Which information.** g is the expected Fisher information (eq. 4). G is the *observed* information, the Hessian of
  the negative log-likelihood "at the fit" (eq. 5, p. 2). "We use G for local fit identities and g for intrinsic
  statements." (p. 2). Everything in §3 is written with G.
- **Horizontal lift.** Hor_z(v) = (v, −G_ηη⁻¹G_ηθ v) (eq. 13, p. 4), the G-orthogonal complement of V_z.
- **Connection one-form.** ω = dη + G_ηη⁻¹G_ηθ dθ, H_z = ker ω_z (eq. 14, p. 4). Called an Ehresmann connection in §2.1
  (p. 3).
- **Proposition 1** (p. 4). For the conditional minimiser of ℓ at fixed θ, D_θ of it is −G_ηη⁻¹G_ηθ (eq. 15), so the
  profile section is tangent to the horizontal distribution; the induced form is G_prof = G_θθ − G_θη G_ηη⁻¹ G_ηθ
  (eq. 16). Variational form (eq. 17): vᵀG_prof v is the minimum of the full form over the nuisance component.
  V_θθ = G_prof⁻¹ (eq. 18).
- **Words about Fisher.** "Fisher orthogonality defines a horizontal distribution on this bundle" (p. 2, citing Cox and
  Reid); "The Fisher or observed information selects horizontal directions orthogonal to the nuisance fibers" (p. 13).
  No formula of §3 is restated with g.
- **Role reversal.** D_α u⋆ = −G_uu⁻¹G_uα = V_uα V_αα⁻¹ (eq. 33), "the horizontal lift for the role-reversed local
  fibration" (p. 7). V_uu = G_uu⁻¹ + V_uα V_αα⁻¹ V_αu (eq. 37).
- **Curvature, holonomy, integrability, orthogonal parameters, a condition like (B): none.** The word curvature occurs
  three times: "inverse curvature of the likelihood" (p. 1, the Hessian); an announcement (p. 2); and §10 (p. 12),
  "curvature adds path-dependence to parallel identification of frames", said of eigenmode frames along a path, "even
  in a flat manifold". That sentence is about the metric's curvature and frames, not about ω of eq. (14). There is no
  curvature of ω, no formula for it, no loop, no example. The two worked models cannot show one: §8 (linear
  Gaussian) has constant G; §9 (two Poisson counts) has one parameter of interest, where any such field is integrable.
- **Symbols.** de Sá's C is two different things, neither the note's C: the response matrix V_θα R^{1/2} Q in eq. (61)
  and the covariance S + ΓR⁻¹Γᵀ in eq. (74).
- **On (B).** The paper never asks whether G_prof is the same along a fibre. It puts one form on M by restricting to
  one section: the metric "is pulled back along the horizontal profile section" (p. 4).
- The rest (§§4–9, appendix) concerns how shifts of observations and of nuisance parameters move the estimate. It is
  outside the note; it was swept for errors (below).

### Checks

**By hand ⟦HAND⟧.**
- Mapping to the note: θ = c, η = k, G_θθ = A, G_ηθ = εC, G_ηη = ε²L. Then G_ηη⁻¹G_ηθ = ε⁻¹L⁻¹C. So eq. (13) is the
  note's H and eq. (14) is ω = dk + a·dc with a = M_kk⁻¹M_kc, the a of the note's §3. Same sign, no rescaling. The ε
  is the note's bookkeeping; de Sá has none.
- G_prof = A − CᵀL⁻¹C: the ε cancels.
- The note's F is the bracket of the lifts. With X_i = ∂_i − a_i ∂_k: [X_κ, X_D] = −F ∂_k. So F = dω(X_κ, X_D), and
  F = 0 is Frobenius' condition for H.
- **With G the Hessian of one function, eq. (14) is flat identically.** G_ηη ω = G_ηη dη + G_ηθ dθ = d(∂_η ℓ). So
  ker ω is tangent to the level sets of the map z ↦ ∂_η ℓ(z; y). Those level sets are the leaves; the profile section
  is the leaf ∂_η ℓ = 0. This is why Proposition 1 can exhibit a horizontal section of any dimension: for the observed
  information one always exists. For the expected information there is no such argument, and for two or more
  parameters of interest a horizontal section through a point need not exist.
- The same argument covers any form that is a Hessian in the (c, k) coordinates: an exponential family with c among
  the natural parameters has M = ∇²ψ, and the leaves are the level sets of the complementary expectation parameters
  (the mixed parametrisation; Cox and Reid 1987 §3.2, p. 4: "θ1 is orthogonal to η2 and θ2 is orthogonal to η1").
- Only the leaf ∂_η ℓ = 0 is intrinsic: away from it the Hessian is not a tensor, and the other leaves change with the
  choice of nuisance coordinates.

**Numerically.** Scripts `check1_pointwise.py`, `check2_flatness.py`, `check3_sweep.py`; each under a timeout; Python
run with `-I`. Each check uses a route that does not recompute the formula tested (null space, generic optimiser,
finite differences of an actual refit, full normal equations).

`check1_pointwise.py`: 300 random positive definite blocks, dimensions 1 to 3, ε in [10⁻³, 1]; worst relative
discrepancy:

    lift of eq. (13) is M-orthogonal to every vertical vector        3.4e-17
    eq. (13) against the note's (u, -L^-1 C u / eps)                 1.2e-15
    complement of V from a null space against -L^-1 C / eps          6.5e-15
    omega of eq. (14) vanishes on the lift                           4.6e-13 (absolute)
    eq. (17): BFGS minimum over the nuisance part against u^T(A - C^T L^-1 C)u   5.0e-10
    squared length of the lift against the eps-free base form        2.0e-15
    eq. (18): block of the full inverse against (A - C^T L^-1 C)^-1  3.5e-15
    note's first split, general dg                                   3.7e-15
    note's second split, general dg                                  3.3e-15
    d_k = 0: d_c (A - C^T L^-1 C)^-1 d_c^T                            3.6e-15
    eq. (37), and its second term against the note's eps^-2 w Lperp^-1 w^T at d_k = 0   6.4e-15
    eq. (33)                                                         4.6e-15

`check2_flatness.py`:

    (a) [X_x, X_y] f + F d_k f  = 0                    (symbolic, generic a_x, a_y, f)
    (b) F for a = l_kc / l_kk, generic l: 0            (symbolic: Hessian of a generic function)
    (c) one model, y_i ~ N(mu_i(x, y, k), 1), four observations, curved mean, at one point:
        observed information (Hessian of l):  F = +2.7e-166   scale s = 1.30
        expected Fisher information J^T J:    F = +0.013037   scale s = 1.717   |F|/s = 0.008
    (d) eq. (15) at a profile point off the fit, same model:
        finite-difference derivative of the conditional minimiser : [0.25610814 0.66804361]
        -G_kk^-1 G_kc, observed (eq. 15)                         : [0.25609116 0.6679779 ]
        -g_kk^-1 g_kc, expected Fisher                           : [0.14615517 0.57824194]
        Hessian of the profile, finite differences               : [1.70510906 1.28960119 1.28960119 0.54045554]
        G_cc - G_ck G_kk^-1 G_kc, observed (eq. 16)              : [1.70511619 1.28960461 1.28960461 0.54045674]
    (e) Hessian form, base and fibre both of dimension 2: curvature components 0 at 50 digits;
        after a non-Hessian change of one off-diagonal entry: -0.2229, -0.0169

  In (d) the finite difference agrees with the observed-information formula to 10⁻⁴ (the optimiser's tolerance) and
  differs from the expected-information one by 0.11 and 0.09. Scope of (c) and (d): one invented regression model, one
  point, one data vector.

`check3_sweep.py`: eqs. (20), (26)–(29), (33), (40), (62), (64), (87), (88) against finite differences of Newton
refits of a non-quadratic likelihood (Poisson primary data, 6 parameters): agreement 2e-11 to 7e-11. Eq. (55), a
finite shift: the all-floating fit and the refit at the induced nuisance value agree to 5e-16. Eqs. (37)–(39),
(47)–(48), (58), (60), (66), (67): 1e-16 to 3e-15. After eq. (68), 2000 random g = g₀ + E R Eᵀ with g₀ positive
semidefinite: all eigenvalues in (0, 1], none violating. Linear Gaussian model through the full normal equations,
eqs. (73), (75), (77)–(80), (51): 0 to 1.3e-15. One example did not do what it is offered for:

    eqs (82)-(83): n_SR ~ Pois(theta s + gamma b_SR), n_CR ~ Pois(gamma b_CR), expected information
    theta=0.87 gamma=2.42 s=2.61 b_SR=0.72 b_CR=3.58:  penalty = 0.0516467600   Sigma_CR = 0.0516467600   ratio = 1.000000000003
    theta=4.20 gamma=1.10 s=0.60 b_SR=0.93 b_CR=2.26:  penalty = 1.1888403865   Sigma_CR = 1.1888403865   ratio = 0.999999999988
    theta=1.79 gamma=1.87 s=2.69 b_SR=4.89 b_CR=1.90:  penalty = 3.2483224698   Sigma_CR = 3.2483224698   ratio = 0.999999999997
    theta=1.29 gamma=3.68 s=4.63 b_SR=1.61 b_CR=1.90:  penalty = 0.2338817749   Sigma_CR = 0.2338817749   ratio = 1.000000000004

  ⟦HAND⟧ Both equal γ b_SR²/(s² b_CR): with two counts and two parameters the signal region carries no information
  on γ once θ is free, so V_γγ = γ/b_CR is exactly the control region's variance for γ.

`check5_rest.py`, the displayed equations the sweep had left out:

    linear Gaussian model, two sources
      (22) against (24), primary source   : J_m S J_m^T = (g^-1 g_m g^-1)_tt      6.1e-16
      (22) against (24), auxiliary source : J_a R^-1 J_a^T = (g^-1 g_a g^-1)_tt   2.8e-16
      (25) sum over sources = (g^-1)_tt                                           4.1e-16
      simulation, 200000 replicates: Cov(theta_hat) against (g^-1)_tt             3.0e-03 (sampling error about 2e-03)
      (30) V_ta R V_at against eq. (78)                                           1.8e-15
      (50) (X^T S^-1 X)^-1 = V_tt - V_ta V_aa^-1 V_at                             3.4e-16
    non-quadratic model, scalar constrained nuisance, R = 1 (finite differences of refits)
      (43) d alpha_GO = sigma_alpha^2 ; d theta_GO = V_theta,alpha                5.8e-12 ; 2.6e-10
      (44) one-sigma nuisance shift                                               1.3e-11
      (45) d theta_GO = sigma_alpha d theta_NP                                    2.7e-10
      (81) profiling penalty of the unconstrained nuisance                        6.9e-16
      (84) path integral of V K da (RK4, 200 steps) against the refit at the end  2.8e-15 (first-order step alone: 1.1e-02)

  Not checked numerically: eqs. (31), (46), (69), (89), which restate checked ones; eq. (85), an approximation; and
  the equations that only define something.

### What failed or differs in de Sá

- **None of the checked equations failed:** eqs. 13–18, 20, 22–30, 33, 37–40, 43–45, 47–51, 55, 58–67, 73–81, 84,
  87–88. The unchecked ones are listed above.
- **The connection is defined with the observed information, not Fisher's.** Eq. (5) defines G at the fit only; eq.
  (14) uses it as a field, and Proposition 1 uses it along the profile section, off the fit. Read as the Hessian
  field, eq. (14) is flat identically (above). Read with g, as the prose on pp. 2 and 13 suggests, Proposition 1's
  tangency claim is false in general (check (d)), and nothing in the paper covers that case.
- **The example of eqs. (82)–(83)** is introduced to show two quantities that "need not be equal" (p. 12). In that
  example they are equal (above).
- Cox and Reid is cited as pp. 1–18. That is the paper without the discussion (Crossref record of the DOI: 1–18;
  the journal header: 1–39).

### Verdict per statement

- **N1 OWNED** by de Sá eq. (13), p. 4, for the pointwise formula, same sign. Scope: stated for the observed
  information; for Fisher's only in words (pp. 2, 13).
- **N2 OWNED** by de Sá eqs. (16)–(17), p. 4 (Schur complement as the form on lifted vectors, and as a minimum). "Free
  of ε" has no counterpart: there is no ε.
- **N3 differs.** de Sá has the two d_k = 0 cases only: eq. (18) is the second split, eqs. (37)–(38) with u = c, α = k
  are the first (its second term is his "profiling penalty"). The identity for a general dg is not there. It is the
  block-inverse identity; no source read here states it for a covector.
- **N4 OWNED in part.** "It is also the efficient information familiar from profile-likelihood theory" (p. 4, citing
  Murphy and van der Vaart 2000, not read). The second efficient information is the role-reversed case (p. 7). The
  efficient score is not named; see Amari and Kawanabe below.
- **N5 not in de Sá.** Nearest: "All identities shown in this paper are local." (p. 2).
- **N6 not in de Sá.** Sidestepped by using one section (p. 4).
- **N7 not in de Sá.** No integrability statement; Cox and Reid is cited only for orthogonality.
- **N8 differs.** The connection is OWNED (eq. 14, p. 4; Ehresmann connection, p. 3). Its curvature and any loop
  shift are not in de Sá; the §10 sentence is about something else. For the G of eq. (5) the curvature is zero.
- **N9 not in de Sá.** No curvature formula, no computed instance.
- **N10 not in de Sá.**

## Source 2. Amari and Kawanabe: the 1993 report was read, not the 1997 paper

**Which version.** The Bernoulli paper (3 (1997) 29–54) did not download: Project Euclid answered the default client
with a bot-check page (two URLs tried); one mirror returned 403. No browser user agent was used. Read instead, in
full (32 PDF pages, pdftotext, with page images of pp. 12–15, 19, 26–27 where the Greek and the transports garble):
Amari and Kawanabe, "Differential Geometry of Estimating functions in Semiparametric Statistical Models", METR 93-20,
University of Tokyo, November 1993, open at `keisu.t.u-tokyo.ac.jp/data/1993/METR93-20.pdf`. Now on the shelf:
`notes/literature/amari_kawanabe_1993_metr/`. Page numbers below are the report's printed ones.

**"m-curvature free" is not in the report.** The word curvature does not occur in it (0 hits). Its term is "m-flat"
(keywords: "mixture m-flat"). "m-curvature free" is a keyword of the 1997 paper according to the Project Euclid
listing as returned by a search engine; one snippet also gives "m-information-curvature freeness". Its definition is
**unconfirmed**: every verdict below is for the 1993 report only. A secondary account (Labouriau, arXiv 2011.07275;
§3.1.3, pp. 32–35 read, the rest by search) restates the transports and the class F^{IA} and does not use the term
either.

### What the report states

- **Bundle.** Over each point (θ, z) of the model, the Hilbert space H_{θ,z} of mean-zero square-integrable random
  variables, with ⟨a, b⟩ = E[ab] (eqs. 3.3–3.4, p. 10). "A collection of such H_{θ,z} is called a fibred structure"
  (p. 10). The fibres are spaces of scores. It is not the parameter space fibred over the parameters of interest.
- **Decomposition at a point.** H_{θ,z} = T^E ⊕ T^A ⊕ T^N (eq. 3.9, p. 11): T^N the closed span of nuisance scores,
  u^E_i the projection of the θ-score on its orthogonal complement (the "effective or projected" score), T^A the rest.
  Effective information G^E = E[u^E u^Eᵀ] (eq. 3.10), credited to Begun et al. 1983 for the bound (eq. 3.11).
- **Transports.** Along the nuisance parameter only, at fixed θ, from (θ, z) to (θ, z′) (p. 12):
  e-transport a ↦ a − E_{θ,z′}[a] (eq. 4.1); m-transport a ↦ (p(x; θ, z)/p(x; θ, z′)) a (eq. 4.2). There is no
  transport in the θ direction and no connection on the parameter space. The abstract: "although we do not mention
  geometrical details".
- **Global decomposition.** F^{I+A}_{θ,z}: vectors whose e-transport to every z′ is orthogonal to T^N_{θ,z′} (eqs.
  4.4–4.5, p. 13). H = F^I ⊕ F^A ⊕ F^N (eq. 4.9, p. 14), with F^N ⊇ T^N; u^I the projection of the score on F^{I+A}.
- **The flatness condition.** "The submodel S_θ is said to be m-flat when" the mixture of any two of its members is
  again in it (eq. 4.11, p. 15), S_θ being the nuisance family at fixed θ. Then the m-transport carries the nuisance
  tangent space to the nuisance tangent space (eq. 4.12), F^N = T^N and F^I = T^E. It is a flatness of each fibre as
  a family of distributions, under mixtures.
- **What it decides.** Existence of an estimating function (Theorem 2, p. 15); the set of all of them, u^I + a with
  a in F^A (Theorem 3, pp. 15–16); the asymptotic covariance (G^I)⁻¹ + (G^I)⁻¹G^A(G^I)⁻¹ (Theorem 4, eq. 5.8, p. 18);
  "The optimal estimating function is fully efficient when S_θ is m-flat", with loss G^E − G^I otherwise (Theorem 5,
  eq. 5.10, p. 19). Nothing about orthogonal coordinates.
- **Example 5** (pp. 26–27), "Not all the models are mixture m-flat": a three-variate normal with means
  (θ, θ + ξ², ξ), scalar θ of interest, scalar nuisance ξ. Information ⟨u,u⟩ = 2, ⟨u,v⟩ = 2ξ, ⟨v,v⟩ = 4ξ² + 1;
  g^E = 1 + 1/(1 + 4ξ²); u^I = x₁ − θ with ⟨u^I, u^I⟩ = 1.

### Checks (`check4_ak.py`)

    Lemma 1, 200 random pairs of laws on 6 points:
      <a,b>_z against <e-transport a, m-transport b>_z' : worst relative gap 9.0e-15
      <a,b>_z against <e-transport a, e-transport b>_z' : worst relative gap 1.9e+02  (the form printed in (4.3))
    Example 5 (symbolic):
      information matrix (<u,u>, <u,v>; <u,v>, <v,v>) = (2, 2 xi, 4 xi^2 + 1)
      g^E = 2(2 xi^2 + 1)/(4 xi^2 + 1), equal to the report's 1 + 1/(1 + 4 xi^2);  d g^E/d xi = -8 xi/(4 xi^2 + 1)^2
      <u^I, u^E - u^I> = 0    <u^E, u^I - u^E> = -1/(4 xi^2 + 1)    g^E - <u^I,u^I> = <u^I - u^E, u^I - u^E> = 1/(4 xi^2 + 1)
      log p(xi')/p(xi) minus the exponent printed on p. 27: nonzero; with 1/2 on the constant terms: 0

**Failed as printed in the report** (all read on the page images; all look like slips of a preprint; the 1997
version is unread):
- Lemma 1, eq. (4.3), p. 13, has the e-transport on both sides. That is false (above). With one e- and one
  m-transport it holds, which is what "dual" means and what Labouriau's eq. (47) states.
- Eq. (4.2), p. 12, carries the label (e); the text calls it the m-transport.
- Proof of Theorem 5, p. 19: "u^I = u^E + (u^I − u^E) is an orthogonal decomposition". The orthogonal one is
  u^E = u^I + (u^E − u^I) (above, in their own Example 5). Eq. (5.10) itself holds.
- Example 5, p. 27: the printed density ratio lacks a factor ½ on its constant terms; "S_ξ" should be S_θ. The
  conclusion u^I = x₁ − θ does not depend on these.

### Verdict per statement (1993 report)

- **N1, N2, N3 not in the report** as formulas. The projection is in Hilbert-space form (eq. 3.9), with no blocks.
- **N4 OWNED in kind.** The efficient score as the projection off the nuisance tangent space and the effective
  information: pp. 2 and 11 (eqs. 3.9–3.11), where the report credits Levit 1978, Begun et al. 1983, Small and McLeish
  1989, Bickel et al. 1993. The report is a carrier of this, not its source.
- **N5 not in the report.**
- **N6 not stated; one instance displayed.** In Example 5 the note's blocks are A = 2, C = 2ξ, L = 4ξ² + 1, and the
  base form A − C²/L = 1 + 1/(1 + 4ξ²) varies with the fibre coordinate ξ. The report shows this number (p. 26) to
  exhibit a loss of information, not as a condition on a metric. Their m-flatness is not (B): it concerns whether
  the efficient score stays unbiased along the fibre. In their m-flat Example 1 (p. 22) the estimating function for
  the scale is (x − μ)² − σ², whose variance involves the fourth moment of z, so the information still varies along
  the fibre ⟦HAND⟧.
- **N7 not in the report.** Its flatness is of the nuisance family S_θ under mixtures; its transports move scores
  along the fibre at fixed θ. It does not decide whether orthogonal coordinates exist. In Example 5 the parameter of
  interest is scalar, where (F) holds trivially, and the model is still "not m-flat": the two conditions are different.
- **N8, N9 not in the report.** No connection whose horizontal spaces are Fisher-orthogonal to the fibres, no
  curvature of one, no loop.
- **N10 not in the report.**
- **The attribution in the note's §5** ("the fibre-bundle form in Amari and Kawanabe") should be narrowed: a bundle of score
  spaces with transports along the nuisance direction. It is not the submersion of the note.

## Source 3. Cox and Reid 1987 (shelf: `notes/literature/cox_reid_1987/`; added mid-task when the library copy arrived)

**Read.** §1, §2 in full (pp. 1–3 and the top of p. 4), §3.1–3.3 (p. 4–5), §6 (p. 17), and the one page of printed
discussion the PDF holds (p. 18, the start of Barndorff-Nielsen's contribution); pp. 5–16 by search for every
occurrence of "orthogon". Page images of pp. 2, 3, 4, 18 for the equations. **The PDF ends at p. 18.** The discussion
runs to p. 39 (journal header: "pp. 1-39"); pp. 19–39 are not on the shelf and are unread. Barndorff-Nielsen's
contribution opens with "Let ψ, of dimension r, denote the parameter of interest" and is cut off after the scalar
case.

### What it states

- **Definition** (eq. 1, p. 2). θ = (θ₁, θ₂); θ₁ is orthogonal to θ₂ if
  i_{θ_s θ_t} = n⁻¹E(∂l/∂θ_s · ∂l/∂θ_t; θ) = n⁻¹E(−∂²l/∂θ_s∂θ_t; θ) = 0 for s in the first block and t in the second.
  Holding "for all θ in the parameter space" is "global orthogonality"; holding at one value θ⁰ is "locally
  orthogonal, at θ⁰". "Totally orthogonal": the information matrix is diagonal. The information is the expected one,
  per observation.
- **When possible** (p. 2): "global orthogonality is possible only in special cases", citing Jeffreys 1961 p. 208,
  Huzurbazar 1950, Mitchell 1962, Amari 1985; locally it "can always be achieved". Introduction (p. 1): "it is
  possible to obtain orthogonality of a scalar parameter of interest". §2.3 (p. 3): "it is not in general possible
  to find a totally orthogonal parametrization".
- **Total orthogonality: no reason is given.** Pp. 1–18 only assert that it is not generally possible and cite the
  four works above. The one argument in the paper is the next item, and it is for a vector of interest.
- **The differential equation** (eq. 4, p. 3). From (ψ, φ₁, …, φ_q) to (ψ, λ) with φ = φ(ψ, λ), ψ scalar:
  Σ_r i*_{φ_r φ_s} ∂φ_r/∂ψ = −i*_{ψ φ_s}, s = 1, …, q. It fixes how φ depends on ψ and leaves the dependence on λ free.
  The argument "generalizes Huzurbazar (1950)"; see also "Amari (85, p. 254)" (p. 3).
- **Why not for a vector of interest** (pp. 3–4). "in general we cannot obtain global orthogonality when ψ is not a
  scalar" (p. 3). With ψ = (ψ₁, ψ₂), eq. (4) gives ∂φ_s/∂ψ₁ and ∂φ_s/∂ψ₂ separately, and "there is no guarantee that
  in general the compatability condition" ∂²φ_s/∂ψ₁∂ψ₂ = ∂²φ_s/∂ψ₂∂ψ₁ holds (pp. 3–4; their spelling).
- **Open question** (§6 (viii), p. 17): "vector parameters of interest, where in general only local orthogonality is
  possible".
- **Integrability or curvature?** The authors state the obstruction as a compatibility condition on mixed second
  derivatives (pp. 3–4). They do not say integrability, Frobenius, connection or curvature, do not write the
  condition out in terms of the information, and give no model in which it fails. The discussant Barndorff-Nielsen
  (p. 18) gives the scalar case geometrically, for any manifold with a metric tensor γ: the line elements
  γ-orthogonal to the level sets of ψ join up into curves, "on account of Frobenius' theorem generally true", and λ
  labels the curves; his eq. (I) is eq. (4) with γ for i. What he says of dimension r > 1, if anything, is on p. 19,
  unread.
- **Exponential families** (§3.2, p. 4): "θ1 is orthogonal to η2 and θ2 is orthogonal to η1", canonical against
  complementary expectation parameters, "implicit in Amari (1982) and Barndorff-Nielsen (1983)".
- **In passing, on (B)** (p. 3): ψ̂_λ can be free of λ while "the standard error, of ψ̂_λ to depend strongly on λ".

### Mapping to (F) ⟦HAND⟧

- **Roles.** The note keeps the reduced coefficients c and asks for new fibre coordinates λ(c, k) orthogonal to all
  of them. So c is Cox and Reid's ψ (of interest, kept as it is) and k is their φ (nuisance, re-coordinatised).
- **Eq. (4) is the horizontal lift.** It reads ∂φ/∂ψ = −i_φφ⁻¹ i_φψ at fixed λ: moving ψ at fixed λ moves the point
  along H = {dk = −M_kk⁻¹M_kc dc}. It is de Sá's eq. (13) with the expected information.
- **The compatibility condition is F = 0.** With ∂φ/∂ψ_i = −a_i(ψ, φ):
  ∂/∂ψ₁(∂φ/∂ψ₂) − ∂/∂ψ₂(∂φ/∂ψ₁) = −(∂₁a₂ − a₁∂_φ a₂) + (∂₂a₁ − a₂∂_φ a₁) = −F, the F of the note's §3 with
  (ψ₁, ψ₂, φ) = (κ, D_x, log γ). If the note's four values of F stand (the note records one route, with a second
  still to be run), they are four points where Cox and Reid's compatibility condition fails.
- **Scalar case.** One reduced coefficient is their scalar ψ: always possible (p. 1; eq. 4; Barndorff-Nielsen p. 18).
- **Which block is kept matters.** In the note's computation c has two components and k one. Keeping k and
  re-coordinatising c is the scalar case and always possible; but the new coordinates c′(c, k) are then not functions
  of the reduced coefficients alone. The note's question is the other one, with c fixed by the reduction.
- **Verdict.** Cox and Reid **OWN (F)**: that orthogonalising against a vector of interest requires a compatibility
  condition on eq. (4) which in general fails, and that for a scalar it always succeeds (pp. 1, 3–4). They own **in
  kind** the wording "H integrable" (it is their condition by Frobenius, which the discussant invokes for the scalar
  case, p. 18). They **neighbour** the wording "curvature of a connection" and the loop shift: neither word is in
  pp. 1–18, the condition is not written out as a quantity, and no failing instance is computed. This last grade is
  provisional: p. 19, where Barndorff-Nielsen's geometric account continues after he has set ψ "of dimension r", is
  the likeliest place for the integrability wording in the vector case, and it is unread.

### Verdict per statement

- **N1 OWNED** in differential form by eq. (4), p. 3, for the expected information (which is the note's M).
- **N2, N3, N5 not in pp. 1–18.**
- **N4** not as such; consequence (ii) of orthogonality (p. 2) is the equal-standard-error property.
- **N6 not as a condition;** remarked in passing (p. 3, quoted above).
- **N7 OWNED** (pp. 1, 3–4, 17), in the terms just given. The note's sentence can drop "from memory, unread".
- **N8 not in pp. 1–18** (no connection, no curvature, no loop).
- **N9 not in pp. 1–18:** the condition is theirs; the quantity F and a computed failure are not there.
- **N10 not in pp. 1–18.**

### Open secondary sources (fetched before the library copy arrived; kept as cross-checks)

- Reid and Fraser, arXiv physics/0312079 (PHYSTAT 2003), §2, p. 1: when ψ is scalar a transformation such that "ψ is
  orthogonal to η can always be found" (Cox and Reid cited).
- Suzuki, arXiv 1905.04733v1, §II, p. 3: "global orthogonalization of parameters is in general impossible" save
  special conditions, one being a single parameter of interest.
- Shen, Li and Tong, arXiv 2501.08093v3 (24 pp.; pp. 1–7 read, the rest by search): quotes question (viii) (p. 2);
  writes eq. (4) for several parameters of interest (their eq. 3, p. 4); gives families where it is solvable (Table 1,
  p. 6). The words integrability, Frobenius, compatibility and curvature do not occur anywhere in it (0 hits); it
  says only that the equations may be "unsolvable" (p. 5).

## Owned, with the citation the note must carry

1. **Horizontal directions and the connection one-form** (N1, the connection of N8): de Sá 2026, arXiv 2608.15312v1,
   eqs. (13)–(14), p. 4, stated there for the observed information. For the expected information, as the equation
   that orthogonalises nuisance coordinates: Cox and Reid 1987, JRSS B 49, eq. (4), p. 3.
2. **The base form as a Schur complement, and as a minimum over the fibre component** (N2): de Sá 2026, eqs.
   (16)–(17), p. 4.
3. **κ_g² for a claim with d_k = 0** (N3, last line): de Sá 2026, eq. (18), p. 4; and the first split at d_k = 0:
   eqs. (37)–(38), p. 7.
4. **The reading as efficient information and efficient score** (N4): carried by de Sá 2026, p. 4 (citing Murphy and
   van der Vaart 2000, unread) and by Amari and Kawanabe, METR 93-20, eqs. (3.9)–(3.11), p. 11 (crediting Begun et al.
   1983 and others, unread). Neither is the original; the note's present attribution to Bickel et al. 1993 stays
   unverified here.
5. **Condition (F) as a condition, the scalar case always, the vector case in general not** (N7): Cox and Reid 1987,
   §2.3, pp. 3–4 (eq. 4 and the compatibility condition), with p. 1 and §6 (viii), p. 17. Geometric form of the scalar
   case by Frobenius: Barndorff-Nielsen, discussion of the same paper, p. 18. The note's F = 0 is their compatibility
   condition written out ⟦HAND⟧.
6. **A class where (F) holds for any number of coefficients** (which the note's §4 "By hand" should name): in a
   regular exponential family, canonical parameters against the complementary expectation parameters, Cox and Reid
   1987, §3.2, p. 4 (who call it implicit in Amari 1982 and Barndorff-Nielsen 1983).

## Not found in these sources

Scope: de Sá 2026 (all), Amari and Kawanabe 1993 report (all), Cox and Reid 1987 pp. 1–18, and the three secondary
texts above. Unread and able to change this list: Amari and Kawanabe 1997; the Cox and Reid discussion pp. 19–39;
Amari 1985 p. 254; Huzurbazar 1950; Murphy and van der Vaart 2000.

1. **(B) as a condition** (N6): the base form constant along fibres, stated as what a single metric on the reduced
   coefficients needs. Instances of its failure are displayed (Amari and Kawanabe Example 5, p. 26; Cox and Reid's
   remark, p. 3) but not named.
2. **The obstruction named as the curvature of the Fisher-orthogonal connection** (N7 wording, N8): no source read
   joins de Sá's connection to Cox and Reid's compatibility condition. de Sá has the connection and no integrability
   statement; Cox and Reid have the condition and no connection. **Provisional.** The shelved PDF stops at p. 18,
   mid-way through Barndorff-Nielsen's geometric account, just after he invokes Frobenius for one parameter of
   interest. The printed discussion pp. 19–39 and Amari 1985 p. 254 (cited by Cox and Reid for the construction) are
   the owed reads that could move this item to "owned".
3. **The curvature as a quantity, F, and a computed nonzero value in a fitted model** (N9); **the loop shift** (N8).
4. **That the observed-information connection is always flat while the expected-information one need not be;** more
   generally that (F) holds whenever the form is a Hessian in the (c, k) coordinates. ⟦HAND⟧, checked symbolically and
   on one model here; not in de Sá, whose Proposition 1 depends on it.
5. **The two splits for a general dg** (N3) and **"all of this is forced"** (N5): elementary, stated nowhere read.
6. **N10** (the collapse in ε, the scale {κ_g ≤ K}, the cost on fibre-preserving maps): untouched by these sources.

## Formulas of a source that failed a check

- **de Sá 2026:** none of the checked equations (list in Source 1). Two defects: the connection and Proposition 1 hold for the
  observed information (eq. 5) while the prose says Fisher, and with the expected information the tangency of the
  profile section fails (finite-difference slope (0.2561, 0.6680) against (0.1462, 0.5782)); the example of eqs.
  (82)–(83) gives equal values for the two quantities it is meant to separate (ratio 1 to 11 digits at four
  parameter points).
- **Amari and Kawanabe 1993 (report):** Lemma 1, eq. (4.3), as printed (e-transport on both sides), is false; the
  label of eq. (4.2); the orthogonal decomposition in the proof of Theorem 5 is stated the wrong way round; the
  density ratio in Example 5 lacks factors ½. The theorems and Example 5's values survive.
- **Cox and Reid 1987:** nothing failed. Eq. (4) and the first example of §3.1 were checked by hand only ⟦HAND⟧.

## Bearing, in one line (a reading, not propagated)

Cox and Reid's statement that orthogonality is always available at a point and over a region only in special cases
(p. 2) is the statistical form of the note's question of when the efficient directions at each point fit together
into one set of fibre coordinates. The note adds a computed instance and the name curvature, not the condition.
