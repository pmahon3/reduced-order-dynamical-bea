reviewed: false

# Scout A: gluing of set-valued records over a design, hostile prior-art search (2026-12-05)

Scope: SEAM_C rounds 2-3 as corrected by the second read (R2.1-R2.3, R3.2-R3.6). About 15 searches plus 2 PDF reads.
Tags: [READ] statement read in the source text; [READ-abstract] abstract only; [SNIPPET] search-result snippet only;
[SHELF] shelf index entry (its own basis stated). Anything I did not open is marked unread. Search was not exhaustive:
a "not found" means not found in about 15 queries, not absent.

## 1. Results against owners

| Claimed result | Nearest owner | Status | Owned? |
|---|---|---|---|
| Possibilistic gluing, joint point = global section; contextuality as no global section | Abramsky-Brandenburger 2011, sheaf of finite-support Boolean-semiring distributions | [READ] 2011 text, pdftotext of arXiv:1102.0264: "In the case of the booleans B, it is the set of non-empty finite subsets of X; thus possibilistic or relational models are also covered" (line ~345). Sec. 10.1 lists the measure-theoretic generalisation as future direction ("from the finite setting considered here to the measure-theoretic one"). | Owned for finite outcomes. Compact continuous value sets: not covered |
| Cohomological obstruction on a loop, "paradox" cycles | Abramsky-Barbosa-Kishida-Lal-Mansfield 2015 (arXiv:1502.03097) | [SHELF] abstract level; not opened by me | Owned in kind (finite). Continuous: not checked |
| Continuous-variable version | Barbosa-Douce-Emeriau-Kashefi-Mansfield, CMP 2022 (arXiv:1905.08267) | [READ] by pdftotext + grep: outcome spaces compact Hausdorff, then locally compact (Secs. 5-6); Riesz-Markov, measures, contextual fraction as an infinite LP, Lasserre SDP hierarchy. The words "possibilistic", "support", "Hardy" and "strong contextuality" do not occur in the text. Fine-AB theorem extended there is the measure-level one | Does NOT treat possibilistic set-valued models. Closest neighbour on the continuous side, not an owner |
| Single loop: joint point = fixed point of the composite once round (R3.2a) | Definitional. Holonomy reading is the programme's own; for finite/discrete: Abramsky et al. cycle scenarios, Araujo et al. 2013 n-cycle [SHELF read] | Elementary | Owned (definition) |
| Scalar interval records on one loop glue (R2.3a, R3.2b, R3.2c): crossing lemma for continua spanning a rectangle | Poincare-Miranda / Hex theorem in dimension 2 is the crossing lemma (Miranda 1940; Gale 1979; Maehara 1984). [SNIPPET] from a survey on expansive-contractive maps (arXiv:0910.3832): "the Crossing Lemma may be used to give a simple proof of Poincare-Miranda in dimension two". Composition of two spanning continua is again spanning: not located as a stated lemma | Method owned; the statement "loop of compact connected scalar records with equal images has a joint point" not found | Partly: tool owned, statement not found |
| Discrete shadow: a loop of connected relations on finite ordered domains | Connected row-convex (CRC) constraints, Deville-Barette-Van Hentenryck IJCAI 1997 / AIJ 1999: path consistency on CRC networks gives minimality and global consistency [SNIPPET] (abstract level). Row convex is not the same as "continuum spanning the rectangle"; CRC needs path consistency, SEAM_C uses arc-level agreement only | Not opened beyond snippet | Near neighbour; whether the interval-on-a-cycle case is a corollary is unchecked |
| Disc-shaped compact connected record need not glue (R3.1, R3.2d) | Lefschetz/fixed-point theory: the "closed connected values, not acyclic" failure is standard in Eilenberg-Montgomery 1946 (acyclic values needed) [SNIPPET from a survey: "Let X be an acyclic compact ANR, F acyclic multifunction, then F has a fixed point"]. The specific disc example (annular slices D \ B(x,1/2)) not found | Example not found; role of acyclicity owned | Partly (the principle is owned; the concrete counterexample is elementary) |
| Table of single-loop criteria by value space (Kakutani for convex; Eilenberg-Montgomery / Gorniewicz for acyclic ARs; Lefschetz number for circle maps, permutations) | Kakutani 1941; Eilenberg-Montgomery 1946; Gorniewicz admissible maps: composition of admissible maps is admissible [SNIPPET: "the superposition of two admissible maps is again an admissible map"]; circle: Lefschetz 1 - deg | The table is applications of owned theorems. No source found that frames a cyclic set-valued gluing problem this way | Owned (each row); the framing not found |
| Convex records glue under central symmetry, centres form a joint point (R3.3) | Nothing found. Elementary (reflection plus R2.1) | Not found | Not found; likely folklore-grade |
| Convex records, no symmetry: twist on two loops, three arcs Q_A, Q_B, Q_C with no common point while any two meet (R3.4b, R3.4d(i)) | Constraint networks: convex binary constraints need path consistency for global consistency (Sam-Haroud and Faltings, "Global consistency for continuous constraints", ECAI 1994; Constraints 1:85-118, 1996) [SNIPPET: "when constraints are convex and binary, path-consistency is sufficient to ensure global consistency"; extended to n-ary via (3,2)-relational consistency]. This marks that arc-level agreement is not enough, consistent with the twist, but it does not exhibit a twist for convex sets under arc/projection agreement on a graph | Not found as an explicit counterexample; closest: Sam-Haroud-Faltings (positive direction), van Beek-Dechter row convexity | Partly: the fact that pairwise agreement does not suffice for convex sets is likely known in CSP; the explicit two-loop construction (theta graph, three arcs) not found |
| Rotation number on the circle; fixed-point-free permutation on finite sets | Poincare rotation number; finite case = Tseitin-type pairwise-consistent but globally inconsistent relations. Atserias-Kolaitis 2020 (arXiv:2009.09488) [SHELF abstract] and Kharoof-Ipek-Okay 2024 (arXiv:2406.19961; [SHELF read]: contextual vertices of the n-cycle, outcomes Z_d, k-order cycle distributions; [READ-abstract] by me: "homotopical methods, simplicial distributions, arbitrary outcomes") | Kharoof-Ipek-Okay: probabilistic, finite outcome sets; no continuous or set-valued records seen | Owned (finite/permutation); circle rotation reading: not found |
| Marginal-problem side: acyclic design means pairwise implies global | Vorob'ev 1962; Beeri-Fagin-Maier-Yannakakis 1983; Atserias-Kolaitis 2020 [SHELF abstract] | Search for a set-valued/compact-set Vorob'ev returned nothing [SNIPPET of search results, none opened] | Owned for finite relations; compact-set version not found |
| Kellerer duality for sets/measures | Kellerer 1964 [SHELF read]; Berrett-Samworth 2023 [SHELF read] | Measure level. A compact-set (support-only) analogue not found | Owned for measures; not for supports of continuous value |
| Tetrahedron glues for convex records with agreement on pairs (R2.2a) | Helly-type / (3,2)-relational consistency (Sam-Haroud-Faltings) | Possible corollary of their (3,2)-relational consistency; Helly route unchecked. Their paper unread beyond snippet | Unknown; needs the paper |
| Pasch twist (R2.2b) | Basic LP relaxation vs pairwise consistency in CSP (Kun-O'Donnell-Tamaki-Yoshida-Zhou 2012; Abramsky-Gottlob-Kolaitis 2013, recall per SEAM_C, not opened by me) | Likely owned in kind per SEAM_C's own table | Likely owned |
| Bipyramid open; exact search found no twist in the 0/1 class | Nothing | Not found | Not found (a negative finding of the programme itself) |

## 2. Verdict on the set as a whole

- The frame is owned. A set-valued (Boolean-semiring) gluing problem over a design, global section = joint point, is
  Abramsky-Brandenburger 2011 (finite supports only). Pairwise-to-global on acyclic designs is Vorob'ev and BFMY.
  Single-loop fixed-point reading, and the dependence on value space, is Kakutani / Eilenberg-Montgomery / Lefschetz.
  The finite twist (permutation, Tseitin) is owned.
- The continuous side of contextuality (Barbosa et al.) is probabilistic: measures on compact or locally compact outcome
  spaces. I found no work that treats the possibilistic (support-only) level with compact continuous outcomes as a
  topological gluing problem.
- Nearest independent owner of the "arc-consistency suffices or not" core: constraint satisfaction on continuous domains
  (Sam-Haroud-Faltings; van Beek-Dechter; Deville et al. CRC). Their direction is positive (path consistency gives
  global consistency for convex or row-convex constraints). I found no source stating or refuting what SEAM_C states:
  that with only arc-level agreement (no-disturbance), a single loop of compact connected scalar records glues, a disc
  record need not, and convex records can twist on two loops. This is absence in about 15 queries, not proof of absence.
- Overall: NOT fully owned; not demonstrated novel. Likely classification: "an instance of owned frames in a corner
  (compact continuous values, support-level, arc-only agreement) where I found no stated results", with the proofs
  built from owned tools (separation, Poincare-Miranda, Kakutani). The CSP literature on path vs arc consistency for
  convex or connected constraints is the live risk of an owner; I did not open it.

## 3. What remains unowned, stated precisely

Each item is "not found", conditional on the reads in section 4.
1. For compact connected R_i in R^2 on a cycle of n >= 3 scalar quantities, with p_1 R_i = p_2 R_{i-1} for all i: a joint
   point exists. (Poincare-Miranda in dimension n plus the epsilon-retraction.)
2. The composition lemma: composites of spanning continua in interval squares contain spanning continua (R3.2b).
3. The scope statements: "contractible" does not suffice for connected records (disc counterexample); contractible with
   acyclic-valued records does; convex does.
4. Connected pair records on a simple graph with scalar quantities and equal images always glue iff every component has
   cycle rank at most 1 (R2.3c).
5. Centre lemma: convex records whose pair images are centrally symmetric glue, centres are the joint point (R3.3).
6. The convex two-loop twist on triangle-valued images (three arcs, any two meet, no common point) and its reading as
   a holonomy twist. The convex 3-quantity tetrahedron gluing (R2.2a) pending the Haroud-Faltings check.
7. The bipyramid status (open) is the programme's own.

## 4. Sources a NOVEL verdict would still need read past the abstract

Priority order.
1. Sam-Haroud and Faltings, "Consistency techniques for continuous constraints", Constraints 1 (1996) 85-118
   (doi 10.1007/BF00143879), and the ECAI 1994 paper. Check: does a counterexample or theorem cover arc-consistent
   convex networks with a cycle, and does (3,2)-relational consistency imply the tetrahedron result?
2. Deville-Barette-Van Hentenryck, AIJ 109 (1999) 243-271 (CRC), and van Beek-Dechter, JACM 1995. Check: is the
   one-cycle interval case R2.3a a discrete corollary, and what exactly is assumed beyond arc consistency?
3. Abramsky, Barbosa, Kishida, Lal, Mansfield 2015 (arXiv:1502.03097) full text, Sec. on logical/possibilistic cycles;
   and "On Possibilistic Conditions to Contextuality and Nonlocality" (arXiv:2011.04111, surfaced in search, unread):
   do they discuss infinite outcome sets at the support level?
4. Kharoof-Ipek-Okay (arXiv:2406.19961) full text, definition of "arbitrary outcomes" and whether the bundle viewpoint
   admits non-discrete fibres. (My read: abstract only; SHELF says finite Z_d.)
5. Kulpa, "Poincare and domain invariance theorem" (Acta Univ. Carolinae 1998) or the Poincare-Miranda survey, and
   Maehara 1984 / Gale 1979: confirm crossing-lemma and "spanning continuum composes" forms, so R2.3a/R3.2b are tagged
   method-owned correctly.
6. Menara 2026 (arXiv 2608.17805 as surfaced; Helly-type for two-component convex sets, credits Kalai): a nearby
   "local conditions give global intersection" result [SNIPPET only, unread].
7. Atserias-Kolaitis 2020 (arXiv:2009.09488), full text: do their Tseitin-type arguments cover infinite
   domains or is the finite-semiring structure essential?
8. Not searched for lack of budget: KKM / cyclic-intersection patterns; interval-based set-membership pose-graph
   consistency (one robotics query returned only probabilistic or outlier-robust work, nothing set-membership);
   Kakutani-type cycle theorems for relations (one query, nothing found).
