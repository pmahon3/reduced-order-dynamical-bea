reviewed: false

# Reads A: primary sources for the gluing lemmas of SEAM_C (2026-12-05)

Follows `SCOUT_A_GLUING_SETS_2026-12-05.md`. Lemmas as in `seams/SEAM_C_2026-12-03.md`, corrected by
`seams/SEAM_C_SECOND_READ_2026-12-03.md`. Each PDF was fetched with curl (default client), converted with pdftotext and
searched inside. Tags: [READ] read in the text; [GREP] located by search and read only around the hit; [NOT READ] not
opened in this pass, so its claim is the scout's or recall. ⟦HAND⟧ marks checks I did by hand. A second reader has not
checked them.

## 0. Dictionary (needed for item 4)

- A SEAM record on an edge is a binary constraint. A quantity is a variable.
- No-disturbance means every record projects onto the common image of each of its quantities. In CSP terms that is
  **arc consistency** with each domain equal to the common image.
- **Path consistency** (van Beek–Dechter 1995, Def. 3; Deville et al. 1999, Def. 4) is strictly stronger. Complete the
  network with universal relations. Then every pair allowed on (i, j) must extend to every third variable k.
- **Globally consistent** in the CSP papers means strongly n-consistent: *every* consistent partial assignment extends
  (vBD Def. 4; DBVH Def. 6 "decomposable"). A SEAM "joint point exists" is only satisfiability. The CSP conclusions are
  stronger and need stronger hypotheses.

## 1. Sources read

| # | Source | Depth | Outcome sets | Anything on compact, convex or connected supports? |
|---|---|---|---|---|
| 1 | Abramsky, Barbosa, Kishida, Lal, Mansfield, "Contextuality, cohomology and paradox", arXiv:1502.03097v2 | [READ] in full | X a finite set of variables (§3: "the discrete space on a finite set X"). The outcome set O is not required to be finite. In §4.2 the outcomes are an arbitrary commutative ring R, so R = ℝ is formally allowed. No topology on O anywhere. | None. The only obstructions are linear: Def. 6 (AvN_R), Prop. 7 (AvN ⇒ strong contextuality), Prop. 9 (for a field R, AvN ⟺ SC(Aff S), the affine closure in each context), Thm. 21 (AvN_R ⇒ SC(Aff S) ⇒ CSC_R ⇒ CSC_Z ⇒ SC). Cohomology uses F_R, formal combinations of finite support. Their (E2) "flasque beneath the cover" is our no-disturbance. |
| 2 | Santos, Amaral, "On possibilistic conditions to contextuality and nonlocality", arXiv:2011.04111v2 | [READ] §§I–III; [GREP] the Thm 2–3 proofs, §IV.B (Thm 4) and §V | Def. II.1: "X and O are finite sets". Thm 4 has ℓ outcomes, O = {0, …, ℓ−1}. | None. The results are Hardy-type complete paradox sets for n-cycles (Thms 2–4). |
| 3 | Kharoof, Ipek, Okay, "Extremal simplicial distributions on cycle scenarios with arbitrary outcomes", arXiv:2406.19961v2 | [READ] §1, §2 setup, §4 (Def. 4.1, Thm 4.4, Def. 4.6, Cor. 4.7); [GREP] the rest | "Arbitrary outcomes" means Z_d for any finite d. D(U) has finite support, and the polytope needs Y "finitely many simplices in each dimension" (§2). Cor. 4.7 allows a different finite set m_x at each vertex, embedded in Z_m with m = max m_x. | No continuous fibres. "Convex" appears only as convexity of the polytope map i_*. Def. 4.1: a k-order cycle distribution has bijective supports whose holonomy round the cycle is a k-cycle on k values ⟦HAND reading of Def. 4.1⟧. Thm 4.4: these, for k ≥ 2, are exactly the contextual vertices. |
| 4a | Deville, Barette, Van Hentenryck, "Constraint satisfaction over connected row-convex constraints", AIJ 109 (1999) 243–271 (journal PDF hosted at cse.unl.edu) | [READ] §§1–4, §6.5, §8; [GREP] §§5–7 (algorithms, experiments) | Def. 1: "a finite domain D_i" with a total order. | Thm 15 (intersection), Thm 16 (composition) and Thm 17 (transposition) say CRC is closed under each. Thm 18: path consistency on CRC gives a minimal, decomposable network. Arc consistency alone is never claimed to suffice. §3 relays Sam-Haroud–Faltings as "when constraints are convex and binary, path consistency is sufficient to ensure decomposability", extended to n-ary via (3,2)-relational consistency. |
| 4b | van Beek, Dechter, "On the minimality and global consistency of row-convex constraint networks", JACM 42 (1995) (author PDF, cs.uwaterloo.ca) | [READ] §§1–3, Examples 2–3, §5 (Defs 7–11, Thms 4–6, Examples 6–11) | Finite domains with an imposed order. Example 3: "finite subsets of the integers". | Lemma 1: pairwise-meeting row-convex vectors share an entry, "a discrete version" of 1-D Helly. Thm 1: path consistency plus row convexity gives minimal and globally consistent. Thm 5: relational path consistency plus row convexity gives global consistency. §2.1, verbatim: "In general, arc consistency is not sufficient to test the satisfiability of networks with only functional and monotone constraints … color a complete graph of three vertices with two colors. The relations are functional and arc consistent but the network is unsatisfiable." |
| 4c | Zhang, Yap, "Set intersection and consistency in constraint networks", JAIR 27 (2006), arXiv:1110.2203 | [GREP] abstract, §1, §8 | Finite (§1). | §8: Sam-Haroud–Faltings "can be lifted from Helly's theorem … on the intersection of convex sets in Euclidean spaces". |
| 5a | Kulpa, "Poincaré and domain invariance theorem", Acta Univ. Carolinae Math. Phys. 39 (1998) 127–136 (DML-CZ) | [READ] statements and the Poincaré–Miranda proof; [GREP] the lemma proof | — | It states Poincaré–Miranda (p. 128) with a combinatorial proof, and a Poincaré–Bolzano variant (p. 135). Nothing on continua spanning a rectangle, on crossing or on composition. This is not the 1997 Monthly survey. |
| 5b | Maehara, "The Jordan curve theorem via the Brouwer fixed point theorem", AMM 91 (1984) 641–643 | [READ] in full | — | Lemma 2: in a closed rectangle, a path from the left side to the right side meets a path from the bottom side to the top side. Paths only, not continua. No composition. |
| 5c | Pireddu, PhD thesis (Udine 2009, with Zanolin), arXiv:0910.3832 | [READ] §1.1.1 (Def. 1.1.1, Lemma 1.1.7) and §1.1.2 (Lemmas 1.1.13–1.1.17); rest not read | — | Lemma 1.1.15: if f is continuous on [a,b]×[c,d], f ≤ 0 on the bottom and f ≥ 0 on the top, then the zero set holds a continuum S with π₁(S) = [a,b]. Credited to the Leray–Schauder continuation principle. Lemma 1.1.16: ε-approximating paths. Lemma 1.1.17 ("Crossing Lemma"): a compact set that cuts every left–right path holds a top–bottom continuum (via Whyburn's lemma). Lemma 1.1.7: "stretching along the paths" composes. It is stated for single-valued maps ψ on generalized rectangles, and its proof is a direct path chase. |
| — | Atserias–Kolaitis 2020, arXiv:2009.09488 (scout item 7) | [GREP] §2.1 | "In this paper all sets of attributes and all relations are finite"; K-relations are finitely supported. | None. |

| 6 | Sam-Haroud, Faltings, "Consistency techniques for continuous constraints", Constraints 1 (1996) 85–118 (shelf copy `notes/literature/pdf/sam_haroud_faltings_1996.pdf`) | [READ] abstract, §1, §2 in full (related work, including Faltings 1994, Lhomme 1993 and Benhamou et al.), §5 in full (5.1–5.4, Thms 1–9, Figs 7–11; p. 103 also viewed as a page image), §6.1; [GREP] §§3–4 (2^k-tree representation, AC-3/PC-2 on trees) and §6.2 onward | Real scalar variables. A relation is a region in ℝ^k. | See §3f. No result assumes arc consistency alone. No cycle counterexample for convex constraints. |

Not obtained: Sam-Haroud's EPFL thesis no. 1423 (1995), which holds the full proofs of SH-F Thms 7–9, and the CP96
paper. Both are open access, but Infoscience served a CAPTCHA, which I did not solve.

## 2. Three things called "crossing lemma"

Each is a different statement, and the scout's table runs them together.
- **SEAM R2.1:** compact convex K1, K2 with nested projections meet. Not in any source read.
- **Spanning continua cross:** a left–right continuum meets a top–bottom continuum in a rectangle. Maehara Lemma 2
  gives it for paths. For continua it follows from Pireddu Lemma 1.1.16 plus a limit, as SEAM R2.3a does. Method
  owned. Not stated for continua in what I read.
- **Pireddu Lemma 1.1.17:** a cutting set contains a continuum. Owned, but SEAM does not use it.
- SEAM R3.2b's "separation lemma" is **Pireddu Lemma 1.1.15**, exactly. Owned, with locator.

## 3. Item 4 in detail: how the CSP theorems and the SEAM lemmas relate

**(a) The one-loop interval lemma is not a corollary. Its discrete version is false, and van Beek–Dechter print the
counterexample.** ⟦HAND⟧
- The case: records b = 1 − a, c = 1 − b, a = 1 − c round a triangle (SEAM R3.1, "Interval").
- Restrict the values to {0, 1}. Each record becomes ≠, so the network is the two-colouring of K₃. That is vBD §2.1's
  example: functional, arc consistent, unsatisfiable. It is also ABKLM's Liar cycle (§2.1, equations x₁ = x₂, …,
  xₙ = ¬x₁).
- It lies inside the CRC class. The matrix of ≠ on {0,1} has rows with images [1,1] and [0,0]. DBVH Def. 10 asks
  b′ ≥ pred(a) and a′ ≤ succ(b): 0 ≥ pred(1) = 0 holds, and a′ = 0 ≤ b = 1 holds. Both reduced forms are row convex,
  so the matrix is CRC (Def. 11), by my hand check. vBD Example 2 states that every 2×2 relation is row convex and that
  the class is closed under the path-consistency operations; DBVH §3 lists two-element domains among van Beek–Dechter's
  classes.
- On [0, 1] the same records glue at ½. That point lies between the grid values. The discrete theory cannot see it,
  and the continuum is what supplies it.
- So R2.3a / R3.2c is neither implied nor contradicted by the CSP theorems. Its hypothesis (arc consistency only) is
  one under which the discrete classes provably fail.

**(b) The two-loop curve twist R2.3b falls outside the CSP hypothesis.** ⟦HAND⟧
- Complete the network: R_AC = {c = 1 − a}, the transpose of record CA.
- Take the triple (A, C, B) and a pair (a, 1 − a) allowed on AB. It needs c with c = 1 − a and b = 1 − c, so
  b = a. That forces a = ½.
- So the network is not path consistent. Even the single interval triangle is not path consistent: path consistency
  would prune it to the point ½.
- No-disturbance is arc consistency and nothing more. Every SEAM twist sits in the gap between arc and path
  consistency, where the CSP theorems are silent.

**(c) The convex three-arc twist (R3.4d as corrected) falls outside the CSP hypothesis too. It is consistent with
their theory.** ⟦HAND⟧
- The case: s, r ∈ T (a triangle in ℝ²). Three arcs s–m_X–r, each with an identity record on s–m_X and Q_X on m_X–r,
  for X = A, B, C.
- *Vector variables.* Complete with the universal relation U on s–r. Take the triple (s, m_A, r): a pair (s, r) ∈ U
  extends iff (s, r) ∈ Q_A. But (B; C) ∉ Q_A, since λ_A(B) + λ_A(C) = 0 < 1. So the network is not path consistent.
  Path consistency would replace U by Q_A ∩ Q_B ∩ Q_C = ∅ and detect the failure.
- *Scalar recoding* (s₁, s₂, r₁, r₂, …). Each record becomes a 4-ary convex relation. Each one-variable fibre of a
  convex set is an interval, the continuous analogue of row convexity (vBD Def. 10). The network has no solution.
  So any theorem of the form "relational path consistency (or SH-F (3,2)-relational consistency) plus convexity
  gives global consistency" forces that consistency to fail here.
- Not checked: the explicit failing pair of relations under vBD Def. 11, and the exact SH-F notion (unread).
- *Helly reading.* Q_A, Q_B, Q_C are convex sets in ℝ⁴. They meet pairwise ((A; B) ∈ Q_A ∩ Q_B) and have no common
  point. Helly's number in ℝ⁴ is 5, so this is allowed. Zhang–Yap §8 say SH-F's theorem is Helly lifted.
- What the twist adds to Helly sharpness: every Q_X has *both projections equal to T* (no-disturbance). With scalar
  quantities, or centrally symmetric ranges, that extra condition makes a twist impossible on any graph (centre
  lemma, R3.3b).
- So the twist is **not a counterexample they give** and **not excluded by their theorem**.

**(d) Positive direction.** The CSP theorems give more than SEAM claims (every partial assignment extends) from more
than SEAM assumes (path consistency). SEAM gives less (one joint point) from less (arc consistency). Neither family
implies the other.

**(e) The ring check on ABKLM.** ⟦HAND⟧
- The clock-offset loop (R3.1 "Line": t₂ = t₁ + d₁₂, …, closure sum ≠ 0) is an AvN_ℝ model in ABKLM's sense, with
  O = R = ℝ.
  - Each S(C) is an affine line with full projections, so (E1) and (E2) hold.
  - Its ℝ-linear theory is inconsistent. By Prop. 7 it is strongly contextual.
  - So that twist is owned in kind by Def. 6 and Prop. 7, read with R = ℝ.
- The convex and curve twists are not AvN. The affine hulls of Q_A, Q_B, Q_C are 4-dimensional, and the DB parabola
  of R2.3b spans ℝ², so Aff S glues. The first link of Thm 21 does not fire, and ABKLM say nothing more.
- Circle rotations need the group ℝ/2πℤ, which is not a ring with unit. ABKLM §4.2 does not cover them as written.

**(f) Sam-Haroud–Faltings 1996, read.**

*What they prove, and under which hypotheses.*
- **Binary.** Thm 2, p. 102: "A binary constraint network which is convex and path-consistent is minimal and
  decomposable."
  - Variables are real scalars. "Convex" means each relation's region in ℝ² is convex.
  - The proof (p. 102) uses only Helly in dimension 1. Each relation cuts the next variable to an interval, and path
    consistency makes those intervals meet pairwise.
  - It is credited to Dechter–Meiri–Pearl 1990 and van Beek 1992, not claimed as new.
  - Cor. 1: path consistency computes the minimal, decomposable network of any convex binary CCSP. Convexity survives
    composition, intersection and projection.
- **Axis-convex.** Thm 4, p. 105: path consistency plus *directional axis-convexity* allows backtrack-free
  instantiation.
  - Axis-convex (Def. p. 103, Lemma 2) means every slice parallel to the axis is an interval. It is the continuous
    analogue of row convexity, and weaker than convexity.
  - Their remark on p. 105: a function graph x₁ = f(x₂) is (x₁)-convex.
- **Ternary, 5-consistency.** Thm 5, p. 106: an axis-convex ternary network that is strongly 5-consistent is minimal
  and decomposable.
- **Ternary, (3,2)-relational consistency.** Thm 7, p. 108: for any *convex ternary* network, (3,2)-relational
  consistency either produces an empty label or yields an equivalent globally consistent labelling, in O(n⁵).
  - Definition, pp. 107–108: three relations R(x₁,u,v), R(x₂,u,v), R(x₃,u,v) are (3,2)-relationally consistent if
    *every* consistent instantiation of x₁, x₂, x₃ extends to (u, v) satisfying all three.
  - The proof is only sketched (a dual network whose variables are pairs, Helly in ℝ²). The full proof is in
    Sam-Haroud 1995 (thesis, unread).
- **Generalisations.** Thm 8: directional (x_j, x_k)-convexity. Thm 9: r-ary networks that are
  (x₁…x_{r−1})-convex and (r, r−1)-relationally consistent are globally consistent. No proof in the paper; it cites
  the thesis.
- "Globally consistent" is strong n-consistency: every partial consistent assignment extends (p. 91).
- **Fig. 8, p. 103** (viewed as an image): three simply connected C-shaped binary relations (x_i, x₄), i = 1, 2, 3.
  - The network is path consistent, but the assignment x_i = v_i leaves x₄ an empty intersection, because the middle
    slice is not an interval.
  - The text says "the problem has no solution". ⟦HAND⟧ As drawn, the only constraints are the star x₁–x₄, x₂–x₄,
    x₃–x₄ plus universal relations. Choosing x₄ first and extending gives a solution, so the figure shows a failure of
    *global consistency* (this partial assignment does not extend). It does not show unsatisfiability.
  - The star is acyclic, so the figure does not bear on SEAM R2.3a or R2.3c.

*Do these theorems imply SEAM lemmas?* ⟦HAND⟧
- **One-loop interval lemma (R2.3a): no.**
  - Its records are compact and connected, neither convex nor axis-convex in general (a C-shape as in Fig. 8 is
    allowed). Its agreement is arc consistency, not path consistency.
  - Even for convex scalar records on one loop, Thm 2 needs path consistency, and the interval triangle is not path
    consistent (§3b).
  - The paper has no statement under arc consistency alone.
- **Centre lemma (R3.3): no.** There is no arc-consistency result and nothing on symmetric images or midpoints.
  - Its scalar special case is the following. A convex binary scalar network that is arc consistent, with compact
    domains, is satisfiable with all variables at domain midpoints.
  - That case is not stated in SH-F, and does not follow from Thm 2, since path consistency is not given.
- **Tetrahedron (R2.2a): no.**
  - In scalar form it is a convex ternary network. Thm 7 would give global consistency only if the network were
    (3,2)-relationally consistent, and no-disturbance does not give that.
  - How I applied the definition. It is stated for three relations sharing (u, v). In the tetrahedron only two
    relations share a pair: ABC and ABD share (a, b). I took the two-relation case (x₁ = c, x₂ = d), which is what the
    proof sketch of Thm 7 needs: every pair label must extend. It then asks that every consistent (c, d) extend to
    some (a, b) lying in both relations.
  - In Case 1 of R2.1 (hull{100, 010, 001} on each face), take (c, d) = (1, 0).
    - It is a consistent instantiation even if pair images are counted: (a, c, d) = (0, 1, 0) ∈ K_ACD, so
      (1, 0) ∈ P_cd.
    - Extending it needs a + b + 1 = 1 and a + b + 0 = 1 at once. So the family is not (3,2)-relationally consistent,
      yet it glues at 1/3.
  - Thm 7 then says only "the algorithm empties a label or the result is globally consistent". Whether
    no-disturbance can lead to an empty label is exactly R2.2a's content, and Thm 7 is silent on it.
  - With vector quantities the tetrahedron is outside the paper's scalar setting altogether.

*Does SH-F give, or rule out, an arc-consistent but inconsistent convex network on a cycle (our three-arc twist)?*
- **They give none.** Their only negative example (Fig. 8) is non-convex and path consistent, and it is satisfiable.
- **They do not rule ours out.**
  - In their binary scalar setting Thm 2 rules out *path-consistent* convex networks with no solution. A nonempty
    path-consistent convex network is decomposable, hence has a solution.
  - It says nothing about arc-consistent ones. For scalar quantities SEAM's centre lemma closes that case: none
    exists, on any graph. That is consistent with SH-F and not stated there.
  - Our twist needs 2-D quantities (values in the triangle T).
- **Exactly how it relates to their consistency notions.** ⟦HAND⟧
  - *As a binary network over vector variables* (s, m_A, m_B, m_C, r ∈ T), every record has full projections, so it
    is arc consistent. It is **not path consistent.**
    - Add the universal relation on s–r. The triple (s, m_A, r) needs every (s, r) to lie in Q_A.
    - (B; C) ∉ Q_A, since λ_A(B) + λ_A(C) = 0 < 1.
    - Path consistency (PC-2 as in SH-F §4) would cut s–r to Q_A ∩ Q_B ∩ Q_C = ∅.
    - Vector variables are outside Thm 2's scalar hypothesis, but the conclusion holds either way.
  - *In their scalar coordinates* (s₁, s₂, …, r₁, r₂), each identity record splits into two binary equalities and each
    Q_X is a convex 4-ary relation. Binary path consistency does not apply. The relevant notion is (4,3)-relational
    consistency (Thm 9).
    - Convex relations are (x₁, x₂, x₃)-convex, and the network has no solution.
    - Read literally, (4,3)-relational consistency concerns relations sharing three variables. Here no two relations
      share more than two, so the literal condition is vacuous. The definition adds "with respect to all subsets of
      shared variables", so I read it as also covering pairs that share fewer variables.
    - Explicit witness under that reading, and under vBD Def. 11 (relational path consistency relative to r₁):
      - Q_A and Q_B share (r₁, r₂). Take m_A = C, m_B = A, r₂ = 0; no constraint lies inside this set except
        membership of T, which holds.
      - (m_A, r) ∈ Q_A forces λ_A(r) ≥ 1 − λ_A(C) = 1, so r = A = (0, 0).
      - (m_B, r) ∈ Q_B forces λ_B(r) ≥ 1, so r = B = (1, 0).
      - No r₁ satisfies both. So the network is not relationally path consistent.
    - The appeal to the contrapositive of Thm 9 is **conditional and unverified**: its proof is only in the thesis,
      and the scope of "all subsets" is my reading.
  - So the twist is **consistent with SH-F's theory.** It lies strictly between arc consistency and the consistency
    level their theorems need.

## 4. Verdict per lemma

| Lemma | Verdict | Locator or reason |
|---|---|---|
| **L1.** Scalar interval-valued records (compact, connected, no-disturbance) glue on one loop (R2.3a, second proof R3.2c) | **NOT FOUND** in sources 1–6, at the depths given in §1. The tools are owned. | Owned tools: Poincaré–Miranda (Kulpa 1998 p. 128); paths cross (Maehara 1984, Lemma 2); zero-set continuum (Pireddu Lemma 1.1.15); ε-paths (Pireddu Lemma 1.1.16). The discrete version is false and printed: vBD 1995 §2.1 (K₃ two-colouring), ABKLM §2.1 (Liar cycle), inside CRC (DBVH Defs 10–11). |
| L1′. Composition lemma: composites of spanning continua contain a spanning continuum (R3.2b) | **NOT FOUND** as a statement about relations. | Map analogue: Pireddu Lemma 1.1.7. It is for single-valued maps, where composition is a path chase; it does not reach relations. Discrete analogue of closure under composition: DBVH Thm 16 (CRC composes), a different class (row convex), not spanning continua. Separation step owned (Pireddu 1.1.15). |
| L1″. Cycle rank ≤ 1 iff connected pair records always glue (R2.3c) | **NOT FOUND.** | Discrete threshold, read in vBD §2.1 citing Freuder: a tree plus arc consistency suffices, and a single cycle can fail. The continuum moves the threshold from a tree to one cycle. |
| **L2.** A compact disc-shaped (connected, not acyclic-valued) record need not glue (R3.1 disc, R3.2d) | **NOT FOUND** as an example in the sources read. The principle is attributed to Eilenberg–Montgomery 1946 (acyclic values) [NOT READ in this pass; scout snippet]. | None of sources 1–5 treats non-discrete values. |
| **L3.** Centre lemma: compact convex K with centrally symmetric projections contains the pair of centres; on any design the centres glue (R3.3a,b) | **NOT FOUND**, with SH-F 1996 read (§1 row 6 gives the depth). | The scalar special case (arc-consistent compact convex binary constraints on intervals admit the midpoint solution; SEAM round 1 §8) is not in SH-F (§3f). Every CSP result read is a path-consistency result. Remaining owner risk: Faltings 1994 (arc consistency for continuous variables). |
| **L4.** Convex lopsided records twist on two loops: three arcs Q_A, Q_B, Q_C on T, both projections T, pairwise meeting, no common point (R3.4d corrected) | **NOT FOUND** as a construction. "Pairwise agreement does not suffice for convex sets" is a **CONSEQUENCE OF** Helly's theorem being sharp (standard; not re-read). | The specific content (full projections plus asymmetric 2-D range; impossible for scalar or symmetric ranges) is not in any source read. Relation to the CSP theorems: outside their hypothesis, so neither given nor excluded. Verified: it is arc consistent and not path consistent over vector variables, with witness (B; C) ∉ Q_A (§3c, §3f). In scalar coordinates it fails relational path consistency, with an explicit witness (§3f). Placing it under SH-F Thm 9 is conditional and unverified. SH-F give no convex arc-consistent counterexample. |
| **L5.** Rotation-number reading: a loop of circle-valued bijective records glues iff the holonomy has a fixed point; for orientation-preserving homeomorphisms, iff its rotation number is 0 | **CONSEQUENCE OF** Poincaré's rotation-number theorem [NOT READ in this pass; recall], in one line: joint points are fixed points of the holonomy (R3.2a, definitional). Stated as a gluing criterion: **NOT FOUND.** | Finite counterpart owned and read: KIO Def. 4.1 and Thm 4.4 (contextual vertices of the n-cycle are exactly bijective supports whose holonomy is a k-cycle, k ≥ 2); ABKLM §2.1 (Liar cycle = holonomy ¬). The ℝ-translation twist is owned in kind as AvN_ℝ (ABKLM Def. 6, Prop. 7; §3e). |

## 5. Overall verdict

- **Owned:** the frame, and the finite twists.
  - Possibilistic gluing with no-disturbance as flasqueness: ABKLM §3; Abramsky–Brandenburger 2011 per the scout.
  - Every obstruction result I read is finite, or linear over a ring.
  - The discrete one-loop twist: vBD §2.1, ABKLM §2.1.
  - The finite holonomy classification: KIO Thm 4.4.
  - The linear translation twist over ℝ: ABKLM Prop. 7.
  - The planar topological tools: Kulpa, Maehara, Pireddu.
  - The CSP local-to-global theorems for convex or row-convex constraints: path consistency gives global consistency
    (vBD Thm 1; DBVH Thm 18; SH-F Thm 2, convex binary scalar). SH-F Thms 7 and 9 extend this to n-ary convex
    constraints through (3,2)- or (r, r−1)-relational consistency.
  - Tetrahedron R2.2a: not implied by SH-F Thm 7, since no-disturbance does not give (3,2)-relational consistency
    (§3f).
- **Plausibly new, stated precisely.** With arc consistency only (no-disturbance), no path consistency, compact
  continuous values, and the conclusion "a joint point exists":
  1. a loop of compact connected records on compact intervals always glues, while the finite-domain version fails;
  2. connected pair records with interval values always glue iff every component has cycle rank ≤ 1;
  3. as relations, spanning continua compose to contain a spanning continuum;
  4. compact convex records whose pair images are centrally symmetric glue at the centres, on any design;
  5. without symmetry, convex records with full projections onto a triangle twist on a theta graph (three arcs);
  6. disc-valued connected records need not glue even on one loop.

  Each is proved from owned tools: Poincaré–Miranda, the zero-set continuum lemma, separation, Kakutani. "New" here
  means not in the eleven sources read, Sam-Haroud–Faltings 1996 included. It does not mean absent from the
  literature. The live risk is what remains of the continuous-CSP line: Faltings 1994 (arc consistency is exactly our
  hypothesis), the Sam-Haroud thesis, Dechter–Meiri–Pearl.
- **Scope warning on items 3 and 6.** Item 3 sits near Pireddu Lemma 1.1.7 (maps). Item 6 sits near the
  acyclic-values literature. Both are likely folklore-grade even if no source states them.

## 6. Still needs the library

1. Done 2026-12-05: Sam-Haroud–Faltings 1996, read from the shelf copy (§3f).
2. Sam-Haroud's EPFL thesis no. 1423 (1995), which holds the full proofs of SH-F Thms 7–9, and the CP96 paper
   "Solving non-binary convex CSPs in continuous domains". Both are open access on Infoscience, which returned a
   CAPTCHA, so they need the user's browser.
3. Faltings, "Arc consistency for continuous variables", AIJ 65 (1994). It covers arc consistency on continuous
   domains, which is our hypothesis exactly. Highest risk for L1 and L3 after item 1.
4. Dechter, Meiri, Pearl, "Temporal constraint networks", AIJ 49 (1991). It is the continuous framework vBD Example 3
   cites; check whether its interval-domain STP results include an arc-consistency statement.
5. Kulpa, "The Poincaré–Miranda theorem", AMM 104 (1997), and Gale, "The game of Hex and the Brouwer fixed-point
   theorem", AMM 86 (1979) (JSTOR). Check whether either states "spanning continua cross" or a composition form.
6. Eilenberg–Montgomery 1946, and a Górniewicz text: confirm the acyclic-values role and look for a disc-type
   counterexample (L2).
7. Unsearched field, from the reviewer's recall (unverified): generalized inverse limits and Mahavier products of
   closed relations on [0, 1], a possible home for L1′ (composition of spanning continua as relations).
