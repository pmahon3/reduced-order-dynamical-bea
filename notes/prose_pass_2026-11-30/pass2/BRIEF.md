# Brief: credit into per-section notes, scope into standing assumptions

## The paper
`/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex` (XeLaTeX), titled "Backward Error
Analysis of Reduced-Order Dynamical Models". It is an exposition note: it says it is "assembled from known pieces".
Read the whole file once first, so you know where each symbol, label and term is defined. Do NOT edit it.

Your section has been extracted to `<ID>.in.tex` in this directory. Write `<ID>.out.tex` (the replacement) and
`<ID>.record.md` (the record) in this directory, and nothing else anywhere.

The paper has just had one prose cut, recorded in
`/Users/pmahon/Research/Statistics/identification-through-reduction/notes/prose_pass_2026-11-30/`. Do not undo it.
This pass changes two conventions.

## Change 1: credit goes to a "Notes and references" paragraph at the end of the section
This follows expository numerical analysis texts (Higham's *Accuracy and Stability*, for example, ends each chapter
with "Notes and References").
- At the very end of the section, after its last subsection, add exactly:
  `\paragraph{Notes and references.}` followed by one paragraph, or a few short ones.
- Move every `\parencite`/`\textcite` from the running text into the notes, with its `\CHECK{...}` mark verbatim
  right after it. Each note entry names the item it credits by its symbol, equation number or a two-to-four-word
  name. Then comes the citation, with locator, exactly as it was, and then the mark if any. Example:
  `Structured backward error \eqref{eq:structured}: \textcite[(2.1)]{higham1992}.`
  Merge entries that cite the same source for the same item. Order the entries by first appearance.
- In the body, the sentence that carried the citation keeps only its mathematical content. If its only job was
  credit ("None of this is new. It is X of Y…"), it moves whole into the notes. Do not leave "(see notes)" pointers.
- **Exceptions, where citations stay put:**
  - inside `figure` captions;
  - inside proofs, where a citation supports a step (e.g. the constant rank theorem `\parencite[Thm 4.12]{lee2012}`);
  - inside statements (Proposition, Definition, Lemma, Conjecture).
  - Section 1, "The concept in numerical analysis", is itself the survey of the standard concept. Keep its citations
    inline, compact, and give it no Notes paragraph.
  - The Opening keeps at most one sentence of related work. Its other citations go into a Notes paragraph at the end
    of the Opening.
- A note may keep a reading or a scope remark about the source when the body carried one, such as "the image under a
  claim is my reading". Keep it short.

## Change 2: scope goes into standing assumptions or into the displays
- If a condition holds for a whole section or subsection (for example "ε = 0", "J has constant rank near θ", "drift
  parameters, the whole state recorded", "without noise"), state it once at the head of that unit:
  `\emph{Standing assumptions.}` followed by one or two sentences. Then delete its repetitions below. Do not add any
  assumption the text does not already make, explicitly or by being needed for the claim as worded.
- Where words carry an order of approximation ("up to the leak", "to first order", "at leading order"), prefer
  `+O(\epsilon)`, `+o(\|\Delta\theta\|)` and similar inside the display, if the display exists and the order is
  stated in the text. Do not invent orders.
- **Do not edit the text of any `proposition`, `definition`, `lemma` or `conjecture` environment**, not even to cite
  a standing assumption. They stay byte-identical. Proofs may be edited only to remove a scope sentence now covered
  by a standing assumption, or to move a citation that is not a step's support.

## Change 3: surface gaps; do not fix them
The author wants gaps surfaced. For every proposition, lemma and nontrivial claim in your section, check this:
**does the hypothesis the proof uses appear in the statement, or in a standing assumption that the statement sits
under?** Record each gap in the record file:
- what is used;
- where it is used;
- what is missing;
- a minimal proposed repair, as exact LaTeX.

Do not apply the repair. If a standing assumption you wrote would close a gap in a statement's meaning, do not
write it. Record it as a gap instead: statements change only on the author's word.

## Hard rules (unchanged from the last pass)
- Every `\label` stays, attached to the same thing; never delete a labelled object. Every citation key and every
  `\CHECK{...}` mark in the input appears in the output exactly once or more, with its locator unchanged.
- Figures, tables, `tikzpicture` and `\includegraphics` stay untouched. So do headings and their labels.
- The author's voice: short sentences, few commas, active voice, no metadiscourse ("we", "in this section", "note
  that"). No new terms and no new mathematics.
- No `\NEW{}` and no colour marks. The LaTeX must be valid.

## `<ID>.record.md`
1. Words of running prose before and after (outside displays, statements, proofs and the Notes paragraph), and the
   Notes paragraph's word count.
2. Every citation moved: from where to which note entry.
3. Every standing assumption written: its text, and each sentence or clause it replaced.
4. Every order-notation change: old words, new display.
5. **Gaps**, numbered, as specified in Change 3.
6. Anything else that looked wrong (Flagged).

Your final reply is short: the paths, the counts, and the Gaps list in one line each.
