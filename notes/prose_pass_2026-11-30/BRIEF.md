# Brief: a prose cut of one section of a mathematical note

## The paper
`/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex` (XeLaTeX). It is an exposition note
titled "Backward Error Analysis of Reduced-Order Dynamical Models". Read the whole file once first, so you know where
each symbol and label is defined. Do NOT edit it. Your section has been extracted to `<ID>.in.tex` in this
directory. You write `<ID>.out.tex` (the replacement) and `<ID>.cuts.md` (the record) in this directory, and nothing
else anywhere.

## The author's complaint, in their words
"theres just way to much prose exposition in general. If that much explanation needs to be done then the math isnt
doing a very good job speaking for itself." They want a mathematical essay: numbered displays carry the content, and
short sentences link them. §2 ("The definition") already went through one pass. Look at its §2.2 and the end of §2.3
for the target style, and still cut it further by the standard below.

## The standard: a sentence stays only if it does at least one of these
1. **States a condition, hypothesis or scope that is not in a display.** Keep it, as short as possible. Better: move
   it into the display or into the hypothesis of the statement it qualifies, if that statement is NOT a Proposition
   or Conjecture (see the hard rules).
2. **Gives credit**: a `\parencite`, `\textcite` or named owner. Keep the citation and its `\CHECK{...}` mark verbatim.
   The sentence carrying it may shrink to what the source is cited for.
3. **Argues for a choice** (why this definition, why a statistic, why a tolerance, why every backward error). Keep
   the argument, shortened.
4. **States a claim that no display states**, and the claim is needed later. Prefer to turn it into a display.

Everything else goes:
- **An argument written in words** becomes a chain of displays with one linking word between them ("so", "by (x)",
  "hence"). Only write a display that states exactly what the words already said. Do not add any new mathematics.
- **A gloss** (a sentence repeating a display in words, or saying what something "means") is deleted.
- **Signposts, forward pointers and summaries** ("This is the rate at which…", "§4 shows…", "In practice…") are
  deleted unless they carry a condition.
- **Examples in the body** that duplicate Appendix A are cut to a pointer `(Appendix~\ref{...})`, unless the example
  is the only support of a claim (then keep it short).

## Hard rules
- **Propositions, the Conjecture, Definitions and Lemma 1: the text inside `\begin{proposition}...\end{proposition}`,
  `\begin{conjecture}`, `\begin{definition}` and `\begin{lemma}` stays word for word.** You may tighten proofs: cut glosses, turn worded
  steps into displays. Every step of a proof must survive. If a proof step looks wrong or a hypothesis looks missing,
  do NOT fix it: record it in the cuts file under "Flagged".
- **Every `\label{...}` stays**, attached to the same thing. Every `\ref`/`\eqref` target that exists today must still
  exist after the whole paper is reassembled, so never delete a labelled equation, figure, table or statement. If a
  labelled equation sits in a paragraph you cut, keep the display with one sentence.
- Figures, tables, `tikzpicture` and `\includegraphics` blocks: untouched, captions included.
- Section and subsection headings and their labels: untouched. A subsection may become very short. Do not merge or
  reorder subsections.
- Keep the author's voice: short sentences, few commas, active voice, no metadiscourse ("we", "in this section",
  "note that", "it is worth"). Do not introduce new terms. Define nothing new.
- No `\NEW{}` or any colour or marking of changed text.
- Keep LaTeX valid: balanced braces, environments closed, `$...$` paired.
- Aim at roughly half the running prose of your section, measured outside displays. Do not reach it by deleting
  conditions, credit or arguments for choices. If the honest result is less of a cut, say so.

## `<ID>.cuts.md`: the record
1. Word counts of the running prose before and after (outside displays, statements and proofs, if you can count it).
2. A table with one row per paragraph of the input. Columns: first words of the paragraph; what happened (kept /
   shortened / converted to displays / cut); and for every sentence removed, its category (gloss, signpost,
   duplicate of appendix, argument moved to display).
3. **"Conditions kept"**: every condition, hypothesis or scope sentence in the input, and where it now lives.
4. **"Credit kept"**: every citation in the input, and confirmation that it is in the output.
5. **"Flagged"**: anything that looked wrong, unsupported or missing. You report these; you do not fix them.

Your final reply is short: the two files' paths, the before and after word counts, and the Flagged list.
