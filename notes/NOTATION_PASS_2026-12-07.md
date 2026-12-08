reviewed: false

# Second notation pass on `paper/core.tex`, 2026-12-07

Dense prose that carries mathematical reasoning is recast as displays. No statement, hypothesis, number, citation,
locator, label or cross-reference changed. Snapshot before the pass:
`~/.claude/jobs/898b1db8/tmp/notation2/core_before_notation2.tex` (outside the project). Format and discipline:
`notes/NOTATION_PASS_2026-12-04.md`.

Result: 5 recasts, in four hunks of the source (changes 1 and 2 were one source line). Pages 25 → 26.

Rule applied to every recast: each inline formula and each qualifier of the old passage appears in the new one, and the
new one holds no formula that the old one lacks. Four departures, all listed under "Not preserved to the letter":
one derived formula (change 1), one symbol set beside its name (change 2), "this equals" written as
$\kappa_g^2=$ (change 3) and "it is" written as "$L_\perp$ is nonsingular" (change 2).

## Changes (old → new)

1. **§4.2, coarse record: the blocks as moments of the scores** (candidate 6). Kind: recast. **Holds the one derived
   formula of the pass.**
   - Old: "With ℓ the vector of the $\ell_v$ over a basis of $\ker D\rho$, $C=\mathbb E[\ell s^\top]$,
     $L=\mathbb E[\ell\ell^\top]$, and $L_\perp$ is the covariance of the leak score after regression on the reduced
     scores."
   - New: "With ℓ the vector of the $\ell_v$ over a basis of $\ker D\rho$," then the display
     `C=E[ℓ s^⊤],   L=E[ℓ ℓ^⊤],   L_⊥=E[(ℓ − C I_C^{-1} s)(ℓ − C I_C^{-1} s)^⊤].`
   - Reason: three second moments, the third given in words. The residual $\ell-C I_{\mathcal C}^{-1}s$ shows at sight
     why $L_\perp=L-C I_{\mathcal C}^{-1}C^\top$, the display above the list.
   - Derived formula: $L_\perp=\mathbb E[(\ell-C I_{\mathcal C}^{-1}s)(\ell-C I_{\mathcal C}^{-1}s)^\top]$ stands for "the
     covariance of the leak score after regression on the reduced scores". It uses only symbols of the same display and
     of the display of $L_\perp$ above the list.
   - Checked:
     - ⟦HAND⟧ The regression of ℓ on $s$ has coefficient $\mathbb E[\ell s^\top]\,\mathbb E[s s^\top]^{-1}=C I_{\mathcal C}^{-1}$:
       the sentence before gives $s$ covariance $I_{\mathcal C}$, and a score has mean zero. The residual is
       $\ell-C I_{\mathcal C}^{-1}s$. It has mean zero, so its covariance is its second moment,
       $L-2C I_{\mathcal C}^{-1}C^\top+C I_{\mathcal C}^{-1}C^\top=L_\perp$.
     - Numerically, on five random centred samples: the second moment of $\ell-C I_{\mathcal C}^{-1}s$, and the residual
       covariance of a least-squares fit of ℓ on $s$ by `numpy.linalg.lstsq`, each equal $L-C I_{\mathcal C}^{-1}C^\top$
       to $10^{-14}$ (`~/.claude/jobs/898b1db8/tmp/notation2/residual_identity.py`). This checks the identity, not the
       paper's claim about scores.
     - The formula rests on the leak score having mean zero. The paper's own sentence rests on it too: with
       $L=\mathbb E[\ell\ell^\top]$, a residual covariance equal to $L-C I_{\mathcal C}^{-1}C^\top$ needs it.
     - $I_{\mathcal C}^{-1}$ exists: the paragraph before assumes $I_{\mathcal C}$ positive definite, and the display of
       $L_\perp$ above the list uses the same inverse.
     - The sentence before ("To leading order the score of a unit length of record is … with covariance
       $I_{\mathcal C}$") is unchanged.
   - First written with `\operatorname{Cov}`. The paper has no such operator and it would have been used once, so the
     formula was rewritten with $\mathbb E$.
   - Fallback if the author prefers no derived formula: end the display at $L$ and restore "and $L_\perp$ is the
     covariance of the leak score after regression on the reduced scores."

2. **§4.2, coarse record: when $L_\perp$ is nonsingular in the linear pair** (candidate 6; reverted for page count on
   2026-12-04). Kind: recast.
   - Old: "$L_\perp$ need not be nonsingular: in a linear slow–fast pair with one kernel coordinate it is with the slow
     noise level known, while with that level a free reduced coefficient the leak only shifts the reduced coefficients
     at this order and the efficient information is of order $\epsilon^4$ (checked numerically,
     `notes/blocks_reversal/`)."
   - New: "$L_\perp$ need not be nonsingular. In a linear slow–fast pair with one kernel coordinate (checked numerically,
     `notes/blocks_reversal/`)," then a two-row array:
     - the slow noise level known: $L_\perp$ is nonsingular;
     - that level a free reduced coefficient: the leak only shifts the reduced coefficients at this order, and the
       efficient information $\tilde I_{\ker}$ is of order $\epsilon^4$.
   - Reason: two cases folded into "it is with … while with …".
   - Checked:
     - "it is" read as "it is nonsingular": the only reading the colon after "need not be nonsingular" allows.
     - The second row gives the paper's two statements and no value for $L_\perp$.
     - $\tilde I_{\ker}$ is the symbol `(efficient)` gives "the efficient information"; the words are kept beside it.
     - "(checked numerically, …)" closed the sentence and so covered both cases. It now sits in the lead, before both
       rows. The `\path` is outside the display.
     - The next sentence ("In that pair the constant $L$ is not uniform in $\tau_{\mathrm s}$ … roughly as
       $1/\tau_{\mathrm s}$ … meets the second case at $\tau_{\mathrm s}\sim\epsilon$ (same check).") is unchanged.
       "The second case" there is the continuous record, as everywhere in the paper. It now stands under a two-row
       display, whose rows are not called cases.

3. **Proposition 4, statement, item (ii)** (candidate 7; reverted for page count on 2026-12-04). Kind: re-lay-out of a
   statement; content identical.
   - Old: `(split)`, then "If $D_{\ker}g=0$ this equals $D_{\mathcal C}g\,(A-C^\top L^{-1}C)^{-1}D_{\mathcal C}g^\top$.
     Here ε enters only through the blocks, and the value is at least that of (i), with equality if and only if
     $D_{\mathcal C}g\,A^{-1}C^\top=0$. If $D_{\ker}g\neq0$ then $\epsilon\kappa_g\to(D_{\ker}g\,L_\perp^{-1}D_{\ker}g^\top)^{1/2}$
     as ε→0 with the blocks held fixed, which is $c_g$ of a coarse record, (coarse), when $J^\top J=I_1$."
   - New: one `gather`. Line 1 is `(split)`, unchanged but for its final stop, now a semicolon. Below it, unnumbered,
     a two-row array:
     - $D_{\ker}g=0$: $\kappa_g^2=D_{\mathcal C}g\,(A-C^\top L^{-1}C)^{-1}D_{\mathcal C}g^\top$, where ε enters only through
       the blocks; the value is at least that of (i), with equality if and only if $D_{\mathcal C}g\,A^{-1}C^\top=0$;
     - $D_{\ker}g\neq0$: $\epsilon\kappa_g\to(D_{\ker}g\,L_\perp^{-1}D_{\ker}g^\top)^{1/2}$ as ε→0 with the blocks held fixed,
       which is $c_g$ of a coarse record, (coarse), when $J^\top J=I_1$.
   - Reason: two sub-cases with five statements between them, run through three sentences.
   - Checked:
     - "this equals" referred to $\kappa_g^2$ of `(split)`; the array writes $\kappa_g^2=$.
     - "Here" referred to the $D_{\ker}g=0$ value (the proof: "and ε has cancelled"); it stays on that row.
     - The labels (i), (ii) and `eq:split` are kept, and the sub-cases are unlabelled. `(split)` is still (25) and
       `(forwardrho)` (26).
     - The proof, §4.3, Limits, the Conclusion and the results array of Definition 3 cite "(i)", "(ii)" and
       "Proposition 4(ii)"; none cites a sentence of the statement by position (grep).
   - Item (i) was also laid out as two rows, for a parallel layout, and put back: it is two short clear sentences.

4. **§4.4, the limiting risks of the two fits** (candidate 9). Kind: recast.
   - Old: "… the two fits are the criterion's narrow and wide models: the reduced fit has limiting risk
     $\tau_0^2+(\omega^\top\delta)^2$ with $\delta=\sqrt T\,(k-k_0)$, the full fit $\tau_0^2+\omega^\top Q\,\omega$
     \parencite[(3.1)]{claeskens2003}."
   - New: "… the two fits are the criterion's narrow and wide models, with limiting risks
     \parencite[(3.1)]{claeskens2003}" then a two-row array:
     - the reduced fit: $\tau_0^2+(\omega^\top\delta)^2$, $\delta=\sqrt T\,(k-k_0)$;
     - the full fit: $\tau_0^2+\omega^\top Q\,\omega$.
   - Reason: two risks to be compared term by term, in one sentence. Stacked, they show the one term that differs.
   - Checked:
     - The citation and its locator (3.1) covered both risks at the end of the sentence. It now stands before both.
     - The conditions before ("Where the reduced model is that slice, for $g\in\mathcal A_\rho$") and the sentence after
       ("For $g\notin\mathcal A_\rho$ the reduced fit returns no value.") are unchanged.
     - No formula was added or dropped.

5. **Conclusion, "The mismatch": the order of the condition number by kind of record** (candidate 11). Kind: recast.
   - Old: "… the finite condition number (split): of order 1/ε for a statistic with the blocks fixed (Proposition 4);
     for a slow–fast reduction, of order 1/ε for the whole of a coarse record, under the assumed expansion of the score,
     and 1/√ε for the whole of a continuous one, as checked numerically (§§4.2, 4.3)."
   - New: "… the finite condition number (split), of order" then a three-row `cases`:
     - 1/ε, for a statistic with the blocks fixed (Proposition 4);
     - 1/ε, for the whole of a coarse record, under the assumed expansion of the score;
     - 1/√ε, for the whole of a continuous one, as checked numerically;

     then "the last two for a slow–fast reduction (§§4.2, 4.3)."
   - Reason: three cases, each with its own warrant, in one sentence. Same layout as the reach in §4.3.
   - Checked:
     - "under the assumed expansion of the score" is on the coarse row only. "as checked numerically" is on the
       continuous row only.
     - "for a slow–fast reduction" and "(§§4.2, 4.3)" covered the coarse and continuous clauses and not the first. The
       closing phrase gives them that scope.
     - "(Proposition 4)" stays on the first row. The conditions before ("$D_{\ker}g\neq0$, $L_\perp$ positive definite")
       and the sentence after are unchanged.
     - No formula was added or dropped.

## Considered, left as prose (reason)

The eleven candidates named for the pass, where not recast above:

- **1. Definition 2, the units and the coordinate split.** The units are two cases whose content is words, and the
  norm on the values of $\varphi$ has no symbol; a display would be a table of words. The split is one sentence that
  feeds a display already holding $J_\pi=(I-P)J_1$ and $\kappa$.
- **2. §2.1, the paragraph on class (T).** Three short qualifications in one sentence. A display of the telescoping
  needs indexed reduced models, $\Lambda_m\circ\rho_m$, which the paper does not have and which clash with the
  $\rho_k$, $\Lambda_k$ of §3; a formula for "the kept sum" is likewise not in the paper.
- **3. §2.3, after `(kernel)`.** The inclusion is already in symbols with its qualifier. "Moves $\pi$" as
  $D\pi\,v\neq0$ is a formula the paper does not have ($D\pi$ occurs nowhere). The sentence on the state is a remark
  with one inline formula.
- **4. §3, the joint fibre and the admitted sets.** The three displays are already there. "A union of joint fibres"
  written out repeats the intersection on both sides of an implication and is longer. "Where it is empty …" is a
  reading, not a formula.
- **5. §4.1, the last paragraph.** $L$ and $L_\perp$ are defined two subsections on. $L_\perp$ already has two
  formulas (with $I_{\mathcal C}$ in §4.2, with $A$ in Proposition 4); a display here would give it a third home before
  its definition. Keyed by "the grade reads / a record resolves" it would be a table of words. The 2026-12-04 pass also
  tried this paragraph and reverted.
- **6, the rest of §4.2.**
  - The three blocks after `(blocks)`: a legend of three names, one clause per block. As an array it is a glossary.
  - "The orders below are per unit of the fibre coordinate …": a convention on units. The paper states a shift in the
    power for an unnamed fibre coordinate; an array of shifted orders, or an equality for the block in the ε
    coordinate, would be new formulas.
  - "To leading order the score of a unit length of record is …": two components named in one sentence; it leads into
    the display of change 1.
  - "In that pair the constant $L$ is not uniform in $\tau_{\mathrm s}$ …": qualitative ("grows", "roughly as"), with
    its own check.
  - The continuous-record item: description and one percentage.
- **7, item (i) of Proposition 4.** Two short sentences (tried as two rows, put back; see change 3).
- **8. §4.3, after the proof.**
  - "Where $D\rho$ is onto, every differentiable $g\in\mathcal A_\rho$ has $D_{\ker}g=0$. A $g\notin\mathcal A_\rho$
    can have it at a point …": two short sentences, one per direction, the witness inline.
  - "The two terms of `(split)` depend on …": one line.
  - "The whole record": its formulas are displayed. The two sentences on $D_{\ker}g\neq0$ and $=0$ for a continuous
    record are one per case, and "The display, its limit and this value are checked numerically" points at them by
    position. A grid with the coarse record would need the coarse, $D_{\ker}g=0$ cell, which lives in Proposition 4(ii).
- **9. §4.4, "When a fit of the reduced model recovers its coefficients".** Conditions from the literature with their
  citations, a sentence or clause per setting; the cells would be words.
- **10. Limits, item 1.** The two comparisons are one sentence each and parallel. The reach has no symbol, and "not
  small against" is not an inequality the paper states. "Do not commute" names no quantity; an iterated limit would
  have to choose one.
- **11. Conclusion, "Which model to fit".** A comparison in words and cross-references. An inequality between the two
  condition numbers needs notation the paper does not have.

Found on the scan of the body and appendix, and left:

- **Proposition 2, statement.** Two equivalences, one sentence each, right sides already in symbols.
- **§4.2, "Where $D_{\ker}g$ lies in the range of the case's $L_\perp$ or $L_{\mathrm f\perp}$ …".** One sentence per
  case (also left on 2026-12-04).
- **Lemma 1, end of the proof.** Three cases, one sentence each.
- **Example S, the forward error to first order.** One inline formula with its two parts named.
- **Example A, "Information about the fibre", after the array.** Numeric results of different kinds (agreement of a
  simulation, a ratio, a range, a fit), one sentence each; they do not form one grid.
- **Example C, the leak of the Markov reduction.** Two orders at two frequencies in one sentence, with "leads" and
  "cancel" in words.

## Not preserved to the letter (look here first)

1. **Change 1:** $L_\perp=\mathbb E[(\ell-C I_{\mathcal C}^{-1}s)(\ell-C I_{\mathcal C}^{-1}s)^\top]$ replaces "the
   covariance of the leak score after regression on the reduced scores". A derived formula; it needs the leak score to
   have mean zero, as the paper's sentence did.
2. **Change 2:**
   - "it is" expanded to "$L_\perp$ is nonsingular";
   - "the efficient information" now carries its symbol $\tilde I_{\ker}$;
   - "(checked numerically, …)" moved from the end of the sentence to the lead;
   - the unchanged next sentence says "meets the second case" (the continuous record) directly under a two-row
     display.
3. **Change 3:** "this equals" written as $\kappa_g^2=$; "Here ε enters only through the blocks" attached to the
   $D_{\ker}g=0$ row as "where ε enters only through the blocks"; `(split)` now ends with a semicolon inside a `gather`.
4. **Change 5:** "for a slow–fast reduction" moved from before the two record clauses to after the display, as "the
   last two for a slow–fast reduction (§§4.2, 4.3)".
5. **Change 4:** the citation \parencite[(3.1)]{claeskens2003} moved from after the second risk to before the display.

## Mechanical check (snapshot against new)

`~/.claude/jobs/898b1db8/tmp/notation/mech.py`, the script of the 2026-12-04 pass, counts not sets:

- **Footnotes:** 35 → 35, bodies byte-identical. None sits inside a display.
- **Citations (command + locator + key):** none lost, none gained.
- **`\ref`/`\eqref`, labels, `\path`:** none lost, none gained.
- **Numbers:** none lost. Gained: "2" four times (the row spacing `\\[2pt]` of the arrays) and "1" twice (the exponent
  of $I_{\mathcal C}^{-1}$, twice in change 1).
- **Hypothesis keywords** (ε=0, injective, constant rank, first order, stationary, ergodic, independent, coarse,
  continuous): every count unchanged.

Qualifier phrases, counted in the whole file, before → after:

- unchanged: "positive definite" 11, "checked numerically" 13, "as checked numerically" 2, "assumed expansion" 4,
  "need not be" 2, "which it need not be" 1, "leading order" 10, "to first order" 12, "held fixed" 3,
  "at this order" 3, "same check" 1, "roughly" 1, "only shifts" 5, "if and only if" 11, "at least" 2,
  "with equality" 4, "enters only through" 1, "for a slow--fast reduction" 1, "whole of a" 5, "blocks fixed" 2,
  "efficient information" 2, "limiting risk" 1, "returns no value" 1;
- changed: "nonsingular" 6 → 7 ("it is" written out, change 2).

Formulas, hunk by hunk (`~/.claude/jobs/898b1db8/tmp/notation2/formulas.py` and `reverse.py`):

- old in new: each of the 48 inline formulas and display lines of the four old hunks occurs in the new file;
- new in old: the mathematics of the new hunks that the old hunks lack is the residual formula of change 1,
  $\tilde I_{\ker}$ in change 2, and "$\kappa_g^2=$" before the $D_{\ker}g=0$ value in change 3. Nothing else.

Full diff against the snapshot, read once: four hunks (old lines 526, 551–555, 630, 661). Changes 1 and 2 share the
first. Nothing else differs.

## Counts

| | before | after |
|---|---|---|
| pages (XeLaTeX) | 25 | 26 |
| `wc -w core.tex` | 13140 | 13149 |
| source lines | 853 | 885 |

Before the pass the body ended within a few lines of the foot of page 17. It now runs seven lines onto page 18 (the
end of the Conclusion), and the appendix still opens on a new page. The 2026-12-04 pass reverted changes 2 and 3 for
the page count alone.

## Build

- **Command:** in `paper/`, `TMPDIR=~/.claude/jobs/898b1db8/tmp/ latexmk -xelatex -interaction=nonstopmode
  -halt-on-error core.tex`, under a 300 s alarm. Run four times; the last after the final edit.
- **Errors and references:** none; no undefined reference or citation.
- **Overfull boxes:** the three of the baseline and no other: 0.11 pt (the Remark's display in §3), 2.2 pt and
  12.3 pt (bibliography).
- **Pages rendered and looked at, final build:** 13 (changes 1 and 2), 14 (change 3), 16 (change 4), 17 and 18
  (change 5 and the spill).
- **Equation numbers:** unchanged; one numbered `equation` became one numbered line of a `gather`.
- **Page break:** page 17 ends two lines into the Conclusion's third item ("Which model to fit"); the display of
  change 5 and its closing phrase are whole on page 17.
