reviewed: false

# Propagation of five second reads (2026-12-03)

Each FALSE and GAP verdict of five hostile second reads was carried into the note it checked. No new mathematics was
done here. Where a read offered two fixes, both are written and neither is chosen, and the choice is listed among the
file's open questions. The corrected text is the second readers' own single-read mathematics. Each appended section
says so: ⟦HAND⟧ unless marked ⟦HAND, unverified⟧. Some inline tags repeat the flag; not all do.

- **Tags.** Every changed spot carries `[2nd read 2026-12-03: corrected]`, `[… : hypothesis added]` or
  `[… : corrected wording]`, with a pointer to the second read and the item ID.
- **History.** Whole false claims are kept struck through with `~~…~~`, and the corrected text follows. Original IDs
  are kept.
- **Registered blocks.** Registered checks and recorded outcomes were left as written. Where they hold an old phrasing,
  a dated erratum follows the block, after the precedent at SEAM_B's "Erratum, written after the runs".
- **Appended sections.** Each checked file ends with `## Second read (2026-12-03)`: corrected items, remarks on
  confirmed items (listed, not applied), and the open questions the read named.
- **Status lines.** Each "Needs a second read" list has a status line "Second read 2026-12-03: confirmed: …;
  corrected: …". The core note has no such list, so its line is in its appended section. Seam C has two lists, R2.8
  and R3.11, and each got its own line.

Snapshots taken before editing: `/Users/pmahon/.claude/jobs/898b1db8/tmp/propagate/`. Second-read files were hashed
before and after (`second_reads.sha1` there): unchanged. No `.bak` files. The paper was not touched.

## Rule for wording findings (applied to all five files)

- **Applied and tagged "corrected wording".** A phrasing the read calls wrong, or says "must say". Cases: SEAM_B §7
  (Riemann map, "an injective pair", the open square); SEAM_A 5b (the "half-length" and the approximate edge).
- **Listed only, in the appended section.** Pure scope or wording remarks on confirmed items. Cases: core R2-GK,
  R3-sharp, R3-c, F1, F2 and L4; A 2c, 3b, 4c, 5a and 5d; B R5 and R6; C R2.4, R2.0a, R3.6 and R2.2b; D item 5, T4,
  the T7 deficiency factor, and 6b.

## Counts

| file | items propagated | of which FALSE | GAP | extra wording fixes |
|---|---|---|---|---|
| CORE_SUBSTRUCTURE_2026-12-02.md | 10 | 1 (R1-L²) | 9 | 0 |
| SEAM_A_2026-12-03.md | 7 | 2 (5c, 7b) | 5 | 2 (5b) |
| SEAM_B_2026-12-03.md | 3 | 0 | 3 | 3 (§7) |
| SEAM_C_2026-12-03.md | 2 | 1 (R3.4d(ii)) | 1 | 0 |
| SEAM_D_2026-12-03.md | 3 | 0 | 3 | 0 (plus 2 pointer tags from core N1) |

These match the verdict tables. Core: 9 GAP and 1 FALSE. A: 5 GAP and 2 FALSE, with 7b counted once. B: 3 GAP.
C: 1 GAP and 1 FALSE. D: 3 GAP.

## CORE_SUBSTRUCTURE_2026-12-02.md (read: CORE_SECOND_READ_2026-12-03.md)

- **F3b (GAP).**
  - §3 (F3): "total-effect index of the fibre coordinates" is struck. New text: 1 − η² (correlation ratio), a
    total-effect index only for independent (ρ, τ).
  - Q2 "What separates", L² bullet: "a sensitivity index of the fibre directions" is tagged with the same scope.
- **F4 (GAP).**
  - §3 (F4), first-term bullet: a hypothesis is added. The κ_{g′} gloss needs a differentiable g′, and the midpoint
    has a kink at c = 2 in the Q2 case. Both offered fixes are written: inf over g′, or a Lipschitz constant. The term
    is local to one constant-rank branch.
  - (F4), second-term bullet: "It does not shrink with more records…" is struck. New text: 2δ is a ceiling, not a
    floor.
  - §6 Q2: "(F4) turns either one into an irreducible term" is tagged as a ceiling.
  - Q2 "What separates", sup-norm bullet: "irreducible term" is tagged the same way.
  - Q2 prior-art row "(F4) two terms, one shrinking with data, one not" is tagged.
- **L1 (GAP).**
  - §4 (L1): a hypothesis is added. The iff is false without constant rank; two counterexamples are given.
  - Both offered fixes are written: constant rank of J and of [J; Dg], or "first-order readable".
- **N1 (GAP).**
  - §5: "joint coverage is ∏(1−α_k)" is struck. New text: ≥ ∏(1 − α_k) for independent coverage events; Bonferroni
    otherwise.
- **Q2-exch (GAP).**
  - Q2 worked, "Explained by hand": "exact for i.i.d. Gaussian log a and log b" is struck.
  - New text: exactly ½ for log a under any i.i.d. law. For a it is e^{s²/2}/(1 + e^{s²/2}) = ½ + O(s²).
- **Q2-m4 (GAP).**
  - Q2 worked: "puts nearly all its weight on one fibre…" is struck.
  - New text: ab is built independent of a (corr 0.008), and concentration is not the reason (counterexample, ratio
    0.000).
- **Q2-two (GAP).**
  - Q2 "two honest forms": "E[Var(g | ρ)] ≤ m²" is struck. New text: ≤ m²/4 (Popoviciu).
- **R1-L² (FALSE).**
  - Seam 1 (R1): a tagged bullet is added. (R1) holds in the sup norm and is false in L²(μ); the counterexample
    Θ = {p, q, r} is given.
  - The L² form, σ(ρ₁) ⊆ σ(ρ₂) ∨ 𝒩_μ (μ-a.e. factorisation), is added.
  - Not struck, because the sup-norm statement is true. It is scoped instead.
- **R2-L² (GAP).**
  - Seam 1 (R2): a hypothesis is added. In L² the meet must be taken on supp μ, along edges between positive-mass
    cells; the counterexample with weights (½, 0, ½) is given.
  - (R3): a tag says that d_g(ρ₁∧ρ₂) means d(g, W), which equals the point-level meet's distance only under full
    support.
- **R3-none (GAP, wording).**
  - Seam 1 (R3): "In the sup norm there is no such constant: the zigzag defeats any bound" is struck. New text: a
    per-pair constant L, the graph diameter of the meet classes, attained by the zigzag, and no function of c. The
    2√r/(1 + r) limit is kept as ⟦HAND, unverified⟧.
  - Reading: "nothing at all" is struck and replaced by "nothing in terms of the angle".
- **Status line and appended section.** These are at the end of the file. There is no "Needs a second read" list.

## SEAM_A_2026-12-03.md (read: SEAM_A_SECOND_READ_2026-12-03.md)

- **1d (GAP).**
  - R2.7 "Proved": under "It recovers (F4) for U ≫ ε" a tagged bullet is added. Via (A2) the bound is (F4) plus
    D_slice; the read's direct route gives (F4) with C_U.
  - (A4)'s own "(F4) for U ≫ ε" bullet bounds D_drift only. It is correct and was left alone.
- **2b (GAP).**
  - R2.2 (A3), "Flat leak range": a hypothesis is added. It needs Y Euclidean, or the quotient norm; both fixes are
    written.
- **3c (GAP).**
  - R2.7 "The sharper question": a hypothesis is added under the β² + 8α < 0 conjecture, with (i)–(iii) and the γc₁³
    cusp counterexample.
  - Status: proved ⟦HAND⟧ in the exact family, sketched otherwise. At β² + 8α = 0 the "only if" holds.
- **3d (GAP).**
  - R2.7, the definite-form U^{1/2} bullet: a hypothesis is added. It needs closure (iii) and stays ⟦HAND, unverified⟧
    in general.
- **5c (FALSE).**
  - R2.2 (A3′), "σ = κ = 0": "…some rate holds whenever … not identically zero near c*" is struck.
  - The exp(−1/Δ²) counterexamples are given. Corrected: a real-analytic φ′ (or finite vanishing order m) gives
    U^{1/m}.
- **6c (GAP).**
  - R2.1, "Correction to round 1 (§6)": "Against (F4) … the anchoring costs a factor up to 2" is struck.
  - New text: the factor holds against the worst case over y ∈ B_U(F(θ*)). Against the diameter at y the ratio is
    unbounded (the max(0, −θ) example).
- **7b (FALSE in part).**
  - R2.1 "A twin model": "two pieces for every U, and θ₂ spreads at least 0.4…" is struck.
  - New text: two pieces only for U < c*², with the anchor-C counts. θ₂'s spread ≥ 2c*/ε = 0.4 holds for every U.
- **5b (confirmed; wording slips applied).**
  - (A3′) "Crossover scales": ε(1 − |k*|) is the room to the nearer end of E, not E's half-length.
  - R2.1 "At c* > 0": the leak-reach edge is approximate (−0.0222 against −0.02).
- **Status line and appended section.** The status line is under R2.8; the section is at the end.
- **Left as written.** The registered checks (5f, 8a and 9b). R2.8 item 3's "conjectured … unverified": the status
  line points to the correction.

## SEAM_B_2026-12-03.md (read: SEAM_B_SECOND_READ_2026-12-03.md)

- **Item 2, R3 closed data (GAP).**
  - R3, "*Closed data.*": the paragraph is kept, not struck (a GAP), and a hypothesis follows. The enlarged admitted
    set must be bounded (one record
    with a bounded admitted set for a larger radius, e.g. ρ_k proper). The counterexample
    ρ = c + U + |θ|²/(1 + |θ|⁴) is given. Without the condition the claim is unproved.
  - Scope tags, open data or the boundedness condition, were added in three places:
    - the Round 2 outcome bullet "Helly number is at most 3 (R3)";
    - R9 "Closed in the plane";
    - R10's first bullet.
- **Item 4, R6 (GAP, minor).**
  - R6 statement: a hypothesis is added. B_k must be closed balls (the (0, 1), (1, 2) example).
  - "A nonlinear class that meets both": the class description is struck. New text: affine records with any interval,
    and convex records whose interval reaches below their infimum.
  - Restatements given the same scope: the Round 2 outcome bullet on R6 (closed data balls); R6's "*For two-sided
    data* the g_k are not convex" (affine records are the exception); R9 "Also open", (R6)(b) for two-sided data
    (affine records also meet it); "Round-1 statements corrected", the last bullet (closed data balls).
- **Item 5, R4 and C14 (GAP).**
  - R4: a hypothesis is added under the cap bullet. The channel swallows a cap from n ≈ 63, or from n ≈ 126 for every
    rotation. The ±30° repair is given, checked at n = 12, 70 and 130 only.
  - R4 "*Checked:* C14": tagged.
  - Round 2 outcome "every larger size": tagged.
  - C14 outcome "Explained by hand (the cap)": tagged.
  - R9: tagged.
  - "Round-1 statements corrected by round 2", first bullet: tagged.
- **§7 side findings (wording, applied).**
  - R0: the Riemann map goes onto the disc; the square should be the open (−3, 3)².
  - R4: the same Riemann-map wording.
  - The registered R-checks block: an erratum follows the existing erratum. The registered text is unchanged.
  - R3, last bullet: "a pair" → "an injective pair".
- **Status line and appended section.** The status line is under "Needs a second read (round 2)"; the section is at
  the end.

## SEAM_C_2026-12-03.md (read: SEAM_C_SECOND_READ_2026-12-03.md)

- **R3.4d(ii) (FALSE).**
  - R3.4d: the β = 3 bullet ("A Helly-type version … every two-loop part glues, the whole does not (K21b)") is struck.
  - New text: Q_A ∩ Q_B ∩ Q_C = ∅ by the sum argument. The three arcs (β = 2) are a minimal, S₃-invariant two-loop
    twist. The four-arc design fails, but not minimally.
  - K21b's registration was left as written: it claims only that the four-arc design has no joint point, which is
    true. Its outcome in R3.7 was also left: the Fix-set results are true.
- **R3.2d (GAP, minor).**
  - "The disc record is connected": the "one arc, so it does not separate D" step is struck and replaced by the read's
    ray argument. The slice is path-connected.
- **Status lines.** One under R2.8 (all confirmed; none corrected) and one under R3.11. The appended section is at the
  end.

## SEAM_D_2026-12-03.md (read: SEAM_D_SECOND_READ_2026-12-03.md)

- **2b (GAP).**
  - T3: a hypothesis is added under "So with binary Y the least favourable blend is the same for every loss". It needs
    binary g; the counterexample g = (0, 1, 1, 2) with V = 7/17 is given.
  - R2.1, "With three outcomes there is not even one least favourable blend": tagged.
  - T4, "when a least blend exists (binary Y)": tagged.
  - R2.6 prior-art row "Binary Y is a capacity case": tagged.
  - R2.8 "Settled": tagged.
  - An erratum after the registered R2.0 block notes that H2's "binary Y" is read with g = θ₁ binary.
- **2c (GAP, wording).**
  - T3, weighted 0-1 bullet: "the reciprocal of the support function … in direction (1/w₀, 1/w₁)" is struck.
  - New text: V_w = 1 / min{u/w₀ + v/w₁ : Φ_D(u, v) ≥ 1}.
- **3b (GAP, minor).**
  - T7: a hypothesis is added under "V = ℓ(d_g)". It needs g real-valued and the fibre midpoints in A; "orders as d_g
    does" needs ℓ strictly increasing.
  - Further tags:
    - T7 "*With noise*" ("for |a − g| to d_g");
    - R2.1 "Deterministic limit";
    - R2.4 Seam 1 ("d_g is the minimax risk of |a − g|");
    - R2.7 ("convex functions of |a − g|");
    - R2.8.
  - Erratum after the registered R2.0 block for Check R2-5's prediction.
- **Status line and appended section.** The status line is under "Needs a second read"; the section is at the end.

## Cross-file updates

- **Core N1 → SEAM_D, as pointers only.** D's statements do not cite core N1, and no read examined them. So they carry
  a pointer tag, not a correction.
  - D1 table row "independent records … coverage ∏(1−α_k)": the tag reads "pointer: core (N1) now reads
    ≥ ∏(1 − α_k); this row was not second-read".
  - D3 (C1), "Under independence its coverage is ∏(1 − α_k)": a pointer tag of the same kind, noting that "at levels
    1 − α_k" may mean exact levels.
  - D's appended section lists this as a cross-file pointer, not among its corrected items. Whether (C1) intends exact
    levels, where the product is attained, is left open.
- **Checked, no change needed.** Each was grepped and read in context.
  - SEAM_A cites core (F4) in (A2), (A4) and R2.7. The uses concern the inequality with the midpoint g′ and the 2δ
    bound, not the κ_{g′} gloss. Unaffected by F4's correction. (A2)'s "D_slice is the details term of (F4)…" stands.
  - SEAM_D (G5) and check 6 ("the second term does not shrink … the fibre's own spread"). Their lower bound concerns
    the spread of the truth's fibre, reached with probability ≥ coverage. That matches the corrected F4 (actual
    contribution = spread over admitted fibres).
  - SEAM_B §1 cites core (L1) for linear records. Constant rank holds automatically there.
  - SEAM_D R2.4 applies core (R3) with W the constants under full-support noise. This is consistent with R2-L²'s added
    hypothesis.
  - SEAM_C (C1.2) and SEAM_B (B3e) cite core (R2) at set level (R2-set, confirmed).
  - SEAM_D's "noisy (R1)" refers to Blackwell's theorem, not to the L² reading.
  - Seams A ↔ D (order of reductions, twins):
    - D R2.4 cites A's round-1 twin floor (6a, confirmed) and the global and anchored moduli. It makes no factor-2
      claim and no "two pieces for every U" claim.
    - A R2.6 cites D's (D4) and the one-number question. Neither touches D's corrected items.
  - Seams B ↔ C (loops):
    - C's R2.4 table cites B's zigzag, difference loop, disc-and-strips and folds (B1b, B3b). None is among B's
      corrected items.
    - B's R7 cites C's K3 and C3.1, not R3.4d(ii) or R3.2d.
    - C cites B2d only. No update needed.

## Mechanical check

Script: `/Users/pmahon/.claude/jobs/898b1db8/tmp/propagate_scripts/check.py`.
- **Method.**
  - It normalises whitespace over the whole file, so phrases wrapped across lines are found.
  - It searches each file for the old phrasings the second reads quote: 15 phrases for the core, 9 for A, 13 for B,
    3 for C and 14 for D.
  - An occurrence counts as marked if it is inside `~~…~~`, within 700 characters of a `[2nd read 2026-12-03` tag, or
    in the appended section.
- **Result: 0 unmarked.** The final run left four occurrences for hand adjudication, listed in the script. A fifth
  allowlist entry, the Riemann map in the registered R-checks block, now falls within a tag's window; its erratum
  follows the block.
  - B, "Helly number is at most 3" in round-1 B3c(ii): a different statement, not second-read.
  - B, the same phrase in R3's open-data statement: confirmed. The closed-data tag follows within R3.
  - B, [−3, 3]² in the registered C13(c) block: the side finding concerned R0 only.
  - D, Check R2-5's registered prediction: erratum added after the R2.0 block.

- **Survival of the original text.** For every line removed in the diff against the snapshots, its whitespace-normalised
  text was looked up in the new file with `~~` removed.
  - All survive except 16 lines.
  - Each of those breaks only at word trigrams that span an inserted tag. Example: "fibre directions. [tag …] It
    bounds". So the original words are all present, in order.
- **Tags on one line.** Every tag's prefix and type sit on one line. One pointer tag in D wraps after its prefix.
- `shasum -c` on the five second-read files: OK, before and after.

## Open questions remaining (listed, not worked)

- **Core.**
  - Owner leads for the 1/(1 − c) bound are unread: Duncan–Taylor 1975/76, and for the Gibbs-sampler Poincaré reading,
    Qin arXiv:2201.12500, Liu–Wong–Kong and Amit.
  - The weighted-zigzag limit 2√r/(1 + r) is ⟦HAND, unverified⟧.
  - The infinite-Θ case (an L² bound with no sup-norm one) is numerical only.
  - The `DetailDistance.lean` header omits δ ≥ 0 (LH2). Not edited.
  - For F4 and L1 the read offered two fixes each; the choice is the user's.
- **Seam A.**
  - 3c in general is only sketched; it is proved in the exact family only.
  - The rate at β² + 8α = 0 is decided by higher terms.
  - 1d, 2b, 5c and 6c are single-read ⟦HAND⟧ findings. 7b rests on a grid count and on (5f).
  - Locators not verified: Federer 4.8(8), van der Vaart 5.7, Donoho–Liu TR 178, Plaskota §2.3.
  - For 2b the read offered two fixes; the choice is the user's.
- **Seam B.**
  - R3 for closed data without the boundedness condition is unproved; no counterexample was found.
  - Helly 1930 and Debrunner 1970 are unread. The "abgeschlossenen" title oddity is unresolved.
  - R4's repaired construction was checked at n = 12, 70 and 130 only.
  - Not checked: Bárány, Katchalski, Molnár.
- **Seam C.**
  - The bipyramid null (H3, q = 1) rests on the solver's optimality proof over 48 binaries. It has not been re-derived
    independently.
  - R3.2d's owned theorems were checked from memory: Kakutani, Eilenberg–Montgomery, Górniewicz (exact hypotheses
    unconfirmed), and Lefschetz/Poincaré on S¹.
  - The B2d cross-references in R2.2a and R2.2b are unchecked.
- **Seam D.**
  - Not checked: Lehrer–Shmaya p. 585, and Zhu et al. arXiv:2611.02914.
  - Rockafellar Thm 23.4, Rényi 1959 and Blackwell's testing-risk criterion were recalled, not read.
  - The reader's route for 6b is single-read ⟦HAND⟧.
  - Whether (C1) intends exact levels is unresolved (see Cross-file updates).
- **No conflicts between reads were found.** Nothing was left unresolved for that reason.
