reviewed: false

# Audit of the relaxation seed (mode: full), 2026-12-07

An agent ran this audit with `~/.claude/skills/audit/SKILL.md` (v2.1), the framework
`~/Research/Mathematics/Resolvent_Framework/notes/programme/contribution_evaluation.md`, and `WHY.md`. Target:
`notes/AUDIT_SEED_relaxation_2026-12-07.md`, with the sources it lists. Hand mathematics is marked ⟦HAND⟧. Each
source carries its read depth:
- [FULL]: read in full.
- [PASSAGE: locator]: the located passage read in the source itself.
- [SECONDARY via X]: known only through X.
- [GREP]: text searched, not read.
- [SNIPPET]: search-engine text only.
- [UNREAD].

The audit edits no file except this one.

## Audit: notes/AUDIT_SEED_relaxation_2026-12-07.md (mode: full)

### Declared contribution type(s): Type 3 (C1); Type 1 (C2); Type 1 or Type 2 (C3); Type 5 or Type 6 (C4)

Claude declared the types, for the user's veto; the user did not declare them. The seed states a bar for each type.
It makes two claims it does not declare:
- C2 introduces a definition (the cost), which is a Type 4 claim.
- C1(ii) introduces an object (the anchored spread ω_g(U; θ*)), which is also a Type 4 claim.

Both are assessed below. All four "or" alternatives are assessed, not the more favourable one.

### Pure Verdict: KNOWN

Verdict per claim: C1, C2 and C4 are KNOWN. C3 is KNOWN as a routine consequence of standard identities. Whether C3's
explicit formula is in print is UNCLEAR, and that question changes the attribution, not the verdict.

**C1(i), exact.** Stripped of vocabulary: g is identified iff it is constant on the classes of observational
equivalence. Under constant rank, the null space of the information is tangent to the local fibres. Then g is
locally identified iff Dg kills that null space, iff Dg lies in the row span of the stacked Jacobian.
- Owned. Rothenberg 1971, Econometrica 39 [shelf; PASSAGE: Def. 4 and Thm 1, p. 579; proof of Thm 1, p. 580].
  - The proof of Thm 1 integrates a null eigenvector field of the information under constant rank, and the density
    is constant along the curve. This is the seed's "null space = tangent field of the fibres".
  - Thm 8 (p. 586, credited there to Wald and to Fisher 1966, p. 181) gives local identification of one element of
    the parameter: the rank does not change when that coordinate's gradient row is added. For a general function g,
    reparametrise so that g is a coordinate; this is the row-span criterion (⟦HAND⟧ step).
- Owned in practice by parameter-redundancy theory [SECONDARY via Cole 2017, slides 28–30].
  - A derivative matrix of rank r has d = p − r null vectors α_j. The estimable parameter combinations are the
    solutions f of Σ_i α_ij ∂f/∂θ_i = 0, so their derivatives kill the null field.
  - Catchpole, Morgan and Freeman 1998 and Cole, Morgan and Titterington 2010 [UNREAD].
- The Lean files (`ReductionHub`, `LocalFibres`) verify the Lean statements. They do not bear on novelty. The hub
  itself says "Nothing here is new mathematics."

**C1(ii), relaxed.** Stripped: the anchored modulus of continuity of a functional,
ω_g(U; θ*) = sup{|g(θ) − g(θ*)| : d(P_θ, P_θ*) ≤ U}. Its behaviour as U → 0 gives three regimes: linear with constant
κ_g, a power below one, or not tending to zero.
- **The object.**
  - Cai and Low 2015, Statistica Sinica 25. Their "local modulus of continuity" is
    ω(ε, f) = sup{|g(0) − f(0)| : ‖g − f‖₂ ≤ ε}. They call it an analogue of the Fisher information, set against
    Donoho and Liu's global modulus [PASSAGE: Wharton preprint pp. 1–6; eq. (5), p. 4; Remark 1].
  - Donoho and Liu 1987, §9.4: the Hellinger modulus on a local model {H²(P₀, P) ≤ 1/n} at P₀. Under LAM conditions,
    n·ω(n^{−1/2})² tends to a constant times 1/I(θ₀) [SECONDARY via Takatsu and Kuchibhotla 2024, arXiv 2405.06437v2,
    Supplement I, pp. 78–79; Donoho and Liu UNREAD].
  - Optimal recovery owns in kind the spread at the data: the "local error" at a data vector y is a supremum over
    the model set consistent with y (Micchelli and Rivlin 1977 lineage) [SNIPPET: Foucart and co-authors, via one
    search; Micchelli and Rivlin and Plaskota UNREAD].
  - Setting gap: Cai and Low treat a convex class and a linear functional. Here the model is nonlinear and
    parametric. The object is the same, anchored at a point.
- **The regular regime, with its constant.** Forchini and Hillier 2005, cemmap CWP04/05 [PASSAGE: §§1–2,
  pp. 1–10].
  - Definition 2, eq. (4), p. 7: der(η, p₀) = lim sup over θ in the divergence ball B_P(θ₀, ε) of
    |η(θ) − η(θ₀)|/ε, which is ω_g(U; θ*)/U as U → 0.
  - Theorem 3, eq. (5), p. 8: der = [λ_max(η̇ G⁻¹ η̇ᵀ)]^{1/2}. For a scalar claim this is κ_g = (Dg M⁻¹ Dgᵀ)^{1/2}.
  - Corollary 1(ii), eqs. (7)–(8), p. 8: for a subvector, the Schur complement G₁₁ − G₁₂G₂₂⁻¹G₂₁. This is the
    efficient information of COLLAPSE §1 and of the paper's Proposition 4.
  - Theorem 5, p. 10: the radius of η(B_P(θ₀, ε)) is ε·der as ε → 0.
  - They call der "the condition number for the problem of inference on η" (p. 3). They tie it to Rothenberg's
    Theorem 1 and to weak instruments (pp. 9–10).
- **The not-identified regime.** Pötscher 2002, Econometrica 70, Thm 2.1: if the oscillation of the functional at
  P₀ is positive, no estimator's risk tends to zero near P₀, so no uniformly consistent estimator exists
  [SECONDARY via Forchini and Hillier, Thm 1, p. 6, and via Takatsu and Kuchibhotla, Suppl. I; Pötscher UNREAD].
- **The singular regime.**
  - Hölder conditional stability, ‖f − f†‖ ≤ R φ(‖F(f) − F(f†)‖) on a set Q, anchored at f†, with φ a power in the
    Hölder case. Source: Werner and Hofmann 2019, arXiv 1905.09765 [PASSAGE: Assumption 2, eq. (7), p. 3].
  - Exponent ¼ under singular information: Rotnitzky, Cox, Bottai and Robins 2000 [SNIPPET, from SEAM_A R2.5].
  - Rates that differ between parameters near singular points of mixtures: Ho and Nguyen [SNIPPET].
  - That an analytic model has some power: the Łojasiewicz inequality [recall; UNREAD].
- **κ_g of order 1/ε off the invariants.** This is the paper's Proposition 4: the block inverse with a Schur
  complement. The paper's footnote says "None of Proposition 4 is new". Forchini and Hillier's Cor. 1(ii) is its
  statistical form.
- **A scope defect in C1(ii) as stated** ⟦HAND⟧. The three regimes are not exhaustive.
  - Take F(c) = exp(−1/c²) and g = c. The admitted set is |c| ≤ (log 1/U)^{−1/2}. So ω_g tends to zero more slowly
    than any power of U. The closed form matches bisection at U = 10⁻⁴, 10⁻¹⁰ and 10⁻⁴⁰ to six digits (script
    `/tmp/audit_relax/scripts/check_c4_scaling.py`, scratch, not kept). Seam A's second read (5c) found the same for
    the coefficient shadow.
  - The trichotomy needs analyticity or a finite order of vanishing.
  - It also needs localisation or compactness. Without them, θ_n → ∞ with P_{θ_n} → P_θ* keeps ω_g away from zero
    when the fibre is a point (Pötscher's positive oscillation covers this).

**C2, the cost.** Stripped: ρ(θ, θ′) = d(P_θ, P_θ′) is a pseudo-distance on Θ, and cost(φ) = sup_θ ρ(θ, φθ) is the
uniform distance of φ from the identity. ⟦HAND⟧ the whole proof:
- cost(φ∘ψ) = sup_θ ρ(θ, φψθ) ≤ sup_θ [ρ(θ, ψθ) + ρ(ψθ, φ(ψθ))] ≤ cost ψ + cost φ.
- For a bijection e, cost(e⁻¹) = sup_θ ρ(θ, e⁻¹θ) = sup_θ′ ρ(eθ′, θ′) = cost e.
- If P = Λ∘ρ_red and φ preserves the fibres of ρ_red, then P_φθ = P_θ, so the cost is 0.

This is the right-invariant uniform distance on the bijections of a pseudo-metric space. The Lean record confirms that
the proofs use only `edist_self`, the triangle inequality and `edist_comm`. The claim is KNOWN as a trivial
consequence.
- Neighbours, for attribution only (read by `SCOUT_COST`, not re-read here):
  - Wang, Walters and Yu 2022, Def. 2.1: ε-approximate invariance, uniform over the group.
  - Burago, Ivanov and Polterovich 2008, §1.1: the pseudo-norm axioms.
  - Mariucci, Property 3.1: sup-TV bounds Le Cam's Δ.
- Unread, and attribution only:
  - Torgersen 1991, §6.5 (invariance of experiments). The shelf holds ch. 1, 2 and 7 only. A [GREP] of them found no
    re-indexing of an experiment by a map of Θ. Ch. 7, Ex. 7.4.24, p. 403, points to §6.5.
  - Le Cam 1986.
- The seed's "with a leak the length is of order ε times the displacement along the fibre" has no proof and is not
  in Lean.

**C3, the curvature identity.** Stripped: the Frobenius tensor of the Fisher-orthogonal complement of the fibre,
written with expected score moments. ⟦HAND⟧ derivation:
- Setting: g is the information metric, ∇ is any torsion-free connection, and ∇* is its conjugate, defined by
  X g(Y, Z) = g(∇_X Y, Z) + g(Y, ∇*_X Z) (Nielsen, arXiv 1808.08271v2 [PASSAGE: §3.2, Def. 1, eq. (35)]).
- The α-connections are torsion-free and pairwise conjugate. Also ∂_i g_jk = Γ^α_{ij,k} + Γ^{−α}_{ik,j} (ibid.
  [PASSAGE: §3.9, eqs. (100)–(103) and the line after]).
- Write X_i = ∂_i − a_i ∂_k with g(X_i, ∂_k) = 0. Then g(∇_{X₁}X₂, ∂_k) = −g(X₂, ∇*_{X₁}∂_k).
- ∇*_{X₁}∂_k = ∇*_{∂_k}X₁ + [X₁, ∂_k], and [X₁, ∂_k] = (∂_k a₁)∂_k is vertical.
- So g([X₁, X₂], ∂_k) = g(X₁, ∇*_{∂_k}X₂) − g(X₂, ∇*_{∂_k}X₁) = Γ*(k, h₂; h₁) − Γ*(k, h₁; h₂), with h_i frozen at
  the point.
- With [X₁, X₂] = −F∂_k and ∇* the exponential connection, Γ^e(u, v; w) = E[(∂_u∂_v ℓ)(∂_w ℓ)]. This gives
  i_kk F = E[(∂_k s̃₁)s̃₂] − E[(∂_k s̃₂)s̃₁], the seed's identity.
- Since the derivation holds for every torsion-free conjugate pair, independence of α is automatic.
- Check: exact rational arithmetic for a generic polynomial metric at one point, Levi-Civita connection. The
  difference between the two sides is 0 at 30 digits. Script `/tmp/audit_relax/scripts/check_bracket_identity.py`,
  scratch outside the project, not kept. One metric, one point.

What else is owned:
- Flatness for the observed information: ω = d(∂_k ℓ)/∂_k²ℓ is closed up to a factor (READS §1, ⟦HAND⟧).
- The exponential-family class: Cox and Reid 1987, §3.2, p. 4 (read by `READS`).
- The condition itself, with the scalar case always solvable and the vector case not in general: Cox and Reid 1987,
  pp. 1, 3–4 (read by `READS`).
- The printed discussion reportedly explains orthogonality by Frobenius' theorem (Barndorff-Nielsen; Moolgavkar and
  Prentice). Moolgavkar and Prentice reportedly add de Rham's theorem for total orthogonality. Source: Slater 2000,
  arXiv quant-ph/0006009v2 [PASSAGE: §III.B.1, p. 6]; the discussion itself is [UNREAD].
- Whether Amari 1985 (p. 254) or the discussion (pp. 19–39) prints the integrability condition for a vector of
  interest in this form is UNCLEAR. Both are unread and not open access. This changes attribution, not the
  verdict.

The computed nonzero F (one model, four points, one point by two routes):
- It is an instance of Cox and Reid's "not in general possible".
- The note's own registered prior that F ≠ 0 was 0.7.
- "Below resolution" is explained by a scaling argument for the two coarse rows (COLLAPSE §7). For the two fine rows
  it comes from constants. Practically it is a negative result: in the one model computed, the obstruction does not
  matter.

**C4, volume exponent against a claim's exponent.** ⟦HAND⟧, exact by scaling, on Θ = [−1, 1]² with g = b:
- F₁(a, b) = (a⁴, b⁴). Then {‖F₁‖ ≤ U} = U^{1/4}·{x⁸ + y⁸ ≤ 1}, with volume ∝ U^{1/2}. The spread of b is 2U^{1/4}.
- F₂(a, b) = (a², 0). Then {‖F₂‖ ≤ U} = {|a| ≤ U^{1/2}} × [−1, 1], with volume 4U^{1/2}. The spread of b is 2.
- The volume exponents are the same (λ = ¼ for K = ‖F‖²). The claim is resolved at U^{1/4} in one model and not at
  all in the other.
- F₃(a, b) = (a³, b⁶) has the same volume exponent with b at U^{1/6}, so finite exponents can differ too.
- Check: the areas, integrated over a by quadrature, have log-slope 0.5000 in U for all three maps, from U = 10⁻²
  to 10⁻⁸ (same script). The largest |b| is set by the slice at a = 0, read off by hand.

A volume exponent cannot see which directions a set extends in. In singular learning theory the coefficient is
defined, and finite, on non-identified true sets. Example: K = w₁²w₂⁴ (true set: both axes) has λ = ¼ (Lau, Furman,
Wang, Murfet and Wei, arXiv 2308.12108v2 [PASSAGE: §3, Fig. 2 and Def. 1, p. 4]). KNOWN as a trivial
consequence. The seed's family, through a Newton polygon, is a richer instance of the same fact.

A correction to a record (not applied):
- COLLAPSE §10 says the two models "can differ in p". That overstates the result. Seam A check 9a puts the α = +1
  curves inside F⁻¹F(θ*), so that member's claim c₁ is not identified.
- The pair contrasts "singular, p = ¼" with "not identified". The seed's wording "order one" is correct.

### Applied Verdict: FAIL

- **Decision test.**
  - The relaxed framework gives no quantity a practitioner can compute beyond κ_g (the paper's Proposition 4, and
    Forchini and Hillier's der) and the spread of the claim over the admitted set. Practitioners already get that
    spread from profile likelihood (Raue et al. 2009, cited in the paper) or by Monte Carlo.
  - The curvature F is below resolution in the one model computed, so it would not change a decision there.
- **Computational comparison.** None: no estimator or criterion is set against a standard one on several systems.
- **Regime boundaries.** The paper states its regimes for the leak (ε√T, εT). The new trichotomy is not exhaustive
  (C1(ii) above).
- **Practitioner hostility test.** "I already report a profile-likelihood interval for the claim, or its
  delta-method standard error, which is κ_g/√n. Why use this?" The seed has no concrete answer. Kill condition met:
  "cannot answer why not just profile or cross-validate".

### Contribution Type Verdicts (mode=full only)

**Type 3 (unifying framework), C1: FAIL.** The bar is method transfer, demonstrated.
- The nearest transfers in the sources:
  - Condition numbers from numerical analysis to inference on a claim: done by Forchini and Hillier 2005
    (Thm 6, p. 10, distance to an ill-conditioned problem, citing Zolezzi and Demmel).
  - Modulus-of-continuity lower bounds from nonparametric functional estimation to fits through reduced dynamical
    models: not attempted in the seed or its sources.
  - Newton-polygon nondegeneracy (Kouchnirenko) to decide the singular exponent: proved by hand only in one
    constructed family (SEAM_A second read, 3c). It is not demonstrated on a model of interest, and the existence of
    an exponent for analytic models is Łojasiewicz's.
- No technique moves from one domain to the other with a consequence shown in the second. "These look alike"
  without "therefore this applies here".

**Type 4 (implicit: the anchored spread of C1(ii); the cost of C2): FAIL.**
- The anchored spread is Cai and Low's local modulus. Its first-order constant is Forchini and Hillier's der.
- The cost is the uniform distance from the identity.
- Three-statements test: no statement was found that these words state and standard vocabulary cannot. The one
  candidate non-trivial result, "length of order ε times fibre displacement", is unproved.

**Type 1 (new theorem), C2: FAIL.** Both prongs of the bar fail. It is a two-line triangle inequality (⟦HAND⟧
above): routine and folklore. Torgersen §6.5 and Le Cam 1986 would change the attribution only.

**Type 1 (new theorem), C3: FAIL.** The identity is the Frobenius tensor of a horizontal distribution, expanded with
the defining identity of conjugate connections in five lines (⟦HAND⟧, checked symbolically at one point). An
information geometer would call it routine. Cox and Reid own the condition, and Frobenius is reported in the
printed discussion (secondary).

**Type 2 (new proof or computation of a known thing), C3: FAIL.** The bar asks for (a), (b) or (c):
- (a) A technique applicable elsewhere. Not met: the Gaussian trace form of Γ is textbook, and computing F in other
  Gaussian models needs nothing new.
- (b) An unexpected connection. Not met: that Cox and Reid's compatibility condition is a Frobenius condition is
  expected, and Amari 1985 is cited by Cox and Reid for the construction.
- (c) A substantial simplification. Not met.
- The one computed instance shows a failure that Cox and Reid already say is generic.

**Type 5 (impossibility or counterexample), C4: FAIL.**
- (a) Does it close a direction people pursue? The nearest direction found is a gloss in Lau et al. (arXiv
  2308.12108v2 [PASSAGE: App., related work, p. 18]): "the LLC can be viewed as a quantitative measure of 'how
  identifiable' the network is near a particular parameter". No source read uses the volume exponent as a
  criterion for identifying a given functional. The counterexample follows from the definition of a volume exponent
  (⟦HAND⟧ above).
- (b) Does it sharpen an existing impossibility? Not met.

**Type 6 (exposition or translation), C4: FAIL.**
- Audience: users of the local learning coefficient.
- The fact sits inside Watanabe's own framework, which exists because non-identified true sets have finite λ. It is
  accessible to them.
- The translation is a remark, not non-trivial conceptual work.

### Cross-reference

Known components, and an assembly known in kind:
- Forchini and Hillier 2005 already assemble, for a claim, the condition number, the Fisher information, the
  Schur-complement information for a subvector, identification, ill-posedness and weak identification. That is
  C1(ii) at exponent one.
- Donoho and Liu, and Cai and Low, supply the local modulus. Pötscher supplies the not-identified regime. Hölder
  conditional stability supplies the singular regime.
- The three residuals offered as new (C2, C3, C4) each fail on the routine prong. No read can raise them.
- The Lean checks (`LeakGeometry`, `ReductionHub`, `LocalFibres`) verify the Lean statements. They are not evidence
  of novelty.

### Recommendation

**Park.**
- Types evaluated: 3 (C1), 4 (implicit, C1 and C2), 1 (C2), 1 and 2 (C3), 5 and 6 (C4).
- Bars failed:
  - Type 3: no demonstrated transfer.
  - Type 4: no new statement.
  - Type 1: routine (C2, C3).
  - Type 2: no technique, no unexpected connection, no simplification (C3).
  - Type 5: trivial, no live direction closed (C4).
  - Type 6: already accessible, no conceptual work (C4).
- Not an open question in the framework's sense. The one sharp open item in the sources (seam A, β² + 8α = 0) is a
  finite-determinacy question owned by singularity theory.

Weights for the user's choice. These are my priors, not validated data. They do not drive the recommendation,
which rests on the owners read and the derivations checked.
- Option A, park now: probability of a cleared bar 0; cost 0.
- Option B, read the Cox and Reid discussion (pp. 19–39) and Amari 1985 (p. 254) first, then park:
  - Probability that a programme verdict changes: about 0, since C3 fails on the routine prong.
  - Probability that C3's attribution moves to "in print": about 0.5.
  - Cost: a library request (the user's step) and about an hour.
  - Expected bars cleared: 0, the same as A. B is worth doing only for correct credit, which the project's rules
    require before anything is printed.
- No check was found whose outcome could clear a bar (next section). So there is no break-even point to state.

### Referee estimate: REJECT-LIKELY
Venue class: none as a research contribution. The material fits as a paragraph in an exposition with the owners
credited.
Value carried by: none (factor 3 needs a new statement or tool; none survives).
Main risk a referee would raise: Forchini and Hillier 2005 and Cai and Low 2015 already own the claim-level
condition number and the anchored modulus, and they are not credited. C2–C4 are routine.

Per claim:
- **C1: REJECT-LIKELY.** An owner of the main object is in print and not credited.
- **C2: REJECT-LIKELY.** Routine.
- **C3: REJECT-LIKELY at a research journal.** At most BORDERLINE as a letters-type note, and only if the discussion
  (pp. 19–39) and Amari 1985 turn out not to contain it. That is a read-depth cap, meaning "read these first", not
  a quality grade. Even then a referee would likely call the identity routine and the example inconsequential.
- **C4: REJECT-LIKELY.** Routine.

Calibration:
- I set these against the community bank (`audit_benchmark/calibration_v2_2026-10-26/RESULTS.md`), not against
  this project's earlier kills.
- The bank's known weakness is leniency when the owner is obscure or unread (misses RN3, NR4). Here the owner of
  C1's object was found and read at passage depth.
- C2–C4 fail on a routine derivation written out here, which the bank's renaming rule (RN1) and the v2.1 caps treat
  as REJECT-LIKELY. A referee in statistics would see Forchini and Hillier's der and Cai and Low's local modulus at
  once. An information geometer would see C3 as the Frobenius tensor.

## Per claim, in one place

- **C1.**
  - Status: (i) owned. (ii) owned in kind: the object and its regular constant are owned; the three-regime
    packaging was not found stated as such.
  - Nearest owners: Rothenberg 1971, Thm 1 (p. 579) and Thm 8 (p. 586); Forchini and Hillier 2005, Def. 2 and
    Thm 3 (pp. 7–8); Cai and Low 2015, eq. (5) (p. 4).
  - Best type it could support: Type 6, as exposition inside the paper. As a Type 3 framework it fails: no transfer
    is demonstrated, and the regimes are not exhaustive without analyticity and localisation.
  - Observed: der(η, p₀) = [λ_max(η̇G⁻¹η̇ᵀ)]^{1/2} is printed in the working paper, with the Schur complement for a
    subvector.
  - Referee estimate: REJECT-LIKELY.
- **C2.**
  - Status: owned in kind. The group-uniform version is Wang, Walters and Yu 2022, Def. 2.1. The axioms are
    Burago, Ivanov and Polterovich 2008, §1.1 (both read earlier by `SCOUT_COST`). The per-element statement was not
    found stated.
  - Best type: Type 1. Fails on the routine prong.
  - Observed: the whole proof is the triangle inequality and a re-indexing (⟦HAND⟧). The Lean proofs use only
    `edist_self`, the triangle inequality and `edist_comm`.
  - Referee estimate: REJECT-LIKELY.
- **C3.**
  - Status: the condition is owned by Cox and Reid 1987, eq. (4) and pp. 3–4. The Frobenius reading is owned in
    kind by the printed discussion (secondary, via Slater 2000, p. 6). The explicit identity was not found stated
    in what was read.
  - Best type: Type 2. It fails: the identity is a five-line consequence of the conjugate-connection identity
    (Nielsen, eq. (35)) and Frobenius, checked symbolically at one point.
  - Referee estimate: REJECT-LIKELY. BORDERLINE as a letters note at most, after the discussion and Amari 1985 are
    read.
- **C4.**
  - Status: owned in kind. A volume exponent is finite on non-identified true sets (Lau et al., Fig. 2, p. 4). The
    explicit distinction was not found stated.
  - Best type: Type 5. Fails: it follows by scaling in two lines (⟦HAND⟧, checked numerically), and no live
    direction is closed.
  - Observed: (a⁴, b⁴) and (a², 0) both have volume ∝ U^{1/2}. The spread of b is U^{1/4} in one and 2 in the other.
  - Referee estimate: REJECT-LIKELY.

## The single read or check that would most change the verdict

No read or check on the table can move a programme verdict.
- C2, C3 and C4 fail on the routine prong. A read can only move their attribution.
- C1 fails Type 3 for lack of a demonstrated transfer. The one transfer I considered was modulus-based lower bounds
  (Donoho and Liu) applied to a reduced model at an exactly degenerate but identified point. It has nowhere to run
  in the project's models:
  - The linear slow–fast pair is regular at every fixed ε. Its efficient information for the fibre is positive at
    all four points (COLLAPSE §7: 1.6e−5 down to 4.5e−8), so its exponent is one by construction.
  - Example A's rescaling direction is exactly unidentified, which is the third regime, not p < 1.
  - The only degenerate but identified point in the records is seam A's constructed family, which is not a model
    of interest.

The most decisive read is the printed discussion of Cox and Reid 1987, pp. 19–39 (p. 19 first, where
Barndorff-Nielsen continues with a parameter of interest of dimension r > 1), then Amari 1985, p. 254. It settles
whether C3's integrability form and its information-geometric expression are already in print. It changes C3's
attribution and lifts the read-depth cap on its referee estimate. It cannot raise the programme verdict.

## Records this audit bears on (listed, not edited)

- `paper/core.tex`, footnote to Lemma 1 ("Identifiability as conditioning … the condition number of the whole
  parameter and not of a claim"), and the Opening's κ_g:
  - Forchini and Hillier 2005 define the condition number of a claim, with Fisher information and the Schur
    complement. The citation is owed.
  - Cai and Low 2015, eq. (5), and Donoho and Liu 1987, §9.4, are owed for any anchored modulus.
  - Pötscher 2002 is owed for the not-identified regime.
- `notes/seams/SEAM_A_2026-12-03.md`, R2.5 ("A local modulus at a point was not found"): now found (Cai and Low;
  Donoho and Liu via Takatsu and Kuchibhotla; Forchini and Hillier, Def. 2).
- `notes/COLLAPSE_2026-12-07.md`:
  - §10 "differ in p" overstates (C4 above).
  - §10 "not searched at all" for the volume exponent: it is now searched, and it is routine.
  - §10 leaves C1(ii) without its scope conditions (analyticity, localisation).
- `notes/SCOUT_LEAK_GEOMETRY_2026-12-07.md` says Torgersen ch. 1–2 and 7 are on the shelf. Its invariance section is
  §6.5, which is not on the shelf.
- `HUB_2026-12-07.md` owners list: add Rothenberg 1971, Thm 8 (p. 586) for the row-span criterion for one function.

## Bearing on the why

The relaxation replaces "a view fixes a claim or not" with a graded modulus. This bears on WHY.md's third question
(a hidden idealisation: the exact reduction ε = 0 makes the dichotomy look sharp). It involves one record and no
loop, so it does not touch the gluing question. Serving the why does not make it more novel.

## Sources and read depth

Read for this audit:
- Rothenberg 1971 [shelf; PASSAGE: pp. 579–580, 586].
- Cole 2017 slides, Kent [PASSAGE: slides 28–30].
- Cai and Low 2015 [PASSAGE: pp. 1–6].
- Takatsu and Kuchibhotla 2024 [PASSAGE: p. 7; Suppl. I, pp. 78–79].
- Forchini and Hillier 2005 [PASSAGE: pp. 1–10]. No journal version was located.
- Werner and Hofmann 2019 [PASSAGE: §1, p. 3].
- Slater 2000 [PASSAGE: §III.B.1, p. 6].
- Nielsen 2020 [PASSAGE: §§3.2, 3.9].
- Lau et al. 2024 [PASSAGE: p. 4, p. 18].
- Shen, Li and Tong 2025 [abstract; GREP].
- Watanabe 2010, JMLR [GREP].
- Torgersen 1991, ch. 1, 2, 7 [shelf; GREP].
- Donoho and Liu 1991 II; Ho and Nguyen; Bates and Watts 1980; Cook and Goldberg 1986 [SNIPPET].

Relied on from project records, not re-read here:
- de Sá 2026; Amari and Kawanabe 1993; Cox and Reid 1987 pp. 1–18 (`READS_LEAK_GEOMETRY`).
- Mariucci; Wang, Walters and Yu; Assaad et al.; Burago, Ivanov and Polterovich (`SCOUT_COST`).

Unread, each able to move an attribution and none a verdict:
- Cox and Reid's discussion, pp. 19–39.
- Amari 1985, p. 254.
- Torgersen 1991, §6.5.
- Le Cam 1986.
- Pötscher 2002.
- Donoho and Liu 1987 and 1991.
- Rotnitzky et al. 2000.
- Huzurbazar 1950 and 1956.
- Bates and Watts 1980 (no open copy found).
- Łojasiewicz 1963.
- Kouchnirenko 1976 and Kuo 1969 (on the shelf; not opened here).
- Micchelli and Rivlin 1977; Plaskota 1996 (optimal recovery).

Searched thinly or not at all:
- Optimal recovery (named in the brief for C1): one search, snippet depth only.
- C2: one web search, which found Le Cam's distance defined for experiments on one parameter set and nothing on
  re-indexing by a map of Θ. Le Cam and Torgersen §6.5 rest on the earlier prior-art search (`SCOUT_COST`) plus a grep of three
  shelved Torgersen chapters.
- Neither gap can move C2's verdict, which fails on the routine prong.

Searches: 15 web searches, open-access only, default client, no browser, no login. Full or passage reads: 10
sources, plus 4 by grep. Checks: two scripts in `/tmp/audit_relax/scripts/`, scratch outside the project, not kept.

## Correction, 2026-12-08 (user)

The verdict above ("park") is not how this audit is to be used. An audit is run to find where the fields' frontier
lies and where the work sits against it; it does not decide whether a line of inquiry stops. Read the owner entries
above as that map: who owns each piece, and where each stops. The stopping points as read are in `doc/LOG.md`,
entry of 2026-12-08. "No bar is cleared" stands as a statement about a claim of novelty for the day's results, and
about nothing else.

