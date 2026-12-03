reviewed: false

# Seam A, second read (2026-12-03)

Second read of `SEAM_A_2026-12-03.md`, § R2.8 "Needs a second read" (round 2). That is the only second-read list in
the file. Setting from `notes/CORE_SUBSTRUCTURE_2026-12-02.md`. Each R2.8 item is split into its sub-claims, so a
false sub-claim is not hidden inside a confirmed item. My own mathematics is marked ⟦HAND⟧. Scripts are in
`/Users/pmahon/.claude/jobs/898b1db8/tmp/second_reads/A/` (s1–s5). None of them imports the author's code. Each was
run once unless stated.
- Scope: round 1's statements, (A0)–(A2.3), were not second-read except where round 2 uses them: (A2.1) in 1e,
  (A1)(b) in 1c, and (A2.2)(i) in 3a and 7b.
- Strength of evidence: 7b rests on a grid count and on the file's own (5f). 1d, 2b, 5c and 6c are single-read
  ⟦HAND⟧ findings. 3c's cubic counterexample has a numeric residual behind it.

## Verdict table

| # | Statement (file section) | Verdict |
|---|---|---|
| 1a | (A4) midpoint lemma: \|D_drift − diam G(ρΘ_U)\| ≤ D_slice | CONFIRMED |
| 1b | (A4) exact under symmetric slices; the affine-in-k sufficient condition | CONFIRMED |
| 1c | (A4) a priori forms: D_drift ≤ diam G(C_U) + D_slice; ≤ diam g′(C_U) + 2δ; a priori bound on D_slice | CONFIRMED |
| 1d | (A4)/R2.7 "recovers (F4) for U ≫ ε" | GAP (minor) |
| 1e | (A4)/(A2.1) Woodbury drift at first order; Schur identity; form for b = 0 | CONFIRMED |
| 2a | (A3) ρΘ_U = {dist(y − φ′(c), E_c) ≤ U} ⊆ C_U ⊆ φ′*(B_{U+ε}) | CONFIRMED |
| 2b | (A3) flat leak range: C_U ⊆ {‖P_{W⊥}(y − w₀ − φ′(c))‖ ≤ U} | GAP (minor: needs Y Euclidean) |
| 2c | (A3) first order: A − CᵀL⁻¹C = J_cᵀ(I − P_W)J_c; the two shadows are the two Schur complements | CONFIRMED (scope note) |
| 2d | (A3) one Schur complement singular iff the other is | CONFIRMED |
| 3a | Check 9: same tangents and relative second form diag(0, −4), opposite fates | CONFIRMED |
| 3b | (9b) hand closure: \|N(c)\| ≤ U(1 + 2\|c₁\| + 6\|c₂\| + 4U), so \|c₁\| ≤ (1.81U)^{1/4} | CONFIRMED |
| 3c | Conjecture: shadow shrinks at (U^{1/4}, U^{1/2}) iff β² + 8α < 0 | GAP (true under hypotheses it leaves implicit) |
| 3d | R2.7: definite relative second form ⇒ rate U^{1/2}, constant from its smallest eigenvalue | GAP (same closure hypothesis as 3c) |
| 4a | (A5) ρ̃ is a reduction, ‖ẽ‖ = dist(F, M) ≤ ‖e‖, ẽ normal to M; uniqueness below the reach | CONFIRMED |
| 4b | (A5) pinning: ‖φ′(ρ̃θ) − φ′(ρ̃θ′)‖ ≤ q t/(q − r) (Federer 4.8(8)) | CONFIRMED (application by hand; constant attained on a circle; source not re-read) |
| 4c | (A5) eq:split is the slice/drift split against ρ̃ when range J_c = T M; independence | CONFIRMED |
| 4d | (A5) chart condition through J_c = Dφ′ + D_ce | CONFIRMED |
| 4e | (A5) case under ρ̃: D̃_slice(θ₂) ≈ 2√U/ε, D̃_drift(θ₂) ≈ 2U/ε | CONFIRMED (to leading order) |
| 5a | (A3′) Taylor bound \|σΔ + ½κΔ²\| ≤ U + K₃\|Δ\|³/6 | CONFIRMED |
| 5b | (A3′) side condition U < σ²/(2\|κ\|); transversal and tangent rates; exact extents in the case | CONFIRMED (one wording slip) |
| 5c | (A3′) σ = κ = 0: "some rate holds whenever ⟨ν, φ′(c) − φ′(c*)⟩ is not identically zero near c*" | FALSE for C³/C^∞ φ′ if "rate" means a power U^{1/m}; true for real-analytic φ′ |
| 5d | (A3′)/check 8: κ_rel = ⟨ν, D²φ′⟩ + ⟨ν, D²e⟩/λ² for a curved leak range | CONFIRMED as a leading-order asymptotic (not an inequality) |
| 6a | Round-1 correction: twins F(ε, −1) = F(−ε, 1); ω_{θ₂}(0) = 2, ω_{θ₁}(0) ≥ 2ε | CONFIRMED |
| 6b | sup_y diam g(Θ_U(y)) = ω_g(2U) | CONFIRMED |
| 6c | diam g(Θ_U(y)) ≤ 2ω_g(2U; θ*); "against (F4) the anchoring costs a factor up to 2" | GAP (the bound holds; the factor-2 sentence needs its reference point) |
| 7a | Case at (0, 0.3): diam θ₂ = (2/ε)(v + 2v³), v⁴ + 4v⁶ = U²; the series; D_slice, D_drift for aθ₁ + bθ₂; U = 1e-3 numbers | CONFIRMED |
| 7b | Twin condition \|k* + 2c*/ε\| ≤ 1; "the admitted set then has two pieces for every U" | condition CONFIRMED; "two pieces for every U" FALSE |

Counts over 27 rows: CONFIRMED 20, GAP 5, FALSE 2, UNDECIDED 0.

## Details

### 1. (A4)

**1a.** Hypotheses: g scalar and bounded on each S_c; for every admitted c, Γ_c (the argmin of ‖F − y‖ on ρ⁻¹(c)) is
nonempty. Conclusion: |m(c) − G(c)| ≤ ½(diam g(S_c) − diam g(Γ_c)), hence |D_drift − diam G(ρΘ_U)| ≤ D_slice.
⟦HAND⟧ Γ_c ⊆ S_c because min ≤ U when S_c ≠ ∅. For [p, q] ⊆ [P, Q], (p+q)/2 − (P+Q)/2 = ((p − P) − (Q − q))/2, and both
brackets are ≥ 0, so the absolute value is ≤ ((p − P) + (Q − q))/2 = ½((Q − P) − (q − p)). Apply it to the hulls of
g(Γ_c) ⊆ g(S_c). The triangle inequality through G(c), G(c′) gives each direction of the bound. Correct as written.

**1b.** If F(c, ·) = a_c + B_c k with B_c injective, Y Euclidean, then {k : ‖a_c + B_c k − y‖ ≤ U} is an ellipsoid
centred at the unique least-squares point. ⟦HAND⟧ If the slice does not meet ∂K, then (ellipsoid ∩ K) is clopen in the
connected ellipsoid, so it is the whole ellipsoid. Its centre is then interior, so it is Γ_c. With g affine in k,
g(S_c) is symmetric about g(Γ_c). Correct. The case satisfies it inside the fibre room.

**1c.** ρΘ_U ⊆ C_U by (A3), so diam G(ρΘ_U) ≤ diam G(C_U). |m(c) − g′(c)| ≤ ½ diam g(ρ⁻¹c) ≤ δ by the same midpoint
lemma applied to S_c ⊆ ρ⁻¹(c). The a priori D_slice bound holds because on one fibre F(θ) − F(θ′) = e(θ) − e(θ′).
Correct.

**1d. GAP (minor).** The displayed inequality bounds D_drift by (F4)'s right side. That is correct. R2.7 says "it
recovers (F4)". Chained through (A2), it gives diam g(Θ_U) ≤ D_slice + diam g′(C_U) + 2δ. That is (F4) plus D_slice,
not (F4). Fix ⟦HAND⟧: skip (A2). For θ ∈ S_c and θ′ ∈ S_c′,
|g(θ) − g(θ′)| ≤ ½diam g(S_c) + |m(c) − g′(c)| + |g′(c) − g′(c′)| + |m(c′) − g′(c′)| + ½diam g(S_c′). By the sharp
midpoint lemma, ½diam g(S_c) + |m(c) − g′(c)| ≤ ½diam g(ρ⁻¹c) ≤ δ. So diam g(Θ_U) ≤ diam g′(C_U) + 2δ: (F4) with
the ε-ball replaced by C_U.

**1e.** ⟦HAND⟧ With y = F(θ*) and F affine, the best fit on the fibre over Δc solves the normal equations,
εΔk̂ = −L⁻¹CΔc. So G = g* + w′Δc, with w′ = a − ε⁻¹bL⁻¹C (1×q · q×q · q×p, so the shapes agree). The minimum residual
squared is Δcᵀ(A − CᵀL⁻¹C)Δc. So, with Δk over ℝ^q, ρΘ_U = C_U is that ellipsoid and the slices are symmetric, by 1b. The
diameter of a linear functional over {xᵀQx ≤ U²} is 2U(w′Q⁻¹w′ᵀ)^{1/2}. Woodbury,
(A − CᵀL⁻¹C)⁻¹ = A⁻¹ + A⁻¹Cᵀ(L − CA⁻¹Cᵀ)⁻¹CA⁻¹, is correct. It also matches the paper's own proof of
Prop. `prop:forward` (ii). The b = 0 form follows. The (A2.1) slice term and the law-of-total-variance reading are
also correct: Var(Δk | Δc) = (ε²L)⁻¹, E[Δk | Δc] = −ε⁻¹L⁻¹CΔc, Var(Δc) = Q⁻¹.
- Numerical check (s1, s1b). The author's check 3b had p = q = 1, where a transpose slip in w′ is invisible. I ran
  p = 2, q = 1 (2-D grid in Δc; the slice in Δk solved as a scalar quadratic inequality) and p = 1, q = 2 (Δc grid
  with exact admitted endpoints found by bisection on a least-squares residual; slice extremes of g found by SLSQP).
  24 random cases, ε in [0.05, 1]. Worst error in D_slice, D_drift and diam, relative to diam: 4.2e-4 (p2q1, grid
  step); 3.5e-5 (p1q2). Among the three closed forms, D_slice² + D_drift² = diam² held to 4e-13. That checks the
  algebra, not the grid.
- Budget note: s1/s1b peaked at 359 MB resident (the 1201² × 3 grid of p2q1). That is over the 100 MB brief. It ran
  10–15 s. The later scripts were kept small.

### 2. (A3)

**2a.** ⟦HAND⟧ c ∈ ρΘ_U iff some θ ∈ ρ⁻¹(c) has ‖φ′(c) + e(θ) − y‖ ≤ U, iff some z ∈ E_c lies within U of
y − φ′(c). E_c ⊆ E gives the middle inclusion. E_c = E gives equality. ‖e‖ ≤ ε gives dist(v, E) ≥ ‖v‖ − ε and the last
inclusion. Correct. The identified-algebra bullet and the "dual to (A1′)" bullet are correct.

**2b. GAP (minor).** P_{W⊥} needs an inner product. The section header allows Y normed. Fix: either assume Y
Euclidean, or write dist(y − w₀ − φ′(c), W) ≤ U (the quotient norm). The proof is then the same: dist(v, E) ≥
dist(v, w₀ + W).

**2c.** ⟦HAND⟧ P_W = J_kL⁻¹J_kᵀ for J_k injective. So J_cᵀP_WJ_c = CᵀL⁻¹C. The Schur complement of the A-block of
JᵀJ = [[A, εCᵀ], [εC, ε²L]] is ε²L_⊥. That of the L-block is A − CᵀL⁻¹C. Correct.
- Scope notes, not errors. With Δk over ℝ^q the leak is unbounded, so ‖e‖_∞ ≤ ε fails and the last inclusion of (A3)
  is vacuous there. The equality and the C_U form do not use it. Also C_U depends on the choice of φ′, through
  e = F − φ′∘ρ; ρΘ_U does not.

**2d.** ⟦HAND⟧ With J_c, J_k injective: Q singular ⟺ some x ≠ 0 has J_c x ∈ range J_k ⟺ range J_c ∩ range J_k ≠ {0}.
L_⊥ = J_kᵀ(I − P_{range J_c})J_k is singular under the same condition. Equivalently,
det JᵀJ = det A · det(ε²L_⊥) = det(ε²L) · det Q. Correct.

### 3. Check 9 and the conjecture

**3a.** ⟦HAND⟧, and symbolically (s4). With k = −c/ε the first two components vanish. The third is
N = −2c₂² + αc₁⁴. The reduced image z = c₁² + c₂² + αc₁⁴ and the reflected leak range z = u₁² + 3u₂² have Hessians
diag(2, 2) and diag(2, 6), with difference diag(0, −4) for both signs of α. For α = +1, N = 0 on c₂ = ±c₁²/√2, and
‖F‖ ≤ 7e-18 on those curves for |c₁| ≤ ε. With K = [−1, 1]², the curve runs over |c₁| ≤ ε. So c₁ spreads ≥ 2ε at every
U, by (A2.2)(i). Correct.

**3b.** The symbolic expansion gives third − N = 2c₁δ₁ + 6c₂δ₂ − δ₁² − 3δ₂², exactly as written. |δᵢ| ≤ U and
|third| ≤ U give the stated bound. One slip with no effect: admitted points have |cᵢ| ≤ ε + U, not ε. That gives
1 + 8(ε + U) + 4U in place of 1 + 8ε + 4U. The bound covers all of Θ, not only the search window, so the grid's
misses do not matter. Correct.

**3c. GAP.** As stated, N = −2c₂² + βc₁²c₂ + αc₁⁴ + (higher weighted order), with weights ¼ and ½. The principal part is
c₁⁴p(s), p(s) = −2s² + βs + α, and the discriminant of p is β² + 8α (sympy).

*Proved in the exact family* F = (c₁ + εk₁, c₂ + εk₂, c₁² + c₂² + βc₁²c₂ + αc₁⁴ + γc₁³ − ε²(k₁² + 3k₂²)). The sympy
remainder third − N = 2c₁δ₁ + 6c₂δ₂ − δ₁² − 3δ₂² does not depend on α, β or γ. So the (9b) closure holds for every
member: admitted ⇒ |N| ≤ U(1 + 2|c₁| + 6|c₂| + 4U). And N(c) = 0 with |c| ≤ ε ⇒ F(c, −c/ε) = 0, so c lies in
F⁻¹F(θ*).

*General sketch* ⟦HAND, unverified⟧, under the hypotheses below:
- If β² + 8α < 0 then μ = inf_s |p(s)|/(1 + s²) > 0 (0.070 at β = 1, α = −0.2; 1.0 at β = 0, α = −1). So
  |principal| ≥ μ(c₁⁴ + c₂²). Monomials of weighted order > 1 are o(c₁⁴ + c₂²). So |N| ≥ (μ/2)(c₁⁴ + c₂²) near 0. With a
  (9b)-type closure, |N| ≤ U(1 + o(1)), this gives the rate.
- If β² + 8α > 0, put c₂ = c₁²s. Every monomial of weighted order > 1 is c₁⁴ · c₁^{i+2j−4} s^j with i + 2j ≥ 5. So
  N/c₁⁴ = p(s) + c₁ q(c₁, s), and the implicit function theorem at a simple root of p gives a zero curve. In s4 the
  curves for (α, β) = (−0.1, 1) and (1, 0) have ‖F‖ ≤ 7e-18.
- If β² + 8α = 0 (the file leaves this open), the "only if" still holds. On c₂ = s₀c₁², with s₀ the double root, the
  principal part vanishes and the remainder is O(|c₁|⁵). So |N| ≤ U allows |c₁| of order at least U^{1/5}, which is not
  O(U^{1/4}). In the exact family, with no higher terms, that curve is a zero curve. Which slower rate holds, if any, is
  decided by the higher terms. The file says that.

Hypotheses the statement leaves implicit:
- (i) **No terms of weighted order below 1.** The relative second form diag(0, −4) excludes c₁² and c₁c₂, but not
  c₁³, which has weighted order ¾. Counterexample to reading the conjecture as "given the second-order data": add
  γc₁³ to check 9's resolved record (α = −1). It has the same tangent planes and the same relative second form. Then
  N = −2c₂² + γc₁³ − c₁⁴ vanishes on c₂ = ±((γc₁³ − c₁⁴)/2)^{1/2}. For γ = 1 the residual there is ≤ 7e-18 for
  0 ≤ c₁ ≤ ε (s4). So c₁ spreads ≥ ε at every U. A generic rank-one relative form comes with a cubic term, and is then
  unresolved along a cusp.
- (ii) "The shadow" means the piece through c*. Other pieces are decided globally, as the twins show.
- (iii) A closure tying admission to N, as (9b) does in the family: the tangential part of De(k*) maps onto the shared
  tangent plane with a bounded inverse, so admitted ⇒ k = k̂(c) + O(U); and ⟨ν, De(k̂(c))⟩ = O(|c|). Then admitted ⇒
  |N(c)| ≤ U(1 + O(|c|) + O(U)). For the converse, the zero curve must lie in the fibre room.

With (i)–(iii) the sketch gives the iff, with "shrinks at (U^{1/4}, U^{1/2})" read as O(U^{1/4}) and O(U^{1/2}). It is
proved in the exact family above and only sketched in general. This is the quasi-homogeneous nondegeneracy condition of the
Kouchnirenko/Kuo literature the file already names.

**3d. GAP.** "Definite relative second form ⇒ U^{1/2} with constant from the smallest eigenvalue" holds under 3c(iii):
|N| ≥ (λ_min/2)|c|²(1 − o(1)), so |c| ≤ (2U/λ_min)^{1/2}(1 + o(1)) on the piece through c*. Without a closure, the
relation between |N| and admission is not established.

### 4. (A5)

**4a.** ‖ẽ(θ)‖ = dist(F(θ), M) ≤ ‖F(θ) − φ′(ρθ)‖. The first-order condition gives normality where M is smooth. Every
point at distance < reach(M) has a unique nearest point (Federer's definition of reach). Correct.

**4b.** The statement as quoted matches my recollection of Federer 1959, Thm 4.8(8). I did not re-read it.
- Smallest case (s5). A is a circle of radius q = 0.5, with reach q. For points at distance r from A on the inside, the
  ratio |ξ(x) − ξ(y)|/|x − y| equals q/(q − r) exactly: 1.25, 2.5 and 10 at r = 0.1, 0.3 and 0.45. Outside it is
  q/(q + r). So the constant is attained and cannot be improved.
- Only
r < q is needed, with r ≤ ε since dist(F, M) ≤ ‖e‖. "While ε + U stays below the reach" is stronger than needed,
which is harmless. The coefficient pinning then needs φ′⁻¹ Lipschitz on M; that is the reduced conditioning the text
names. Correct.

**4c.** ⟦HAND⟧ In the linear case M is flat, so π_M = P_T exactly. P_TJ_k = J_cA⁻¹Cᵀ, so c̃ = Δc + εA⁻¹CᵀΔk. Then
g = ac̃ + (b − εaA⁻¹Cᵀ)Δk. That is the paper's w = D_ker g − ε D_C g A⁻¹Cᵀ (core.tex, eq:split). Also
‖JΔθ‖² = c̃ᵀAc̃ + ε²ΔkᵀL_⊥Δk is block-diagonal in (c̃, Δk). This is the paper's own factorisation
JᵀJ = E diag(A, ε²L_⊥)Eᵀ. So the slices over c̃ are centred at Δk = 0, D̃_drift = 2U(aA⁻¹aᵀ)^{1/2},
D̃_slice = 2Uε⁻¹(wL_⊥⁻¹wᵀ)^{1/2}, and under the Gaussian c̃ and Δk are independent. Correct. It needs L_⊥ positive
definite (full column rank of J).
- A caution for the curved case. There the relevant tangent is at the foot of F(θ*), not at φ′(c*). In the case the
  foot is at c̃ = 0.0299, not 0. The file uses only leading order there, and 4e below holds to that order.

**4d.** D_cF = Dφ′ + D_ce, because F = φ′∘ρ + e. range J_c = T M iff the columns of D_ce lie in T M (J_c of full
rank). Correct.

**4e.** ⟦HAND⟧ On the ρ̃-fibre through θ*, c + εk ≈ εk* and F − y ≈ (0, c²), with c = ε(k* − k). So the admitted part
is |c| ≤ √U and θ₂ spreads 2√U/ε. The slice midpoints sit at k = t/ε, and the admitted feet t are pinned to ±U, so
the θ₂ drift is ≈ 2U/ε. This agrees with the author's check 6. Correct to leading order.

### 5. (A3′)

**5a.** ⟦HAND⟧ ⟨ν, y − φ′(c*) − w₀⟩ = ⟨ν, e(θ*) − w₀⟩ = 0. If c is admitted with z ∈ E, then
|⟨ν, y − φ′(c) − z⟩| ≤ U and ⟨ν, z⟩ = ⟨ν, w₀⟩. So |⟨ν, φ′(c) − φ′(c*)⟩| ≤ U. Taylor with the Lagrange remainder
finishes it. Correct; it needs Y Euclidean. When W has codimension above one and σ = 0, κ depends on the choice of ν;
the best bound takes the best ν.

**5b.** f(Δ) = σΔ + ½κΔ² has |f(−σ/κ)| = σ²/(2|κ|) and f(−2σ/κ) = 0. The piece of C_U through c* lies in the
component of the inequality set containing 0. The transversal rate U/|σ| and the tangent rate (2U/|κ|)^{1/2} follow.
In the case, ⟨ν, φ′(c) − φ′(c*)⟩ = c² − c*², which gives the exact extents (s2: 0.011270 and 0.009161 at B,
U = 1e-3). Correct.
- Wording slip: "the leak range's half-length ε(1 − |k*|)" is the room from e(θ*) to the nearer end of E, not E's
  half-length, which is ε.
- Related, in R2.1: "as far as the leak can reach, c − c* ≥ −ε(1 − k*)" is approximate. The edge goes about U
  further, round the corner of the distance to the segment (s2: −0.0222 against −0.02 at B, U = 3e-3).

**5c. FALSE as written.** "In one coefficient a nonzero term of some order always gives an isolated zero, so some rate
holds whenever ⟨ν, φ′(c) − φ′(c*)⟩ is not identically zero near c*." The first half is true. The "so" needs a nonzero
Taylor term, which a C³ or C^∞ function that is not identically zero need not have. The verdict reads "rate" as a
power U^{1/m}, as the sentence before it does. Counterexamples ⟦HAND⟧, with f = ⟨ν, φ′(c* + Δ) − φ′(c*)⟩, E flat and
the leak's feet inside E:
- f(Δ) = exp(−1/Δ²). The zero is isolated, but the piece of C_U through c* has half-width (log 1/U)^{−1/2}. That is
  no power of U.
- f(Δ) = exp(−1/Δ²) sin(1/Δ). The piece through c* still shrinks like (log 1/U)^{−1/2}. But the zeros c* + 1/(nπ)
  accumulate at c*, so the whole C_U keeps them for every U. That goes beyond what (A3′) claims, which is only about
  the piece through c*.

Corrected statement: if φ′ is real-analytic near c* (or ⟨ν, φ′ − φ′(c*)⟩ vanishes to finite order m), then
|Δ| ≲ U^{1/m} on the piece through c*.

**5d.** ⟦HAND⟧ With De(k*) = −λDφ′(c*), the tangential match is Δk = Δc/λ + O(Δc²). The O(Δc²) correction enters the
normal part only at third order, since ⟨ν, De(k*)⟩ = 0. So the normal residual is
½(⟨ν, D²φ′⟩ + ⟨ν, D²e⟩/λ²)Δc² + O(Δc³). The formula and the plus sign are correct, but only as leading-order
asymptotics. For a curved E there is no inequality of (A3′)'s kind, and none is claimed beyond "⟦HAND, unverified⟧".
- Check in a family with no parity (s3, s3b). φ′ = (c, c² + 1.5c³), e = (ε(k + 0.8k²), −(β/2)k² + 0.05k³), ε = 0.1,
  κ_rel ∈ {2, 1, −1}. Membership from the definition. Range of half-width over (2U/|κ_rel|)^{1/2}, over the three
  values of κ_rel and both sides:

  | U | 1e-4 | 1e-5 | 1e-6 | 1e-7 | 1e-8 |
  |---|---|---|---|---|---|
  | ratio range | 0.62–1.66 | 0.80–2.27 | 0.92–1.14 | 0.970–1.035 | 0.990–1.011 |

  The deviation shrinks like √U, so the leading constant is confirmed. But at U = 1e-5 and 1e-6 this family falls
  outside the author's registered (8a) window [0.9, 1.1]. It comes inside only at 1e-7. The author's family was even,
  with no cubic term in the normal residual, so check 8 could not see this.
- Three sides overran: 1.66 (κ_rel = 2, 1e-4), 1.96 (κ_rel = 1, 1e-5) and 2.27 (κ_rel = −1, 1e-5). ⟦HAND⟧ For
  κ_rel = 1 the normal residual is ½c² − 56.5c³, with a hump of height about 6e-6. Above that U the set runs past it.
  This is the third-order analogue of the signed caveat in (A3′). Where κ_rel leads, its range of validity is set by
  the cubic coefficient, U ≪ (½κ_rel)³/(cubic)², not by κ_rel alone.

### 6. Correction to round 1

**6a.** F(ε, −1) = F(−ε, 1) = (0, ε²) (s2). The floors follow. Correct.

**6b.** ⟦HAND⟧ "≤": two points of Θ_U(y) have ‖F(θ) − F(θ′)‖ ≤ 2U. "≥": for such a pair, the midpoint y is within U of
both. Correct. The attribution to the diameter of information (Micchelli–Rivlin; Traub–Wasilkowski–Woźniakowski;
Plaskota) fits what I know.

**6c. GAP.** diam g(Θ_U(y)) ≤ 2ω_g(2U; θ*) when ‖y − F(θ*)‖ ≤ U is correct. "Against (F4) … the anchoring costs a
factor up to 2" is true only against the worst case over data consistent with θ*. For every θ with
‖F(θ) − F(θ*)‖ ≤ 2U, the midpoint data admit θ and θ*. So sup over y ∈ B_U(F(θ*)) of diam g(Θ_U(y)) ≥ ω_g(2U; θ*),
and the factor is at most 2 against that supremum. Against the diameter at the given y the ratio is unbounded.
Example ⟦HAND⟧: Θ = ℝ, F = θ, g = max(0, −θ), θ* = 0, y = U. Then diam g(Θ_U(y)) = 0 and 2ω_g(2U; 0) = 4U. Fix: state
the reference point.

### 7. The case's closed forms

**7a.** ⟦HAND⟧ Maximising −c + (U² − c⁴)^{1/2} gives 2c³ = −(U² − c⁴)^{1/2}, so with c = −v, v⁴ + 4v⁶ = U², and the
maximum is v + 2v³. The series v = √U − U^{3/2} + 4.5U^{5/2} gives (2/ε)(√U + U^{3/2} − 1.5U^{5/2}). Numerically (s2,
slices from the definition) diam θ₂ / (2/ε)(v + 2v³) = 1.000000 at U = 1e-4, 1e-3 and 3e-3. At 1e-3 the values are
0.633087, θ₁ spread 0.06324 and θ₁ + εθ₂ spread 2.00e-3. D_slice = 2U|b|/ε and D_drift = 2√U|a − b/ε| follow from the
slice k* − c/ε ± (U² − c⁴)^{1/2}/ε. Correct.

**7b.** The twin condition is correct: F(c*, k*) = F(−c*, k* + 2c*/ε). **"The admitted set then has two pieces for
every U" is FALSE.**
- The coefficient shadow is c*² − U ≤ c² ≤ c*² + U, plus the leak's room. It has two pieces iff U < c*².
- At anchor C (c*² = 4e-4), s2 finds 2 pieces at U = 1e-4, 3e-4 and 3.9e-4, and 1 piece at 4.1e-4, 5e-4, 1e-3 and 3e-3.
- The file's own outcome (5f) reports one piece from U = 1e-3 on, which contradicts R2.1.
- From the shadow to the admitted set: each slice is an interval in k whose ends move continuously with c. So one
  piece of the shadow carries one connected piece of the admitted set. Two pieces of the shadow give at least two,
  since projection keeps connectedness.
- Corrected: two pieces for U < c*². For every U, θ₂ spreads at least 2c*/ε = 0.4, which is the part that matters for
  (A2.2)(i).

## Prior art
None of the attributions in the file are known to me to be wrong. The theorem and chapter locators were not verified
(Federer 4.8(8), van der Vaart Thm 5.7, Donoho–Liu TR 178, Plaskota §2.3). One gloss is loose: the "Łojasiewicz
exponent ½" in §5 matches the gradient-inequality exponent. The rate U^{1/2} is more directly the error-bound form
dist ≤ C|f − f*|^{1/2} at a nondegenerate critical point.
