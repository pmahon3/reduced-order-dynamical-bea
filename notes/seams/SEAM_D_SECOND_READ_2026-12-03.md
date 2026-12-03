reviewed: false

# Seam D, Round 2: second read (2026-12-03)

Independent hostile read of `SEAM_D_2026-12-03.md` § Round 2, its "Needs a second read" list, plus T1 and T4 (not
listed, but T2 rests on T1 and the brief names T4's exact counterexample). All mathematics below written by me is
⟦HAND⟧. Scripts are my own and do not import the author's `r2lib.py`: `/Users/pmahon/.claude/jobs/898b1db8/tmp/second_reads/D/`
(`lib.py`, `t4_t5_t7.py`, `t2_t3.py`). One run each; timed at 1.2 s and 1.8 s, under 90 MB.
SEAM_A read at its R2.6 only ("Where seam A meets the others"): it states no conflict with D, and I found none.

## Verdict table

| # | statement | verdict | what I observed |
|---|---|---|---|
| — | T1 (not listed): V_ℒ(E) = max_κ V_ℒ(D_κ) = max_λ G_ℒ(λ,E); G concave | CONFIRMED | Proof re-done by hand; finite game, bilinear risk, sup of concave over fibres of a linear map. |
| 1a | T2 ⇐ (sufficiency) | CONFIRMED | Composing an E₁-rule with M gives an E₂-rule with the same Bayes risk; holds per λ. |
| 1b | T2 ⇒, Step 1 (separation, action set Y₁, identity rule) | CONFIRMED | Every inequality points the right way; the uniform law adds a factor 1/\|Γ\|; strictness survives the max over κ₁ (compact, continuous). |
| 1c | T2 ⇒, Step 2 (supergradient h) | CONFIRMED | u is in the relative interior of the simplex, so a supergradient exists; the inequality is used over the whole simplex. Own run: 190 failing (E₁, E₂, κ₂) cases with ternary Y, all flipped by ℓ + h (smallest margin 8.9·10⁻³). The LP's separating ℓ alone did not flip 10 of the 190. |
| 1d | T2 cross-check: deterministic case | CONFIRMED | Reduces exactly to T7's cover order (details below). |
| 2a | T3: the corner is a garbling of every blend; overlap gives an uninformative blend | CONFIRMED | Two segment moves plus transitivity; diagonal lies in every testing region. |
| 2b | T3 / R2.1 / T4: "with binary Y the least favourable blend is the same for every loss" | GAP | True only when g is also two-valued (the rectangle I₀ × I₁). Binary Y with \|g(Θ)\| = 3 already loses it: least favourable blend q = 0.3 for "is g = 0?" and q = 0.7 for "is g = 2?"; V = 7/17 by hand, LP agrees to 6 digits. Fix: add "and binary g" wherever binary Y is said to give one least blend. |
| 2c | T3: weighted 0-1 losses decide the order; V = reciprocal of the "support function" | GAP | Conclusion true. As written the formula gives 1/∞: the set {Φ_D ≥ 1} is unbounded upward. Fix: V_w = 1 / min{u/w₀ + v/w₁ : Φ_D(u,v) ≥ 1}. |
| — | T4 (not listed): E_Z, E_B flip; 1/3 > 1/4 and 3 − 2√2 < 3/16 | CONFIRMED | All four values recomputed on the full four-point Θ by my LP (primal = dual to 10⁻¹²) and certified exactly by hand (equaliser rule + two-point prior). Absolute error = 0-1 here. Finite action set {0, ¼, √2 − 1, ¾, 1} gives the same values. |
| 3a | T7: V = max_c v(S_c); cover order ⟺ ⪰_g (membership loss, 1/\|S²_c\|) | CONFIRMED | Averaging over γ ∈ S²_c gives the bound. Two-valued equivalence and the {0,1,2} example rechecked. |
| 3b | T7: V_{ℓ(\|a−g\|)} = ℓ(d_g) for convex increasing ℓ; "orders reductions as d_g does" | GAP | True with hypotheses the text omits: g real-valued; the action set contains the fibre midpoints (A = ℝ is outside R2.3's finite-A class); ℓ strictly increasing for "orders as d_g does" (nondecreasing ℓ can tie). |
| 4 | T5 numbers: b_{3/8} = 0.1875(1+s), unique max at s = 1; b_{1/2} piecewise, unique max at s = 5/7, value 5/14 | CONFIRMED | Derived by hand; grid of 70,001 s values agrees to 6·10⁻¹⁷. Minimax 0-1 = 3/8 at s = 1 (LP); squared error 0.20139 at s ≈ 0.666; at s = 1 it is 0.19052. |
| 5 | V_sq(E_Z(η)) = η/(1+√η)², and the window expansion | CONFIRMED | All four closed forms derived; LP matches at every η run. Lower edge ε/η = 1 − 2√η + 4η + O(η^{3/2}); upper 1 − η + O(η²). Scope note: the window is nonempty for η ∈ (0,1), and empty at η = 1, not "every η > 0" (R2.0). |
| 6a | T6: no-data value for every loss ⟺ the hulls of the level sets meet (binary g) | CONFIRMED | Strictness V₀₁ < ½ on each informative dichotomy, plus compactness of the blends. |
| 6b | Seam-1 corollary: Var(g)(1 − ρ_max) ≤ r₁ + r₂; meet trivial under full-support noise | CONFIRMED | Hypothesis made explicit: finite alphabets and N_k(c)(y) > 0 for every c and y, so the joint support of (Y₁, Y₂) is full and the common part is constant. I re-proved the inherited (R3) by hand (below). |

Counts (15 rows): 12 CONFIRMED, 3 GAP, 0 FALSE, 0 UNDECIDED. By listed item: 1, 4, 5 and 6 CONFIRMED; 2 and 3 each
have one confirmed core and a GAP sub-part (2b, 2c; 3b). Not listed: T1 and T4 CONFIRMED.

## Details

### T1 (not listed; T2 rests on it)

- **Restated.** Θ, Y, Γ = g(Θ) and A are finite, and ℒ : Γ × A → ℝ. Then V_ℒ(E) := min_δ max_θ R(θ, δ) equals
  max_π B_ℒ(π). That in turn equals max_λ G_ℒ(λ, E), where G_ℒ(λ, E) := max{B_ℒ(π) : g₊π = λ}. G_ℒ(·, E) is concave.
- ⟦HAND⟧ Rules form a polytope and priors a simplex, and the risk is bilinear, so von Neumann applies. Write
  π = λ·κ. Since ℒ sees θ only through g, B_ℒ(π) = B_ℒ^Γ(λ, D_κ).
- Concavity: take π, π′ near-optimal for λ and λ′. The mixture tπ + (1−t)π′ has law tλ + (1−t)λ′ of g, and B is concave
  in π. ✓
- G is continuous: it is a max of a jointly continuous function over a compact set. This is used in T2.
- **CONFIRMED.**

### Item 1: T2

**Restated.** Θ, Y₁, Y₂ and Γ are finite. Say E₂ ⪰_g E₁ if V_ℒ(E₂) ≤ V_ℒ(E₁) for every ℒ : Γ × A → ℝ with A finite.
Then E₂ ⪰_g E₁ iff for every blend κ₂ of E₂ there are a blend κ₁ of E₁ and one kernel M : Y₂ → P(Y₁), the same for all γ,
with D₂(κ₂)(γ)M = D₁(κ₁)(γ) for every γ.

**⇐** ⟦HAND⟧
- Fix π₂ = (λ, κ₂) and take the κ₁ and M of the condition.
- For any rule δ₁ of D₁(κ₁), the rule Mδ₁ of D₂(κ₂) has the same Bayes risk under λ. So
  B(λ, D₂(κ₂)) ≤ B(λ, D₁(κ₁)) ≤ V(E₁).
- Take the sup over π₂: V(E₂) ≤ V(E₁). ✓

**⇒, Step 1** ⟦HAND⟧
- The set K of pairs (M, κ₁) is a product of polytopes. The map (M, κ₁) ↦ D₂(κ₂)M − D₁(κ₁) is jointly affine, since κ₂
  is fixed. Its image X is a compact convex polytope that misses 0.
- Strict separation gives ℓ ∈ [−1,1]^{Γ×Y₁} with ⟨ℓ, x⟩ ≥ δ > 0 on X.
- Take A = Y₁ and the uniform law u.
  - Bayes risk of D₂(κ₂): B(u, D₂(κ₂)) = (1/|Γ|) min_M ⟨ℓ, D₂(κ₂)M⟩. Every rule of E₂ is a kernel M, which depends on y₂
    alone, not on γ. ✓
  - Bayes risk of a blend of E₁: B(u, D₁(κ₁)) ≤ (1/|Γ|)⟨ℓ, D₁(κ₁)⟩, the identity rule. ✓
- So B(u, D₁(κ₁)) ≤ B(u, D₂(κ₂)) − δ/|Γ| for every κ₁.
- The max over κ₁ is attained, by compactness and continuity. Hence G_ℓ(u, E₁) ≤ G_ℓ(u, E₂) − δ/|Γ| < G_ℓ(u, E₂). ✓
- Any law of full support would do in place of u. A law with a zero would lose the strictness.

**⇒, Step 2** ⟦HAND⟧
- Adding h(γ) adds ⟨λ, h⟩ to every rule's Bayes risk, so V_{ℓ+h}(E) = max_λ [G_ℓ(λ, E) + ⟨λ, h⟩] by T1.
- G_ℓ(·, E₁) is concave and finite on the simplex. u is in its relative interior, so a supergradient s exists in the
  affine hull (Rockafellar, Thm 23.4; recalled, unread). Extend s to ℝ^Γ in any way.
- With h = −s, for every λ in the simplex: G(λ) + ⟨λ, h⟩ ≤ G(u) + ⟨s, λ − u⟩ − ⟨s, λ⟩ = G(u) + ⟨u, h⟩. So
  V_{ℓ+h}(E₁) = G_ℓ(u, E₁) + ⟨u, h⟩ < G_ℓ(u, E₂) + ⟨u, h⟩ ≤ V_{ℓ+h}(E₂). ✓
- The loss ℓ + h keeps the finite action set Y₁, so it lies in the class.

**Smallest hand case** ⟦HAND⟧
- Take T4's least blends: (0, 0.5) for E_Z and (0.25, 0.75) for E_B.
- (0, 0.5) is outside the testing region of (0.25, 0.75). On the line x = 0 that region holds only (0, 0).
- (0.25, 0.75) is outside the testing region of (0, 0.5). At x = 0.25 that region tops out at 0.5 + 0.5·0.25 = 0.625.
- So T2 and T3 predict that neither experiment is ⪰_g the other. This matches the flip in T4.

**Cross-check against T7** ⟦HAND⟧
- Take Ψ_i(θ) = δ_{ρ_i(θ)}. The blends at γ are exactly the laws on C_i(γ) = ρ_i(g⁻¹γ).
- Cover order ⇒ T2's condition: the deterministic kernel M(c) = δ_{c′(c)}, with S²_c ⊆ S¹_{c′(c)}, sends each law on
  C₂(γ) to a law on C₁(γ).
- T2's condition ⇒ cover order: fix c and choose κ₂ with D₂(γ) = δ_c for every γ ∈ S²_c. Then every c′ in the support of
  M(c) has S²_c ⊆ S¹_{c′}.
- So T2 reduces to T7's cover order. The two are consistent.

**Own computation** (`t2_t3.py`)
- Setup: Θ = {0,1}², g = θ₁, Y₁ = Y₂ = {0,1,2}, 150 random pairs, 5 values of κ₂ each (the 4 vertices and 1 random).
- Separation: an LP over the 27 × 4 vertex pairs.
- h: from the numerical one-sided derivatives of G_ℓ(·, E₁) at ½.
- V: computed by the primal minimax LP on the full Θ.
- Results:
  - 190 failing κ₂;
  - all 190 have V_{ℓ+h}(E₂) > V_{ℓ+h}(E₁), smallest margin 8.9·10⁻³;
  - the LP's separating ℓ alone did not flip 10 of the 190, so in this run Step 2 did work the separation alone did not.
- The LP verifies the construction, not the logic. The logic is checked above by hand.

**Verdict:** CONFIRMED, all of 1a–1d.

### Item 2: T3

**2a. Restated.** Binary Y and binary g. The blends form I₀ × I₁. If I₀ lies below I₁ and they are disjoint, the corner
D* = (max I₀, min I₁) is a garbling of every blend. If they overlap, some blend has q₀ = q₁.

⟦HAND⟧
- The garblings of the pair (Bern q₀, Bern q₁) are the pairs (r + q₀(s−r), r + q₁(s−r)), with r, s ∈ [0,1]. This set is
  the parallelogram with vertices (0,0), (q₀,q₁), (1−q₀,1−q₁) and (1,1), the testing region. It is convex and contains
  the diagonal.
- From any blend (q₀, q₁) with q₀ ≤ max I₀ < min I₁ ≤ q₁:
  - raise q₀ to max I₀, along the segment to (q₁, q₁);
  - then lower q₁ to min I₁, along the segment to (max I₀, max I₀) in the new pair's region.
- Transitivity of garbling gives the result. The proof names only the first move; the second is the same argument.
- Overlap: q₀ = q₁ is a constant experiment, a garbling of everything.
- "E₂ ⪰_g E₁ iff D₁* is in the testing region of D₂*" follows from T2 and transitivity. The pair is ordered (γ = 0, γ = 1);
  the region contains the relabelling (1−q₀, 1−q₁), not the swap (q₁, q₀).
- **CONFIRMED.**

**2b. Scope.**
- T3's setting has g = θ₁, two-valued. But R2.1 ("With three outcomes there is not even one least favourable blend"),
  T3's "So with binary Y the least favourable blend is the same for every loss", and T4's "when a least blend exists
  (binary Y)" read as if binary Y were enough.
- It is not enough. Counterexample ⟦HAND⟧, confirmed by LP (`t2_t3.py`):
  - Models: Θ = {θ₀, θ₁, θ₁′, θ₂} with laws Bern(0), Bern(0.3), Bern(0.7), Bern(1), and g = (0, 1, 1, 2). The blends at
    γ = 1 are Bern(q), q ∈ [0.3, 0.7].
  - (0, q, 1) is a garbling of (0, q′, 1) only if r = 0 and s = 1, that is q = q′. So no blend is a garbling of another.
  - Loss "is g = 0?": V = 7/17 = 0.4118, least favourable q = 0.3 (q = 0.7 gives 0.2308).
  - Loss "is g = 2?": V = 7/17, least favourable q = 0.7 (q = 0.3 gives 0.2308).
- **Fix:** say "binary Y and binary g".
- T2 and the order T3 states inside its own setting are unaffected.
- **GAP.**

**2c. The weighted 0-1 sub-claim.**
- ⟦HAND⟧ For costs (w₀, w₁), V_w = max_λ Φ_D(λw₀, (1−λ)w₁).
- Φ_D is concave and 1-homogeneous, so V_w = 1/m(c), with c = (1/w₀, 1/w₁) and m(c) = min{⟨c, x⟩ : Φ_D(x) ≥ 1}.
- m is the lower support function, minus the support function at −c. The support function at +c is +∞.
- With D* least, V_w(E₂) ≤ V_w(E₁) for every w gives {Φ₂* ≥ 1} ⊆ {Φ₁* ≥ 1}. By homogeneity that is Φ₂* ≤ Φ₁*, the
  testing-risk criterion for dichotomies (Blackwell; recalled, unread). So the conclusion holds.
- **GAP**, wording only: replace "support function in direction (1/w₀, 1/w₁)" by the minimum above.

### T4 (not listed): the exact counterexample

**Restated.**
- Setting: Θ = {0,1}², g = θ₁, binary Y. E_Z = (0, 0, 0.5, 0.9) and E_B = (0.1, 0.25, 0.75, 0.95).
- Conclusion: V₀₁(E_Z) = 1/3 > V₀₁(E_B) = 1/4, and V_sq(E_Z) = 3 − 2√2 < V_sq(E_B) = 3/16.
- So the minimax order for one claim depends on the loss.

Recomputed on the full four-point Θ (`t4_t5_t7.py`). Primal = dual to 10⁻¹² in every case.

| | 0-1 | absolute error (2001-point A) | squared error, A = {0, ¼, √2−1, ¾, 1} | squared error, 2001-point A |
|---|---|---|---|---|
| E_Z | 0.333333333333 | 0.333333333333 | 0.171572875254 | 0.1715729 |
| E_B | 0.250000000000 | 0.250000000013 | 0.187500000000 | 0.1875 |
| E_O | 0.5 | 0.5 | (0.2714: the finite A lacks ½) | 0.25 |

Exact certificates ⟦HAND⟧:
- **E_Z, squared error.**
  - Rule a(1) = 1, a(0) = √2 − 1. Risks at the four θ: 3 − 2√2, 3 − 2√2, ½(2 − √2)² = 3 − 2√2, and 0.1(2 − √2)² = 0.034.
  - Lower bound: the prior P(g = 0) = √2 − 1 on {(0,·), (1,0)}. Its posterior mean at Y = 0 is √2 − 1, so the rule is
    Bayes with Bayes risk 3 − 2√2.
- **E_B, squared error.**
  - Rule a(0) = ¼, a(1) = ¾. Risks: 0.1125, 3/16, 3/16, 0.0875.
  - Lower bound: the uniform prior on (0,1), (1,0) gives Bayes risk 3/16.
- **0-1.**
  - E_Z: rule "say 1 if Y = 1; if Y = 0, say 1 with probability 1/3". Risks 1/3, 1/3, 1/3, 0.067. Prior (1/3 on (0,0),
    2/3 on (1,0)) gives Bayes risk 1/3.
  - E_B: rule a = Y. Risks 0.1, 0.25, 0.25, 0.05. The uniform prior on (0,1), (1,0) gives 1/4.
- **Absolute error = 0-1.** For γ ∈ {0,1}, |a − γ| is linear in a ∈ [0,1], the same as randomising between 0 and 1. ✓
- **One difference from the file.** My LP's least favourable prior for E_Z under squared error with the finite A is
  0.264/0.736, not the file's 0.414/0.586. With a finite A the Bayes risk is flat in λ near the optimum, so the least
  favourable prior is not unique there. With A = [0,1] it is unique, P(g = 0) = √2 − 1 = 0.414, as the file says. No
  error.
- **Verdict:** CONFIRMED.
- **Prior art:** after T1 and T3 the flip is the classical fact that two dichotomies with crossing ROC curves are
  Blackwell-incomparable, so some loss prefers each. Blackwell 1951; the file's own (G1) cites it. The flip is owned in
  substance. What T1 and T3 add is the reduction from a claim with nuisance to one least favourable dichotomy.

### Item 3: T7

**3a. Restated.** Ψ_i = δ_{F_i}, F_i = φ′_i∘ρ_i with φ′_i injective, Θ finite. S^i_c = g(ρ_i⁻¹c). Then
V_ℒ(E_i) = max_c v_ℒ(S^i_c), and E₂ ⪰_g E₁ ⟺ every S²_c lies inside some S¹_{c′}.

⟦HAND⟧
- The rule depends on c only, and the sup over θ splits fibre by fibre. So V = max_c v(S_c), and v is monotone. ✓
- ⇐: V(E₂) = max_c v(S²_c) ≤ max_c v(S¹_{c′(c)}) ≤ V(E₁). ✓
- ⇒: take A = ρ₁(Θ) and ℒ(γ, a) = 1{γ ∉ S¹_a}. Then V(E₁) = 0.
  - Let S²_c be inside no S¹. For any randomised μ on A,
    max_{γ ∈ S²_c} Σ_a μ(a) 1{γ ∉ S¹_a} ≥ the average over γ ∈ S²_c = Σ_a μ(a) |S²_c \ S¹_a| / |S²_c| ≥ 1/|S²_c|. ✓
- Two-valued g:
  - S_c is a singleton or the whole pair.
  - If some S¹ is the pair, everything is covered, and d_g(ρ₁) = |γ₁ − γ₀|/2 is the largest possible value.
  - If every S¹ is a singleton, both singletons occur, since g takes both values on Θ. Then cover ⟺ every S² is a
    singleton ⟺ d_g(ρ₂) = 0.
  - So cover order = d_g order. ✓
- The {0,1,2} example:
  - Fibres {0,1},{2} against {0},{1,2}; d_g = ½ for both.
  - The loss "is g = 0?" gives ½ under ρ₁ and 0 under ρ₂. The loss "is g = 2?" is the mirror case.
  - The cover order holds in neither direction. ✓
- **CONFIRMED.**

**3b. V = ℓ(d_g). Restated.** In 3a's setting, with g real-valued and ℓ convex and increasing, the loss ℓ(|a − g|) has
V = ℓ(d_g). Hence every such loss orders reductions as d_g does.
⟦HAND⟧
- Upper bound: the midpoint action on each fibre gives ℓ(½ diam S_c).
- Lower bound: for any μ, the larger of the risks at the two endpoints s₋ and s₊ of S_c is
  ≥ ½E[ℓ(|a − s₋|) + ℓ(|a − s₊|)] ≥ E ℓ(½(|a − s₋| + |a − s₊|)) ≥ ℓ(½(s₊ − s₋)).
  The steps use convexity, then monotonicity.
- So V = max_c ℓ(½ diam S_c) = ℓ(d_g). ✓
- Hypotheses the text omits:
  - g is real-valued;
  - A contains the fibre midpoints. R2.3's class has A finite; with A = ℝ the loss is outside that class;
  - ℓ is convex and nondecreasing for V = ℓ(d_g), and strictly increasing for "orders reductions as d_g does".
- **GAP** (minor; fix by stating these).

**Not listed, noted.** "|ΔV| ≤ ‖ℒ‖_∞ times the deficiency" holds up to a factor 2 that depends on how the total
variation is normalised. That factor does not affect the limit statement.

### Item 4: T5 numbers

**Restated.**
- Setting: Θ = {θ₀, θ₁, θ₁′}, g = (0, 1, 1), Y = {0,1,2}. The laws are Ψ(θ₀) = (0, ½, ½), Ψ(θ₁) = (0, 0, 1) and
  Ψ(θ₁′) = (0.4, 0.3, 0.3).
- Claim 1: b_{3/8}(s) is uniquely maximised at s = 1, with value 3/8.
- Claim 2: b_{1/2}(s) is uniquely maximised at s = 5/7, with value 5/14.
- Hence no blend is least. The minimax least favourable blends are s = 1 for 0-1 and s ≈ 0.665 for squared error.

⟦HAND⟧ Q_s = (0.4s, 0.3s, 1 − 0.7s).
- **t = 3/8.** tP₀ = (0, 3/16, 3/16) and (1−t)Q_s = (0.25s, 0.1875s, 0.625 − 0.4375s).
  - The terms are 0, 0.1875s, and 0.1875, since 0.625 − 0.4375s ≥ 0.1875 iff s ≤ 1.
  - b = 0.1875(1 + s): strictly increasing, with unique max 3/8 at s = 1. ✓
- **t = ½.** tP₀ = (0, ¼, ¼) and (1−t)Q_s = (0.2s, 0.15s, 0.5 − 0.35s).
  - The terms are 0, 0.15s, and min(¼, 0.5 − 0.35s), with the switch at s = 5/7.
  - b = 0.25 + 0.15s, then 0.5 − 0.2s. Unique max 0.25 + 0.75/7 = 5/14 at s = 5/7. ✓
- No blend maximises both b_t, so none is Blackwell-least. ✓
- Grid (70,001 values of s): agreement to 6·10⁻¹⁷.
- Minimax 0-1 on the full Θ by LP: 0.375, prior 0.375 on θ₀ and 0.625 on θ₁′ (s = 1). ✓
- Squared error:
  - a grid over (t, s) gives 0.201388 at t = 0.465, s = 0.6655;
  - the LP with 2001 actions gives 0.201388, with dual prior s = 0.666;
  - the Bayes maximum at s = 1 is 0.190525. ✓
- **CONFIRMED.**

### Item 5: the closed forms and the window

**Restated.**
- Setting: E_Z(η) = (0, 0, 1−η, 1−η) and E_B(ε) = (ε, ε, 1−ε, 1−ε).
- Closed forms: V₀₁(E_Z) = η/(1+η), V_sq(E_Z) = η/(1+√η)², V₀₁(E_B) = ε, V_sq(E_B) = ε(1−ε).
- Window: the flip holds for ε between the smaller root of ε(1−ε) = V_sq(E_Z) and η/(1+η). In ratio it is
  ε/η ∈ (1 − 2√η + O(η), 1 − η + O(η²)).

⟦HAND⟧
- E_Z(η) is Bern(0) against Bern(1−η). The rule a(1) = 1 is forced.
  - 0-1: equalise t = η(1−t), so V₀₁ = η/(1+η).
  - Squared error: equalise c² = η(1−c)², so c = √η/(1+√η) and V_sq = η/(1+√η)². The equaliser is Bayes for the prior
    whose posterior mean at Y = 0 is c; that prior exists by continuity.
- E_B(ε) is symmetric. V₀₁ = ε, and V_sq = ε(1−ε) with c = ε, Bayes under the uniform prior. ✓
- Window: ε(1−ε) > η/(1+√η)² and ε < η/(1+η).
  - It is nonempty iff η/(1+η)² > η/(1+√η)², that is iff η < 1. At η = 1 it is empty (computed).
  - So the window exists for every η ∈ (0,1). R2.0's "every η > 0" overreaches only past the range where E_Z(η) is
    defined, plus the endpoint η = 1.
- Expansion:
  - η/(1+√η)² = η(1 − 2√η + 3η − …), and ε = that + ε² + …;
  - so ε_lo/η = 1 − 2√η + 4η + O(η^{3/2}), matching "+4η";
  - the upper edge is 1/(1+η) = 1 − η + O(η²).
- Table recomputed. η = 0.1: (0.0615043, 0.0909091). η = 0.001: (0.00094052, 0.00099900). An LP on the full Θ at each
  window midpoint matches the closed forms, and the flip is present at η = 0.5, 0.1, 0.03, 0.01, 0.003, 0.001.
- T4 is this family at η = 0.5, ε = 0.25. ε = 0.25 lies inside the window (0.2200, 0.3333).
- **CONFIRMED** (scope note: η ∈ (0,1)).

### Item 6: T6 and the seam-1 corollary

**6a.** Binary g, finite Θ and Y. V_ℒ(E) equals the no-data value for every ℒ ⟺ conv Ψ(g⁻¹0) ∩ conv Ψ(g⁻¹1) ≠ ∅.

⟦HAND⟧
- ⇐: some blend has D(0) = D(1), so V ≥ the no-data value by T1. V ≤ the no-data value always. ✓
- ⇒ (contrapositive): every blend has D(0) ≠ D(1).
  - For t ≠ ½, Σ min(tD₀, (1−t)D₁) ≤ min(t, 1−t) < ½. At t = ½ it equals ½Σ min(D₀, D₁) < ½.
  - So V₀₁ < ½ on each blend.
  - The function (κ, t) ↦ that sum is continuous on a compact set, so max_κ V₀₁(D_κ) < ½. ✓
- The reduction remark also holds: a ρ-fibre meeting both level sets gives two models with one law, so the hulls meet.
  For binary g, d_g > 0 iff such a fibre exists.
- E_O recomputed by LP: V₀₁ = ½ and V_sq = ¼ (2001-point action set), the no-data values, as the file says.
- **CONFIRMED.**

**6b. Restated.**
- Setting: Y_k = N_k(ρ_k θ), conditionally independent given θ, finite alphabets, and θ drawn from a prior on Θ.
- Hypothesis I add: N_k(c)(y) > 0 for every c and y.
- Conclusion: the common part of Y₁ and Y₂ is trivial, and Var(g)(1 − ρ_max(Y₁, Y₂)) ≤ E Var(g | Y₁) + E Var(g | Y₂).

⟦HAND⟧
- P(Y₁ = y₁, Y₂ = y₂) > 0 for every pair, so the support graph is complete. A function of Y₁ that equals a function of
  Y₂ a.s. is constant. So W = M ∩ N = the constants, and c = ρ_max(Y₁, Y₂) (Rényi 1959; recalled, unread).
- (R3) re-proved without the identity ‖P + Q‖ = 1 + ‖PQ‖:
  - Take z = g − Eg ∈ W^⊥, u = P_M z ∈ M ⊖ W, v = P_N z ∈ N ⊖ W, and S = ‖u‖² + ‖v‖².
  - Then S = ⟨z, u + v⟩ ≤ ‖z‖‖u + v‖, and ‖u + v‖² ≤ S + 2c‖u‖‖v‖ ≤ (1 + c)S.
  - So S ≤ (1 + c)‖z‖², and r₁ + r₂ = 2‖z‖² − S ≥ (1 − c)Var(g). ✓
- This is the scout's route recorded in the core note. It needs only |⟨u, v⟩| ≤ c‖u‖‖v‖, which is the definition of the
  Friedrichs cosine.
- **CONFIRMED.** The route above is an alternative to the identity ‖P + Q‖ = 1 + ‖PQ‖; it is itself ⟦HAND⟧, unchecked by a
  second reader.

## Prior-art attributions

- **Not cited in SEAM_D:** Blackwell–Sherman–Stein, Fritz and Cho–Jacobs (grep). Jacobs appears only as "effectus
  theory" for (P1), which is apt.
- **Neyman test inversion** for (N1) and (P4) is the right owner.
- **Kozen 1981** ("Semantics of probabilistic programs") for the state/predicate-transformer duality: apt.
- **None known to be wrong.**
- **Not verifiable by me:** Lehrer and Shmaya 2008 (J. Appl. Probab. 45, 580–586, "Two remarks on Blackwell's theorem").
  I recall that it exists and treats a malevolent-Nature (maxmin) version, but I did not re-read the quoted p. 585.
- **After my knowledge cutoff, unchecked:** Zhu, Shao, Liu and Hu, arXiv:2611.02914.
- **Owner to add for T4's flip:** the classical incomparability of dichotomies with crossing ROC curves (Blackwell; the
  file's own G1). See the T4 section.
