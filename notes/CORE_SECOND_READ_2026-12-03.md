reviewed: false

# Second read of CORE_SUBSTRUCTURE_2026-12-02.md (2026-12-03)

Hostile second reader, independent of the note's author. Mathematics written here is marked ⟦HAND⟧. Scripts are in
`/Users/pmahon/.claude/jobs/898b1db8/tmp/second_reads/core/`: `seam1_check.py`, `replay_summary.py`, `c_meaning.py`,
`q2_check.py` and `lognormal_quad.py`. Each was run once, under 60 s, with independent code: the note's
`proj`/`meet`/`opnorm` were not reused. Lean was not rerun. Every Lean name the note cites resolves, by grep in
`QuerySystem/{DualStructure,IdentifiedAlgebra,LocalIdentification,DetailDistance}.lean`.

## Verdict table

| # | Statement | Verdict |
|---|---|---|
| S1 | Image ⊣ preimage; Θ_U(y) is the largest set with image in the ball | CONFIRMED (Lean) |
| S2 | F*F₊ is a closure; saturated sets form a complete Boolean algebra ≅ 𝒫(F(Θ)) | CONFIRMED |
| S3 | Records combine by intersection; preimage preserves meets and joins, image does not | CONFIRMED (Lean) |
| S4 | Leak sandwich ρ*φ′*(B_{U−ε}) ⊆ Θ_U(y) ⊆ ρ*φ′*(B_{U+ε}) | CONFIRMED |
| F1 | g constant on ρ-fibres ⟺ g = g′∘ρ; "Doob–Dynkin in set form" | CONFIRMED (attribution remark) |
| F2 | dist_∞(g, A_ρ) = ½ sup_c diam g(ρ⁻¹c); ℝ^q: Chebyshev radius | CONFIRMED (scope remarks) |
| F3a | L² distance = E[Var(g\|ρ)]^{1/2} | CONFIRMED |
| F3b | Divided by Var g, it is "a total-effect index of the fibre coordinates" | GAP |
| F4 | diam g(Θ_U) ≤ diam g′(φ′*(B_{U+ε})) + 2δ; first term ≤ 2κ_{g′}(U+ε); second = (F2) | GAP |
| L1 | Locally identified ⟺ Dg ∈ range Jᵀ | GAP (constant rank omitted) |
| L2 | κ_g = sup{\|Dg v\| : ‖Jv‖ ≤ 1} = min{‖w‖ : Jᵀw = Dgᵀ}; κ² = Dg(JᵀJ)⁺Dgᵀ | CONFIRMED (κ² formula now ⟦HAND⟧ too) |
| L3 | ‖Jv‖² = ⟪v, JᵀJv⟫ | CONFIRMED |
| L4 | Joint reading: Dg ∈ Σ_k range J_kᵀ | CONFIRMED |
| N1 | Coverage pulls back; joint coverage "is ∏(1−α_k)" | GAP (minor) |
| Q2-num | Worked case: sup distance ½; L² 0.205/0.503 and 0.204/0.502 | CONFIRMED |
| Q2-exch | "Exact for i.i.d. Gaussian log a, log b" | GAP |
| Q2-m4 | Fourth measure: ratio 1 "because weight is on one fibre" | GAP (wrong reason) |
| Q2-two | The two "up to m" forms: ½·spread ≤ m/2 vs E[Var] ≤ m² | GAP (normalisation off by 2) |
| Q2-mono | Monotone under refinement ρ₁ = h∘ρ₂ (both norms) | CONFIRMED |
| R1-sup | Better for every bounded claim ⟺ finer (sup norm) | CONFIRMED |
| R1-L² | The same read in L²(μ), as the notation allows | FALSE as stated (holds μ-a.e.) |
| R2-set | A_{ρ₁} ∩ A_{ρ₂} = A_{ρ₁∧ρ₂}; meet = connected components | CONFIRMED |
| R2-L² | M ∩ N = L²(σ(ρ₁∧ρ₂)) as used in R3 | GAP (needs full support) |
| R2-GK | "This meet is Gács–Körner common information" | CONFIRMED (wording: the meet is the *common part*; C_GK is its entropy) |
| R3-zig | Zigzag: d₁ = d₂ = ½, d_meet = n/2 | CONFIRMED |
| R3-bound | d_meet² ≤ (d₁² + d₂²)/(1 − c) | CONFIRMED |
| R3-sharp | "Tight" | CONFIRMED, but the scripts' evidence is degenerate (see below) |
| R3-c | c = maximal correlation once the common part is removed | CONFIRMED, made precise |
| R3-none | "In the sup norm there is no such constant"; "in the worst case by nothing at all" | GAP (wording: a per-pair constant exists, but none in terms of c) |
| LH1 | Lean header ⟦HAND, unverified⟧: (F2) needs only bounded fibre diameters, not bounded g | CONFIRMED |
| LH2 | Lean header ⟦HAND, unverified⟧: Q2b survives without boundedness only through the junk value | CONFIRMED (needs δ ≥ 0, which Lean assumes) |
| PA | Prior-art attributions | mostly confirmed; one owner lead added (not counted below) |

Counts (31 rows, PA not counted): CONFIRMED 21, GAP 9, FALSE 1, UNDECIDED 0.

## Details

### Level S

- **S1.** For F : Θ → Y, F₊A ⊆ B ⟺ A ⊆ F*B. Hence F*B is the greatest A with F₊A ⊆ B. This is standard, and the Lean
  names resolve (`DualStructure.lean`, D1).
- **S2.** ⟦HAND⟧
  - F*F₊ is extensive, monotone and idempotent, since F₊F*F₊ = F₊.
  - A is saturated ⟺ A = F*(F₊A).
  - Saturated sets are closed under arbitrary ∪ and ∩ and under complement, because preimage commutes with all three.
  - B ↦ F*B restricted to subsets of F(Θ) is a bijection onto them, with inverse A ↦ F₊A. So the isomorphism is
    correct.
  - The tube statement follows from `tube_eq`.
- **S3.** Lean-backed; standard.
- **S4.** ⟦HAND⟧ Hypothesis: d(F θ, φ′ρ θ) ≤ ε for all θ, with closed balls.
  - If d(φ′ρθ, y) ≤ U − ε then d(Fθ, y) ≤ U.
  - If d(Fθ, y) ≤ U then d(φ′ρθ, y) ≤ U + ε.
  - For U < ε the left set is empty and the inclusion is trivial. CONFIRMED.

### Level F

- **F1.**
  - Set form: g is constant on fibres ⟺ g = g′∘ρ, with g′ defined arbitrarily off ρ(Θ). Lean
    `identified_iff_inIdentifiedAlgebra` assumes Λ injective and `[Nonempty G]`; it uses `Function.extend` for
    off-image values.
  - Attribution: the Doob–Dynkin lemma is the *measurable* version. If Y is σ(X)-measurable with values in a standard
    Borel space, then Y = h(X) with h measurable. The set form is elementary. Calling it "Doob–Dynkin in set form" is
    acceptable, but the measurable version needs the standard Borel target, and that matters for R1-L² below.
- **F2.** ⟦HAND⟧
  - Upper bound: the per-fibre midpoint g′(c) = ½(sup + inf of g on ρ⁻¹c) has error ≤ ½ diam on that fibre.
  - Lower bound: a constant within M of g on a fibre forces diam ≤ 2M.
  - Both directions hold, and the infimum is attained.
  - Scope:
    - The midpoint proof needs only sup_c diam < ∞, not g bounded. If some fibre has infinite diameter the distance is
      ∞.
    - Lean `isLeast_uniformError` covers bounded g, with the error written as a bound.
  - ℝ^q: the distance is sup_c r(g(ρ⁻¹c)), where r is the Chebyshev radius in the chosen norm. The per-fibre choices
    are independent, so inf over g′ of sup over c equals sup over c of inf. Chebyshev centres exist in finite
    dimension. r = ½ diam holds in ℓ∞^q only, which the prior-art row says.
  - Remark on "says exactly":
    - Paper §3.7 bounds the diameter of *the fibre through θ*.
    - (F2) is the sup over all fibres. They agree only when the allowance is required at every θ.
    - The Lean header notes the same.
- **F3a.**
  - E[(g − E[g|ρ])²] = E[Var(g|ρ)], and conditional expectation is the L² projection onto L²(σ(ρ)).
  - Needs g ∈ L². The law of total variance gives the decomposition Var g = Var E[g|ρ] + E Var(g|ρ).
- **F3b. GAP.**
  - The total-effect index of Homma–Saltelli is E[Var(Y|X_{~u})]/Var Y. It applies to a split of *independent* input
    coordinates (X_u, X_{~u}).
  - Our ratio is that index only when Θ ≅ (ρ, τ) with ρ and the fibre coordinate τ independent under μ.
  - For a general map ρ it is 1 − η², with η² Pearson's correlation ratio of g on ρ.
  - Fix: say "1 − correlation ratio; the total-effect index of the fibre coordinates when Θ splits into independent
    coordinates (ρ, τ)."
- **F4. GAP.**
  - ⟦HAND⟧ The inequality is right. For θ₁, θ₂ ∈ Θ_U: |gθ₁ − gθ₂| ≤ 2δ + |g′ρθ₁ − g′ρθ₂|, and ρθᵢ ∈ φ′*(B_{U+ε})
    by S4. Lean `diam_image_le_add` covers it without the leak step.
  - The gap is the gloss that the first term is ≤ 2κ_{g′}(U+ε) *and* the second is (F2) with δ = dist_∞(g, A_ρ):
    - δ = dist_∞ is attained by the midpoint g′, and that g′ need not be differentiable.
    - In the worked case (Θ = [1,2]², ρ = ab, g = a) the midpoint is (1+c)/2 for c ≤ 2 and c/4 + 1 for c ≥ 2. It has
      a kink at c = 2, exactly the fibre that sets δ. So κ_{g′} is undefined there.
  - Fix: state the bound as inf over g′ of [diam g′(φ′*(B_{U+ε})) + 2‖g − g′∘ρ‖_∞]. A smooth g′ trades a larger δ for
    a finite κ, or the first-order term can use a Lipschitz constant of g′ on the admitted set.
  - Also, the first-order term is local to one constant-rank branch of φ′ (paper Prop. `prop:forward`).
  - 2δ is a ceiling, not a floor. At ε = 0 the actual detail contribution is the largest spread over the *admitted*
    fibres only. With data near ab = 1 the admitted fibres have spread ≤ 2U, far below 2δ = 1. "Does not shrink with
    more records" is true of the bound term only.

### Level L

- **L1. GAP.**
  - "A claim is locally identified iff Dg ∈ range Jᵀ" is false pointwise without constant rank.
    - F = θ³ on ℝ, g = θ: at 0, J = 0 and Dg = 1 ∉ range Jᵀ, yet g is identified.
    - Conversely, the paper's own case (line 394): ρ = θ₁, g = θ₂² at 0 passes the test and is not identified.
  - The Lean names are pure linear algebra (range Jᵀ = (ker J)^⊥) and are correct.
  - Fix: add the paper's hypotheses (`prop:target`, `prop:rank`): constant rank of J and of [J; Dg] near the point.
    Or read L1 as "first-order readable".
- **L2.** ⟦HAND⟧
  - Weak duality: ⟨a, v⟩ = ⟨w, Jv⟩ ≤ ‖w‖‖Jv‖. Strong duality: the least-norm representer is the projection of any
    representer onto range J (Lean `attainment`).
  - Scope (Lean header): inner-product norms on E and F, F finite-dimensional, and Dg ∈ range Jᵀ. Otherwise both sides
    are +∞ (`unbounded_of_ker`, `bddAbove_iff_ker`). For a non-Euclidean data norm the min is in the dual norm.
  - κ² formula, now by hand: the least-norm solution of Jᵀw = aᵀ is w = (Jᵀ)⁺aᵀ, and
    ‖w‖² = a J⁺(J⁺)ᵀ aᵀ = a (JᵀJ)⁺ aᵀ, using (JᵀJ)⁺ = J⁺(J⁺)ᵀ.
  - Numerically: on a random rank-3 J (5×6), the min-norm value, the pseudo-inverse formula and the attained sup agree
    at 3.143184.
- **L3.** Trivial. "Fisher form" holds when the data metric is Σ⁻¹-weighted for Gaussian noise with covariance Σ.
- **L4.** range[J₁; …; J_K]ᵀ = Σ_k range J_kᵀ. Correct. The same constant-rank caveat as L1 applies to "locally".

### Level N

- **N1. GAP (minor).**
  - If F(θ*) is the system's value, then {θ* ∈ Θ_U(y)} is the same event as {F(θ*) ∈ B_U(y)}. So coverage is
    inherited, ≥ 1 − α, and g(Θ_U) ∋ g(θ*). Owned: test inversion.
  - "For K independent records, joint coverage is ∏(1 − α_k)" should read **≥** ∏(1 − α_k). That holds only if the K
    coverage events are independent.
  - Without independence, Bonferroni gives ≥ 1 − Σα_k.

### Q2 worked

- **Numbers.** Independent quadrature, not Monte Carlo.
  - Given c = ab, the conditional density of a is ∝ 1/a on [max(1, c/2), min(2, c)]. This holds under *both* uniform
    (a, b) and uniform (log a, log b). ⟦HAND⟧ Jacobian: p(a, c) = p(a, c/a)/a. Only the marginal of c differs, which
    is why rows 1 and 2 nearly coincide.
  - Half the largest spread is 0.5, at c = 2.
  - Uniform: L² 0.2047, ratio 0.5026. Log-uniform: L² 0.2039, ratio 0.5026.
  - The note's rows (0.205/0.503; 0.204/0.502) agree to rounding.
  - Rows 3 and 4, recomputed with the measures of `check_detail_distance_case.py`, at N = 600,000 with quantile bins
    (`q2_rows34.py`): L² 0.0703 with ratio 0.500, and L² 0.1710 with ratio 0.999. The note has 0.070/0.501 and
    0.171/1.000, which agree to Monte Carlo error.
- **Q2-exch. GAP.** ⟦HAND⟧
  - For g = log a: with X, Y i.i.d. (any law with finite variance), E[X | X+Y] = (X+Y)/2 by exchangeability. So
    Var E[X|S] = Var(X)/2, and the ratio is **exactly ½ for any i.i.d. law**, not only the Gaussian.
  - For g = a, which the table reports, the ratio is not ½ even for Gaussian logs. With log a, log b i.i.d. N(0, s²):
    ratio = e^{s²/2}/(1 + e^{s²/2}). Quadrature: 0.50500 at s = 0.2 and 0.62246 at s = 1, matching the formula to 5
    digits. A first Monte Carlo pass (0.5076, 0.634) was noise from the lognormal tail; quadrature is the record.
  - Fix: "exact for log a under any i.i.d. law; for a it is ½ + O(s²)." The withdrawal of the ½ as evidence stands.
- **Q2-m4. GAP.**
  - In the fourth measure b = (2/a)·e^{N(0, 0.02)}, so ab = 2e^{N(0, 0.02)} is built **independent of a**:
    corr(a, ab) = 0.008. That independence is why Var E[a|ab] ≈ 0.
  - Concentration near one fibre is not the reason. Counterexample: a = √2 e^Z and ab = 2e^{Z/6}, equally concentrated
    (sd(ab) = 0.040). Then a is a function of ab and the ratio is 0.000.
  - Widening the b-noise to sd 0.2 gives 0.956.
  - Fix the sentence.
- **Q2-two. GAP.**
  - The worst-case form is d_∞ = ½·spread ≤ m/2. The population form E[Var(g|ρ)] ≤ m² is d₂ ≤ m.
  - ⟦HAND⟧ By Popoviciu (Var on a set ≤ (diam/2)²), d₂ ≤ d_∞. So the matching population form is E[Var(g|ρ)] ≤ m²/4.
    As written it is twice as loose.
- **Q2-mono.**
  - Sup norm: Lean `iSup_diam_mono`, for bounded g.
  - L²: σ(ρ₁) ⊆ σ(ρ₂) needs h measurable.
  - CONFIRMED.
- **Lean coverage** (`DetailDistance.lean` header):
  - Covered: F2 for real, bounded g with the error as a bound (Q2a); F4 without the leak step (Q2b); sup-norm
    monotonicity (Q2c).
  - Not covered: L², ℝ^q, the leak, R1–R3.
- **LH1, LH2 (the header's two ⟦HAND, unverified⟧ items).** ⟦HAND⟧
  - LH1: the midpoint construction uses only sup_c diam < ∞ (see F2). CONFIRMED.
  - LH2: Q2b without the boundedness hypothesis, given |g − g′∘ρ| ≤ δ on S and δ ≥ 0.
    - If g′(ρS) is unbounded, so is g(S), which lies within δ of it. Both diameters are then the junk 0, and the claim
      reads 0 ≤ 2δ.
    - Otherwise g(S) is bounded and the proved case applies.
    - So it survives, through the junk value only, as the header says.
  - The header omits δ ≥ 0. With S = ∅ and δ < 0 the claim reads 0 ≤ 2δ and fails. Lean's `hδ : 0 ≤ δ` excludes
    this.

### Seam 1

- **R1-sup. CONFIRMED.** ⟦HAND⟧ g = 1_{ρ₁-fibre} has d_g(ρ₁) = 0. Then d_g(ρ₂) = 0, so each ρ₂-fibre lies inside or
  outside each ρ₁-fibre. So ρ₁ is constant on ρ₂-fibres and ρ₁ = h∘ρ₂ on Θ.
- **R1-L². FALSE as stated.** The notation line lets d_g be the L²(μ) distance.
  - Counterexample: Θ = {p, q, r}, μ = (½, ½, 0), ρ₂ = {p}|{q, r}, ρ₁ = {p, r}|{q}.
    - On supp μ both reductions separate p from q, so every L² distance is 0 under both.
    - Yet q and r share a ρ₂-fibre and differ in ρ₁, so ρ₁ ≠ h∘ρ₂.
  - The proof breaks at "so g is constant on ρ₂-fibres": that holds only μ-a.e. For continuous μ the fibre indicator is
    itself null.
  - Corrected: in L², using indicators of sets in σ(ρ₁), one gets σ(ρ₁) ⊆ σ(ρ₂) ∨ 𝒩_μ. Hence ρ₁ = h∘ρ₂ μ-a.e. when
    ρ₁ takes values in a standard Borel space (Doob–Dynkin).
- **R2-set. CONFIRMED.** The meet in the partition lattice is the transitive closure of the union of the two
  equivalences, that is, the connected components.
- **R2-L². GAP.** R3 defines W = M ∩ N, so the bound itself is fine. The gap is the identification d_g(ρ₁∧ρ₂) = d(g, W)
  with the point-level meet.
  - Counterexample (`seam1_check.py`, part 4): Θ = {0, 1, 2}, ρ₁ = {0,1}|{2}, ρ₂ = {0}|{1,2}, weights (½, 0, ½),
    g = (−1, 0, 1).
    - The point-level meet has one class. So the distance² to its functions (the constants) is 1.
    - But d₁² = d₂² = 0, and on the support there are 2 classes.
    - With the point-level meet the bound would read 1 ≤ 0.
  - Fix: take the meet on supp μ with edges between cells of positive mass. That is exactly the Gács–Körner bipartite
    graph, finite case. In general take σ(ρ₁) ∩ σ(ρ₂) modulo null sets.
  - With full support (the scripts use weights ≥ 0.2), dim(M ∩ N) = number of meet classes. This was asserted in all
    600 random draws.
- **R2-GK.** Gács–Körner (1973) define the common part of (X, Y) from the bipartite support graph. The GK common
  information is the *entropy* of that common part. "The meet is the GK common part" is the exact wording. Owned, as
  the note says.
- **R3-zig. CONFIRMED.** By hand and by script: n = 5, 11, 41 give 2.5, 5.5, 20.5.
- **R3-bound. CONFIRMED.** ⟦HAND⟧
  - Setting: H = L²(μ); M, N closed; W = M ∩ N; c = ‖P_M P_N − P_W‖, the cosine of the Friedrichs angle.
  - Since W ⊆ M, N, P_W commutes with P_M and P_N, and d(z, M) = d(z − P_W z, M). So take z ∈ W^⊥.
  - Then d_M² + d_N² = 2‖z‖² − ⟪(P_M + P_N)z, z⟫ ≥ (2 − ‖(P_M + P_N)|_{W^⊥}‖)‖z‖² ≥ (1 − c)‖z‖².
  - Only the ≤ half of ‖P + Q‖ = 1 + ‖PQ‖ is needed, for the projections onto M ⊖ W and N ⊖ W. Their product is
    P_M P_N − P_W.
  - The identity fails at P = Q = 0, i.e. M = N = W. There the bound is trivially true.
  - Independent route (SVD of the normalised joint table; W from a null space, not from the meet code): 12,000 random
    claims, max ratio 1.0, largest c 0.984.
- **R3-sharp. CONFIRMED; the cited evidence does not show it.**
  - Replaying the note's seed-3 draws: all 32 draws with ratio > 0.9999 have **c = 0 exactly** and one of d₁², d₂²
    ≤ 4·10⁻⁵·d_meet². What was observed is c = 0 with one reduction nearly injective, a case where equality is trivial.
  - Over 9,900 claims with c > 0.05, the max ratio is 0.992 and the median 0.137.
  - ⟦HAND⟧ Genuine sharpness holds for every pair in finite dimension: z = the top eigenvector of P_M + P_N on W^⊥
    gives ⟪(P_M + P_N)z, z⟫ = (1 + c)‖z‖², hence equality.
  - Smallest partition case: Θ = {0, 1, 2}, uniform, ρ₁ = {0,1}|{2}, ρ₂ = {0}|{1,2}, g(i) = i. Then c = ½,
    d₁² = d₂² = 1/6 and d_meet² = 2/3 = bound. This is the n = 2 zigzag, and it realises inside partitions
    the two-lines-on-the-bisector extremal case of the note's prior-art table.
- **R3-c. CONFIRMED, made precise.** ⟦HAND⟧
  - The spaces decompose over meet classes, and P_M, P_N preserve each class block. So c is the **largest, over meet
    classes K of positive mass, of the Hirschfeld–Gebelein–Rényi maximal correlation of (ρ₁, ρ₂) under μ(·|K)**.
  - Equivalently, c is the (k+1)-th singular value of D₁^{−1/2} P D₂^{−1/2}, with P the joint table and k the number of
    classes.
  - All three routes agree to 1e-15 on 300 draws (`c_meaning.py`).
- **Boundary cases of c.**
  - *c = 0.* M ⊖ W ⊥ N ⊖ W, and the bound reads d_meet² ≤ d₁² + d₂². For a product measure with ρ₁ = x, ρ₂ = y this is
    the **Efron–Stein inequality for two independent coordinates**.
    - In Sobol terms it says T_x + T_y = 1 + S_xy ≥ 1.
    - Equality holds iff g is additive. On {0,1}² uniform: g = x + y gives 0.5 = 0.5, and g = xy gives
      0.1875 < 0.25.
  - *c → 1.* The bound becomes vacuous.
    - On finite Θ, c < 1 always: the subspaces M ⊖ W and N ⊖ W meet only at 0, and their unit spheres are compact. So the note's
      `if c > 1 − 1e-9: continue` never fires.
    - c = 1 needs infinite dimension (M + N not closed).
    - c → 1 is reached by the zigzag: for uniform μ on {0, …, n}, c = cos(π/(n+1)). ⟦HAND⟧ K = ½(P_M + P_N) is the
      lazy path walk, K z(i) = ½z(i) + ¼z(i−1) + ¼z(i+1), with K z(0) = ¾z(0) + ¼z(1) and likewise at n, for both
      parities of n. Its eigenvalues are ½ + ½cos(πk/(n+1)), so (1 + c)/2 = ½ + ½cos(π/(n+1)). Checked: the eigenvalues
      agree to 2e-16 at n = 4, 5, and c agrees to 1e-6 at n = 2, 3, 5, 11, 41. So 1/(1 − c) ≈ 2(n+1)²/π².
    - The bound stays nearly tight for g(i) = i: ratio 1.000, 0.976, 0.938, 0.886, 0.842.
- **R3-none. GAP (wording).**
  - ⟦HAND⟧ For a fixed pair there *is* a sup-norm constant. Let L be the largest graph distance between two points of
    one meet class, with points joined when they share a fibre of ρ₁ or ρ₂.
    - Each step of a shortest path moves g by at most one fibre diameter ≤ 2 max(d₁, d₂).
    - Hence d_meet ≤ L · max(d₁, d₂).
    - The zigzag attains it: L = n, d = ½, d_meet = n/2. On 3,000 random cases the max ratio is 1.0 and none fails.
  - That constant is **not a function of c**, and the note's asymmetry is true in that reading (`zigzag_geom.py`).
    - Put weights ∝ rⁱ on the zigzag. At r = ½, c(n) = 0.8165, 0.9107, 0.9402, 0.9424, 0.9427 for
      n = 5, 11, 41, 101, 201.
    - So 1/(1 − c) stays ≤ 17.5, and c levels off at 2√r/(1 + r) = 0.94281. That limit is ⟦HAND, unverified⟧: it is
      the gap of a walk with constant drift towards 0, matched numerically only.
    - Meanwhile d_meet/max(d₁, d₂) = n in the sup norm.
    - So no bound d_meet ≤ K(c)·max(d₁, d₂) exists in the sup norm, while the L² bound holds with c ≤ 0.943.
  - With uniform weights the same zigzag drives c → 1, so the L² constant is also unbounded over pairs. Whether the angle
    controls a pair depends on μ.
  - Fix: "in the sup norm the constant for a pair is the graph diameter L of its meet classes, attained by the zigzag,
    and no function of the angle bounds it". "Nothing at all" should become "nothing in terms of the angle".
  - Infinite Θ (numerical, not proved): on Θ = ℕ with weights ∝ 2^{−i} and g(i) = i, L = ∞ and the sup-norm d_meet = ∞.
    The truncations' c converge to 0.943 < 1 and d_meet² → 2.000 in L². So there is an L² bound with no sup-norm
    one.

### Prior art

| Item | Check | Status |
|---|---|---|
| Doob–Dynkin | Measurable factorisation needs a standard Borel target | correct attribution; set form elementary |
| Law of total variance | Var g = Var E[g\|ρ] + E Var(g\|ρ) | standard |
| Gács–Körner 1973; Witsenhausen 1975 | Common part = components of the positive-mass bipartite graph; for finite alphabets a nontrivial common part ⟺ maximal correlation 1 | consistent, [memory, not reread] |
| Maximal correlation as a cosine | Hirschfeld 1935, Gebelein 1941, Rényi 1959 | owned; add the earlier two |
| Friedrichs 1937; Kayalar–Weinert 1988 | c = ‖P_M P_N − P_W‖; ‖(P_N P_M)^k − P_W‖ = c^{2k−1} | consistent, [memory] |
| ‖P + Q‖ = 1 + ‖PQ‖ | **Duncan & Taylor, Proc. Roy. Soc. Edinburgh A 75 (1975/76) 119–129**; new proof in Conde 2024; a corollary in Fujii–Nakamoto (RIMS Kôkyûroku 1312) | owner found, [SNIPPET] |
| The 1/(1−c) bound | ⟦HAND⟧ It is the **Poincaré inequality of the random-scan two-block Gibbs sampler** K = ½(P_M + P_N). The Dirichlet form is ⟪(I − K)z, z⟫ = ½(d₁² + d₂²) and the spectral gap on W^⊥ is (1 − c)/2 by Duncan–Taylor, so Var_W ≤ Dirichlet/gap gives exactly the bound. | strong owner lead: Qin, arXiv:2201.12500 (two projections and two-component Gibbs samplers); Liu–Wong–Kong 1994/95; Amit 1991 [all SNIPPET or unread]. Read these before calling the constant new. |
| c = 0 case | Efron–Stein (1981), two coordinates; Sobol total indices sum ≥ 1 | owned |

Sources for the [SNIPPET] rows: one web search each.
- Duncan–Taylor attribution, via Conde 2024 (ri.conicet.gov.ar/handle/11336/237708) and the Kyoto RIMS note
  (kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1312-4.pdf).
- Gibbs lead: arxiv.org/abs/2201.12500.
