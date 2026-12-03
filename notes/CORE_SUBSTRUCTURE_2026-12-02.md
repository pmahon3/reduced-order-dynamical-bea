# The core under the construction (2026-12-02)

reviewed: false. A working note, not for the paper. Marks:
- "(Lean: name)": checked in `~/Research/Mathematics/Resolvent_Framework/formalization/QuerySystem/QuerySystem/`.
- ⟦HAND⟧: my own argument, unchecked.
- "prior art: unchecked": likely owned; to search before anything is claimed.

## 0. One case to hold

Θ = (0,∞)², ρ(a,b) = ab, φ′(c) = c, data y, uncertainty U.
- The admitted set is the band y − U ≤ ab ≤ y + U, between two hyperbolas.
- The claim g = ab is fixed to within 2U.
- The claim g = a is not fixed at all. Along a hyperbola it runs from 0 to ∞.
- Every statement below is about this picture in general.

## 1. The setting

- A set Θ of models.
- For each record k: an outcome space Y_k with a metric, a map F_k : Θ → Y_k (the binding function: the model's
  prediction of the statistic), the data y_k, and an uncertainty U_k.
- A reduction is a factorisation F = φ′ ∘ ρ, with ρ : Θ → 𝒞 and φ′ : 𝒞 → Y. It holds exactly at ε = 0. With a leak
  it holds up to ε: ‖F − φ′∘ρ‖_∞ ≤ ε.

In the query system of the Resolvent Framework, F_k is a query's evaluation map and Θ_U(y) is a cylinder.
- The difference: there the points form the projective limit Ω.
- Here Θ is a chosen model class, and nature need not be one of its points.

## 2. Level 1: sets

- **(S1) Adjunction.** F₊A ⊆ B ⟺ A ⊆ F*B (Lean: `image_subset_iff_subset_preimage`,
  `galoisConnection_image_preimage`). So the admitted set Θ_U(y) = F*(B_U(y)) is the *largest* set of models whose
  predictions all lie in the ball (Lean: `compatible_isGreatest`).
- **(S2) Saturation.** F*F₊ is a closure on subsets of Θ: A ↦ the union of the F-fibres that A meets. The admitted
  sets are saturated, that is, unions of F-fibres.
  - Under a reduction they are unions of ρ-fibres, since F* = ρ*φ′* (Lean: `tube_eq`).
  - The saturated sets form a complete Boolean algebra isomorphic to the subsets of F(Θ). ⟦HAND⟧, standard.
- **(S3) Records combine by intersection.** What K records admit together is ⋂_k F_k*(B_k) = (F_1,…,F_K)*(∏ B_k)
  (Lean: `admitted_together_eq_preimage_pi`). Preimage preserves every meet and join; image does not (Lean:
  `preimage_iInter_eq`, `image_inter_ssubset_example`).
- **(S4) Leak sandwich.** ⟦HAND⟧ If ‖F − φ′∘ρ‖_∞ ≤ ε, then

    ρ*φ′*(B_{U−ε}) ⊆ Θ_U(y) ⊆ ρ*φ′*(B_{U+ε}).

  The admitted set is a tube of whole fibres up to a boundary layer of width 2ε in the data. (Triangle inequality.)
  The paper's reach ε‖L_⊥^{1/2}Δk‖ ≤ 2U is the local, first-order shape of that layer.

## 3. Level 2: functions (claims)

- **(F1) Identified claims.** At ε = 0, g is constant on the fibres of ρ iff g = g′∘ρ. This is the factorisation
  (Doob–Dynkin) lemma in set form (Lean: `identified_iff_inIdentifiedAlgebra`). The identified algebra A_ρ is the image
  of the pullback ρ*.
- **(F2) How far a claim is from identified.** ⟦HAND⟧ For a bounded real claim g,

    dist_∞(g, A_ρ) = ½ · sup_c diam g(ρ⁻¹(c)).

  On each fibre the best constant is the midpoint, and its error is half the oscillation. So "the fine details make no
  difference to g, up to m" (the paper's §3.7) says exactly that g is within m/2 of the identified algebra.
  - For g with values in ℝ^q the ½·diam becomes the Chebyshev radius of g on each fibre.
  - Prior art: unchecked. This is the best uniform approximation by fibre-constant functions.
- **(F3) L² form.** For a probability μ on Θ, the L²(μ) distance from g to the ρ-measurable functions is
  E_μ[Var_μ(g | ρ)]^{1/2}, because conditional expectation is that projection.
  - ~~Divided by Var_μ(g), this is a total-effect index of the fibre coordinates in global sensitivity analysis (Sobol;
    Saltelli).~~ [2nd read 2026-12-03: corrected] Divided by Var_μ(g), this is 1 − η², with η² Pearson's correlation
    ratio of g on ρ. It is the total-effect index of the fibre coordinates (Homma–Saltelli) only when Θ splits into
    independent coordinates (ρ, τ) under μ (CORE_SECOND_READ, F3b). Prior art: owned, and cross-field. Only the
    reading is ours.
- **(F4) What a record leaves open about a claim, split in two.** ⟦HAND⟧ If ‖g − g′∘ρ‖_∞ ≤ δ, then by (S4)

    diam g(Θ_U(y)) ≤ diam g′(φ′*(B_{U+ε})) + 2δ.

  - The first term is what the reduced coefficients do not pin down. It shrinks with better data, and to first order it
    is ≤ 2κ_{g′}(U+ε).
    - [2nd read 2026-12-03: hypothesis added] The inequality stands. The gloss does not: δ = dist_∞(g, A_ρ) is attained
      by the fibre midpoint g′, which need not be differentiable. In the Q2 case (Θ = [1,2]², ρ = ab, g = a) the
      midpoint has a kink at c = 2, the fibre that sets δ, so κ_{g′} is undefined there. The read offers two fixes, not
      chosen between here: state the bound as inf over g′ of [diam g′(φ′*(B_{U+ε})) + 2‖g − g′∘ρ‖_∞], where a smooth g′
      trades a larger δ for a finite κ; or let the first-order term use a Lipschitz constant of g′ on the admitted set.
      The first-order term is also local to one constant-rank branch of φ′ (paper `prop:forward`). (CORE_SECOND_READ, F4.)
  - The second term is how much the details matter, (F2) with δ = dist_∞(g, A_ρ). ~~It does not shrink with more records
    of the same reduced kind.~~
    - [2nd read 2026-12-03: corrected] 2δ is a ceiling, not a floor. At ε = 0 the actual detail contribution is the
      largest spread over the *admitted* fibres only. With data near ab = 1 in the Q2 case those spreads are ≤ 2U, far
      below 2δ = 1. "Does not shrink with more records" is true of the bound term only. (CORE_SECOND_READ, F4.)

## 4. Level 3: first order

- **(L1) Readable claims.** A claim is locally identified iff Dg lies in range Jᵀ, i.e. Dg kills ker J (Lean:
  `representable_iff_ker`, `ker_le_iff_mem_rowspan`). That is Propositions 2–3.
  - [2nd read 2026-12-03: hypothesis added] As an iff it is false pointwise without constant rank. F = θ³ on ℝ, g = θ:
    at 0, J = 0 and Dg ∉ range Jᵀ, yet g is identified. Conversely ρ = θ₁, g = θ₂² at 0 (paper, line 394) passes the
    test and is not identified. The Lean names are pure linear algebra (range Jᵀ = (ker J)^⊥) and stand. The read offers
    two fixes, not chosen between here: add the paper's hypotheses (`prop:target`, `prop:rank`), constant rank of J and
    of [J; Dg] near the point; or read (L1) as "first-order readable". (CORE_SECOND_READ, L1.)
- **(L2) Primal = dual.** κ_g = sup{|Dg v| : ‖Jv‖ ≤ 1} = min{‖w‖ : Jᵀw = Dgᵀ} (Lean: `weak_duality`, `attainment`,
  `sup_eq_min`, `bddAbove_iff_ker`).
  - In words, a claim's condition number is the size of the smallest reading of the data that reproduces it.
  - κ_g² = Dg (JᵀJ)⁺ Dgᵀ was checked numerically only (`notes/check_dual_condition_number.py`).
- **(L3) The data metric pulls back.** ‖Jv‖² = ⟪v, JᵀJ v⟫ (Lean: `norm_sq_eq_inner_adjoint_comp`). The Fisher form is
  (eq:fisher).
- **(L4) Several records read a claim together.** Dg = Σ_k J_kᵀ w_k. A claim that no single record can read, but the
  family can, has Dg in Σ_k range J_kᵀ and in no single range J_kᵀ. That is Proposition 3 read on the dual side.

## 5. Noise

- **(N1) Coverage pulls back.** ⟦HAND⟧ Suppose B_U(φ(y)) covers the system's value with probability ≥ 1−α. If some
  model reproduces the system, the admitted set covers it with the same probability, and g(Θ_U(y)) covers its g.
  This is test inversion (Neyman). Prior art: owned.
- ~~For K independent records, joint coverage is ∏(1−α_k).~~ [2nd read 2026-12-03: corrected] For K records whose
  coverage events are independent, joint coverage is ≥ ∏(1 − α_k). Without independence, Bonferroni gives
  ≥ 1 − Σα_k. (CORE_SECOND_READ, N1.)

## 6. Questions at the level of the substructure

Ranked by how much they would teach, and by their bearing on the why.

- **Q1. Pairwise compatible, jointly empty: the nerve of the records.**
  - What K records admit, ⋂_k F_k*(B_k), can be empty while every pair of them meets. Each pair of experiments is
    consistent with some model in the class; all of them together are consistent with none.
  - The pattern of which sub-families meet is a simplicial complex, the nerve. A missing face with its boundary present
    is a cycle in that nerve.
  - Under reductions each F_k*(B_k) is a union of fibres of its own ρ_k. So the question has geometric content: when
    can families of fibre-tubes from different reductions be pairwise but not jointly compatible? What do Helly-type
    numbers look like for such families?
  - This is where this note meets the Resolvent Framework's question (local views pairwise fine, failing to add up)
    on its finite, metric, parameter side.
  - Prior art: Helly theorems for non-convex families (topological Helly; nerve theorems). Unchecked.
- **Q2. How much the details matter, as a metric.**
  - (F2) and (F3) give two candidate measures of "the fine details make no difference to g": the sup-norm distance to
    A_ρ, which is half the largest fibre diameter, and the L² distance, a conditional variance.
  - (F4) turns either one into an irreducible term in what records can settle. [2nd read 2026-12-03: corrected] In
    (F4) it is an upper-bound term, a ceiling and not a floor; see (F4).
  - Questions:
    - Which measure is the right one for the across-levels claim?
    - How does it behave under a leak?
    - Under a change of reduction: is there an order on reductions by how much detail they absorb?
  - This is the downstream aim (non-reductive mechanistic hypotheses) at the level of the core.
- **Q3. Approximate factorisation.**
  - (S4) is global and crude. The paper's reach is local and sharp.
  - Is there a middle statement: the admitted set's extent along a fibre in terms of how fast the leak varies along it,
    a Lipschitz constant of F − φ′∘ρ restricted to fibres? It would tie the leak sandwich to the reach without blocks.
  - Prior art: perturbation of level sets and of preimages under uniform approximation. Unchecked.
- **Q4. The Boolean algebra of what records can say.**
  - (S2): a record's sayable propositions about models are the saturated sets, a Boolean algebra B_F.
  - Several records generate the join of their algebras.
  - Under reductions with different ρ_k the algebras of fibre-unions need not be compatible in the way a common
    refinement requires.
  - Is the family of B_{F_k} a Boolean or an orthomodular-like structure when conditions cannot be run jointly?
    That is the contextuality side of the framework. A record taken under one condition excludes another.
  - Speculative; likely the deepest and the least ready.

## 7. What is not here

- Claims in ℝ^q in the duality.
- Measurability details. Everything above is set-level or finite-dimensional.
- A check that (S4), (F2) and (F4) are owned. They are short and probably are. A prior-art pass comes before any of
  them is used in the paper.

## Q2, worked (2026-12-02)

**The case.** Θ = [1,2]², ρ = ab, g = a (`notes/check_detail_distance_case.py`, one run each).
- On the fibre ab = c, a runs over [max(1, c/2), min(2, c)]. Its spread is c − 1 for c ≤ 2 and 2 − c/2 for c ≥ 2,
  largest at c = 2, where it is 1.
- So the sup-norm distance from g = a to the identified algebra is ½, by (F2). The best fibre-constant approximation is
  the midpoint of each fibre's range of a.
- The L² distance E[Var(a | ab)]^{1/2} depends on the measure over the same models:

  | measure on [1,2]² | L² distance | E[Var(a\|ab)]/Var(a) |
  |---|---|---|
  | uniform in (a, b) | 0.205 | 0.503 |
  | uniform in (log a, log b) | 0.204 | 0.502 |
  | weight near (1, 1), where fibres are short | 0.070 | 0.501 |
  | weight near ab = 2, the longest fibre | 0.171 | 1.000 |

**Explained by hand.**
- The ratio near ½ under the first three measures comes from exchangeability. With log a and log b independent and
  alike, log a = ½(log ab + log(a/b)), and the two halves are uncorrelated and of equal variance. So half the variance of
  log a lies along the fibres. ⟦HAND⟧ ~~This is exact for i.i.d. Gaussian log a and log b, and close here.~~
  [2nd read 2026-12-03: corrected] For g = log a the ratio is exactly ½ under any i.i.d. law of (log a, log b) with
  finite variance, since E[X | X+Y] = (X+Y)/2 by exchangeability. For g = a, which the table reports, it is not ½ even
  for Gaussian logs: with log a, log b i.i.d. N(0, s²) the ratio is e^{s²/2}/(1 + e^{s²/2}) = ½ + O(s²) (0.505 at
  s = 0.2, 0.622 at s = 1, by quadrature). ⟦HAND⟧ by the second reader. (CORE_SECOND_READ, Q2-exch.)
- So the ½ is a fact about these measures, not about the reduction. It is withdrawn as evidence of anything general.
- ~~The fourth measure puts nearly all its weight on one fibre, so nearly all the variance of a is along the fibre: ratio 1.~~
  [2nd read 2026-12-03: corrected] In the fourth measure b = (2/a)·e^{N(0, 0.02)}, so ab = 2e^{N(0, 0.02)} is built
  independent of a (corr(a, ab) = 0.008). That independence is why Var E[a | ab] ≈ 0 and the ratio is 1. Concentration
  near one fibre is not the reason: a = √2e^Z with ab = 2e^{Z/6} is equally concentrated and gives ratio 0.000.
  (CORE_SECOND_READ, Q2-m4.)

**What separates the two candidates.**
- *Sup norm.* It depends only on the fibres and on g. It is unchanged by any measure and by any reparametrisation of Θ,
  so it is chart-free. It is the worst case over models. It enters (F4) directly, as an irreducible term in what a
  record can settle. [2nd read 2026-12-03: corrected] In (F4) it is an upper-bound term, a ceiling and not a floor;
  see (F4). It needs g bounded on each fibre; g = a on the unbounded hyperbolas of (0,∞)² gives ∞.
- *L².* It needs a measure over models, a population or a prior, and moves with it (0.07 to 0.20 above). It is an
  average. Divided by Var(g) it is a sensitivity index of the fibre directions. [2nd read 2026-12-03: corrected] It
  is 1 − η² (correlation ratio), a total-effect index only when Θ splits into independent coordinates (ρ, τ); see
  (F3). It bounds what a record leaves open
  only in probability (Chebyshev), not in the worst case.
- **So the across-levels claim "the details make no difference to g, up to m" has two honest forms.**
  - A worst-case form: half the largest fibre spread ≤ m/2. It is chart-free and needs no measure.
  - A population form: ~~E[Var(g | ρ)] ≤ m²~~ [2nd read 2026-12-03: corrected] E[Var(g | ρ)] ≤ m²/4, relative to a
    stated measure over the models. By Popoviciu (Var on a set ≤ (diam/2)²), d₂ ≤ d_∞, so m²/4 is the population form
    that matches the worst-case one; as first written, ≤ m², it was twice as loose in d₂. (CORE_SECOND_READ, Q2-two.)
  - The first is a property of the model class. The second also says something about which models are deemed likely.

### Q2, prior art (one search, 2026-12-02; nearly all [SNIPPET], so unverified)

| Statement | Nearest owner | Status |
|---|---|---|
| (F2) sup-norm distance = ½ largest fibre spread | the distance from a bounded function to the constants is ½·osc, applied per fibre; Weinstein, Math. Comp. 26 (1972) on uniform approximation through partitioning (abstract only) | folklore; not found stated for a general ρ; treat as elementary |
| (F2) for g in ℝ^q | Chebyshev radius; = ½ diam in ℓ∞ by hyperconvexity (Aronszajn–Panitchpakdi 1956); Jung 1901 in Euclidean space | owned |
| (F3) L² = E[Var(g\|ρ)]^{1/2}; ratio as an index | conditional expectation; Pearson's correlation ratio; Sobol 1993, Homma–Saltelli 1996 for coordinate subsets | owned; with a general map ρ, a reading of owned results (nearest: Lamboni arXiv:2104.12938; Chastaing et al. arXiv:1112.1788; sufficient dimension reduction, unread) |
| monotonicity under ρ₁ = h∘ρ₂ | trivial (nested algebras); framing: Blackwell 1951/53 garbling, Le Cam 1964 deficiency | the inequality needs no owner; Blackwell and Le Cam compare overall, uniform over losses. A target-relative form for one g was not found; Torgersen 1991 unread, look there first |
| (F4) two terms, one shrinking with data, one not [2nd read 2026-12-03: corrected: the second term is a ceiling, not a floor; see (F4)] | Rahman et al. arXiv:2601.22736, Def. 5 and 8 (nonID region = intersection, sample uncertainty = the rest), read in part | partly owned as structure (causal setting, regions); the sup-norm bound with a fibre-spread term not found; Molinari 2020 and Kennedy–O'Hagan 2001 unread |
| a formal measure of "the details make no difference" | RG relevance exponents (rate of washing out near a fixed point); Batterman and Franklin qualitative | none found; two 2026 papers unread (arXiv:2603.19323; PhilSci-Archive 29974) |

Reading: (F2) and (F3) are classical; what is ours is applying them to the fibres of a reduction and reading the result
as "how much the details matter". (F4)'s structure has a near owner. The open seam is the target-relative comparison of
reductions: Blackwell and Le Cam order experiments for all losses at once; ordering reductions for one claim g is
what the across-levels claim needs.

## Seam 1: ordering reductions for one claim (2026-12-03)

Notation: d_g(ρ) is the distance from g to A_ρ, in the sup norm (half the largest fibre spread) or in L²(μ)
(E[Var(g | ρ)]^{1/2}).

**(R1) Better for every claim ⟺ finer.** ⟦HAND⟧ If d_g(ρ₂) ≤ d_g(ρ₁) for every bounded g, then ρ₁ = h∘ρ₂ on Θ.
- Proof: take g the indicator of one ρ₁-fibre. Then d_g(ρ₁) = 0, so d_g(ρ₂) = 0, so g is constant on ρ₂-fibres. Each
  ρ₁-fibre is therefore a union of ρ₂-fibres.
- The converse is the monotonicity (Lean: `iSup_diam_mono`).
- This is the deterministic shadow of Blackwell's theorem (better for every decision problem ⟺ garbling). Prior art:
  probably folklore; under search.
- [2nd read 2026-12-03: corrected] (R1) holds for the sup-norm d_g. Read in L²(μ), as the notation line allows, it is
  false as stated. Θ = {p, q, r}, μ = (½, ½, 0), ρ₂ = {p}|{q, r}, ρ₁ = {p, r}|{q}: every L² distance is 0 under both
  reductions, yet q and r share a ρ₂-fibre and differ in ρ₁, so ρ₁ ≠ h∘ρ₂. The proof's "so g is constant on
  ρ₂-fibres" holds only μ-a.e. The L² form: σ(ρ₁) ⊆ σ(ρ₂) ∨ 𝒩_μ, hence ρ₁ = h∘ρ₂ μ-a.e. when ρ₁ takes values in a
  standard Borel space (Doob–Dynkin). (CORE_SECOND_READ, R1-L².)

**(R2) For one claim the order is a number.** d_g ranks every pair of reductions. The structure is in which claims two
non-nested reductions both settle: exactly A_{ρ₁} ∩ A_{ρ₂} = A_{ρ₁∧ρ₂}, the functions of the meet partition. The meet
partition is the finest common coarsening: the connected components of the graph that joins two models when they
share a fibre of either reduction. In information theory this meet is Gács–Körner common information (under search).
- [2nd read 2026-12-03: hypothesis added] In L²(μ), identifying d_g(ρ₁∧ρ₂) with the distance from g to M ∩ N (as R3
  does) needs the meet taken on supp μ, with edges only between cells of positive mass: the Gács–Körner bipartite
  graph, finite case. In general take σ(ρ₁) ∩ σ(ρ₂) modulo null sets. With full support this is the point-level meet
  above. Counterexample with the point-level meet: Θ = {0, 1, 2}, ρ₁ = {0,1}|{2}, ρ₂ = {0}|{1,2}, weights (½, 0, ½),
  g = (−1, 0, 1); then d₁² = d₂² = 0 while the distance² to the point-level meet's functions is 1, and the bound would
  read 1 ≤ 0. (CORE_SECOND_READ, R2-L².)

**(R3) Nearly settled by each is not nearly settled by both.**
- *Sup norm, a counterexample.* Θ = {0,…,n}, ρ₁ pairs {2k, 2k+1}, ρ₂ pairs {2k+1, 2k+2}, g(i) = i. Then d_g(ρ₁) =
  d_g(ρ₂) = ½, but the meet has one class and d_g(ρ₁∧ρ₂) = n/2 (n = 5, 11, 41 give 2.5, 5.5, 20.5;
  `notes/check_two_reductions_angle.py`). Errors accumulate along zigzags between fibres of the two reductions.
- *L², a bound.* ⟦HAND⟧ With M = L²(σ(ρ₁)), N = L²(σ(ρ₂)), W = M ∩ N and c the cosine of the Friedrichs angle between
  M ⊖ W and N ⊖ W,

    d_g(ρ₁∧ρ₂)² ≤ (d_g(ρ₁)² + d_g(ρ₂)²)/(1 − c).

  [2nd read 2026-12-03: hypothesis added] Here d_g(ρ₁∧ρ₂) means the distance from g to W. It equals the distance to
  functions of the point-level meet only under full support; otherwise take the meet on supp μ (see R2).

  Proof: work in W^⊥; ‖P_M z‖² + ‖P_N z‖² = ⟪(P_M + P_N)z, z⟫ ≤ ‖P_M + P_N‖ ‖z‖² = (1 + c)‖z‖², and ‖z − P z‖² =
  ‖z‖² − ‖Pz‖². This uses the identity ‖P + Q‖ = 1 + ‖PQ‖ for two orthogonal projections (owner under search).
- **Pre-registered defeat:** any random case where the bound fails.
  - **Check:** 400 random pairs of partitions of 4–24 points with random weights, 30 random claims each, 12,000 tests,
    all with d_g(meet) > 0. No case fails. The ratio of the left side to the bound reaches 1.0000 (tight); median
    0.17. The identity ‖P_M + P_N‖ = 1 + c on W^⊥ holds to 2e-15. Largest c seen: 0.986.
    (`notes/check_two_reductions_angle.py`, `notes/check_two_reductions_tight.py`)
- For partitions, c is the maximal correlation between ρ₁ and ρ₂ once their common part is removed. So the bound says
  that two reductions which are not too correlated, beyond what they share, cannot both nearly settle a claim that
  their common part leaves open. ~~In the sup norm there is no such constant: the zigzag defeats any bound.~~
  [2nd read 2026-12-03: corrected] In the sup norm, for a fixed pair, there is a constant: the largest graph distance L
  between two points of one meet class (points joined when they share a fibre of ρ₁ or ρ₂). Then
  d_meet ≤ L·max(d₁, d₂), attained by the zigzag (L = n). That constant is not a function of c: on the zigzag with
  weights ∝ rⁱ, r = ½, c stays ≤ 0.943 while the sup-norm ratio d_meet/max(d₁, d₂) = n. So no bound in terms of the
  angle exists in the sup norm. ⟦HAND⟧ by the second reader; the limit 2√r/(1 + r) is ⟦HAND, unverified⟧, matched
  numerically only. (CORE_SECOND_READ, R3-none.)

**Reading.** Ordering reductions for one claim is just comparing numbers. The substance is in combining reductions:
a claim robust across several reductions (multiple realizability: whatever the reduction, the claim stands) is a
function of their meet. How close a claim comes to that is controlled, on average, by the angle between the
reductions, and in the worst case by ~~nothing at all~~ [2nd read 2026-12-03: corrected] nothing in terms of the angle.
A per-pair constant exists in the sup norm: the graph diameter of the meet classes (see R3).
- The zigzag is the sup-norm form of the loop: fibres of two reductions chained around.
- This is where seam 1 runs into seam 5 (the nerve).

### Seam 1, prior art (one search, 2026-12-03; mixed [READ] and [SNIPPET])

| Statement | Nearest owner | Status |
|---|---|---|
| (R1) better for every bounded claim ⟺ finer | Blackwell; Le Cam's randomization criterion (Mariucci arXiv:1605.03301, Thm 2.7, read) owns it for every bounded *loss* on the whole parameter, with kernels | the deterministic sup-norm form over *claims* g not found; folklore-likely |
| sufficiency or comparison for one function of the parameter | Fraser 1956 "specific/partial sufficiency", Basu 1978, Hájek, Raiffa–Schlaifer, Rémon 1984 (via Montanero et al., Statistica 2003, pp. 508–509, read); Torgersen 1991 and Stepniak–Torgersen 1981 on linear parametric functions (snippets) | partial sufficiency is a yes/no property for θ in a product (θ, φ), not an order for a general g; the Torgersen line is unread and is the real risk of a miss |
| (R2) the meet; claims both settle | Gács–Körner 1973 common information = the meet of two partitions, connected components of the bipartite support graph; Witsenhausen 1975: it exists iff maximal correlation = 1 (via arXiv:1610.09289 and 1304.6133, read) | owned |
| (R3) angle machinery | Friedrichs 1937; Kayalar–Weinert 1988 (alternating-projection rate cos^{2k−1}); Deutsch ch. 9 (unread); maximal correlation = cosine of the angle between mean-zero subspaces (Rényi 1959; read via 1304.6133) | owned |
| (R3) the bound with 1/(1 − c) | Badea–Grivaux–Müller 2012 (arXiv:1006.2047, Def. 3.8, Prop. 3.9, read): inclination ℓ ≥ (1 − c)/4, the same form with a weaker constant | the sharp constant not found. The scout derived it independently, by a different route (⟨u, v⟩ ≤ c‖u‖‖v‖), and gave the extremal case: two lines at angle θ in the plane, x on the bisector, equality. Deutsch ch. 9 and Bauschke–Borwein may hold it |
| the zigzag counterexample and the meet used for identification | none found | not found |

[2nd read 2026-12-03: owner found, see Second read section: Qin–Jones 2022 Thm 4.1.] Reading: the meet (R2) and the angle machinery are owned, and the 1/(1 − c) constant is a sharpening likely to sit in
Deutsch or Bauschke–Borwein. What is not found is the reading: the meet and the angle as what decides whether a claim
survives a change of reduction, and the zigzag as the worst-case failure. Library reads that would settle the rest:
Torgersen 1991 (comparison for parametric functions), Stepniak–Torgersen 1981, Basu 1978, Deutsch 2001 ch. 9.


## Second read (2026-12-03)

Second read: `notes/CORE_SECOND_READ_2026-12-03.md` (hostile, independent). This note has no "Needs a second read"
list, so the status line goes here.
- Second read 2026-12-03: confirmed: S1, S2, S3, S4, F1, F2, F3a, L2, L3, L4, Q2-num, Q2-mono, R1-sup, R2-set, R2-GK,
  R3-zig, R3-bound, R3-sharp, R3-c, LH1, LH2; corrected: F3b, F4, L1, N1, Q2-exch, Q2-m4, Q2-two, R1-L², R2-L²,
  R3-none.

The corrected text in place is the second reader's own single-read mathematics: ⟦HAND⟧ unless marked ⟦HAND,
unverified⟧.

**Corrected items** (each marked in place with `[2nd read 2026-12-03: …]`):
- F3b, GAP: the ratio is 1 − correlation ratio; a total-effect index only for independent coordinates (ρ, τ). In (F3)
  and in Q2 "What separates". Pointer: CORE_SECOND_READ § Level F, F3b.
- F4, GAP: the inequality stands; the κ_{g′} gloss needs a differentiable g′ (two fixes offered, not chosen); 2δ is a
  ceiling, not a floor. In (F4), Q2 (§6), Q2 "What separates" and the Q2 prior-art row. Pointer: § Level F, F4.
- L1, GAP: needs constant rank, or read as "first-order readable" (two fixes offered, not chosen). Pointer: § Level L, L1.
- N1, GAP (minor): joint coverage ≥ ∏(1 − α_k) under independent coverage events; Bonferroni otherwise. Pointer:
  § Level N.
- Q2-exch, GAP: exact ½ for log a under any i.i.d. law; for a it is ½ + O(s²). Pointer: § Q2 worked.
- Q2-m4, GAP: ratio 1 comes from ab built independent of a, not from concentration. Pointer: § Q2 worked.
- Q2-two, GAP: the matching population form is E[Var(g | ρ)] ≤ m²/4. Pointer: § Q2 worked.
- R1-L², FALSE as stated: (R1) is a sup-norm statement; in L² only μ-a.e. Pointer: § Seam 1, R1-L².
- R2-L², GAP: the L² meet must be taken on supp μ (positive-mass edges). In (R2) and (R3). Pointer: § Seam 1, R2-L².
- R3-none, GAP (wording): a per-pair sup-norm constant exists (graph diameter of the meet classes), but none in terms
  of c. In (R3) and its Reading. Pointer: § Seam 1, R3-none.

**Remarks on confirmed items, listed and not applied:**
- R2-GK: exact wording is "the meet is the Gács–Körner common part"; C_GK is its entropy.
- R3-sharp: the claim stands, but the cited check evidence ("reaches 1.0000") is degenerate (c = 0 with one reduction
  nearly injective). Genuine sharpness holds by the top eigenvector of P_M + P_N on W^⊥; smallest case Θ = {0, 1, 2},
  c = ½, d_meet² = 2/3 = bound.
- R3-c: c is the largest, over meet classes of positive mass, of the maximal correlation of (ρ₁, ρ₂) under μ(·|K).
- F1: the measurable Doob–Dynkin form needs a standard Borel target. F2: the midpoint proof needs only bounded fibre
  diameters; "says exactly" holds only when the allowance is required at every θ. L4: the constant-rank caveat of L1
  applies to "locally".

**Open questions the second read named (listed, not worked):**
- ~~Owner leads for the 1/(1 − c) bound … unread. Read before calling the constant new.~~ Resolved 2026-12-03
  (`notes/GIBBS_PRIOR_ART_2026-12-03.md`): **owned in substance.** (R3) is the Poincaré inequality of the random-scan
  two-block Gibbs sampler. Its spectral gap (1 − c)/2 at r = ½ is Qin and Jones 2022 (Thm 4.1 and Remark 4.5;
  arXiv:2006.14801, pp. 12–14, read), which for r = ½ follows from the norm of a sum of two projections (Duncan and
  Taylor 1976, Thm 7, cited there, unread), with c the maximal correlation (Liu–Wong–Kong 1994, Thm 3.2, read) once
  the common part is removed. The Dirichlet form ½(d₁² + d₂²) is Liu–Wong–Kong 1995, Lemma 3 (read). Amit 1991
  (p. 85, read) defines the Friedrichs cosine. Ours: the step to the complement of the meet (Qin–Jones have γ̄ = 1, no
  gap, with a common part) and the variance form, neither found stated.
- The limit c → 2√r/(1 + r) on the weighted zigzag is ⟦HAND, unverified⟧, matched numerically only.
- Infinite Θ (ℕ, weights ∝ 2^{−i}, g(i) = i): an L² bound with no sup-norm one, numerical only, not proved.
- Lean header (`DetailDistance.lean`): LH2 needs δ ≥ 0, which the header omits (Lean's `hδ` has it). Not edited here.
- Gács–Körner / Witsenhausen and Friedrichs / Kayalar–Weinert attributions are [memory, not reread].
- F4: the read offers two fixes for the first-order term (inf over g′ of the two-term bound, or a Lipschitz constant of
  g′ on the admitted set); not chosen here.
- L1: the read offers two fixes (constant-rank hypotheses of `prop:target`/`prop:rank`, or "first-order readable");
  not chosen here.
