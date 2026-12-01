# F_limits_concl: record (pass 2, notes and standing assumptions)

**Outcome.** `F_limits_concl.out.tex` is byte-identical to the input (`cp`, then `cmp`). Neither section carries a
`\parencite` or `\textcite`. Nothing moves, and neither section gets a Notes paragraph. No standing assumption is
written and no order notation is changed. The work of this pass for this section is the Gaps list (§5).

## 1. Word counts

Method: a script over the `.tex`. It drops `\[...\]` displays, `\CHECK{}` text, `\section` headings and list markup. It
counts each `$...$` and each `\eqref`/`\ref`/`\path` as one word and keeps `\emph{}` text. The `\text{}` words inside
displays are not counted. (The prose-pass record counted differently, and the input no longer matches its wording, so
its 388/69 are not comparable.)

| | before | after |
|---|---|---|
| Limits | 371 | 371 |
| Conclusion | 72 | 72 |
| Notes paragraph | none | none |

## 2. Citations moved

None. The input contains no `\parencite`/`\textcite`.

- The one `\CHECK{an inference from the review; the 2003 paper unread}` (Limits, item "Which model is fitted") flags a
  body claim, not a citation. It stays in place, verbatim. See Flagged 1 for an optional note entry.
- `\path{notes/estimator_plan.md}` (Limits, last paragraph) points to evidence, not credit. Kept in place.
- "All of this is assembled from known pieces." (Conclusion) is a credit sentence without a citation. Per the caller,
  the Conclusion gets no Notes paragraph unless it carries a citation. Kept in place.

## 3. Standing assumptions written

None.
- Limits: the opening paragraph already states the scope of the whole section ("Everything above assumes
  `\eqref{eq:factor}`" and the next three sentences). The section is a list of scope, and each limit is kept as written.
- Conclusion: its claims span both $\epsilon=0$ and $\epsilon>0$ (the grid's two columns), so no single condition holds
  over the unit. The hypotheses it omits are recorded as gaps (§5). Writing them as a standing assumption would change
  the meaning of its statements, and the brief forbids that.

## 4. Order-notation changes

None. Considered and left:
- **Limits item 1, "To first order two of its models differ along the fibres by $\Delta k$ with
  $\epsilon\|L_\perp^{1/2}\Delta k\|\le2\tol$".** Lemma `lem:bound` is "to first order in $\Delta\theta$" and
  `eq:forwardrho` is "to first order in $\tol$". The sentence names neither. Either `+o(\cdot)` would invent the
  variable.
- **Conclusion S1, "up to the leak".** There is no display to carry it.
- **Conclusion grid, "of order $1/\epsilon$".** Proposition `prop:forward`(ii) gives $\epsilon\cond_g\to c_g$, a
  two-sided rate. `O(1/\epsilon)` would weaken it to an upper bound.
- **Limits ¶2, "Proposition~\ref{prop:forward} is to first order".** This is a scope sentence about the proposition,
  with no display.

## 5. Gaps

Algebra marked ⟦HAND, unverified⟧ is mine and has not been checked by Lean or by an independent hand.

**G1. Conclusion S1: "identify the functionals ... in $\mathcal{A}_\rho$".**
- *Used:* injectivity of $\Lambda$, and $\epsilon=0$.
- *Where:* proof of `prop:target`, the "If" half (core.tex l.373: "$\Lambda$ is injective, so
  $\rho(\theta)=\rho(\theta')$"). The "Only if" half (l.378) uses only $\Psi=\Lambda\circ\rho$. This differs from
  prose-pass flag 6, which put injectivity on the "only if" half ("and no others"). On these lines it sits on the
  "if" half.
- *Missing:* the Conclusion does not state that $\Lambda$ is injective. "Up to the leak" stands in for $\epsilon=0$
  only loosely.
- *Repair:*
  `Statistics of a reduced model with $\Lambda$ injective identify the functionals of the full model in $\mathcal{A}_\rho$ and no others, up to the leak.`

**G2. Conclusion S2: "Independent measurements and families of conditions enlarge that set by \eqref{eq:rank}."**
- *Used:* $\epsilon=0$; $\theta\in\Theta_{\mathrm{adm}}$; constant rank of $R$ and of $[R;Dg]$ near $\theta$; each
  $I_{\mathcal{C},k}$ nonsingular. The conclusion is *local* identification.
- *Where:* statement of `prop:rank` (l.457) and its proof (l.464–478).
- *Missing:* "that set" in S1 is the global class $\mathcal{A}_\rho$, but `eq:rank` characterises local
  identification under the rank hypotheses. The Conclusion drops "locally" and the hypotheses.
- *Repair:*
  `Independent measurements and families of conditions enlarge it, locally and under constant rank, by \eqref{eq:rank}.`

**G3. Conclusion S3: "A fit within $\tol$ bounds the backward error of a claim $g$ by $2\cond_g\,\tol$".**
- *Used:* $g$ scalar and differentiable near $\theta$; $J$ of constant rank, with $Dg$ vanishing on $\ker J$, near
  $\theta$; $\Theta_{\tol}(y)$ inside one neighbourhood given by the constant rank theorem; first order in $\tol$;
  $\cond_g$ its largest value on that neighbourhood.
- *Where:* the paragraph after the cases in `prop:forward` (l.549–554), and "The bound" in its proof (l.579).
- *Missing:* all of these. Limits item 1 restates one of them (one neighbourhood); the Conclusion restates none.
- *Repair:*
  `Where $\Theta_{\tol}(y)$ lies in one neighbourhood of constant rank, a fit within $\tol$ bounds the backward error of a scalar claim $g$ by $2\cond_g\,\tol$ to first order (Proposition~\ref{prop:forward}), where $\cond_g$ is`

**G4. Conclusion grid: rows indexed by $g\in\mathcal{A}_\rho$ / $g\notin\mathcal{A}_\rho$.**
- *Used:* `prop:forward` splits its cases on $D_{\ker}g$ at $\theta$ (zero or not), not on membership in
  $\mathcal{A}_\rho$.
- *Where:* `prop:forward`(i) and (ii) (l.541–547).
- *Missing:* $g\in\mathcal{A}_\rho$ gives $D_{\ker}g=0$ when $g'$ is differentiable. The converse fails. With
  $\rho=\theta_1$ and $g=\theta_2^2$ (the paper's own example, l.199 and l.384), $g\notin\mathcal{A}_\rho$ but
  $D_{\ker}g=0$ at $\theta_2=0$. There $\cond_g$ at the point is finite (Lemma `lem:bound`, last sentence), not
  $\infty$. ⟦HAND, unverified⟧ The same goes for "$\epsilon>0$, of order $1/\epsilon$". That cell also uses $L_\perp$
  positive definite and $D_{\ker}g\neq0$ (`prop:forward`(ii), last sentence). Where $L_\perp$ is singular along a
  direction the leak does not reach, Limits item 2 gives $\cond_g=\infty$, and the cell's "where the leak reaches $g$"
  covers this only loosely.
- *Repair* (row labels; the cells stay):
  `D_{\ker}g=0: & \text{the reduced model's own} & \text{at least that}\\`
  `D_{\ker}g\neq0: & \infty & \text{of order }1/\epsilon\ \text{where the leak reaches }g .`
  Alternatively, keep the labels and add under the grid:
  `with $D_{\ker}g$ taken at the point, and $L_\perp$ positive definite in the right-hand column.`

**G5. Limits item 1: "For $g\in\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$, with equality if and only if $D_{\mathcal{C}}g\,A^{-1}C^{\top}=0$".**
- *Used:* $A$ and $L_\perp$ positive definite (the PSD added term $A^{-1}C^\top L_\perp^{-1}CA^{-1}$, l.577; the
  "equality iff" needs $L_\perp^{-1}$ positive definite).
- *Where:* `prop:forward`(ii) hypothesis (l.542) and its proof (l.565–577).
- *Missing:* item 1 does not say $L_\perp$ is positive definite. The singular case is item 2, so the reading is
  implicit.
- *Repair:*
  `For $g\in\mathcal{A}_\rho$ and $L_\perp$ positive definite the value in (ii) is at least that in (i) at every $\epsilon>0$, ...`

**G6. Limits item 1: "Where that reach is not small against the fibre, $\Theta_{\tol}(y)$ runs the length of the fibre and Proposition~\ref{prop:forward}(i) describes it" and "at a fixed tolerance the backward error passes from one to the other without a jump".**
- *Used:* a size of the fibre (or of the constant-rank neighbourhood) to compare $\tol/\epsilon$ against, and a bound
  on the diameter of $g$ over $\Theta_{\tol}(y)$ once $\Theta_{\tol}(y)$ leaves one constant-rank neighbourhood.
- *Where:* nowhere. `eq:forwardrho` needs $\Theta_{\tol}(y)$ inside one neighbourhood (l.549), so it says nothing
  in the regime the sentence describes. No proof of "without a jump" appears in the paper. Table `tab:checks`
  reports a numerical check of "the first and third limits in a two-parameter case" (l.797).
- *Missing:* the measure of "small against the fibre" and an argument for continuity. ⟦HAND, unverified⟧ In the
  linear model with the fibre coordinate confined to $\|k\|\le K$, the supremum of $D_{\mathcal{C}}g\,u$ moves
  continuously from the (ii) value (as $\tol/\epsilon\ll K$) to the (i) value (as $\epsilon\to0$ at fixed $\tol$),
  because the cross term $\epsilon\,u^\top C^\top k$ is bounded by $\epsilon\|C\|\|u\|K$. That reading is plausible
  but is not in the paper.
- *Repair* (mark, do not prove):
  `at a fixed tolerance the backward error passes from one to the other without a jump \CHECK{argued, not proved: once $\Theta_{\tol}(y)$ leaves one neighbourhood of constant rank, \eqref{eq:forwardrho} no longer applies; numerical check in Table~\ref{tab:checks}}.`

**G7. Limits item 2: "\eqref{eq:split} then holds with the inverse taken on the range."**
- *Used:* a block inverse of $J^\top J$ when the Schur complement $\epsilon^2L_\perp$ is singular.
- *Where:* the proof of `prop:forward`(ii) (l.565–567) inverts $L_\perp$ and assumes it positive definite.
- *Missing:* a proof for singular $L_\perp$. ⟦HAND, unverified⟧ It appears to follow from the generalised Schur
  complement: with $A$ invertible, the block formula with $L_\perp^{+}$ is a generalised inverse of $J^\top J$, and
  $Dg\,M^{-}Dg^\top$ does not depend on the choice when $Dg^\top$ lies in the range of $M$. That is exactly the
  condition $w\,n=0$ on $\ker L_\perp$. The paper reports only a numerical check ("the singular case on random blocks
  with both kinds of null direction", l.797). The equivalence displayed above it, $\cond_g<\infty\iff w\,n=0$, agrees
  with my hand computation: $\ker J=\{(-\epsilon A^{-1}C^\top n,\,n):n\in\ker L_\perp\}$, on which $Dg$ equals $w\,n$.
  That computation uses $\epsilon>0$ and $A$ positive definite, both inherited from (ii).
- *Repair:*
  `and \eqref{eq:split} then holds with $L_\perp^{-1}$ replaced by the pseudo-inverse $L_\perp^{+}$, by the generalised Schur complement \CHECK{source for the generalised block inverse not yet cited}.`

**G8. Limits item 3: the bias identity and "leaves the forward error alone and displaces the fitted claim".**
- *Used:* the focused information criterion's local-misspecification frame ($\gamma=\gamma_0+\delta/\sqrt n$) and
  the identification of $k$ with $\gamma$ under `eq:fic`. The algebra holds: for $g\in\mathcal{A}_\rho$,
  $w=-\epsilon D_{\mathcal{C}}g\,A^{-1}C^\top$, so $\omega^\top(k-k_0)=\epsilon D_{\mathcal{C}}g\,A^{-1}C^\top(k-k_0)$
  ⟦HAND, unverified⟧.
- *Where:* `eq:fic` (l.588–591), sourced to the authors' review; the 2003 paper is unread.
- *Missing:* nothing in the paper proves that the reduced-model fit's displacement equals the narrow model's bias
  outside the criterion's $n^{-1/2}$ frame. The text already says so in its last sentence and carries a `\CHECK`. No
  further repair is proposed. The gap is already surfaced in the text.

## 6. Flagged

1. **Uncited source behind the `\CHECK` in Limits item 3.** "The criterion's asymptotics hold the model fixed and let
   the misspecification shrink as $n^{-1/2}$" reports the review's content (`claeskens2026`), but Limits cites
   nothing. If the author wants the credit explicit, an optional Notes paragraph at the end of Limits (not applied):
   `\paragraph{Notes and references.} Asymptotics of the focused information criterion: \parencite{claeskens2026} \CHECK{an inference from the review; the 2003 paper unread}.`
   Applying it would mean moving the `\CHECK` out of the body.
2. **Limits ¶2, "Proposition~\ref{prop:forward} is to first order".** Cases (i) and (ii) are exact formulas for
   $\cond_g$ at $\theta$. Only `eq:forwardrho` is first order.
3. **Limits last ¶, "reduced claims".** The term defined in `eq:sort` is "reduced-model claim". The prose-pass record
   says this was changed, but the input has "reduced claims". Not changed here.
4. **Carried forward from the prose-pass record, still present:** flag 3 ("met only if" is true but weaker than the
   "iff" that holds, item 2 grid); flag 4 ($n$ is both a null direction in item 2 and the sample size in item 3;
   $\gamma$ is both the FIC parameters and Example A's fast rate); flag 7 (Limits ¶1 S4: `prop:kernel` has no
   constant-rank hypothesis).
5. **Notation.** In Limits, $L_\perp=L-CA^{-1}C^\top$ is the Schur complement of `eq:blocksJ`. In `eq:efficient` it
   is built with $I_{\mathcal{C}}$. The two agree only for the whole record ($A=I_{\mathcal{C}}$, l.582).
