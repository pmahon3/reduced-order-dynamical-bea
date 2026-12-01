# F_limits_concl: cuts record

## 1. Word counts (running prose outside `\[...\]` displays, plus the `\text{}` words inside the new grid displays; `\CHECK` text excluded)

| | before | after |
|---|---|---|
| Limits | 484 | 388 |
| Conclusion | 143 | 69 |
| Total | 627 | 457 |

Limits is cut by about 20%, not half. Nearly every sentence there is a condition or scope statement; the cut came from
glosses, one duplicate of prop:forward(ii), and moving two worded case splits into displays. Conclusion is cut by
about half; its case analysis is now a 2x2 grid.

## 2. Paragraph table

| Paragraph (first words) | What happened | Sentences removed or changed, with category |
|---|---|---|
| "Everything above assumes a reduction of the factorised form" | shortened | S1 kept, "a reduction of the factorised form" -> `\eqref{eq:factor}`. S2 "the kernel fails with it and the full model becomes visible in the reduced observables" -> "`\eqref{eq:kernel}` fails with it and the reduced observables see the full model" (see Flagged 1). S3 "In practice the order parameters are often chosen rather than derived and the argument applies to whichever are used" -> "The argument applies to whichever order parameters are used, derived or chosen" ("In practice" signpost dropped). S4 kept verbatim. |
| "Proposition~\ref{prop:forward} is to first order and has three limits." | kept | Carries the first-order condition. |
| Item "The tolerance against the leak" | shortened | "The bound" dropped before `\eqref`. Display kept. "So the limits ... do not commute" kept. "For a claim in $\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$, with equality if and only if ..." shortened to "exceeds ... unless ..." (the inequality half duplicates prop:forward(ii); kept only as the contrast the next clause needs). "The regimes between are those of ..." -> "Between lie the regimes of ...". |
| Item "A singular $L_\perp$" | converted to displays | "$\cond_g$ is finite if and only if $w$ vanishes on the null space" -> display `\cond_g<\infty\iff w\,n=0` (argument moved to display). "$L_\perp$ has two kinds of null direction $n$. Along one ... Along the other ..." -> a two-row grid display (crossed cases go in a grid; argument moved to display). "Where $L_\perp$ is singular" folded into the item title ("Then ..."). "the condition is" kept as the lead-in to the grid. |
| Item "Which model is fitted" | shortened, one formula moved to display | "the leak does more than raise the forward error" dropped (gloss of the next sentence). The FIC bias identity `$\omega^\top(\gamma-\gamma_0)=\epsilon D_{\mathcal C}g A^{-1}C^\top(k-k_0)$` moved from inline prose to a display (argument moved to display). "That reading is exact" -> "This is exact". Slice condition, "need not be such a slice", the asymptotics sentence and its `\CHECK` kept verbatim. |
| "The approximate grade rests on an expansion" | kept, lightly shortened | "The bound" dropped before `\eqref{eq:leakrate}`. Added pointer `(Conjecture~\ref{conj:leaky})` to name the conjectured generator (pointer only). "reduced claims" -> "reduced-model claims" (the term of `\eqref{eq:sort}`). |
| Conclusion "Statistics of a reduced model identify" | cut hard, converted to a grid | S1 kept, "that factor through the reduction" -> "in $\mathcal{A}_\rho$". S2 "by a rank condition" -> "by `\eqref{eq:rank}`". S3 "In the terms of backward error analysis a good fit bounds the forward error, and the backward error of a claim is then at most twice ..." -> "A fit within $\tol$ bounds the backward error of a claim $g$ by $2\cond_g\,\tol$ `\eqref{eq:forwardrho}`" (gloss "in the terms of backward error analysis" cut). S4-S5 (values of the condition number in four cases) -> 2x2 grid display (argument moved to display). S6 "How much such a claim varies over a fibre is its diameter there (\S\ref{sub:ex7})" cut (signpost / summary of a definition). Judgement call: the Opening's last paragraph points to the same subsection; to reverse, append that sentence after the grid. S7 "All of this is assembled from known pieces" kept (scope of credit). |

## 3. Conditions kept

| Condition / scope | Where it now lives |
|---|---|
| Everything assumes the factorised form `\eqref{eq:factor}` | Limits ¶1 S1 |
| Where the factorisation fails, `\eqref{eq:kernel}` fails and the full model shows in the reduced observables | Limits ¶1 S2 |
| Argument applies to whichever order parameters are used, derived or chosen | Limits ¶1 S3 |
| Props kernel–rank at $\epsilon=0$ under constant rank | Limits ¶1 S4 |
| Prop forward is first order | Limits ¶2 |
| `\eqref{eq:forwardrho}` needs $\Theta_\tol(y)$ in one constant-rank neighbourhood | Item 1 S1 |
| Fibre reach $\epsilon\|L_\perp^{1/2}\Delta k\|\le2\tol$ | Item 1 display (unchanged) |
| When reach is not small, $\Theta_\tol$ runs the fibre and (i) applies | Item 1 |
| Limits $\tol\to0$, $\epsilon\to0$ do not commute | Item 1 |
| (ii) vs (i) for $g\in\mathcal A_\rho$; equality iff $D_{\mathcal C}g A^{-1}C^\top=0$; no jump at fixed tolerance | Item 1 |
| Weak / semi-strong / strong regimes between | Item 1, with `\S\ref{sub:ex5}` |
| Singular $L_\perp$: reach unbounded on null space | Item 2 S1 |
| $\cond_g$ finite iff $w$ vanishes on null space | Item 2 display 1 |
| `\eqref{eq:split}` holds with inverse on the range | Item 2, after display 1 |
| Two kinds of null direction and the condition for each | Item 2 grid |
| Prop forward concerns a full-model fit | Item 3 S1 |
| Reduced-model fit: imitated leak displaces the claim, forward error unchanged | Item 3 S2 |
| FIC bias identity for $g\in\mathcal A_\rho$ | Item 3 display |
| Exact only when the reduced model is the slice $k=k_0$ with no leak; need not be | Item 3 |
| FIC asymptotics fix the model, misspecification $n^{-1/2}$; $\epsilon\to0$ coverage not decided | Item 3, last sentence |
| Approximate grade: assumed score expansion; worked rate on a conjectured generator | Limits last ¶ S1 |
| `\eqref{eq:leakrate}` needs $\epsilon\sqrt T$ large | Limits last ¶ S2 |
| Single estimator / system / sampling interval evidence, biased at shorter interval | Limits last ¶ S3 |
| Nothing here bears on reduced-model claims | Limits last ¶ S4 |
| Conclusion: "up to the leak" | Conclusion S1 |
| Conclusion: "where the leak reaches the claim" | Conclusion grid, bottom-right cell |

## 4. Credit kept

The input carries one citation mark: `\CHECK{an inference from the review; the 2003 paper unread}` (Item 3). It is in
the output verbatim, on the same sentence. The FIC is cited through `\eqref{eq:fic}` (its credit to Claeskens and Hjort
sits in §5, unchanged). The `\path{notes/estimator_plan.md}` pointer is kept. "All of this is assembled from known
pieces" is kept. No `\parencite`/`\textcite` occurs in the input.

Labels: the input defines no `\label`. All `\ref`/`\eqref` targets used in the input are still used, plus one added
pointer `\ref{conj:leaky}` (existing label).

## 5. Flagged (reported, not fixed)

1. **Limits ¶1, "the kernel fails with it".** The input does not say which statement fails. Rendered as
   "`\eqref{eq:kernel}` fails with it" (the statement of the subsection headed "The kernel of the reduction is the
   kernel of every reduced observable"). Author should confirm that is the intended reading.
2. **Item 1, "not small against the fibre".** No measure is given for the fibre's size, so "small against" is
   informal. The non-commuting limits claim rests on it.
3. **Item 2, "only if".** For $g\in\mathcal A_\rho$ and $C^\top n\neq0$, $w\,n=-\epsilon D_{\mathcal C}g A^{-1}C^\top n$,
   so the condition holds if and only if $D_{\mathcal C}g A^{-1}C^\top n=0$. "Only if" is true but weaker than what
   follows. Kept as written.
4. **Item 3, notation clashes.** $n$ is the FIC sample size in $n^{-1/2}$, the paper elsewhere uses $T$ for record
   length, and $n$ names a null direction in Item 2 one paragraph earlier. $\gamma$ (FIC further parameters) also
   names the fast rate in Example A `\eqref{eq:small}`.
5. **Conclusion, $\epsilon>0$ column.** prop:forward(ii) assumes $L_\perp$ positive definite; the Conclusion (input
   and output) states its values without that hypothesis. Where the leak does not reach $g\notin\mathcal A_\rho$ the
   Conclusion is silent (by Item 2 $\cond_g=\infty$ there).
6. **Conclusion S1, "and no others".** The "only if" half of prop:target needs $\Lambda$ injective; the Conclusion
   (input and output) omits it.
7. **Limits ¶1 S4.** "Propositions kernel to rank ... under constant-rank hypotheses": prop:kernel has no
   constant-rank hypothesis, and prop:target's global part has none. Wording kept.
