reviewed: false

# Recall pass on `paper/core.tex`, 2026-12-07

The author asked for a short recall at the first use of concepts the argument leans on, even where the field knows them, and then that nothing re-explains a concept after its first use. One clause each, in the paper's own objects; the Objects list is untouched. Snapshot before the pass: `~/.claude/jobs/898b1db8/tmp/recall/core_before_recall.tex` (outside the project).

## Changes (old → new)

1. **§1.3 shadowing.**
   - Old: `Put on the start instead, with the equation left alone, it is shadowing.`
   - New: `Put on the start instead, with the equation left alone, it is shadowing: an exact solution from a nearby start stays near the curve.`
   - Reason: The term is used once and named without saying what it is.
2. **§1.3 Novikov.**
   - Old: `and the drifts meet a Novikov-type condition and are regular enough for the expansion below,`
   - New: `and the drifts meet a Novikov-type condition, under which the two distributions of records have a ratio, and are regular enough for the expansion below,`
   - Reason: Says what the condition buys in the sentence that needs it: the ratio whose logarithm the relative entropy averages.
3. **§1.3 relative entropy.**
   - Old: `of the distribution of records under $\theta$ from that under $\theta'$ is ⏎ \begin{equation} ⏎ \frac{T}{2}`
   - New: `of the distribution of records under $\theta$ from that under $\theta'$, the mean under $\theta$ of the logarithm of that ratio, is ⏎ \begin{equation} ⏎ \frac{T}{2}`
   - Reason: First use; the display that follows is its value.
4. **§1.3 Fisher information and score.**
   - Old: `\label{eq:pathdistance} ⏎ \end{equation} ⏎ `
   - New: `\label{eq:pathdistance} ⏎ \end{equation} ⏎ $I_1$ is the Fisher information per unit length of that record. It is the covariance per unit length of the score, the derivative in $\theta$ of the record's log-likelihood, and by \eqref{eq:pathdistance} the second-order term of the relative entropy. ⏎ `
   - Reason: I_1 was displayed without a name. Fisher information and score are now named at their first appearance, tied to the display; later uses (§2.1 list, §2.3, §4.2) stay bare.
5. **§1.4 display comma.**
   - Old: `\Theta_0(y)=\bigl\{\theta:\ \varphi(\Psi(\theta))=\varphi(y)\bigr\}, ⏎ \] ⏎ with tangent space $\ker J$ where $J$ has constant rank.`
   - New: `\Theta_0(y)=\bigl\{\theta:\ \varphi(\Psi(\theta))=\varphi(y)\bigr\}. ⏎ \] ⏎ Where the rank of $J$ is the same at every nearby $\theta$ the level set is a smooth surface, and the directions along it are $\ker J$: the changes $\Delta\theta$ with $J\,\Delta\theta=0$, which leave $\varphi(\Psi(\theta))$ unchanged to first order.`
   - Reason: The user's example. Says what constant rank gives (a smooth level set) and what ker J is, which the next paragraph uses (every Δθ in ker J is a backward error).
6. **§1.4 Definition 2.**
   - Old: `\cond=1\big/\sigma_{\min}\!\bigl(J_\pi\bigr),\qquad J_\pi=(I-P)J_1 . ⏎ \] ⏎ `
   - New: `\cond=1\big/\sigma_{\min}\!\bigl(J_\pi\bigr),\qquad J_\pi=(I-P)J_1 . ⏎ \] ⏎ $J_\pi\,\Delta\pi$ is the part of the change in the statistic that no retuning $\Delta t$ can undo, and $\sigma_{\min}$ the smallest singular value: the least such change per unit of $\Delta\pi$. ⏎ `
   - Reason: Says what J_π and 1/σ_min measure.
7. **§2.1 Mori-Zwanzig.**
   - Old: `such as the Mori--Zwanzig projection with its memory in general.`
   - New: `such as the Mori--Zwanzig projection in general, which closes the equation of the recorded variables exactly with a memory term and a noise.`
   - Reason: First use; 'with its memory' assumed the reader knew the projection.
8. **§2.3 root density.**
   - Old: `with the root density of $\Lambda(c)$ differentiable in $L^{2}$ in $c$, its null space contains $\ker D\rho$.`
   - New: `with the root density $\sqrt{p_c}$ of $\Lambda(c)$ differentiable in $L^{2}$ in $c$ (differentiability in quadratic mean), its null space contains $\ker D\rho$.`
   - Reason: Gives the symbol at the first use in running text and the standard name of the condition.
9. **Prop 1 dedupe.**
   - Old: `For (iii) let $c\mapsto\sqrt{p_c}$, the root density of $\Lambda(c)$, be differentiable in $L^{2}$ at $\rho(\theta)$.`
   - New: `For (iii) let the root density $c\mapsto\sqrt{p_c}$ be differentiable in $L^{2}$ at $\rho(\theta)$.`
   - Reason: Removed the appositive 'the root density of Λ(c)', now given at first use; the hypothesis itself is unchanged.
10. **§4.2 ergodic.**
   - Old: `The factor $T$ is for an ergodic record and for parameters the dynamics does not forget;`
   - New: `The factor $T$ is for an ergodic record, whose time averages settle to those of its stationary distribution, and for parameters the dynamics does not forget;`
   - Reason: First use.
11. **§4.2 quadratic variation.**
   - Old: `The slow noise level is then fixed by the quadratic variation and is not a coordinate.`
   - New: `The slow noise level is then fixed by the quadratic variation, the limit of the sum of squared increments of the record, and is not a coordinate.`
   - Reason: First use; says why a continuous record fixes the noise level.
12. **§4.4 focused information criterion.**
   - Old: `\emph{The focused information criterion.} Take the reduced coefficients`
   - New: `\emph{The focused information criterion.} The criterion chooses between a narrow model and a wider one that contains it by the estimated mean squared error of one quantity, the focus. Take the reduced coefficients`
   - Reason: The criterion was applied without saying what it does.
13. **§2.1 display after Definition 3 (earliest mention of root densities).**
   - Old: `\eqref{eq:fisher}\text{ where root densities expand}\\`
   - New: `\eqref{eq:fisher}\text{ where root densities }\sqrt{p}\text{ expand}\\`
   - Reason: The earliest mention is inside a display; the symbol is added there, the name of the condition at the first use in running text.

## After the first use: what was checked
- **Shadowing, relative entropy, Novikov, ergodic:** one occurrence each.
- **Fisher information, score:** later uses are bare (§2.1 list of examples, §2.3 at (fisher), §3, §4.2). 'With covariance I_C' in §4.2 identifies the reduced model's information and is a use. §4.3 'The whole record' redefines I_1 for whatever is recorded at its sampling: a wider object under the same letter, as before this pass; left.
- **Constant rank, ker J:** the proofs of Propositions 2 and 4 state what the constant rank theorem gives, with the citation; these are proof steps (the second uses 'tangent space ker J' in its next sentence) and stay.
- **J_π, σ_min:** used in the proof of Lemma 1 only. The paragraph 'The standard bound runs …' says which way the bound runs, not what κ is.
- **Mori–Zwanzig:** the second use (§2.5) is bare.
- **Root density:** the appositive in Proposition 1 removed (change above); the Remark of §3 and the proof of Proposition 1 use it bare.
- **Quadratic variation:** Example C uses it bare.
- **Focused information criterion:** later sentences use 'narrow', 'wide' and 'focus' without restating the criterion.

## Examined and left without a recall
- Terms already glossed where they first appear: binding function, regularity, observationally equivalent, coverage factor, fibre, leak, grade, efficient information, identification region (footnote), Chernoff information (footnote), weak/semi-strong/strong identification (footnote), structural and practical non-identifiability.
- Appendix terms used once (Whittle information, quasi-stationary distribution, cell problem, Wong–Zakai).
- Centre-manifold reduction and slow manifold in §2.5's list: Example A shows them.
- The discrepancy term of calibration (§4.4): its source is not read at the level a recall would need.
- Lipschitz, stationary, Schur complement, singular value in a proof.

## Corrected after the independent check (`notes/RECALL_CHECK_2026-12-07.md`), same day

Seven of the thirteen recalls were inexact as first written and now read as the check proposed (exact wording in the
paper):
- **Shadowing** is the finding of an exact solution from a nearby start that stays near x̂ over the record; it can
  fail (it does in Example S), so it is no longer stated as a fact.
- **Novikov and relative entropy:** the ratio is a likelihood ratio of θ to θ′ from a given start; the sentence was
  split in two.
- **Fisher information and score:** "given X(0)"; I₁ is the second derivative in θ′, at θ′ = θ, of the relative
  entropy per unit length, not its second-order term.
- **Constant rank, ker J:** "smooth surface" dropped (smoothness of the binding function is not assumed in §1, and a
  level set can be a line); the terms "constant rank", "tangent space" and "kernel" are kept and each said once.
- **Definition 2:** "to first order", and σ_min(J_π) written as the minimum over unit Δπ.
- **Mori–Zwanzig:** "a noise and a memory term over their whole past", which keeps the link to infinitely many
  coefficients.
- **Ergodic, quadratic variation, focused information criterion:** each made exact (averages over time settling as
  the record lengthens; the limit as the sampling interval shrinks; the criterion ranks the models from narrow to
  wide by the estimated limiting mean squared error of each model's estimator of the focus).
- The display after Definition 3 now reads "the root densities √p of the laws".
Left as first written: the root density and "differentiability in quadratic mean" (true as worded; from memory, not
verified at a textbook page), and the shortened hypothesis of Proposition 1 (same content; the check would also
name Λ(c) there again, which the author's rule against re-explaining after first use decides against).
The check found no later re-explanation that must be cut, no other change to the paper, and no clash for "ratio",
"score", "focus" or p.
