reviewed: false

# Seam C, second read (2026-12-03)

Independent hostile read of `SEAM_C_2026-12-03.md`, lists R2.8 and R3.11. Setting from
`notes/CORE_SUBSTRUCTURE_2026-12-02.md`. My own mathematics is marked ⟦HAND⟧. Scripts:
`/Users/pmahon/.claude/jobs/898b1db8/tmp/second_reads/C/` (`sr_triangle.py`, `sr_k17_fixed.py`, `sr_pasch_iso.py`).
SEAM_C was not edited.

Counting rule: one row per listed statement, except R3.4d, which is split in two. Its main twist and its β = 3 add-on
get different verdicts.

## Verdict table

| # | statement | verdict | basis |
|---|---|---|---|
| R2.1 | crossing lemma | CONFIRMED | proof checked line by line; three small cases show each hypothesis is needed |
| R2.2a | tetrahedron glues (image identities) | CONFIRMED | all four identities re-derived; uses no-disturbance on ab, cd |
| R2.3a | one loop of continua (Poincaré–Miranda, ε-step) | CONFIRMED | signs, PM orientation, the ε-retraction and the limit checked |
| R2.3c | connected pair records: β ≤ 1 per component | CONFIRMED | both directions checked; the parity forcing of ½ is checked |
| R2.2b | Pasch twist and its triple witnesses | CONFIRMED | 4 records' corners, sum argument, all 12 witness inequalities, certificate checked by hand |
| R2.2c | loop with vector quantities | CONFIRMED | nested form of R2.1; both inclusions checked |
| R2.4 | table against seam B | CONFIRMED, with remarks | 5 rows re-derived; two wording remarks; B2d cross-reference not checked |
| R2.0a | what K8 covers | CONFIRMED, with remark | duality exact; widening goes through h(λ), not through inclusion |
| R3.3a/b | centre lemma and its consequence | CONFIRMED | reflection plus R2.1; centres agree by no-disturbance; tight case on the boundary |
| R3.4d(i) | Q_rot + Q_B two-loop twist on triangle values | CONFIRMED | Fix(Q_rot) = {g}, λ_B(u) + λ_B(v) ≥ 1, Fix(Q_B) = {λ_B ≥ ½} exactly; LP agrees |
| R3.4d(ii) | β = 3 "Helly-type" version: "every two-loop part glues" | **FALSE** | Q_A ∩ Q_B ∩ Q_C = ∅ already, off the diagonal; the three Q-arcs (β = 2) twist alone |
| R3.2b | composition lemma for spanning continua | CONFIRMED | sign conditions, full path against end-to-end sub-path, Hausdorff limit checked |
| R3.5a | bipyramid reduction lemma | CONFIRMED | p_X T1 = p_ac S_T uses P_ab(top) = P_ab(bottom); nested form of R2.1 |
| R3.2d | disc record connected; owned theorems in the table | GAP (minor) | conclusion true; "one arc, so does not separate" is asserted, not shown; fix below. Theorems from memory, sources unread |
| K17 | MILP encoding, q = 1 scope, widening | CONFIRMED | encoding read; reruns reproduce; original code with S fixed agrees with an independent LP on 2 hand cases and 7,255 random families |
| R3.4a | relational criterion; K20 intersections | CONFIRMED | all K20 points re-derived by hand |
| R3.6 | Navara–Pták as "class too small" | CONFIRMED, with remark | checked against `pointless_coherence.tex` §1; one terminology clash with C2.5 |

Counts: 15 CONFIRMED (3 of them with remarks: R2.4, R2.0a, R3.6), 1 GAP (minor), 1 FALSE, 0 UNDECIDED.

## Details

### R2.1 Crossing lemma — CONFIRMED

**Statement.** K1, K2 ⊆ X × Y compact convex, X, Y finite-dimensional. If p_X K2 ⊆ p_X K1 and p_Y K1 ⊆ p_Y K2, then
K1 ∩ K2 ≠ ∅.

**Proof check.** ⟦HAND⟧
- Disjoint compact convex sets separate strictly: n = (u, w), s.
- Case K1 below (n·z < s on K1, > s on K2). The minimum of w·y over p_Y K2 is attained at some z2 = (x2, y2) ∈ K2 by
  compactness. Then x2 ∈ p_X K2 ⊆ p_X K1 gives z1 = (x2, y1) ∈ K1. And y1 ∈ p_Y K1 ⊆ p_Y K2 gives w·y1 ≥ w·y2. So
  n·z1 = u·x2 + w·y1 ≥ n·z2 > s, which contradicts n·z1 < s.
- Case K1 above: use the maximum; the inequalities reverse. Correct.
- Convexity is used only for the separation. Compactness is used for the separation and for attaining the minimum.

**Smallest cases that could break it.** ⟦HAND⟧ Each one drops one hypothesis, and each fails as it should.
- *Compactness dropped:* the lines y = x and y = x + 1 in ℝ². Both images are ℝ, and the lines are disjoint.
- *Nesting in the same direction:* K1 the diagonal segment {(t, t) : t ∈ [0, 1]}, K2 = {(¼, ¾)}. Then p_X K2 ⊆ p_X K1
  and p_Y K2 ⊆ p_Y K1, and the sets are disjoint. So the inclusions must cross.
- *Convexity dropped:* K1 = {(0, 0), (1, 1)}, K2 = {(0, 1), (1, 0)}. The images are equal and the sets are disjoint.
- The lemma is sharp in this sense.
- K16 tested equal images only. R2.2c and R3.5a use the nested form. The proof covers the nested form, and the note's own
  picture ([0, 1] × {0} against {½} × [−1, 1]) is a nested case.

### R2.2a Tetrahedron — CONFIRMED

**Statement.** Records ABC, ABD, ACD, BCD are compact convex, with no-disturbance on the six shared pairs; quantities
may be vectors. Then a joint point exists.

**Check.** ⟦HAND⟧ T1 = {abc ∈ K_ABC, abd ∈ K_ABD} and T2 = {acd ∈ K_ACD, bcd ∈ K_BCD} are compact and convex.
- p_ac T1 ⊇ P_ac: lift (a, c) through K_ABC. Then (a, b) ∈ P_ab = p_ab K_ABD, which supplies d.
- p_ac T2 ⊇ P_ac: lift through K_ACD. Then (c, d) ∈ P_cd = p_cd K_BCD, which supplies b.
- p_bd T1 ⊇ P_bd: lift through K_ABD. Then (a, b) ∈ p_ab K_ABC, which supplies c.
- p_bd T2 ⊇ P_bd: lift through K_BCD. Then (c, d) ∈ p_cd K_ACD, which supplies a.
- The reverse inclusions are immediate. X = (a, c) and Y = (b, d) exhaust the quantities.
- So R2.1 applies with equality.
- Case 1 re-solved: the four equations give 3(a + b + c + d) = 4, so each quantity is 1/3.

**Breaking attempt.** Without convexity the claim fails: the ℤ/3 face-sum records of R3.9 have every pair image full
and the four face sums inconsistent mod 3. So convexity is essential, as stated.

### R2.3a One loop of compact connected scalar records — CONFIRMED

**Statement.** R_i ⊆ ℝ² on (z_i, z_{i+1}), i mod n, n ≥ 3. Each R_i is compact and connected, with no-disturbance
(common images I_i = [m_i, M_i]). Then a joint point exists.

**Check.** ⟦HAND⟧
- Second coordinates of γ_{i−1} lie in I_i. So f_i ≤ 0 on t_i = 0 and f_i ≥ 0 on t_i = 1.
- Poincaré–Miranda in this orientation (f_i ≤ 0 on the face t_i = 0, ≥ 0 on the face t_i = 1, f continuous on the
  cube) gives a zero.
- At the zero, γ_i(t*_i) = (x_i, x_{i+1}): its first coordinate is x_i by definition, and its second equals x_{i+1}
  by f_{i+1} = 0.
- **ε-step.**
  - N_ε(R_i) is an open connected subset of ℝ², hence path-connected.
  - π, the nearest-point map onto the rectangle, is continuous and 1-Lipschitz, and fixes R_i.
  - So π(N_ε(R_i)) is path-connected, contains R_i, and lies within ε of R_i.
  - It sits in I_i × I_{i+1} and contains R_i, so its images are exactly I_i and I_{i+1}. No-disturbance survives.
- **Limit.** A subsequence of x^ε converges in ∏ I_i. Closedness of R_i puts the limit in every record.

**Breaking attempts.**
- The topologist's sine curve (connected, not path-connected) is handled by the ε-step.
- The disc (R3.1) and the line (clock offsets) break the claim only outside its scope (non-interval values; not
  compact). The note records this.

### R2.3c Connected pair records — CONFIRMED

**Statement.** G is a simple graph, quantities scalar, records compact connected, with no-disturbance. A joint point
always exists iff every component has cycle rank ≤ 1.

**Check.** ⟦HAND⟧
- *If.* R2.3a on the cycle. A unicyclic component minus its cycle edges is a forest, each tree hanging from one fixed
  vertex. Each tree edge's record has image I_u at the fixed end, so it extends. Trees and isolated vertices are
  trivial.
- *Only if.* Diagonals b = a and anti-diagonals b = 1 − a are compact connected, with images [0, 1].
  - Round the fundamental cycle of e1, the composite is x ↦ 1 − x when the flips are odd in number. Its only fixed
    point is ½, and 1 − ½ = ½, so every vertex on the cycle is ½.
  - Tree diagonals carry ½ everywhere. Extra non-tree edges (β > 2) also hold diagonals, which (½, ½) satisfies.
  - e2 carries v = 1 − u², with images [0, 1] and [0, 1]. It misses (½, ½) in either orientation: v = ¾ at u = ½;
    reversed, u = √½ at v = ½.

### R2.2b Pasch twist — CONFIRMED

**Statement.** Six quantities x_ij. Record k reads the x_ij with k ∈ {i, j}:
- record 1: x14 + x12 ≤ x13;
- record 2: x24 + x23 ≤ x12;
- record 3: x34 + x13 ≤ x23;
- record 4: x14 + x24 + x34 ≥ 2;
- all in [0, 1]³.

No-disturbance holds, there is no joint point, and every three records meet.

**Check.** ⟦HAND⟧
- **Record 1 is a simplex.** It is cut out by x12 ≥ 0, x14 ≥ 0, x13 ≤ 1 and x12 + x14 ≤ x13. Its vertices, in the
  order (x12, x13, x14), are (0,0,0), (0,1,0), (1,1,0), (0,1,1). These are the note's 000, 001, 101, 011 in the order
  (x12, x14, x13); the note does not state its order.
- Records 2 and 3 are the same shape. Record 4 is hull{011, 101, 110, 111}.
- **No-disturbance.** Each record's image on each quantity is [0, 1].
- **No joint point.** The sum of the first three inequalities gives x14 + x24 + x34 ≤ 0, while record 4 needs ≥ 2.
- **Triple witnesses**, all twelve inequalities:
  - {1,2,3}, all zero: 0 ≤ 0 three times.
  - {1,2,4}, x13 = x14 = x34 = 1:
    - record 1: 1 + 0 ≤ 1;
    - record 2: 0 + 0 ≤ 0;
    - record 4: 1 + 0 + 1 = 2.
  - {1,3,4}, x23 = x24 = x34 = 1:
    - record 1: 0 ≤ 0;
    - record 3: 1 + 0 ≤ 1;
    - record 4: 0 + 1 + 1 = 2.
  - {2,3,4}, x12 = x14 = x24 = 1:
    - record 2: 1 + 0 ≤ 1;
    - record 3: 0 + 0 ≤ 0;
    - record 4: 1 + 1 + 0 = 2.
  - All hold.
- **Certificate.** λ = (1, 1, −1) on records 1–3, in the order (two smaller, larger), and (−1, −1, −1) on record 4.
  It sums to 0 on each of the six quantities. The support values are 0, 0, 0, −2.

**Through the K17 code path.** The original K17 encoding, with S fixed to this family's 0/1 vertices, gives optimum −2.
An independent hull LP finds it infeasible (`sr_k17_fixed.py`).

**Side check.** K17's Pasch family (R3.7) is not R2.2b's up to relabelling or bit flips: its records have 3, 3, 3, 4
vertices against 4, 4, 4, 4 (`sr_pasch_iso.py`, 0 of 1,536 maps). It is a second, flatter twist: three of its records
are triangles. I checked its certificate by hand: per-quantity sums 0, support values 1, −2, 0, −1, total −2.

### R2.2c Loops with vector quantities — CONFIRMED

**Statement.** On a cycle z1, …, zn of compact convex pair records with no-disturbance and vector quantities, a joint
point exists.

**Check.** ⟦HAND⟧
- K2 = K_{zn z1} × ∏_{i=2}^{n−1} I_i is compact convex, since each I_i is a projection of a compact convex set.
- K1 is the path's joint set.
- p_{z1} K1 = I_1, by forward propagation using no-disturbance at each vertex. p_{z1} K2 = I_1.
- p_Y K1 ⊆ ∏_{i≥2} I_i = p_Y K2.
- So the nested form of R2.1 applies. Kakutani gives a second proof (R3.2d row 2).

### R2.4 Classification against seam B — CONFIRMED, with remarks

The kinds are exclusive and exhaustive by construction: the records glue in Ω_D or not, and if not, propagation empties
a record or stops at a no-disturbance family. That a twist needs a loop is BFMY's argument, which works for arbitrary
sets on an α-acyclic design.

Rows, re-derived against SEAM_B §0, B1b, B3b, B3e and the C2 table. ⟦HAND⟧
- **Zigzag.**
  - D_coords: both records read θ; A₁ = {0, 1} and A₂ = {n} are disjoint. The table calls this "a pair conflict". It is
    the size-2 case of R2.4's Helly-type kind: propagation on θ empties a record. The table should say so, so that
    every cell names one of the three kinds.
  - D_meet: the meet has one class, so nothing is shared. That is class too small.
- **Difference loop.**
  - D_coords: the strips project onto ℝ and the loop sum blocks the triple. Twist, as in C3.3.
  - D_meet: the pairwise W_k ∩ W_l are {0}. Class too small.
- **Disc and two strips.** The design {xy, x, y} is α-acyclic. Propagation shrinks the disc to the box and empties it.
  Helly-type under both designs.
- **Fold (B1b).**
  - D_coords: correct only if each record's admitted set is read as a subset of the coordinates it reads (record 3's
    set {0.4–0.6} ∪ {2.4–2.6} in θ). C2.1's records report ρ-values, and |θ − 1.5| has no projection to θ. So D_coords
    must be read this way; the note should say so.
  - D_meet: the meets are θ (records 1, 2) and |θ − 1.5| (with record 3). Propagation gives θ ∈ [1, 2], so r ∈ [0, ½],
    which misses [0.9, 1.1]. Helly-type.
- **Fold (B3b)**, D_coords: all records read (a, b). Helly-type.

**Not checked.**
- The parenthesis on P, P, Q, Q, "all four records read all three coordinates", depends on the planes. With
  coordinate kernels the records read (x, y) or (y, z). The design is then still α-acyclic, so "Helly-type" stands
  either way.
- The B2d transversal-circuit cross-references in R2.2a and R2.2b.

### R2.0a What K8 covers — CONFIRMED, with remark

**Check.** ⟦HAND⟧
- **Duality.** A joint point exists iff ∏ K_k meets the subspace {(P_k x)_k}. Compact against closed separates
  strictly, which gives λ ⊥ range (sum zero per quantity) with Σ h_k(λ_k) < 0. Exact; no qualification issue.
- **Hull of actual lifts.** It lies inside the record and has the same three images. Each image of the hull contains
  the lifted corners, and the image is convex.
- **The endpoint step.** The end-of-L(v) hulls are not subsets of the original records. The step goes through the
  support function instead: the original lift t_v lies in L(v), so the endpoint hull has h(λ) ≤ the original h(λ).
  The certificate therefore transfers. This is valid; the text should say that it does not go by inclusion.
- **Pair images.**
  - A slice of a 0/1 polygon at a = 0 or 1 is a face of the polygon, so its ends lie in {0, 1}.
  - The 0/1 points of such a polygon are its corners, so the discrete images of the endpoint lifts agree across
    records.
- **Scope remark.** "0/1 polygon" means corners at the corners of the box I_a × I_b, after rescaling each quantity
  affinely.

### R3.3 Centre lemma — CONFIRMED

**Statement.** K ⊆ X × Y is compact convex, p_X K is symmetric about c_X and p_Y K about c_Y. Then (c_X, c_Y) ∈ K.
- (b): if every record's quantities split into two blocks with symmetric images, the centres form a joint point.

**Check.** ⟦HAND⟧
- K′ = 2c − K has the same images, so R2.1 gives z ∈ K ∩ K′. Then z ∈ K and 2c − z ∈ K, and convexity gives c.
- (b): the z-coordinate of a block centre is the centre of I_z, the projection of a symmetric set. I_z is the same in
  every record that reads z, by pairwise no-disturbance. So the centres agree.

**Smallest case.** K = hull{(0,0), (1,0), (0,1)}. The images are [0, 1] and [0, 1], and (½, ½) lies on the hypotenuse.
The lemma holds and is tight: the centre can sit on the boundary.

**Pasch.** R2.2b's records have only triangle pair images, as the note says. I checked record 1's three pair images and
record 4's (x14, x24) image.

### R3.4d Triangle-valued twists

**(i) Q_rot + Q_B on the design of R2.3b — CONFIRMED.** ⟦HAND⟧
- T = hull{A, B, C} has affinely independent vertices, so a point of Q_rot has a unique weight vector. The first part
  is (w_A, w_B, w_C) and the second (w_C, w_A, w_B). A fixed point forces equal weights: g.
- Q_B's six generators each have λ_B(u) + λ_B(v) ≥ 1, and λ_B is affine. So every fixed point has λ_B ≥ ½.
- Conversely, with λ_B(u) ≥ ½, (u, u) = λ_A[(A;B) + (B;A)] + λ_C[(C;B) + (B;C)] + (1 − 2λ_A − 2λ_C)(B;B). So
  Fix(Q_B) = {λ_B ≥ ½} exactly.
- All the projections are T, and the design is simple with β = 2.
- LP (`sr_triangle.py`):
  - Fix(Q_rot) = {g};
  - Q_rot ∩ Q_B on the diagonal is infeasible;
  - 0 mismatches for Fix(Q_B) = {λ_B ≥ ½} on 2,000 random points.

**(ii) "A Helly-type version with β = 3 … every two-loop part glues, the whole does not" — FALSE.**

*Counterexample.* ⟦HAND⟧ Q_A ∩ Q_B ∩ Q_C = ∅ as relations, without any diagonal condition.
- Every (u, v) ∈ Q_X has λ_X(u) + λ_X(v) ≥ 1.
- Summing over X = A, B, C gives Σ_X λ_X(u) + Σ_X λ_X(v) = 2 ≥ 3, which is impossible.
- So the theta design with the three arcs Q_A, Q_B, Q_C and no identity arc has no joint point:
  - vertices s, r, m_A, m_B, m_C;
  - the identity on each s–m_X, and Q_X on m_X–r;
  - β = 2.
- It is a two-loop part of the four-arc design, and it fails.
- LP: each pair of Q's meets off the diagonal, e.g. (A; B) ∈ Q_A ∩ Q_B; the triple is infeasible.

*Corrected statement.*
- The three arcs Q_A, Q_B, Q_C already form a minimal two-loop twist. Every two of the relations meet, and dropping any
  one record glues.
- The four-arc design (identity, Q_A, Q_B, Q_C) has no joint point. That part is true. It is not a minimal β = 3
  failure, since one of its β = 2 parts already fails.
- The three-arc twist is simpler and more symmetric than Q_rot + Q_B: it is S₃-invariant and needs no rotation.

*Why it slipped.* K21b's defeat conditions tested the Fix sets and the four-arc triple, never the minimality clause.
Nothing downstream that I found rests on that clause: R3.9, R3.10 and R3.12 cite only the Q_rot + Q_B twist.

### R3.2b Composition lemma — CONFIRMED

**Statement.** If R ⊆ I × J and S ⊆ J × K are spanning continua (each meets all four sides), then S∘R contains a
spanning continuum in I × K.

**Check.** ⟦HAND⟧
- **Sign conditions.** b(s) ∈ J, g(0) = min J and g(1) = max J, so F ≥ 0 at σ = 0 and F ≤ 0 at σ = 1. Correct.
- **The separation lemma** is true as stated. If no component of Z = {F = 0} joins the left and right sides, a path
  from the bottom to the top avoids Z. Along it F goes from > 0 to < 0, which contradicts the intermediate value
  theorem. That step uses the standard planar fact, owned.
- **Full path against end-to-end sub-path.**
  - W ⊆ [0, 1]² is a continuum meeting s = 0 and s = 1, so its s-projection is [0, 1].
  - On W, b(s) = g(σ) = y, with α(s) = (a(s), y) ∈ R and β(σ) = (y, h(σ)) ∈ S. So (a(s), h(σ)) ∈ S∘R.
  - The image's x-values cover a([0, 1]) = I.
- **Two crossing continua.** One joins left to right, the other top to bottom, so they meet and their union is
  connected. That is standard, owned.
- **Hausdorff limit.**
  - Limits of continua are continua.
  - For a limit point (x, z), the intermediate y_n have a convergent subsequence. Closedness of R and S then gives
    (x, z) ∈ S∘R.
  - The side contacts pass to the limit.

**Breaking attempt.** A C-shaped R, and S the identity: the composite is R, which is spanning. K19's 82,322 cases are
consistent with the lemma. The proof explains them.

### R3.5a Bipyramid reduction lemma — CONFIRMED

**Statement.** If p_ac S_T = P_ac, a joint point exists. Likewise for any equator edge, and for S_B.

**Check.** ⟦HAND⟧ The hypothesis gives p_X T1 = P_ac. The step that needs no-disturbance is the one from (a, b) ∈ p_ab S_T
to some e:
- p_ab S_T ⊆ p_ab K_abd = P_ab = p_ab K_abe, by no-disturbance across the equator edge ab.
- p_X T2 ⊆ p_ac K_cae = P_ac.
- p_Y T2 = P_be, lifting through K_bce and then K_cae via P_ce.
- p_Y T1 ⊆ P_be.
- So the nested form of R2.1 applies.

S_T is compact convex, a projection of the top joint set, and nonempty by "each apex value extends". That claim is also
checked: the slices of abd and cad at d both have a-image {a : (a, d) ∈ P_ad}.

**Averaging cone.** d = (a + b)/2 etc. gives full equator squares and apex images {(a, d) : d − a/2 ∈ [0, ½]}, equal
across faces. S_T is the diagonal. Checked.

### R3.2d Disc record and the theorem table — GAP (minor)

**Disc record.** The conclusion is true. The step "B(x, ½) meets the unit circle in at most one arc, so it does not
separate D" is asserted, not shown. One contact arc alone does not prevent an open set from separating D.

*Fix.* ⟦HAND⟧
- From p ∈ D ∖ B(x, ½), move along the ray from x through p to the unit circle. The distance to x increases, and the
  ray stays in D by convexity.
- So every point of the slice joins, inside the slice, the set S¹ ∖ B(x, ½).
- That set is one closed arc (radius ½ < 1, and two circles meet in at most two points). So the slice is
  path-connected.
- The rest holds:
  - the projection R → D is closed (R is compact);
  - it is onto, since x has the partner −x/|x|, or any boundary point when x = 0;
  - its fibres are connected;
  - so R is connected.

**The cited theorems, from memory; no source was opened in this read.**
- *Kakutani 1941.* Hypotheses: a nonempty compact convex set in ℝ^d; a map with closed graph and nonempty convex
  values. C = composite of compact convex relations has a compact convex graph (a projection of a convex set), and
  nonempty values under no-disturbance. Consistent with my recollection.
- *Eilenberg–Montgomery 1946.* An upper semicontinuous map with compact acyclic values on a compact acyclic ANR (so on
  a compact AR) has a fixed point. Consistent with my recollection.
- *Górniewicz (admissible maps; compositions of Vietoris maps).* A Lefschetz theorem for admissible maps of compact
  ANRs, so composites of acyclic-valued usc maps on a compact AR have a fixed point. Consistent with my recollection;
  the exact hypotheses are not confirmed here. The table also needs every intermediate X_i to be a compact AR, which
  the row's "quantities" column supplies.
- *Lefschetz on S¹.* L(f) = 1 − deg f.
  - An orientation-reversing homeomorphism has deg −1 and L = 2, so it has a fixed point.
  - Poincaré: an orientation-preserving homeomorphism has a fixed point iff its rotation number is 0 mod 1.
  - Consistent with my recollection.
- *Permutations.* The Lefschetz number of a permutation of a finite discrete set is its number of fixed points.
  Correct.
- *Abramsky–Brandenburger* (cited in C2.4): possibilistic and strong contextuality as the failure of local sections to
  extend, or of any global section to exist. The use matches.
- *Vorob'ev 1962* (cited in R2.6): pairwise-consistent marginals always have a joint iff the complex is regular
  (acyclic). The tetrahedron boundary is not, so laws can fail there. The use matches.
- *Poincaré–Miranda* and the *Hex lemma*: standard; the uses match.

### K17 — CONFIRMED

**Encoding, read line by line.**
- s_{k,j} ∈ {0, 1}.
- m_{k,sh,g} is continuous with m ≥ s_{k,j} for every j over g and m ≤ Σ s_{k,j}, so m is the indicator of g ∈ the
  image.
- m_k = m_l on every shared tuple: equal point images, including the single-quantity overlaps on the bipyramid. Those
  are implied anyway by the chain of pair overlaps.
- λ ∈ [−1, 1]³ with per-quantity sum 0. The scaling is harmless, since the problem is homogeneous.
- The big-M row reads h ≥ λ·p/q − M(1 − s). The term λ·p/q lies in [−3, 3] and h ≥ −3, so M ≥ 6 suffices; M = 7 and
  M = 6 were used.
- The optimum is min over (S, λ) of Σ h_{hull S_k}(λ_k). It is negative iff some family has no hull joint point, by
  the duality under R2.0a.

**The q = 1 scope.** Every point of {0,1}² is an extreme point of the square, so two subsets have equal hulls iff they
are equal. Equal point images and equal hull images therefore coincide. Correct.

**Widening through R2.0a.** Valid via h(λ), as above. For the bipyramid, L(v) has the same form, {d : (a, d) ∈ P_ad,
(b, d) ∈ P_bd}.

**Reruns** of the original script, q = 1:

| design | optimum | time |
|---|---|---|
| tetrahedron | −8e−14 | 0.4 s |
| Pasch | −2, with the same family and certificate as the note | 2.1 s |
| bipyramid | −1.7e−12 | 6.3 s |

**Encoding against known cases.** `sr_k17_fixed.py` patches only the bounds of the s-variables in the original source.
- Tetrahedron case 1: K17 gives 0; the independent LP finds a joint point.
- R2.2b's Pasch family: K17 gives −2; the independent LP finds none.
- 7,255 random 0/1 families with no-disturbance (propagation generator, 40 s):

  | design | families | K17 and the independent LP |
  |---|---|---|
  | tetrahedron | 2,314 | all 0 and joint |
  | Pasch | 3,585 | 3,582 at 0 and joint; 3 negative and not joint |
  | bipyramid | 1,356 | all 0 and joint |

  0 disagreements.

**Remark.** At q = 1 the evidence for H3 is a solver's optimality proof over 48 binaries. I did not re-derive it by an
independent exhaustive route. It is too large for one minute: 255⁶ families before symmetry.

### R3.4a Relational criterion and K20 — CONFIRMED

**Functional records.** x_r fixes the tree through the bijections, and loop j closes iff H_j(x_r) = x_r. Checked.

**Relations.** Common fixed points of the based holonomies are necessary. K20 shows they are not sufficient. ⟦HAND⟧
- With u = x_s − ½:
  - V ∩ circle: 5u² = 2|u|, so x_s ∈ {½, 1/10, 9/10} with x_r ∈ {0, 4/5, 4/5};
  - Λ ∩ circle: the same x_s, with x_r ∈ {1, 1/5, 1/5};
  - V ∩ Λ: |2x_s − 1| = ½, the points (¼, ½) and (¾, ½), at distance ¼ from the centre, not ½.
- So the arcs have common based fixed points and no common point. All three are spanning continua.

**R3.4b's reading of R2.3b.** The arc through C composes to the diagonal, and the arc through D to b = 1 − a². Checked.

### R3.6 Navara–Pták as "class too small" — CONFIRMED, with remark

Checked against `Resolvent_Framework/notes/open_questions/cyclic_marginal/pointless_coherence.tex` §1:
- six sandwiches, four one-filling questions, each sandwich yes on exactly two;
- D = four unshared bits, so Ω_D = {0,1}⁴ ∋ (no, no, no, no), and the six-world class misses it: class too small.
- Two "no"s are met by the sandwich made of the other two fillings. Three are not.

**Remark.** C2.5 lists "Helly failure" as a sub-case of *records conflict* (Ω_B = ∅). R3.6 uses "a Helly failure inside
a fixed Θ" for a class-too-small case. Both are right, but they speak of different nerves: the nerve in Θ against the
kind relative to D. A reader may take the two as contradicting each other; one clause would fix it.

**Certificate.** The K17 certificate weights in R3.6 are as printed by the rerun and sum to 0 at each quantity.

## Also checked in passing (not on the lists)

- R3.9, ℤ/3 face sums. Top minus bottom sums = 3d − 3e ≡ 0 on the bipyramid; the four tetrahedron sums total
  3(a + b + c + d) ≡ 0. Correct.
- R3.2c, the second proof of R2.3a. The sign change of x′ − x on a spanning continuum is correct.
