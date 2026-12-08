reviewed: false

# Reads A: the Sam-Haroud thesis against the six gluing lemmas (2026-12-05)

Source: D. Sam-Haroud (Jamila Sam), *Constraint consistency techniques for continuous domains*, EPFL thesis no. 1423
(1995), 200 PDF pages. Shelf copy `notes/literature/pdf/sam_haroud_thesis_1995.pdf`. Supervisor B. Faltings; van Beek
on the jury. Follows `READS_A_GLUING_2026-12-05.md` (cited below as RAG). Lemma numbers follow the task: 1 one loop,
2 composition, 3 cycle rank ≤ 1, 4 centre lemma, 5 convex two-loop twist, 6 disc.

## 0. How it was read

- The text layer is unusable: Type-3 bitmap fonts with a custom encoding, so pdftotext prints noise. I rendered every
  page with pdftoppm (150 dpi) and ran macOS Vision OCR on all 200 pages. The OCR drops brackets and garbles formulas.
- Quotes checked against the page image: printed pp. 26, 32, 38, 64, 65, 72, 90, 95, 99, 100, 106, 107, 113. Quotes
  from pp. 30 and 35 are OCR text only, marked (OCR).
- Locators are printed page numbers. Printed page = PDF page − 22.
- Depth, all [READ] in OCR text: front matter and Ch. 1 (pp. 1–14); Ch. 2 (pp. 15–34; §§2.1–2.4 cover math
  programming and interval arithmetic, with no existence theorem relevant here); Ch. 3 (pp. 35–61); Ch. 4 (pp. 63–87;
  §4.4 is the k-consistency algorithm, with only the algorithmic Thm 4.3); Ch. 5 (pp. 89–142); Ch. 6 (pp. 143–158;
  worked examples, path consistency, (3,2)-relational consistency and 𝒯-AC-3 runs, no new statements); Ch. 7
  (pp. 159–165). Bibliography: entries [41], [44], [47] only.
- ⟦HAND⟧ marks my own checks. No second reader has checked them.

## 1. (a) Arc consistency in the thesis, and its account of Faltings 1994

**The thesis proves no result about what arc consistency gives on continuous networks.** Its only arc-consistency
theorem is algorithmic. Thm 4.1, p. 72: "𝒯-AC-3 computes an arc-consistent network representation of a CCSP, (V,C,D),
in O(W.e²) where W is the number of nodes in the 2^k-tree of maximal size and e, the cardinality of C." All its structural results assume path consistency or more (§3 below).

**What it relays from others about arc consistency** (each source unread here):
- p. 26, Freuder [47]: "it has been shown [47] that when the constraint network is a tree, arc-consistency also
  guarantees global consistency." Repeated p. 90: "solutions can be derived backtrack-free after enforcing
  arc-consistency (Freuder [47])."
- p. 90, Deville & Van Hentenryck [41]: "a condition sufficient for testing the satisfiability of a network is
  arc-consistency when the constraints are functional and monotone".
  - This is the thesis's only sentence of the form "arc consistency gives satisfiability". It is relayed, and [41] is a
    discrete-domain paper.
  - **Unresolved conflict.** As worded it clashes with van Beek–Dechter 1995 §2.1, quoted in RAG: "In general, arc
    consistency is not sufficient to test the satisfiability of networks with only functional and monotone constraints
    … The relations are functional and arc consistent but the network is unsatisfiable." [41] is unread. I do not
    settle which class each paper means.

**What the thesis says Faltings 1994 ([44], "Arc consistency for continuous variables", AIJ 65(2)) did.** Everything
it says, with locators:
- p. 30 (OCR): the most significant improvements of arc consistency in continuous domains are by Lhomme, Benhamou et
  al. and Faltings. Faltings "tackles the issue from a different perspective and analyzes the cause behind the bad
  performances of traditional arc-consistency techniques in continuous domains."
- p. 32, verbatim: "In [44], Faltings shows that some undesirable features of propagation algorithms with interval
  labels must be attributed to the inadequacy of the propagation rule and to a lack of precision in the solution space
  description. Faltings demonstrates that by using a network of total constraints along with a relaxation rule — based
  on the identification and classification of local extrema — sound and locally complete propagation becomes
  possible. Faltings arc-consistency algorithm is defined for binary constraints. Generalization to higher arity
  constraints has been implemented but requires more sophisticated mathematical preprocessing of constraints."
- p. 32, verbatim: "In the presence of cyclic constraints network, fixed-point iterations cannot guarantee
  convergence. … In [44], Faltings stresses the need for algorithms computing labels of higher degrees of consistency
  to avoid the problem of infinite iterations."
- p. 35 (OCR): [44] shows "the choice of a proper representation for continuous constraints is not a trivial issue".
- p. 38: individual propagation of parallel constraints "leads to incomplete propagation [44]". Fig. 3.3 is "borrowed
  from [44]": "an example where classical local propagation techniques fail to detect an inconsistency in a set of
  four simultaneous constraints between two variables" (§2 below).
- p. 65: each hyper-arc is labelled "by a single total constraint [44]". A total constraint is the intersection of all
  constraints on the same variables (Def. 3.1 iii, p. 40).

The 1996 paper is a different source, but Faltings co-wrote it, so I record it. SH-F 1996 p. 93: "Note that if only
arc-consistency is required, there exists a better propagation rule which is guaranteed to find it (Faltings, 1994).
It is based on propagating all constraints between the same set of variables simultaneously and thus avoids the
artificial loops introduced by simpler algorithms." And: "Local propagation of continuous constraints may never
terminate ((Davis, 1987), (Faltings, 1994))."

**Reading.** On both accounts Faltings 1994 is about *computing* arc consistency: a propagation rule that reaches the
exact arc-consistent labels, total constraints to remove parallel arcs, and non-termination on cycles. Neither source
attributes to it a theorem that an arc-consistent network has a solution, for any class or graph. "Locally complete"
means the labels found are the arc-consistent ones, not that a joint point exists.

## 2. (b) Theorems and examples that bear on lemmas 1–6

**Fig. 3.3, p. 38 (from Faltings 1994).** Four constraints on one pair (x, y): y < 0.25(x−5)² + 1,
y < 0.25(x−1)² + 1, y > 5 − 0.25(x−1)², y > 5 − 0.25(x−5)². Dashed lines mark x, y ∈ {1, 5}. The thesis does not
state the domains.
- ⟦HAND, plus a grid check on a 2001 × 2001 grid⟧ My reconstruction, not the figure as printed: close the inequalities
  and take the box [1, 5]².
  - Each closed record is compact and connected (the region on one side of a graph) and projects onto [1, 5] on both
    axes. So the four parallel records are arc consistent in our sense.
  - Every two of them meet. Every three meet, at one corner each ((5,1), (1,1), (1,5), (5,5)). All four have no common
    point.
  - Two of them, y ≤ 0.25(x−5)² + 1 and y ≥ 5 − 0.25(x−1)², meet only at (1, 5) and (5, 1). That is a tight case of
    "spanning continua cross" (RAG §2), the two-record analogue of lemma 1 (R2.3a itself is stated for n ≥ 3).
- ⟦HAND⟧ With the strict inequalities as printed, and on the same assumed box [1, 5]², the four projections are
  half-open intervals that do not agree. So that version is not arc consistent in our sense, and I make no claim about
  it.
- Shape: two variables, four parallel records, connected, not convex. As a multigraph its cycle rank is 3.
  Subdividing each edge by an identity record gives a simple graph with cycle rank 3.
- Bearing: it answers the "or not" half of (b). Arc-consistent connected continuous networks with several cycles can
  lack a solution, and this was in Faltings 1994 (as relayed). It owns none of the six lemmas. It has cycle rank 3, not
  2.

**Fig. 5.5, pp. 106–107.** Text, verbatim (p. 107): "The simple example of (Figure 5.5, -a-) is mapped from a standard
unsolvable graph coloring problem with three colors and four variables. Each variable can take its values within one
of three intervals I1, I2 and I3 and each variable has to be assigned values from different intervals. The problem of
Figure 5.5 is path-consistent but not 4-consistent —it admits no solution … In this example, the constraints do not
determine path-connected regions but it is possible to construct a variant of the same problem with simply connected
regions by just tearing and pasting different disconnected regions (see Figure 5.5, -b-)."
- The figure draws only the three relations (x_i, x₄), i = 1, 2, 3. The text says the problem is three-colouring on
  four variables. So the intended network constrains all six pairs (K₄, cycle rank 3), not only the star.
- That variant (b), with simply connected regions, has no solution is the thesis's claim. The three x_i–x_j relations
  are not drawn, and I have not verified it.
- If true, it is a second owned instance of "connected records, arc (even path) consistent, no solution", at cycle
  rank 3.
- **Correction candidate for RAG §3f.** RAG read the same figure in SH-F 1996 (its Fig. 8) as a star with universal
  relations elsewhere, hence satisfiable. The thesis text says the intended network is K₄ and unsolvable. RAG's
  ⟦HAND⟧ point holds for the figure as drawn. It does not hold for the problem the text describes. Not propagated.

**Other items.**
- Thm 5.13, p. 130: deciding consistency of a multi-convex CCSP is NP-hard, by reduction from 3-colouring on
  arbitrary graphs. Its relations are three disjoint convex blocks (disconnected). It says nothing about single loops.
- Lemma 5.2, p. 94: a finite family of convex relations in ℝ² whose x-projections meet pairwise has a common x-value.
  This is Helly in dimension 1. Thm 5.3, p. 95: "A binary constraint network which is convex and path-consistent is
  minimal and decomposable."
- p. 95 and Fig. 5.2: convexity is preserved under intersection, projection and composition.
- Fig. 5.7, p. 109: the intersection of two (x)-convex relations need not be (x)-convex. Nothing is said about
  composing connected relations.
- Def. 4.1 ii, p. 64: "A domain is an interval of ℝ." Every variable in the thesis is scalar.
- No mention anywhere of centres, midpoints, symmetric ranges, fixed points of composites, Poincaré–Miranda, Brouwer
  or Kakutani (searched by OCR; read in context where hit).

## 3. (c) The proofs behind SH-F 1996 Thms 7–9

**Mapping.** 1996 Thm 7 = thesis Thm 5.6 (p. 99). 1996 Thm 8 = thesis Thm 5.10 (p. 114). 1996 Thm 9 = thesis Thm 5.9
(p. 113).

**Thm 5.6 has a full proof,** pp. 99–103.
- Lemma 5.3: if any set of variables fails to extend to some pair (u, v), the algorithm empties every relation. The
  step "each variable of N is involved in a ternary relation in which x_a, x_b or x_c participate (closure)" assumes
  the completed network.
- Lemma 5.4: N and its dual N_d (variables are pairs of N's variables, values in ℝ²) have the same solutions.
- Lemma 5.5: in N_d every consistent triple extends to a fourth variable. Helly in ℝ² then extends any consistent
  partial assignment.
- The algorithm, p. 99, ranges over every (i, j, k) ∈ V³ and every (u, v) ∈ V², with "R(i, j, k) by convention a
  binary relation" when indices coincide. So the condition is applied to the completed network. This answers RAG
  §3f's worry that (r, r−1)-relational consistency might be vacuous when relations share few variables. In the
  thesis's form it is not.

**Thm 5.10 is argued only in the paragraph before it,** p. 114. Its statement differs from 1996 Thm 8. The thesis
asks, for each i, j, either a unique ternary relation on (x_i, x_j) whose projection is (x_i)-convex, or several
ternary relations each (x_i, x_j)-convex. 1996 Thm 8 asks R(x_i, x_j, x_k) (x_j, x_k)-convex for i < j < k.

**Thm 5.9 has no full proof.** Its entire proof, p. 113, verbatim: "The proof is similar to the one given for Theorem
5.6. In the general case, the nodes in the binary dual representation of N represent (r−1)-ary subsets of N's
variables." The 1996 paper points to the thesis for it. The full r-ary proof is not there.

**Def. 5.12, p. 113** (verbatim): "Let N be a network of relations over a set of variables X, of arity r. Let
R_{I_1}, … R_{I_r} be r relations of N. The relations R_{I_j}, j : [1…r] are (r,r-1)-relationally consistent relative
to r − 1 variables {u_1, … u_{r−1}} iff any consistent instantiation of the variables in (∪_{j:[1…r]} I_j) −
{u_1 … u_{r−1}} has an extension to {u_1, … u_{r−1}} that satisfies R_{I_j}, j : [1…r] simultaneously."
- It lacks the 1996 clause "with respect to all subsets of shared variables". It does not require the u's to lie in
  every I_j.
- ⟦HAND⟧ At r = 2 it reads: two binary relations R(x, u), R(y, u); every consistent (x, y) extends to u. That is path
  consistency (relational path consistency in the binary case). Thm 5.9 at r = 2 is Thm 5.7. So the whole family
  sits at path consistency or above. It never assumes arc consistency alone.

**Scope against the convex two-loop twist (lemma 5).** ⟦HAND⟧
- The thesis's variables are scalar. The twist enters only after recoding T-valued quantities as coordinate pairs.
  Each Q_X becomes a convex 4-ary relation, so the network has arity 4 and Thm 5.9 would need (4, 3)-relational
  consistency.
- Under Def. 5.12 as printed the twist fails it. Read the identity records as 4-ary relations Id_X(s, m_X). Take the
  four relations Q_A, Q_B, Q_C, Id_A and the three u's {r₁, r₂, s₁}. The remaining variables are m_A, m_B, m_C, s₂.
  Instantiate m_A = C, m_B = A, m_C = g, s₂ = 1. No relation lies wholly inside these variables, so the instantiation
  is consistent (reading "consistent" as satisfying the relations among the instantiated variables). An extension
  must satisfy Q_A and Q_B. Q_A forces λ_A(r) ≥ 1 − λ_A(C) = 1, so r = A. Q_B forces λ_B(r) ≥ 1 − λ_B(A) = 1, so
  r = B. No extension exists.
  - If the identities are split into binary equalities s_i = m_{X,i}, instantiating s₂ would force m_A₂ = m_B₂, which
    C and A violate. Then take u = {r₁, r₂, s₂}, instantiate s₁ = 0, m_A = C, m_B = A, m_C = A. The equalities
    s₁ = m_{X,1} = 0 hold, and the same argument applies.
- So the twist sits strictly between arc consistency and the hypothesis of Thms 5.6 and 5.9. Thm 5.9 neither gives
  nor excludes it. That is independent of Thm 5.9's missing proof, since the witness is direct.
- Lemma 5.5's argument, read on its own, gives this ⟦HAND reading⟧: a binary network of convex relations over
  ℝ²-valued variables that is strongly 4-consistent is globally consistent (Helly number 3). The twist is arc
  consistent but not path consistent (RAG §3c, witness (B; C) ∉ Q_A), so this does not reach it either.

## 4. Verdict per lemma

| # | Lemma | Verdict | Locator or reason |
|---|---|---|---|
| 1 | Compact connected scalar records with no-disturbance glue round one loop | **NOT FOUND** | No arc-consistency result for cycles. Fig. 3.3 (my closed reconstruction) is consistent with the two-record analogue: two parallel closed records touch only at two corners. |
| 2 | Composition of spanning continua under closed relations contains a spanning continuum | **NOT FOUND** | Only composition closure for convex relations (p. 95, Fig. 5.2). Fig. 5.7: (x)-convexity is not closed under intersection. |
| 3 | Connected pair records always glue iff every component has cycle rank ≤ 1 | **NOT FOUND** as a threshold. Pieces owned in kind. | *If*: the tree-extension step is Freuder [47], relayed pp. 26, 90 ([47] unread). The loop step is lemma 1 (not found). *Only if*: cycle rank 3 failures are owned in kind: Fig. 3.3 from Faltings 1994 (my closed reconstruction) and Fig. 5.5 (K₄, claimed by the thesis, unverified). No cycle rank 2 failure, and no statement that one cycle suffices. |
| 4 | Centre lemma: convex records with centrally symmetric images glue at the centres | **NOT FOUND** | Scalar case (arc-consistent convex binary network is solved by midpoints) is not stated. It is not a consequence of Thm 5.3, which needs path consistency. The interval triangle is convex and arc consistent but not path consistent (RAG §3b). |
| 5 | Convex two-loop twist: three arcs, asymmetric 2-D ranges | **NOT FOUND** | All variables scalar (Def. 4.1). After recoding, the twist fails Def. 5.12 by a direct witness (§3). Thms 5.6 and 5.9 neither give nor exclude it. |
| 6 | Disc counterexample: a compact connected record need not glue on one loop | **NOT FOUND** | No vector-valued variables. Fig. 5.5 (b) is a different statement: scalar variables, cycle rank 3, simply connected records. |

## 5. Overall verdict for candidate A

- The thesis does not own any of the six. Its theory is "convexity (or axis-convexity) plus path consistency or
  (r, r−1)-relational consistency gives global consistency", from Helly. Candidate A's regime, arc consistency only
  with compact continuous values and "a joint point exists", is not treated.
- What it adds to the ownership picture:
  - The phenomenon "arc-consistent continuous networks of connected constraints can be unsatisfiable when there are
    several cycles" is owned in kind at cycle rank 3, with qualifiers: Faltings 1994's figure (thesis Fig. 3.3), as
    an instance only in my closed reconstruction on the assumed box [1, 5]²; and thesis Fig. 5.5 (b), whose
    unsatisfiability is the thesis's claim, unverified, with three of its six relations undrawn.
  - Candidate A's claims 1–2 in RAG §5 (one loop always glues; the threshold sits exactly at cycle rank ≤ 1) remain
    unfound. So does the cycle-rank-2 twist.
  - The tree step of lemma 3 is Freuder's.
- RAG's earlier statement that the thesis "holds the full proofs of SH-F Thms 7–9" is only partly true. Thm 7 has a
  full proof. Thms 8 and 9 have a paragraph and two sentences.
- Bearing on the why: views that agree on every overlap (arc consistency) add up to one world on a single loop when
  each view is compact and connected and each quantity is a scalar interval (lemma 1, ours, ⟦HAND⟧). They need not with
  disc-valued quantities (lemma 6) or on richer designs. The thesis's local-to-global theorems all need views that agree on
  triples (path consistency), which is a stronger demand than overlap agreement.

**Is Faltings 1994 still needed? Yes.**
- The thesis restates no theorem from it: one summary paragraph (p. 32), one borrowed figure (p. 38), four pointers.
  That is survey depth, so it cannot clear the paper.
- The figure shows the paper itself works with arc-consistent, unsatisfiable continuous networks containing cycles.
  That is our regime. So it may also discuss single cycles.
- Evidence against ownership: both the thesis and the 1996 paper (Faltings a co-author) describe it only as a
  propagation-rule and representation paper. Both survey sufficient conditions for global consistency (p. 90) without
  citing an arc-consistency result of his.
- Judgment, unvalidated: P(Faltings 1994 states lemma 1 or the scalar case of lemma 4) ≈ 0.05–0.10. Reading it costs
  one library request. A missed owner would cost a false novelty claim, which is far larger. Break-even is
  p* = (cost of reading) / (cost of a false claim), well below any estimate in this range on any cost ratio I would
  defend. So the case for reading does not hinge on the estimate.
- Still unread and relevant: Deville & Van Hentenryck [41] (the p. 90 sentence and its conflict with vBD §2.1);
  Freuder 1982 [47] (tree result, low risk).
