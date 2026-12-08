reviewed: false

# Concision and presentation pass on `paper/core.tex`, 2026-12-08

One editorial pass: concision first, then mathematical presentation of what remains. No mathematics, statement,
hypothesis, number, citation, locator, label or cross-reference target is changed or lost. The Opening, the figure
captions, Definition 3 with its displays, Figure 2 with its diagram, and `refs.bib` are untouched. Snapshot before the
pass: `~/.claude/jobs/898b1db8/tmp/concision/core_before_concision.tex` (outside the project; the same state is commit
`a84ce71`). Scripts of this pass: `~/.claude/jobs/898b1db8/tmp/concision/scripts/`. Format and discipline:
`notes/NOTATION_PASS_2026-12-07.md`.

Result: 4 cuts (two duplicates, one presignalling clause, one restated conclusion in a proof) and 1 recast. No
footnote changed: the brief's first item, footnotes that repeat each other, produced no edit, for the reasons in the
next section. One further cut, in Limits, was made and put back. 68 source words removed. Pages 27 → 27.

Baseline (clean build of the snapshot in `~/.claude/jobs/898b1db8/tmp/concision/base/`): 27 pages. Body pp. 1–19 (the
last two lines of the Conclusion stand alone on p. 19), appendix pp. 20–24, references pp. 25–27. Overfull boxes:
0.11 pt (the Remark's display in §3), 2.2 pt and 12.3 pt (bibliography). Footnotes as printed: 40 (38 `\footnote` and
2 `\CHECK` in the body; the 1 `\CHECKin` sits inside a footnote and is not counted).

## Finding before any edit: how much is said twice

The brief expected the newest footnotes to repeat each other. Read side by side they mostly do not: the credits pass
already wrote the later ones at pointer length. The eleven citations of Forchini and Hillier, by fact, home and
pointer (line numbers of the snapshot):

- **Opening ¶2 (l. 51)**, "as its condition number": the paper-level credit, no locator. Opening, not touched.
- **Opening ¶4 (l. 55)**, "a condition number κ_g of its own [Def. 2 and Thm 3]": an overview of the fact whose home
  is the footnote to κ_g in Definition 2. Opening, not touched.
- **Footnote to κ, Definition 2 (l. 156).** Fact: for a subvector, the inverse square root of the smallest eigenvalue
  of the partial information, the Schur complement of the nuisance block [Cor. 1(ii), (7)–(8), p. 8]. Home. Pointer:
  the footnote to Proposition 4, "the Schur complement for a subvector" (five words, own locator).
- **Footnote to κ_g, Definition 2 (l. 161).** Facts: the largest change over an information ball per unit radius is
  the square root of the largest eigenvalue of Dg I⁻¹Dgᵀ [Def. 2 and Thm 3, pp. 7–8]; their name for it (p. 3). Home.
  Pointer: the footnote to Proposition 4, "κ_g² = Dg M⁻¹Dgᵀ" (the formula only, own locator).
- **Footnote to "They measure Θ_U(y) per unit of U" (l. 167).** Fact: the image of an information ball of radius r
  lies, to first order, in a ball of radius r times that number and in none smaller [Thm 5, p. 10]. Home of the
  radius form. Pointer: the footnote in "The whole record", "its square root is the radius of the image of a unit
  information ball" (13 words, own locator).
- **Footnote to Lemma 1 (l. 183).** Facts: infinite where the functional is discontinuous (Thm 4(iii), p. 9); under a
  singular information, finite or infinite by dependence on the identified coordinates (p. 18, stated without proof).
  Home. Pointer: the footnote to Proposition 4, "case (i) in their terms, p. 18, stated without proof" (nine words).
- **Footnote to "which is standard", §2.5 (l. 398).** Fact: the functions of the parameter a statistic is informative
  for [§5.4, pp. 19–20]. Home; said nowhere else.
- **Footnote to the efficient information, §4.2 (l. 510).** Fact: efficient score and information used for a condition
  number [(17)–(18) and Cor. 3, pp. 14–15], after van der Vaart (`\CHECKin`). Home; said nowhere else.
- **Footnote to the regimes, §4.2 (l. 550).** Fact: the condition number with instruments of fixed strength and of
  strength T^{-1/2} [p. 17]. Home; said nowhere else.
- **Footnote to Proposition 4 (l. 581).** Home of two facts: invariance to the coordinates [Thm 3 and Cor. 1(ii),
  p. 8], and the condition number of the instrumental-variables model (Thm 11, p. 16). The rest of it is the three
  pointers listed above.
- **Footnote in "The whole record", §4.3 (l. 613).** Home of two facts: the covariance of an efficient estimator
  (Remark 4, p. 8) and the lower bound on local risk (Thm 2, p. 7). Its third clause is the pointer to Thm 5.

Two real overlaps remain, and both are left (reasons under "Examined and left").

## Part 1, concision: changes (old → new)

Four cuts, all in the body and appendix text; no footnote changed. A fifth, in Limits, was made and put back (see
"Examined and left"). Line numbers are those of the snapshot. Hand arguments of mine are marked ⟦HAND⟧; none was
checked by a second reader.

1. **Proof of Proposition 4, step "Finite or infinite" (l. 584).** Kind: a derivation given twice; one kept, the
   other a pointer.
   - Old: "By (condg), κ_g = sup{|Dg v| : ‖Jv‖ ≤ 1}. If Dg n ≠ 0 for some n ∈ ker J then v = tn is allowed for every t
     and |Dg v| = t |Dg n| is unbounded. If Dg vanishes on ker J the supremum is over a complement of ker J, where
     ‖Jv‖ bounds ‖v‖. So for a scalar g, κ_g is finite if and only if Dg vanishes on ker J. Where M = JᵀJ is
     invertible …"
   - New: "By (condg), κ_g = sup{|Dg v| : ‖Jv‖ ≤ 1}. By Lemma 1 it is finite if and only if Dg vanishes on ker J.
     Where M = JᵀJ is invertible …"
   - Reason: Lemma 1 states "At a point, κ_g is finite exactly when Dg vanishes on ker J" and proves it (the same
     scaling argument for the infinite case; the least nonzero singular value for the finite one). The proof of
     Proposition 4 proved it again.
   - Checked, ⟦HAND⟧ (that Lemma 1 covers the step, and that the two later uses of "the first step" still hold):
     - The lemma's g is "as in Definition 2", a differentiable functional with values in ℝ^q; the proposition's g is
       scalar, q = 1. The lemma's sentence is "at a point"; the proposition gives κ_g "at θ".
     - The lemma's proof of that sentence uses none of θ′ ∈ Θ_U(y), Δθ or U from the lemma's first sentence.
     - The Cauchy–Schwarz half of the step is unchanged, with its display and "So κ_g² = Dg M⁻¹Dgᵀ".
     - "by the first step" in Case (i) ("If D_ker g ≠ 0 then κ_g = ∞ by the first step") now runs through Lemma 1:
       there ker J is the fibre direction, so D_ker g ≠ 0 is Dg not vanishing on ker J. "the first step, with
       diag(A, ε²L_⊥) for M" in Case (ii) uses the Cauchy–Schwarz half. Both still hold as worded.
     - Limits, "The supremum in the proof of Proposition 4(ii), whose factorisation needs only A positive definite":
       it refers to the supremum of Case (ii), unchanged.
     - Dropped with the cut: "for a scalar g" (the hypothesis stays in the statement, "Let g be a scalar claim", and
       in the absolute value of the sentence kept); one `\neq0`; the word "unbounded" once.
   - Gained: one `\ref{lem:bound}`.

2. **§2.3, last sentence (l. 335).** Kind: a statement made twice, in §2.3 and in the proof of Proposition 1.
   - Old: "… stiff along 𝒞, sloppy along ker Dρ.[footnote] In exact form, under that hypothesis, (fisher) is the
     chain rule for Fisher information."
   - New: "… stiff along 𝒞, sloppy along ker Dρ.[footnote]"
   - Reason: the proof of Proposition 1 has it with the formula and the hypothesis: "At ε = 0, (fisher) is
     I(θ) = Dρ(θ)ᵀ I_𝒞(ρ(θ)) Dρ(θ), the chain rule for the Fisher information of Λ∘ρ, which holds under that
     hypothesis", and the counterexample follows it there.
   - Checked: the sentence before ("so at ε = 0, with the root density √p_c of Λ(c) differentiable in L² in c
     (differentiability in quadratic mean), its null space contains ker Dρ"), which holds the recall at first use, is
     unchanged. `\eqref{eq:fisher}` 6 → 5; the label stays. The footnote is byte-identical.

3. **Example B, first paragraph (l. 840).** Kind: presignalling cut (one clause).
   - Old: "Across temperatures a = a_0(T − T_c), which will serve as a family of conditions."
   - New: "Across temperatures a = a_0(T − T_c)."
   - Reason: the clause announces the item "Two conditions", which says it: "Temperatures are conditions with
     θ = (a_0, T_c, b, c, k) and ρ_T(θ) = (a_0(T − T_c), b)."
   - Checked: the formula is kept in both places.

4. **Proof of Proposition 1, step "Non-identification" (l. 357).** Kind: a restatement of the clause being proved.
   - Old: "… nor on its meet with any V (Definition 4): no reduced observable identifies θ within its fibre, locally
     or globally."
   - New: "… nor on its meet with any V (Definition 4), which is (ii)."
   - Reason: clause (ii) of the statement, ten lines above, reads "θ is not identified within its fibre by any of
     them, locally or globally".
   - Checked, ⟦HAND⟧: Definition 4 ends "A parameter is identified, or locally identified, within A when the identity
     map is", so the sentence kept gives (ii) for the fibre (globally) and for its meet with every V (locally).
     "locally or globally" stays in the statement.

## Part 2, presentation: changes (old → new)

One recast, on the text as it stood after Part 1.

5. **Definition 2, the least singular value (ll. 158–160).** Kind: re-lay-out inside a definition; content identical.
   - Old: the display "κ = 1/σ_min(J_π),  J_π = (I − P)J_1 ." and then "To first order J_π Δπ is the part of the change
     in the statistic that no retuning Δt can undo, and σ_min(J_π) = min_{‖Δπ‖=1} ‖J_π Δπ‖ is the least such change
     per unit of Δπ, the smallest of its dim Π singular values."
   - New: the display "κ = 1/σ_min(J_π),  J_π = (I − P)J_1,  σ_min(J_π) = min_{‖Δπ‖=1} ‖J_π Δπ‖ ." and then "To first
     order J_π Δπ is the part of the change in the statistic that no retuning Δt can undo, and σ_min(J_π) is the least
     such change per unit of Δπ, the smallest of its dim Π singular values."
   - Reason: the formula that defines σ_min stood as the subject of a sentence of gloss. It now stands with the two
     formulas it completes, and the sentence is words only. This sentence is the recall of 2026-12-07; the notation
     pass of that morning (candidate 1) had left Definition 2 before the recall was added.
   - Checked:
     - The formula is moved whole; no symbol is added.
     - ⟦HAND⟧ "To first order" opens the same sentence and governs the same clause. The identity for σ_min is exact
       linear algebra and carried no "to first order" of its own in the old sentence either: there it was the
       subject, and "the least such change" took the first order from "such".
     - The footnote to "the condition number of the fit" and the numbered display (condg) are unchanged. No equation
       number moved (all 78 labels keep their numbers, by a comparison of the two `.aux` files).
     - Rendered p. 4 looked at: the display fits on one line with room on both sides; no overfull box.
   - Fallback: put the formula back in the sentence.

The newest footnotes hold four formulas in running prose (Dg I⁻¹Dgᵀ twice, κ_g² = Dg M⁻¹Dgᵀ, T^{-1/2}). Each is short
and has its words beside it. "The square root of the largest eigenvalue of" and "the inverse square root of the
smallest eigenvalue of" could only be shortened with an eigenvalue symbol, which the paper does not have. Left.

## Examined and left (one line of why)

Forchini and Hillier, and the other new credits:
- **Footnotes to κ_g and to "They measure Θ_U(y) per unit of U" (ll. 161, 167).** The source's Definition 2 (largest
  change per unit radius) and its Theorem 5 (the smallest ball that holds the image) are one fact in two forms. Each
  footnote hangs on the sentence it credits; a pointer in place of the second would be about 24 words of mine for 31
  of the text, and would have to keep "to first order" and "in none smaller".
- **Footnote in "The whole record", the clause on Thm 5 (l. 613).** Thirteen words that say "radius", which is the
  point of that footnote (a variance on one side, a diameter on the other). A pointer is not shorter.
- **Footnote to Proposition 4 (l. 581).** Its repeats of Definition 2's and Lemma 1's footnotes are already pointers
  of five to nine words with their own locators. "Stated without proof" is kept in both places.
- **The two footnotes on the instrumental-variables model (ll. 550, 581).** Two facts (p. 17; Thm 11, p. 16), each
  at the statement it credits.
- **Pötscher's read-depth mark, three times** (the Opening's `\CHECK`, and "of the working-paper version" in two
  locators). They are locator text.
- **The three footnotes to Molinari (ll. 427, 447, 451).** "By the definition of the region [§1.1]" occurs twice,
  five words, each time as the warrant of a different sentence.

Long footnotes (item 2 of the brief). Read clause by clause: the footnotes at ll. 138, 161, 227, 335, 347, 366, 398,
419, 453, 550, 581, 613. Every clause is a credit, a locator, a hypothesis of the source or a read-depth mark. None
shortened.
- **l. 366, the two quotations from Fillion and Moir.** They say nearly the same; each has its own locator and is the
  evidence of the read.
- **l. 161, "who approximate the posterior of the quantity without computing that of the parameter".** It says what
  the cited theorem does.
- **ll. 335 and 421, labels that repeat the sentence they hang on.** The "Topic: owner" form is the convention of the
  footnotes pass of 2026-12-03.

Statements made in two places:
- **Limits, last paragraph (l. 681): cut, then put back.** "(leakrate) holds in the regime its case in §4.2 gives:
  ε√T large for a coarse record, εT large for a continuous one." The clause after the colon repeats the two items of
  §4.2 ("It is valid, and g resolved, once ε√T is large"; "… once εT is large") beside a pointer to them, and it was
  cut. It is the condition under which (leakrate) holds, and the brief says to cut no condition of a statement; a
  pointer is not the condition. Restored. The text is byte-identical to the snapshot there. With it cut the paper
  built at 26 pages; see "Counts".
- **§2.1, Nolen and co-authors' model error for a random fine scale, against §4.4.** The same fact twice. The clause
  in §2.1 is what its locator [§5] supports; cut, the locator would hang on the paper's own line "What it does to the
  record is the leak". Left whole. The paragraph is also the dictionary the Opening leans on.
- **§2.5, "A prediction is a claim, 𝓕(u) in Nolen … and g(θ) here".** Repeats the dictionary of §2.1 in seven words;
  it is where the Opening sends the reader for the prediction, and how the Opening is anchored is not for this pass.
- **The Conclusion.** It answers the Opening's three questions and restates by design. Not touched.
- **"The leak does not reach, or only shifts the reduced coefficients"** (§4.1; §4.2 after (efficient); §4.2 "Where
  D_ker g lies in the range …"; Limits, item 2; Conclusion). Each has a different subject (the grade, Ĩ_ker, the range
  of L_⊥, the reach, the claim). The passes of 2026-12-04 and 2026-12-07 tried §4.1 and put it back.
- **"Not structural"** (§4.1, "sloppy does not mean structurally unidentifiable"; §4.3, the vocabulary paragraph).
  The first is about the grade before the blocks are defined, the second maps case (ii) to the field's terms, each
  with its own citation.
- **The regimes** (§4.2, twice; Limits, item 1, a pointer). §4.2 states them once per case and once as weak,
  semi-strong and strong identification; the second is the comparison with the literature.
- **§4.2, "That figure rests on … a conjecture".** Restored after the 2026-12-04 pass, where the cut was put to the
  author's veto. Not touched.
- **§1.4, "Its statistic differs from the system's own value by the sampling variability, by at most U at the stated
  level of confidence".** It applies the definition of U from §1.2; it is the step that "So equality cannot test a
  fit" rests on.
- **§1.4, "A claim is the same across Θ_0(y) to first order exactly when Dg vanishes on ker J", against Lemma 1.**
  Two statements: one about the level set, one about κ_g.
- **"Unless said otherwise it is the full model" (§2.1) and "Proposition 4 concerns a fit of the full model"
  (§4.4).** The second is nine words and turns the subsection.
- **The counterexample g = θ_2² in three places** (after Lemma 1; proof of Proposition 2; after Proposition 4). Each
  is the witness for a different statement.
- **§4.3, "For a coarse record (§4.2) L is fixed as ε → 0 and ε κ_g → c_g", against Proposition 4(ii).** The statement
  cannot change; the sentence sets up the contrast with the continuous record.
- **§4.3, "Let ‖JΔθ‖² = Δθᵀ I_1 Δθ" before a display that begins JᵀJ = I_1.** The sentence is the hypothesis in the
  form of §1.4; the display is in the form Proposition 4(ii) cites. Left by the 2026-12-07 pass too.
- **§1.3 and Appendix A.1, "a structured backward error" said in both.** The short form at first use, the derivation
  and the credit for the term in the appendix. Moving the credit is a structural choice.
- **Proposition 2, "(at ε = 0 every statistic is a reduced observable, so this is the whole hypothesis)", and the same
  words in its proof.** The first is in a statement; the proof needs the second.
- **Limits, first paragraph, "Propositions 1 to 3 are stated at ε = 0 …".** Restates hypotheses; that is what the
  section is for.
- **Example C, "With μ known the scaling is fixed. One interventional condition therefore cuts the scaling direction
  of the fibre entirely."** Reason, then consequence.

Words (item 4 of the brief):
- A search for hedges and fillers (in fact, indeed, note that, clearly, simply, essentially, very, quite, however,
  moreover, in other words, recall that, as noted, and others) found none outside quotations and "rather than".
- **Appendix, first sentence, "are listed … are listed there too".** Four words to gain by rewriting the author's
  sentence.

Presentation (Part 2), found on the scan and left:
- **Example C, ρ(θ) with its four combinations, inline.** A display would cost two lines and is not "no longer".
- **§3, the information of the joint experiment, inline.** It was a numbered display, (jointmetric), until an earlier
  pass took it inline.
- **Proof of Proposition 4, Case (ii), "the supremum of |D_𝒞g u_1 + w u_2| over u_1ᵀAu_1 + ε²u_2ᵀL_⊥u_2 ≤ 1".** One
  formula with its constraint in a proof step; a display adds two lines.
- **§1.3, the recalls before and after (pathdistance).** A display needs symbols for the two distributions and their
  ratio, which the paper does not have.
- The candidates the 2026-12-07 pass left as prose were not reopened.

Seen and not edited, for the author: in Example C, "Proposition 2 applies off that set. It contains the scaling …",
"It" is the fibre, two sentences back, and reads at first as "that set".

## Not preserved to the letter (look here first)

1. **Change 1 (proof of Proposition 4).** The proof no longer proves the finite/infinite criterion; it cites Lemma 1
   for it. Points to confirm: the lemma's sentence is for g with values in ℝ^q "at a point", the proposition's g is
   scalar "at θ"; "for a scalar g" no longer appears in the step; the two later uses of "the first step" still read
   correctly.
2. **Change 5 (Definition 2).** A formula moved from a sentence into the display of a definition. Confirm that "To
   first order" still has the scope it had.
3. **Change 4 (proof of Proposition 1).** "no reduced observable identifies θ within its fibre, locally or globally"
   is replaced by "which is (ii)". Confirm that the sentence kept, with the last sentence of Definition 4, gives
   clause (ii) as worded ("by any of them").
4. **Change 2 (§2.3).** The reason why (fisher) holds exactly at ε = 0, the chain rule, now appears only in the proof
   of Proposition 1, not where (fisher) is first displayed.
5. **Change 3 (Example B).** The setup sentence now ends at the formula; the first mention that temperatures are
   conditions is in the item "Two conditions".

No citation, locator or credit was moved or reworded. No footnote changed.

## Mechanical check (snapshot against new)

`~/.claude/jobs/898b1db8/tmp/concision/scripts/mech2.py`; counts, not sets. It extends the script of the earlier
passes: citation keys and optional locator arguments are also counted on their own; numbers are counted a second time
as every digit string, whatever precedes it (the earlier regex skips the digits of "§5.3"); locators written in prose
are counted by kind; the protected regions are compared byte for byte. Every difference in its output is listed
below with the change that makes it. Output: `~/.claude/jobs/898b1db8/tmp/concision/mech_final.txt`. The script is
mine and was not checked by a second reader; it was run once on the snapshot against itself (no difference reported)
before any edit.

- **Preamble:** identical.
- **Footnotes as printed:** 40 → 40 (38 `\footnote` and 2 `\CHECK` in the body; 1 `\CHECKin` inside a footnote).
  All 40 bodies byte-identical.
- **Citations (command + locators + keys):** 109 → 109; none lost, none gained.
- **Citation keys:** 118 → 118; none lost, none gained.
- **Optional locator arguments:** 79 → 79; none lost, none gained, none moved.
- **Labels:** 78 → 78; none lost, none gained.
- **`\ref`/`\eqref`:** 236 → 236. `\eqref{eq:fisher}` 6 → 5 (change 2). `\ref{lem:bound}` 0 → 1 (change 1). Every
  target referred to before is still referred to; every target has its label.
- **`\path`:** 24 → 24; none lost.
- **Numbers, earlier regex:** 840 → 840; none lost, none gained.
- **Numbers, every digit string:** 1177 → 1176. Lost: one "0", the `\neq0` of the sentence cut in change 1 ("If
  Dg n ≠ 0 for some n ∈ ker J"). None gained.
- **Locators in prose:** `\S` followed by a number 43 → 43; named (Thm, Cor., Def., Remark, Lemma, Assumptions,
  Table, Fig., ch., clauses, Result) 45 → 45; pages (p., pp.) 38 → 38; equation numbers in parentheses 57 → 57. None
  lost, none gained.
- **`\CHECK` and `\CHECKin` marks:** 3 → 3.
- **Phrases, fewer** (each accounted for):
  - "locally or globally" 2 → 1 (change 4; it stays in the statement);
  - "under that hypothesis" 2 → 1 and "chain rule" 2 → 1 (change 2; both stay in the proof of Proposition 1);
  - "vanishes on" 7 → 6, "scalar" 4 → 3, "bounded" 9 → 8, the last inside "unbounded" (change 1).
- **Phrases, unchanged:** "coarse" 16, "continuous" 28, "to first order" 14, "first order" 20, "to leading order" 7, "leading order" 10, "ε=0" 32,
  "ε>0" 3, "positive definite" 11, "checked numerically" 13, "as checked numerically" 2, "checked symbolically" 1,
  "assumed expansion" 4, "assumed and not derived" 1, "stated without proof" 2, "need not be" 2, "held fixed" 3,
  "at this order" 3, "same check" 1, "roughly" 1, "only shifts" 5, "if and only if" 11, "exactly when" 5,
  "at least" 3, "with equality" 4, "enters only through" 1, "for a slow--fast reduction" 1, "whole of a" 5,
  "blocks fixed" 2, "efficient information" 3, "limiting risk" 1, "returns no value" 1, "injective" 19,
  "constant rank" 15, "stationary" 15, "ergodic" 1, "independent" 10, "nonsingular" 8, "singular" 18,
  "at the stated level of confidence" 3, "on a neighbourhood" 6, "not decided here" 1, "conjecture" 6,
  "by my reading" 1, "working-paper version" 3, "preprint" 1, "Monte Carlo" 3, "up to the leak" 3, "by hand" 1,
  "pre-registered" 1, "differentiable" 16, "smooth" 3, "Lipschitz" 2, "in general" 2, "at a point" 3.
- **Protected regions, byte-identical:** the Opening; Definition 3 with the paragraph that holds the results array;
  Figure 2 with its caption; the diagram of §2.2; Figures 1 and 3 with their captions; the sentence of §2.6 on the
  details and its display; all three captions. `refs.bib` is byte-identical to the copy taken before the pass.
- **Statements:** of 6 definitions, 1 lemma, 4 propositions, 1 conjecture and 1 remark, one differs: Definition 2
  (change 5).
- **Displays:** 41 `equation`, 43 unnumbered, 7 `array`, 3 `cases`, 1 `gather`, 1 `gather*`, 1 `alignedat`,
  1 `tikzcd`, before and after. None added, none removed.
- **Full diff against the snapshot, read once:** six hunks on six source lines (old ll. 158, 160, 335, 357, 584,
  840). Change 5 is two of them. Nothing else differs.

## Counts

| | before | after |
|---|---|---|
| pages (XeLaTeX) | 27 | 27 |
| body | pp. 1–19 | pp. 1–19 |
| appendix | pp. 20–24 | pp. 20–24 |
| references | pp. 25–27 | pp. 25–27 |
| `wc -w core.tex` | 13912 | 13844 |
| source lines | 887 | 887 |

Source words by section, before → after: Opening 587 → 587; Backward error 2149 → 2150; A reduction 3331 → 3309;
Several conditions 950 → 950; A leak 3178 → 3139; Limits 481 → 481; Conclusion 304 → 304; Examples 2806 → 2798.

The pass removes 68 source words, 0.5 %. The page count does not move.
- Before and after, the last two lines of the Conclusion stand alone on p. 19, and the appendix opens on p. 20.
- The lines saved by changes 2 and 4 are on p. 8 and those of change 1 on p. 15. §2.5 now opens at the foot of p. 8
  and not on p. 9. The saving does not reach p. 18: its first line is the same before and after.
- Observed on the way: with the clause of Limits cut (see "Examined and left") the build was 26 pages. That one
  line on p. 18 let the last paragraph of the Conclusion end there, with about three lines to spare. Body pp. 1–18,
  appendix pp. 19–23, references pp. 24–26. The clause was restored for its content, not weighed against the page.
- So the 27th page hangs on one line of pp. 17–18 (§4.4 from "The focused information criterion", Limits, the
  Conclusion). This pass found no line there that the rules allow it to cut.

## Build

- **Command:** in `paper/`, `TMPDIR=~/.claude/jobs/898b1db8/tmp/ latexmk -xelatex -interaction=nonstopmode
  -halt-on-error core.tex`, under a 400 s alarm. Exit 0. Run twice in `paper/`; the second run is of the final
  source. Before them, three clean builds in scratch folders (the snapshot; after Part 1 and after Part 2, both with
  the clause of Limits cut).
- **Errors and references:** none; no undefined or multiply defined reference or citation.
- **Overfull boxes:** the three of the baseline and no other: 0.11 pt (the Remark's display in §3), 2.2 pt and
  12.3 pt (bibliography).
- **Equation and section numbers:** unchanged, all 78 labels (comparison of the `.aux` files of the snapshot's build
  and the final build); one label is on a different page.
- **Pages rendered and looked at:** 4 (change 5), from the build after Part 2; the source of that page is the same in
  the final build. Page 18 was looked at with the clause cut. The other changes, and the last lines of pp. 18 and 19
  of the final build, were read in the text extracted from the PDF.
- **`paper/core.pdf`** is rebuilt in place by the command and matches the final source. No backup file was made in
  the project. Nothing was committed.

## After the whole read (2026-12-08)

- The cut in §2.3 ("In exact form, under that hypothesis, (12) is the chain rule for Fisher information") was
  reverted: the whole read found the display (12) left with no reason where it is shown
  (`notes/WHOLE_READ_2026-12-08.md`, P4). The other three cuts and the recast stand.
- The scripts of this pass (`mech2.py`, `fn.py`) are copied to `notes/whole_read_2026-12-08/`; the paths above point
  to a scratch folder that does not last.

