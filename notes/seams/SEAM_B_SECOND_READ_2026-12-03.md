reviewed: false

# Seam B, round 2: second read (2026-12-03)

An independent, hostile reader checked the "Needs a second read (round 2)" list of `SEAM_B_2026-12-03.md`. Marks:
⟦HAND⟧ means the reader's own argument. Scripts are in `/Users/pmahon/.claude/jobs/898b1db8/tmp/second_reads/B/`
(`r2_exhaustive.py`, `r4_channel.py`, `r5_r7_b3b.py`). Each run took under 60 s and well under 100 MB.

## Verdicts

| # | statement | verdict | one line |
|---|---|---|---|
| 1 | R2, window lemma | CONFIRMED | Every step holds, including the "above and left" path argument and the winding step. Exhaustive discrete instances found no defeat. |
| 2 | R3, planar h ≤ 3 | GAP | Holds for open data. The closed-data paragraph needs an *enlarged* admitted set to be bounded, not just the original one. Helly 1930 itself is still unread. |
| 3 | R5, local bound false | CONFIRMED | The witnesses, the independence of the differentials and contractibility for every choice of data all check. The infimum is not attained (value → 0.0698 as c → −∞). |
| 4 | R6, transfer lemma | GAP (minor) | The core proof is right. It needs *closed* balls for t* > 0. The "class that meets both" is misdescribed: the example's records a and b have two-sided intervals that do not reach below inf ρ. |
| 5 | R4 and C14, keyhole n-gons | GAP | The cap argument ignores the channel. For near-regular inscribed polygons a cap is swallowed by the channel once n ≳ 63 (a side facing the channel) or n ≳ 126 (any rotation). "Every size" survives with a fixed construction. C14 (n ≤ 12) cannot see this. |
| 6 | R7, K3 gradients and B1b pieces | CONFIRMED | The minimax point, the gradients and the positive relation check out. B1b's multinerve is the path 3′–1–2–3″. |

Counts: CONFIRMED 3, GAP 3, FALSE 0, UNDECIDED 0 (one sub-point of 2 is undecided at primary-source level).

Side findings (wording, not mathematics): see §7.

## 1. R2, window lemma: CONFIRMED

**Statement.** Let Ω ⊆ ℝ² be open and connected, and let every horizontal and every vertical line meet it in a
connected set. Let R = I × J be a product of intervals. Then Ω ∩ R is empty or connected. If R is open, then also
H₁(Ω ∩ R) = 0.

**Line by line** ⟦HAND⟧.
- Degenerate I or J: Ω ∩ R is then part of one section, so it is connected. Below, I and J are non-degenerate.
- Step 1 is right. Each section of Ω ∩ R is (interval) ∩ (interval).
- Step 2.
  - Ω ∩ R is relatively open in R, not open, when R is closed. R is locally connected, so its components are relatively
    open, and projection R → I is open. So π_x X is a relatively open interval.
  - σ = sup π_x X ≤ inf π_x Y, and π_x Y is a non-degenerate relatively open interval, so σ < sup I and σ ∈ I.
  - σ ∉ π_x X, since π_x X is relatively open and σ < sup I.
  - Any other component whose projection holds σ holds (σ − ε, σ) ⊂ π_x X, a contradiction. So V = {σ} × J misses Ω.
  - The same holds for t and H.
- Step 3 is right. One interval on the line x = σ that misses J lies wholly on one side of J.
- Step 4.
  - X ⊂ {x < σ, y < t} and Y ⊂ {x > σ, y > t} follow from Step 2.
  - *Above and right.* Ω-points on {x = σ} have y > sup J ≥ t. Points with y = t have x > sup I > σ. So ∂Q misses Ω,
    and Ω ∩ Q is clopen in Ω. That contradicts connectedness. ✓
  - *Below and left.* Ω-points on {x = σ} have y ≤ inf J < t. Here t > inf J, because π_y X is non-degenerate. ✓
  - *Above and left.* Let τ₁ be the first time the path meets {x = σ}, where y > t. Let τ₀ be the last time in [0, τ₁]
    with y = t. Then y > t on (τ₀, τ₁]. At τ₀ the path's x lies left of I, so it is < p_x: if I is closed, x < inf I ≤ p_x;
    if I is open, x ≤ inf I < p_x. At τ₁, x = σ > p_x. So by the intermediate value theorem some z = (p_x, z_y) on the
    path has z_y > t. The section at p_x then holds p_y < t and z_y > t, so it holds (p_x, t) ∈ H. That is a
    contradiction. ✓
  - *Below and right.* Swapping x and y maps it onto "above and left". ✓
  - An empty full line fits any case.
- *No hole.*
  - z ∉ R would give a ray from z missing the convex R, so the winding number is 0. Hence z ∈ R ∖ Ω.
  - Then γ meets both vertical rays from z, and the section through z is disconnected. ✓
  - The last step uses a standard fact: in an open planar set, a 1-cycle bounds iff its winding number about every
    outside point is 0 (the homology form of Cauchy's theorem). Every 1-cycle is homologous to a sum of loops, so the
    loop argument covers all of H₁. Only vertical sections are used here, and connectedness of Ω is not.

**Smallest examples.**
- Exact instances (`r2_exhaustive.py`), not sampled.
  - Take a 4-connected set of grid cells that meets each row and each column in one run. The interior of its union
    satisfies R2's hypotheses exactly. A cell-aligned open rectangle then gives an exact R2 instance. ⟦HAND⟧ At a
    grid line, the section is the overlap of two runs, which is an interval.
  - Every such set on 3×3, 4×4 and 4×5 grids was tested against every cell rectangle: 167, 2,685 and 9,987 sets, with
    4,460, 211,804 and 1,200,662 windows.
  - 0 windows were disconnected or had a hole.
  - Control: connected, row-convex, not column-convex sets gave 34, 11,430 and 84,070 disconnected windows. So the test
    can fire.
  - 5×5 did not finish in 60 s.
- The hand proof covers these, so they are a guard against a slip, not further evidence.

Prior art: restricted-orientation convexity (Rawlins–Wood; Fink–Wood 2004) is the right place to look. The seam
labels it [RECALL]. I did not find the lemma stated there.

## 2. R3, planar h ≤ 3: GAP (closed data)

**Statement.** Let ρ_1, …, ρ_K : ℝ² → ℝ be continuous, with K ≥ 2. Let every fibre be connected, every pair (ρ_k, ρ_l)
be injective, and every data interval I_k be open. Then every A_k and every A_k ∩ A_l is empty or a homology cell, and
every minimal non-face has size ≤ 3.

**Line by line** ⟦HAND⟧.
- Invariance of domain: a continuous injection ℝ² → ℝ² is open and a homeomorphism onto its image. ✓
- ψ maps ρ_k⁻¹(c) onto Ω_kl ∩ {x = c}, so the sections are connected. ✓
- R2 then applies with R = I_k × I_l or I_k × ℝ. Open planar sets have H_i = 0 for i ≥ 2. ✓
- Helly's topological theorem is applied to the sub-family S. Every triple of S meets by minimality, and the singles
  and pairs satisfy the hypothesis. ✓

**Statement of Helly's theorem.** I read GPPTW (arXiv 1310.4613, local copy `dl_gpptw/gpptw.txt`, lines 67–70) and found
it verbatim as the seam gives it. "A finite family of open subsets of R^d has Helly number at most d + 1 if the
intersection of any sub-family of at most d members of the family is either empty or a homology cell." GPPTW adds that
openness "is crucial" in Helly's original proof, and it points to Debrunner 1970 for a modern proof.
- I did not read Helly 1930 or Debrunner 1970 either. The primary-source check the seam asked for is still owed.
- One oddity to resolve there: Helly's title is "Über Systeme von *abgeschlossenen* Mengen …" (closed sets), while the
  form cited is for open sets.
- GPPTW Corollary 24 drops openness, but it needs β̃₀ = β̃₁ = 0 for *every* proper sub-family, triples included. R3
  does not control triples, so Corollary 24 cannot replace Helly's theorem here.

**The gap: the closed-data paragraph.**
- The paragraph reads: "If the admitted sets are bounded … a closed minimal failure stays a failure under a small
  enlargement … by nested compactness."
- Nested compactness needs ⋂_k A_k^ε to be compact for some ε > 0. Boundedness of the original A_k does not give that.
  - Example ⟦HAND⟧: ρ = c + U + |θ|²/(1 + |θ|⁴). Its closed admitted set is {0}, which is bounded. Every enlargement
    holds a neighbourhood of infinity.
  - With all enlargements unbounded, the closed failure can be a failure "at infinity". ⋂_k A_k^ε can then be nonempty
    for every ε even though ⋂_k A_k = ∅, and the open theorem gives nothing.
- *Fix.* Assume one record of S has an admitted set that stays bounded for some larger radius (for instance, ρ_k
  proper). Then the argument goes through as written.
- Without that, the closed-data claim is unproved. I did not find a counterexample, and I did not search hard for one.
- The open-data statement, which is the one R3 states, is CONFIRMED.

**Smallest case.** C13(c)'s hand configuration was re-checked by hand. The full polygon has x, y ∈ [−0.7, 0.8], inside
the hole. The witnesses with one record dropped:

| dropped | witness |
|---|---|
| x − y | (1.3, −0.7) |
| x + y | (2.5, 2.5) |
| x | (−1.5, −0.7) |
| y | (−0.7, −1.5) |

So it is a size-4 failure with cut fibres, consistent with R3 needing connected fibres.

## 3. R5, the local transversal-circuit bound is false: CONFIRMED

**Statement.** There are C^∞ records on ℝ² and on ℝ³ whose differentials are independent at every point, so the local
number h(W(θ)) = 1, but which have minimal failures of size 2 and of size 3. Every joint admitted set is empty or
contractible, for every choice of data.

**Checks** ⟦HAND⟧ (numbers in `r5_r7_b3b.py`).
- ℝ²: on A₁, eᵃ > e = 2.718 > 1.1, so A₁ ∩ A₂ = ∅. det[(1, 0); (eᵃ, eᵇ)] = eᵇ ≠ 0.
- ℝ³, the witnesses:
  - ρ₃(1.2, −10, −10) = 3.3202 ∈ (−0.1, 5), and the same for the symmetric witness.
  - (1.5, 1.5, 0) works for records 1 and 2.
  - For the triple, ρ₃ > 2e = 5.437 > 5.
- det[e_a; e_b; (eᵃ, eᵇ, eᶜ)] = eᶜ ≠ 0. No two of the W_k coincide, so there are no 2-circuits, and no 3-circuits
  either. The local number is 1.
- Contractibility for all data.
  - The (a, b) that admit some c form {eᵃ + eᵇ < β} ∩ (box). That set is convex.
  - Over each such (a, b), eᶜ ranges over (max(α − S, 0), β − S), with S = eᵃ + eᵇ.
  - The log of the midpoint of that range is a continuous section. Retract c onto it, then contract the convex base.
  - The same argument works on ℝ² and for closed or half-open intervals. ✓
- Non-attainment (relevant to R6), with closed data:
  - The minimum over (a, b) at fixed c is 0.2469, 0.0923, 0.0709, 0.06985 and 0.06984 at c = 0, −2, −5, −10, −20.
  - The limit is 1 − a with 1 − a = 2eᵃ − 5, giving a = 0.9302 and t* = 0.06984.
  - The value strictly decreases towards the limit, so the infimum is not attained. ✓
- The size-4 circuit of the edge's normal: (−eᵘ, −eᵛ, 1) = −eᵘe_u − eᵛe_v + e_w. All coefficients are nonzero, so it
  is a circuit. ✓

## 4. R6, transfer lemma: GAP (minor)

**Statement.** Let each ρ_k be C¹, each B_k a Euclidean ball, g_k = dist(ρ_k, B_k) and F_T = max_{k∈T} g_k. Assume:
- (a) F_S attains its infimum;
- (b) for every T, each Clarke-critical point of F_T is a global minimiser.

Then every minimal failure S has θ* at which the W_k(θ*) (k ∈ S) have a transversal circuit of size |S|.

**Line by line** ⟦HAND⟧.
- t* > 0 needs B_k *closed*.
  - With open balls, {g_k = 0} = ρ_k⁻¹(closure of B_k), which is not A_k.
  - Example: on ℝ, (0, 1) and (1, 2) are disjoint, yet F = 0 at θ = 1.
  - *Fix:* say "closed Euclidean ball". The examples used (R5 with closed data, B3b, the paraboloid example) work with
    closed intervals.
- Active g_k have value t* > 0, so they are C¹ near θ*, with gradient Dρ_kᵀu_k ∈ W_k(θ*). ✓
- Clarke's subdifferential of a max of C¹ functions is the convex hull of the active gradients (Clarke 1983, Prop.
  2.3.12). So 0 ∈ co(active gradients). ✓
- Every k ∈ T ⊆ active has g_k(θ*) = t* = F_T(θ*), so all of T is active for F_T, and 0 ∈ ∂_C F_T(θ*). ✓ This is the
  point the seam flagged, and it holds.
- (b) gives F_T ≥ t* > 0, so T fails, and T = S by minimality. ✓ (a) is used only for S. ✓
- The zero-gradient sentence is loosely put but right. If an active gradient is 0, choose T = {k}; then A_k = ∅ and
  S = {k}. So for |S| ≥ 2 none is zero.
- Affinely independent vectors with 0 in the relative interior of their hull have a one-dimensional relation space,
  with full support. So they form a circuit. ✓
- The closed-image route to (a): y ↦ max_k dist(y_k, B_k) is continuous and coercive, so it attains its minimum on a
  closed nonempty set. ✓
- B3b's properness: (ρ₁ + ρ₂)/2 = b and ρ₂ − ρ₁ = q₁(a), with |q₁| → ∞. So R_S is proper and its image is closed.
  - A circuit in ℝ² has at most 3 vectors, so (b) must fail for some T. ✓
  - B3b itself was re-checked (`r5_r7_b3b.py`, σ = 0.8, r = 1, c in the middle of the window, m = 2–5). The full family
    has min (max_i |q_i| − c) = +0.36 > 0 over a grid of 2·10⁶ points. Every one-record removal meets at a = z_i, with
    margin −0.28. This reuses the seam's parameters, so it is only a re-run of C9b, not independent evidence.
- R5 keeps (b): g₃ = max(0, ρ₃ − β), because the lower data end lies below inf ρ₃ = 0. It is convex. ✓
- R4 breaks (a): F_S is convex with zero set inside the disc. Any minimiser over Ω′ could be pushed towards the
  polygon, so the infimum is not attained in the open Ω′. ✓

**Misdescribed class.**
- The text says: "Convex ρ_k with intervals that reach below inf ρ_k, so that every admitted set is a sublevel set".
- Its example has ρ₁ = a with interval (1, 2), and inf a = −∞. So records 1 and 2 are not in the stated class. Their
  g_k are still convex, because dist to an interval composed with an affine map is convex.
- *Fix:* "affine records with any interval, and convex records whose interval reaches below their infimum".
- Re-check of the example: the minimax point is a = b = (−1 + √21)/4 = 0.8956, c = 0. The weights μ = (2a, 2b, 1) on
  (−e_a, −e_b, (2a, 2b, 0)) are positive. So it is a 3-circuit. ✓

Not assessed: the ⟦HAND, unverified⟧ Morse-theory remark at the end of R6. The seam itself flags it.

## 5. R4 and C14, keyhole n-gons: GAP

**Statement.** On Ω′ = ℝ² ∖ (closed unit disc ∪ {x ≥ 0, |y| ≤ 0.05}), with n pairwise non-parallel linear records
and data [−50, r_j], there are r_j that make all n records a minimal failure, for every n ≥ 3.

**What holds** ⟦HAND⟧.
- Ω′ is open and connected, and its complement in the sphere is connected, so it is simply connected. ✓
- The pairs are injective. ✓
- A polygon inside the closed disc misses Ω′. ✓
- For an inscribed polygon, dropping a side lets the two neighbouring sides, extended, meet beyond the circle. ✓

**The gap.**
- The text says only that the cap "pokes out of the disc". A witness must also miss the channel.
- For a near-regular inscribed n-gon, the cap's part outside the disc lies within angle about π/n of its centre
  direction.
  - The cap facing the positive x-axis therefore lies wholly in the channel once π/n < 0.05, that is n ≳ 63.
  - Once 2π/n < 0.05, so n ≳ 126, this happens for *every* rotation. Some cap always contains the direction 0, and its
    outside part has |y| < 0.05.
- `r4_channel.py`, circumradius 1 − 10⁻⁷. The margin is the largest norm − 1 of a witness outside the disc and the
  channel, over the worst dropped side:

  | n | regular, a side facing the channel | regular, best of 8 rotations | repaired |
  |---|---|---|---|
  | 12 | +0.088 | +0.115 | +0.093 |
  | 40 | +0.0027 | not run | not run |
  | 70 | −0.0000 (no witness) | +0.0026 | +0.0022 |
  | 130 | −0.0000 (no witness) | −0.0000 (no witness) | +0.0006 |
  | 200 | −0.0000 (no witness) | not run | not run |

- *Fix (checked at n = 12, 70, 130).* Inscribe the polygon with two vertices at ±30° and no vertex between them; spread
  the other n − 2 vertices on the arc from 30° to 330°.
  - The side facing the channel is then wide, so its cap has outside points near ±30°, where |y| ≈ 0.5.
  - Every other cap faces away from the channel.
  - All angular gaps are < π, so the polygon is bounded.
  - The circumradius must still tend to 1 as n grows.
- So "every size" is true, but the proof as written does not show it.
- C14 tested n ≤ 12, where the regular construction works, so it could not have caught this.

The attribution (Helly numbers of a non-convex set S: Doignon 1973; Hoffman 1979; Amenta–De Loera–Soberón) is
correct. Points on a circle in convex position give infinite Helly number for the complement of the open disc. ✓

## 6. R7: CONFIRMED

**K3.** Records AB, BC, CD; unit discs about (0, 0), (2, 0), (2, 0).
- ⟦HAND⟧ The objective is convex and invariant under (b, c) ↦ (2 − c, 2 − b), so a symmetric minimiser exists. Then
  max(t, √2(2 − t)) is least at t = 4 − 2√2 = 1.171573.
- The gradients there are (0, 1, 0, 0), (0, −1, 1, 0)/√2 and (0, 0, −1, 0). The relation μ = (1, √2, 1) is positive
  with full support. ✓
- Numerically, Nelder–Mead from 20 starts gave a least value of 1.171580, at (0.008, 1.17155, 0.82842, 0), against the
  predicted 1.171573.
- "No-disturbance fails" holds: AB allows b ∈ [−1, 1] and BC allows b ∈ [1, 3]. ✓

**B1b's pieces.**
- The pieces: A₁ = [0, 2], A₂ = [1, 3], 3′ = [0.4, 0.6], 3″ = [2.4, 2.6].
- The edges 1–2, 1–3′ and 2–3″ are nonempty. 1–3″, 2–3′ and 3′–3″ are empty, and so is 1∩2∩3′. So the nerve of the
  pieces is the path 3′–1–2–3″. ✓
- Multinerve: Colin de Verdière, Ginot and Goaoc, "Helly numbers of acyclic families", Adv. Math. 253 (2014). The
  attribution is correct.

## 7. Side findings (wording; no change to any result)

- **"A Riemann map carries it onto ℝ²"** (R0, R4, the C13/C14 header) is wrong as worded. By Liouville's theorem, no
  conformal map takes a proper simply connected domain onto ℂ. The Riemann map goes onto the disc, which is
  diffeomorphic to ℝ². The conclusion (smooth records on ℝ² with the same nerve) stands.
- **R3, last bullet:** "Its error was the premise that a pair can fold while its single fibres stay connected." This must
  say *an injective pair*. B3b's mirror pairs fold with connected single fibres, but they are not injective. The
  "Outcome" paragraph already scopes it correctly.
- **R0:** the horseshoe's square should be open, (−3, 3)², for Ω to be open as stated.
- **Prior art, checked against GPPTW's text:**
  - Helly's topological theorem as stated ✓.
  - Corollary 23 at d = 2: h ≤ 4 with connected proper intersections ✓.
  - Remark 25: 4 is attained (k = d − 1, n = d + 2) ✓.
  - Example 3: in ℝ³, 1-skeleta give unbounded h with connected intersections ✓.
  - Debrunner 1970 is cited there as a modern proof ✓.
  - No attribution I could check is wrong. Not checked: Bárány arXiv 2308.10106, Katchalski, Molnár (stated from
    memory, and consistent with the usual form).
