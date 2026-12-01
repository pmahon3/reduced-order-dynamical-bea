# A_opening_s1: cuts record

## 1. Word counts (running prose outside displays and math; citations, \CHECK, \ref, \path stripped)

| part | before | after | cut |
|---|---|---|---|
| Opening | 426 | 339 | 20% |
| §1 | 247 | 199 | 19% |
| total | 673 | 538 | 20% |

Short of half, and that is the honest result. The Opening is the question plus the argument for the approach. Nearly
every sentence of §1 is a definition, a condition or a citation. What remains are the forward error, condition number
and parameter-against-claim chain, the scope list, the four-things gap, credit, and the set-aside scope. Each is
category 1, 2 or 3 of the standard.

## 2. Paragraph table

| input paragraph (first words) | what happened | sentences removed or changed, with category |
|---|---|---|
| Opening ¶1 "Fitting a full dynamical model through a reduced one…" | shortened | "A reduced model's regularity, the probability distribution of the records it generates, …" became "The distribution of the records a reduced model generates …". The term "regularity" and its gloss are dropped here because §2.1 is the term's one home (gloss). The separate sentence "Normal forms, Landau free energies, … are all of this kind" is folded into the preceding sentence as an "as for …" scope clause (kept, merged). "use them in reverse and" is cut as a gloss of "draw conclusions about the full model from statistics of the reduced one". |
| Opening ¶2 "Backward error analysis says what is at stake…" | shortened, and one sentence moved | The two sentences "Its backward error is the distance… To first order that is bounded…" are merged into one, with nothing cut. The three sentences "A claim about the model is a functional of its parameters. It inherits a backward error and a condition number of its own. That number is finite… (Proposition~\ref{prop:forward})" moved to ¶3. There they merge with ¶3's duplicate "a claim is a functional of it with a meaning fixed outside the class". "inherits a backward error" is dropped (gloss: the condition number carries the claim). The Lehmann sentence and the orbit sentence are kept verbatim. |
| Opening ¶3 "Stated about the full parameter the theorem proves too much…" | shortened, with the moved sentence from ¶2 merged in | "Relative to a target functional the theorem sorts claims into those the record identifies and those it does not" is cut as a summary of Proposition~\ref{prop:target}. The sorting is now carried by the claim's condition-number sentence that came from ¶2. "Independent measurements and further conditions enlarge the first set" is cut as a summary of §\ref{sub:ex4}. "the reductions under each condition" became "the reductions under each experimental condition", §4's own wording, because the cut sentence was its antecedent. The four-things sentence and the Fisher-metric sentence are kept. |
| Opening ¶4 "A theory that calls the degeneracy a virtue…" | shortened | "A theory that calls the degeneracy a virtue is making a claim about the directions a reduction forgets: that what the system does is the same along them (\S\ref{sub:ex7})" is cut as a signpost and summary. **This is a judgment cut.** It is the Opening's only statement that the system behaves the same along the fibre, and its only pointer to the robustness theories (Haken, Jirsa). It is within the standard because eq:kernelprediction in §\ref{sub:ex7} states it, but the caller may reverse it. The set-aside sentence is kept, re-worded to stand without that antecedent: "Two questions are set aside (\path{archive/}): which of the directions a reduction forgets…". |
| §1 ¶1 "A problem takes an input to a solution…" | shortened | ": the method has solved a nearby problem" is cut (gloss of the backward-error definition). "Figure~\ref{fig:classical} is the picture." became a parenthetical "(Figure~\ref{fig:classical})" (signpost compressed, ref kept). "The concept has four features." is cut (signpost). "And" is dropped from the last sentence. |
| §1 ¶2 "Two cases are standard…" | shortened, with one inline equation turned into a display | "Two cases are standard." is cut (signpost). The two linear-system sentences are merged into one carrying the pinpoint citation. "$\dot x=F(x)+r(t)$" is moved into an unnumbered display, with no new content. "where $r$ is the residual left when the computed trajectory is put into the equation" became "with residual $r$" (gloss: §2.2 defines the residual with a display). "It can be put on the starting condition instead… which is shadowing" became "Put on the starting condition instead, with the equation left alone, it is shadowing." |

## 3. Conditions kept

| condition, hypothesis or scope in the input | where it now lives |
|---|---|
| The reduced model's distribution depends on the full parameters only through a few coefficients | Opening ¶1, sentence 3 |
| Scope: normal forms, Landau free energies, slow flows on an attracting manifold, effective theories | Opening ¶1, the "as for…" clause |
| Many full models share one reduced model | Opening ¶1 |
| The bound holds "to first order" | Opening ¶2 |
| Infinite for an exact reduction, at best large for an approximate one | Opening ¶2 |
| The claim's condition number is finite when the claim does not vary along forgotten directions, and infinite or large when it does | Opening ¶3, now in the same sentence that defines a claim |
| A claim's meaning is fixed outside the class; the parameter is a coordinate | Opening ¶3 |
| Four things one rarely has (differential, class-test power, the reductions per condition, finite-sample information) | Opening ¶3, kept in the same order. Line 380 of core.tex ("the first thing one rarely has") depends on this list. |
| The Fisher metric is degenerate along the fibres | Opening ¶3 |
| Set aside: which forgotten directions are facts and which relabel what is hidden; the response to an intervention | Opening ¶4 |
| A backward error may not exist; there may be many, and then the smallest is taken; it may be placed on parts of the input with separate allowances | §1 ¶1 |
| Forward error at most backward error times condition number, to first order | §1 ¶1. Line 187 ("The standard bound runs from the backward error to the forward error (§1)") depends on it. |
| For an ODE the backward error is a change of the equation | §1 ¶2. Line 76 ("That is the backward error of §1: a change of the equation") depends on it. |
| Shadowing: the backward error placed on the starting condition, with the equation unchanged | §1 ¶2 |

## 4. Credit kept

| citation in input | in output |
|---|---|
| `\parencite{corless2016,fillion2014,fillion2018} \CHECK{the two Fillion papers: bodies unread}` | yes, verbatim (Opening ¶2) |
| `\parencite[ch.~6]{lehmann2005}` with the content cited for (invariant statistic, equivariant model, dependence only through the orbit) | yes, verbatim (Opening ¶2) |
| `\parencite[\S2]{corless2016}` | yes (§1 ¶1) |
| `\parencite{higham2020}` | yes (§1 ¶1) |
| `\parencite{higham1992}` | yes (§1 ¶1) |
| `\parencite[(1.1)--(1.2)]{higham1992}` | yes, with the content it is cited for (residual over weighted data size) (§1 ¶2) |
| `\parencite{corless2025}` | yes (§1 ¶2) |

Labels and refs: `\label{sec:concept}` is kept. `\ref{prop:forward}` and `\ref{fig:classical}` are kept. `\ref{sub:ex7}` is
removed with the cut ¶4 sentence. Its target in §3 is untouched, and other refs to `sub:ex7` exist elsewhere (core.tex
line 572).

## 5. Flagged

- **Overlap with the Conclusion (another section's agent).** The Opening keeps the results sentence: the claim's
  condition number is finite when the claim is invariant along the fibres and infinite or large otherwise
  (Proposition~\ref{prop:forward}). It also keeps "the Fisher metric … degenerate along the fibres". The Conclusion
  (core.tex line 572) states the condition-number result too. I kept the Opening's version because it is the argument
  for using claims instead of the parameter. If the Conclusion's agent also cuts its copy on a "one home" rule, the
  claim could vanish from both. Reconcile at reassembly.
- **"the theorem" is ambiguous** (Opening ¶3, input and output). "Stated about the full parameter the theorem proves
  too much" refers to Lehmann's theorem. Proposition~\ref{prop:target} does the sorting relative to a target, which the
  input also attributed to "the theorem". Not fixed.
- **Overclaim risk in the claim's condition-number sentence** (Opening ¶3, carried over from the input). "Finite when
  the claim does not vary along the directions the reduction forgets" omits the conditions Proposition~\ref{prop:forward}
  needs:
  - constant rank;
  - $A$ positive definite, that is, the observables fix the reduced coefficients to first order (core.tex line 392);
  - $L_\perp$ positive definite in case (ii).

  With too few observables, $\ker J$ is larger than $\ker D\rho$, so an invariant claim can still have an infinite
  condition number. Not fixed.
- **`\path{archive/}`** points to a repository folder (`identification-through-reduction/archive/`), not to a source a
  reader of the note can reach. It is kept unchanged.
- **The ¶4 "virtue" sentence cut** is a judgment call (see the table). The caller may restore it.
