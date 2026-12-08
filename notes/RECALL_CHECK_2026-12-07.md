reviewed: false

# Check of the recall pass on `paper/core.tex`, 2026-12-07

Independent check of the thirteen edits recorded in `notes/RECALL_PASS_2026-12-07.md`. Compared: `paper/core.tex`
(887 lines) against `~/.claude/jobs/898b1db8/tmp/recall/core_before_recall.tex` (885 lines). The paper was not edited.
Line numbers are those of the current `core.tex`.

**How each claim was checked.**
- Read at the page today, on the shelf: Claeskens and Hjort 2003 (§1.2, §2.1, (3.1), (3.2)); Lee 2012 (Thm 4.12,
  Thm 5.12, Prop. 5.38); Corless 2025 (§4, Shadowing); Pavliotis and Stuart 2007 ((2.2), Thm 4.1).
- Read at the page today, fetched from arXiv (arXiv versions; none is on the shelf):
  - Dupuis et al., arXiv:1503.05136: Appendix A.3, Lemma A.6, (A.8)–(A.9), and (3.4). This is the read of (A.8)
    against "given $X(0)$" that `notes/GAP_RECOUNT_2026-12-03.md` item G16 lists as not checked: (A.8) carries the
    term $R(\nu_0\|\mu_0)$ of the starting laws, which "given $X(0)$" removes.
  - Gouasmi, Parish and Duraisamy, arXiv:1611.06277v2 (abstract, §1, §2.1, §2.4), and Gupta, Schmid and Sipp,
    arXiv:2310.10745 (one passage), on the Mori–Zwanzig projection. Neither is a founding source.
- From memory, unverified at the page: differentiability in quadratic mean (Lehmann–Romano Def. 12.2.1,
  van der Vaart (7.1); one web search agrees); ergodicity.
- Hand mathematics is marked ⟦HAND⟧. Three small numerical checks were run outside the project (last section).

## Verdicts, one per edit

1. **§1.3 shadowing (line 89). TRUE with this change.**
   - Corless 2025 §4: a computed trajectory is shadowed when "some exact reference trajectory that starts at a slightly
     different set of initial conditions … matches our computed trajectory for all time"; this is generic, "and we do
     know of some that are not". So shadowing is the existence of such a solution, and it can fail.
   - As worded the clause reads as a fact: an exact solution from a nearby start stays near. In the paper's own
     Example S it does not ⟦HAND⟧: Euler's record has radius $r_0(1+\tau^2)^{n/2}$, every exact solution of $\theta_0$
     has constant radius, so every one is at least $r_0\bigl((1+\tau^2)^{n/2}-1\bigr)/2$ from the curve somewhere:
     $0.052\,r_0$ at twenty steps of $0.1$, growing without bound with the record.
   - "The curve": in the body it is $\hat x$ (line 85). In the caption of Figure 1, which follows at once, "the curve
     is the model's family".
   - Replacement: `Put on the start instead, with the equation left alone, it is shadowing: finding an exact solution, from a nearby start, that stays near $\hat x$ over the whole record.`
     (§1.1 already says a backward error may not exist.)

2. **§1.3 Novikov (line 126). TRUE with this change.**
   - Dupuis et al., Appendix A.3: under Novikov's condition, by Girsanov's theorem $Q_{[0,T]}\ll P_{[0,T]}$, with
     density $\frac{d\nu_0}{d\mu_0}(X_0)\exp\{\dots\}$. So the condition does give a ratio. Two things are left open by
     "have a ratio":
     - the direction. The source's ratio is the law the mean is taken under ($\theta$) over the other ($\theta'$);
     - the start. The ratio of the two laws of records carries the factor $d\nu_0/d\mu_0$ of the starting laws. The
       display has no such term; it is the ratio from a given start.
   - Grammar: after the insertion, "and are regular enough for the expansion below" can attach to "the two
     distributions" and not to "the drifts".
   - "Ratio" is the field's likelihood ratio, the term footnote line 419 uses.
   - Replacement (order changed so that the clause ends the condition):
     `If the record is stationary, and the drifts are regular enough for the expansion below and meet a Novikov-type condition, under which the two distributions of records from a given start have a likelihood ratio, that of $\theta$ to $\theta'$, then by Girsanov's theorem`
   - The sentence now carries nine commas. A split is the author's call.

3. **§1.3 relative entropy (line 126). TRUE with this change** (none needed here if edit 2 is changed as above).
   - Dupuis (A.8): $R(Q\|P)=\mathbb{E}_Q[\tfrac12\int_0^T|u|^2dt]+R(\nu_0\|\mu_0)$. The mean under $\theta$ of the log
     of the ratio $\theta$ over $\theta'$, from a given start, is the display. With the ratio the other way it is minus
     the display. With the starting laws in the ratio it is the display plus $R(\nu_0\|\mu_0)$.
   - Ornstein–Uhlenbeck check (40 000 runs, $\theta=1$, $\theta'=1.3$, $T=5$): mean under $\theta$ of
     $\log dP_\theta/dP_{\theta'}$ is $0.1135\pm0.0027$ against $T\Delta\theta^2/(4\theta)=0.1125$; of the inverse
     ratio, $-0.1135$.
   - Replacement if edit 2 is left as it is:
     `the mean under $\theta$ of the logarithm of that ratio, taken as $\theta$ over $\theta'$ from the given start,`

4. **§1.3 Fisher information and score (line 131). TRUE with this change; the third clause is false as worded.**
   - Score and covariance ⟦HAND⟧: given $X(0)$ the log-likelihood is
     $\int_0^T F_\theta^{\top}(\sigma\sigma^{\top})^{-1}dX-\tfrac12\int_0^T F_\theta^{\top}(\sigma\sigma^{\top})^{-1}F_\theta\,ds$;
     its derivative in $\theta$ is $\int_0^T\partial_\theta F_\theta^{\top}\sigma^{-\top}dW$ under $\theta$; by the Itô
     isometry and stationarity its covariance is $T\,I_1$. So "the covariance per unit length of the score" is $I_1$.
     Same check: variance of the score given $X(0)$, per unit length, $0.4941\pm0.0035$ against $I_1=1/(2\theta)=0.5$.
   - "Of that record" is exact only given $X(0)$. With the stationary start in the record the information is
     $T\,I_1$ plus the information of the starting law. Same check: $0.5995\pm0.0042$ per unit length at $T=5$, against
     $1/(2\theta)+1/(2\theta^2T)=0.6$ ⟦HAND⟧. The paper says "given $X(0)$" at lines 126 and 203; this sentence does not.
   - "The second-order term of the relative entropy" is $\tfrac T2\Delta\theta^{\top}I_1\Delta\theta$, not $I_1$
     ($0.1125$ against $0.5$ in the check). $I_1$ is its matrix, per unit length and without the half. Dupuis et al.
     (3.4) define the path Fisher information as the Hessian of the relative entropy rate.
   - "Log-likelihood" is itself new here and is not tied to "that ratio". Optional: "the derivative in $\theta$ of the
     logarithm of that ratio" is the same score.
   - Replacement:
     `Given $X(0)$, $I_1$ is the Fisher information per unit length of that record. It is the covariance per unit length of the score, the derivative in $\theta$ of the record's log-likelihood, and by \eqref{eq:pathdistance} the second derivative in $\theta'$, at $\theta'=\theta$, of the relative entropy per unit length.`

5. **§1.4 constant rank and $\ker J$ (lines 136–138). TRUE with this change.**
   - Lee 2012, Thm 5.12: for a *smooth* map of constant rank $r$, each level set is an embedded submanifold of
     codimension $r$. Its tangent space is the kernel of the differential (from the slice chart of Thm 4.12 ⟦HAND⟧;
     Prop. 5.38 states it for a defining map).
   - "Smooth" is new. The old text claimed a tangent space, not smoothness. §1 gives the binding function a Jacobian
     and nothing more; "Let the binding function be smooth" is stated only in Proposition 4.
   - The conclusion is local: the level set is a surface near such a point, not as a whole.
   - "Surface" has dimension $\dim\Theta-\operatorname{rank}J$. In Example S it is a line ($J=(0,1)$, $\ker J$ the
     growth-rate direction; the recall holds there).
   - The words "constant rank" and "tangent space" were at this spot before the edit and are gone. They are used bare
     afterwards: "constant rank" first at line 199, then 14 more times; "tangent space" at 392, 460, 479, 602. The word
     "kernel" is first used in the title of §2.3.
   - The second half ($J\,\Delta\theta=0$, unchanged to first order) is the definition of the kernel and needs no rank
     condition. Correct.
   - Replacement:
     `Where the binding function is smooth and $J$ has constant rank, the same rank at every nearby $\theta$, the level set is there a smooth surface whose tangent space, the directions along it, is the kernel $\ker J$: the changes $\Delta\theta$ with $J\,\Delta\theta=0$, which leave $\varphi(\Psi(\theta))$ unchanged to first order.`
   - "The binding function is smooth" is my addition, a hypothesis the paper does not state in §1. The other way is
     to drop both: `Where $J$ has constant rank, … the level set is there a surface whose tangent space, …`. That
     restores what the text claimed before the edit, which still needs a continuously differentiable binding function
     ⟦HAND⟧.

6. **Definition 2, $J_\pi$ and $\sigma_{\min}$ (line 160). TRUE with this change.**
   - First half ⟦HAND⟧: $\min_{\Delta t}\|J_1\Delta\pi+J_2\Delta t\|=\|(I-P)J_1\Delta\pi\|$, a least-squares residual.
     Confirmed on random matrices to $10^{-15}$. It holds to first order, which the clause does not say (the change in
     the statistic is $J\Delta\theta$ only to first order; Lemma 1 says so).
   - Second half: "the least such change per unit of $\Delta\pi$" is $\min_{\|\Delta\pi\|=1}\|J_\pi\Delta\pi\|$, the
     quantity the proof of Lemma 1 uses. "The smallest singular value" equals it only when the singular values are
     counted over all $\dim\Pi$ coordinates. Example S with the frequency for the statistic and $\pi=\theta$:
     $J_\pi=(0,\ 1)$; its one singular value in the usual count is $1$, which gives $\cond=1$; the least change per
     unit of $\Delta\pi$ is $0$, which gives $\cond=\infty$. Only the second is consistent with \eqref{eq:settled}
     ⟦HAND⟧: every growth rate gives the same frequency (line 750), so no finite $\cond$ bounds $\|\Delta\pi\|$. The
     paper does not work this case; line 750 gives $\cond_g=\infty$ for $g=\theta_1$.
   - Replacement:
     `To first order $J_\pi\,\Delta\pi$ is the part of the change in the statistic that no retuning $\Delta t$ can undo, and $\sigma_{\min}(J_\pi)=\min_{\|\Delta\pi\|=1}\|J_\pi\,\Delta\pi\|$ is the least such change per unit of $\Delta\pi$, the smallest of its $\dim\Pi$ singular values.`

7. **§2.1 Mori–Zwanzig (line 245). TRUE as worded, by one source read at the page; a change is optional.**
   - Gouasmi et al., abstract: the procedure "allows one to write down formally closed evolution equations for the
     resolved physics. In these equations, the unclosed terms are recast as a memory integral involving the past
     history of the resolved variables, and a 'noise' term." §1: "An exact system, known as the generalized Langevin
     equation". §2.1: three terms, "a Markovian term, a memory … and a term that encapsulates the influence of the
     initial conditions", the last "interpreted as noise produced by the uncertainty in the initial conditions".
     Closed, exact, memory and noise all agree with the recall.
   - The field is not of one mind on "closed". Gupta et al.: "in practice, this equation is not fully closed since …
     the noise term is unknown". Gouasmi et al. say "formally closed". The paper's own "closes" (lines 760, 765) is an
     equation in the recorded variable alone, which this one is not: the noise carries the unrecorded start.
   - The old "with its memory" said why the coefficients are infinitely many. The new clause leaves that to be
     inferred.
   - "A noise" here is not the paper's noise ($\sigma\,dW$); it is the field's name for the term from the unrecorded
     start.
   - Optional replacement, which keeps "closes" and restores the link (a memory over the whole past is a function,
     not finitely many coefficients):
     `such as the Mori--Zwanzig projection in general, which closes the equation of the recorded variables exactly with a noise and a memory term over their whole past.`

8. **§2.3 root density (line 335). TRUE as worded. Unverified at the page.**
   - Differentiability in quadratic mean is Fréchet differentiability of $c\mapsto\sqrt{p_c}$ into $L^2$ of a
     dominating measure (Lehmann–Romano Def. 12.2.1, van der Vaart (7.1), from memory; a web search agrees). The
     dominating measure is not named, as before the edit.

9. **Proposition 1, appositive removed (line 342). Same content. TRUE with this change (optional).**
   - Before: $c\mapsto\sqrt{p_c}$, the root density of $\Lambda(c)$, differentiable in $L^2$ at $\rho(\theta)$. After:
     the same map, the same space, the same point. $p_c$ is the density of $\Lambda(c)$ by line 335, seven lines up in
     the previous subsection.
   - The statement of the proposition no longer says what $p_c$ is the density of. "The root density
     $c\mapsto\sqrt{p_c}$" also names a map as a density.
   - Replacement: `For (iii) let the root density $\sqrt{p_c}$ of $\Lambda(c)$ be differentiable in $L^{2}$ in $c$ at $\rho(\theta)$.`

10. **§4.2 ergodic (line 505). TRUE with this change.**
    - "Those of its stationary distribution" refers to "time averages". A distribution has means, not time averages.
      The limit is as the record lengthens.
    - Replacement: `The factor $T$ is for an ergodic record, whose averages over time settle, as it lengthens, to the means under its stationary distribution, and for parameters the dynamics does not forget;`

11. **§4.2 quadratic variation (line 546). TRUE with this change.**
    - Pavliotis and Stuart 2007, (2.2) and Thm 4.1: the quadratic variation of the path is the sum of
      $|x_{n+1}-x_n|^2$ over samples $x_n=x(n\delta)$, and "Fix $T=N\delta$ … $\lim_{N\to\infty}$" gives the noise
      level. So the limit is in the sampling interval, at a fixed length. Unsaid, it can be read as the limit in the
      length of the record. For $dx=\dots dt+\sigma\,dW$ the limit is $\sigma^2T$ ⟦HAND⟧.
    - Replacement: `The slow noise level is then fixed by the quadratic variation, the limit as the sampling interval shrinks of the sum of squared increments of the record, and is not a coordinate.`

12. **§4.4 focused information criterion (line 638). TRUE with this change.**
    - Claeskens and Hjort 2003, §2.1: "There are $2^q$ model subset estimators to consider, one for each subset $S$";
      the narrow model is $S=\emptyset$. §3: "the limit distribution of $\sqrt n(\hat\mu_S-\mu_{\mathrm{true}})$ has
      mean squared error" (3.1); "The submodel with the smallest value of FIC is chosen", FIC being an unbiased
      estimate of that limiting risk up to a constant.
    - So the criterion ranks every model between the narrow and the wide one, not two. The mean squared error is the
      limiting one, and it is that of each model's estimator of the focus, not of the focus.
    - The paper compares only two of these, the narrow model and the full one (its footnote: "(3.1) with $S$ the full
      model"). So the recall describes the paper's use, not the criterion. Later lines already say "limiting".
    - Replacement: `The criterion chooses among the models from a narrow one to a wide one that contains it, by the estimated limiting mean squared error of each model's estimator of one quantity, the focus.`

13. **§2.1 display, $\sqrt{p}$ (line 231). TRUE as notation, with this change (optional).**
    - $p$ is attached to no distribution. By "likewise" it is the density of $\Psi(\theta)$ (my reading); at line 335
      $p_c$ is the density of $\Lambda(c)$.
    - Replacement: `\eqref{eq:fisher}\text{ where the root densities }\sqrt{p}\text{ of the regularities expand}\\`
      (width of the row not checked).

## What must change, and what may

- Must, on a source read at the page or on the paper's own text (the clause says something false or open as worded):
  - 1: reads as a fact; fails in Example S (Corless 2025; hand computation).
  - 2 and 3: direction and start of the ratio (Dupuis et al.; numerical check).
  - 4: "given $X(0)$"; the second-order term is not $I_1$ (Dupuis et al.; numerical check).
  - 5: smoothness is not assumed in §1; the conclusion is local; two terms lost their first use (Lee 2012; the
    paper's text).
  - 11: which limit (Pavliotis and Stuart 2007).
  - 12: more than two models; the error is an estimator's (Claeskens and Hjort 2003).
- Must, on the sentence itself: 10 ("those of" has no referent that fits). The definition of ergodicity behind the
  replacement is from memory.
- May: 6 ("to first order"; the count of singular values), 7 (the lost link to "infinitely many coefficients"),
  9 (name $\Lambda(c)$ in the statement), 13 ($p$ of what).
- No change: 8 (from memory, unverified at the page).

## Point 2. First use

- At the first use in the body: shadowing (89), Novikov (126), relative entropy (126; the footnote on the same
  sentence names it a few words earlier), Fisher information and score (131; next uses 242 and 330), $\ker J$ (138),
  $J_\pi$ and $\sigma_{\min}$ (158–160), Mori–Zwanzig (245; next 410), ergodic (505; only use), quadratic variation
  (546; next 881), focused information criterion (638).
- Not at the first use:
  - "constant rank", "tangent space", "kernel": see edit 5.
  - Root density: the first use is the display at line 231. It gets the symbol there and "(Hellinger)" at line 232;
    the name "differentiability in quadratic mean" comes at the second use, line 335.
- "Log-likelihood" (131) and "likelihood ratio" (footnote, 419) are used without a recall; edit 2's replacement ties
  them.

## Point 3. Later places that say again what a recalled concept is

Nothing must be cut. Each candidate, with the ruling and the wording to leave:

- Line 167, "They measure $\Theta_{\unc}(y)$ per unit of $\unc$." A second gloss of the condition numbers, seven lines
  after the new one. It says something else (the set per unit of data uncertainty). Leave as is.
- Lines 186–188, proof of Lemma 1, "Since $(I-P)J_2=0$ and $\|I-P\|\le1$". Proof step. Leave.
- Line 199, "on a neighbourhood where $J$ has constant rank". Use. Leave.
- Line 203, "for drift parameters and a stationary record of the whole state given $X(0)$,
  $\|J\Delta\theta\|^2=\Delta\theta^{\top}I_1\Delta\theta$ by \eqref{eq:pathdistance}". Use, with its conditions. Leave.
- Line 335, "In exact form, under that hypothesis, \eqref{eq:fisher} is the chain rule for Fisher information.", and
  line 359, proof of Proposition 1, "the chain rule for the Fisher information of $\Lambda\circ\rho$, which holds under
  that hypothesis". One statement twice, 24 lines apart. Not a recall, and there before this pass. The proof step
  stays. If one goes it is the sentence at 335, leaving the paragraph to end at "sloppy along $\ker D\rho$." with its
  footnote. Author's call.
- Lines 392 and 460, proofs of Propositions 2 and 3, "By the constant rank theorem … one slice, connected, with tangent
  space $\ker D\rho$" and "… with tangent space $\ker R$". Proof steps, about $\rho$ and $R$. Leave.
- Line 479, "Under the constant-rank hypothesis of Proposition 3 the tangent space of $\mathcal{F}(\theta)$ is". A
  statement about the joint fibre. Leave.
- Line 602, proof of Proposition 4, "The constant rank theorem … gives a neighbourhood on which the level sets of the
  binding function are connected, with tangent space $\ker J$, and its image is a piece of an embedded submanifold."
  The one place that says of $J$ what §1.4 now says. It adds connectedness and the image, and the proof needs both.
  Leave.
- Line 477, Remark, "$I_{\mathcal{C}}=4\,D\sqrt{p_c}^{\,\top}D\sqrt{p_c}$". The only place that ties the information
  to the root density, used as a step. Leave.
- Line 510, "what their scores carry after regression on the reduced scores". Gloss of the efficient information,
  another concept, at its first use. Leave.
- Line 528, "the score in $c$ of $\Lambda(c)$, with covariance $I_{\mathcal{C}}$". Defines the reduced score; "with
  covariance" says which matrix $I_{\mathcal{C}}$ is, and the display under it needs that. Leave.
- Line 608, "Let $I_1=\lim_{T\to\infty}I_T/T$ be the information per unit length of what is recorded, at its sampling,
  where the limit is finite." A second definition of $I_1$, for any record. It agrees with line 131 (the starting
  term is $O(1/T)$: $0.6$ against $0.5$ at $T=5$ above). Needed. Leave; optional "Let $I_1$ now be …".
- Line 643, "In the criterion this form is the limiting mean squared error of the wide model's estimator". Says what
  \eqref{eq:fic} is in the criterion. Leave.
- Line 656, "The criterion's asymptotics hold the model fixed …". The criterion's assumptions, not what it does. Leave.
- Line 410 (Mori–Zwanzig, "its short-memory approximation"), line 881 (Example C, "fixes $\sigma_x$ exactly by its
  quadratic variation"), caption of Figure 3 ("$\psi$ the score of the transition density"), footnote at 419
  (log-likelihood ratio, in the definition of the Chernoff information). Uses. Leave.

## Point 4. Other changes

- A word-level diff of the two files shows the thirteen edits and nothing else.
- `\label`: identical lists. Citation commands with their locators: identical lists. `\ref` and `\eqref`: one more
  `\eqref{eq:pathdistance}`, from edit 4. Numerals: one more "0" ($J\,\Delta\theta=0$) and one more "1" ($I_1$).
- Proposition 1, hypothesis for (iii): same content (edit 9 above).
- Two edits are more than an added clause:
  - edit 5 replaces "tangent space" and "constant rank" by paraphrases and adds "smooth";
  - edit 7 drops "with its memory" and moves "in general".
- The build log in `paper/` (09:59, after the edits) has no undefined reference and no overfull box at an edited line.
  It was not rebuilt here.
- `log.json` beside the snapshot lists twelve edits; the thirteenth ($\sqrt{p}$ in the display) is only in the notes
  record.
- Not compared: `refs.bib` (no snapshot of it).

## Point 5. Clashes with terms and symbols already in use

- "The curve" (edit 1): $\hat x$ in §1.3 and Appendix A.1; the model's family in the caption of Figure 1.
- "Ratio" (edits 2, 3): no other sense in the paper. The footnote at 419 calls the same thing the likelihood ratio.
- "Score" (edit 4): later uses agree (leak score, reduced score, score of the transition density).
- "Surface" (edit 5): used nowhere else. The same kind of object is elsewhere "level set", "slice", "embedded
  submanifold" (line 602) and "manifold" (slow, attracting, degeneracy).
- "Smooth" (edit 5): the paper's standing assumption makes $\rho$ smooth, in §2; the binding function only in
  Proposition 4.
- $\Delta t$ (edit 6): $t$ is the tuning coordinates (Objects, Definition 2), time (§1.3, Appendix A) and the step
  along $v$ (lines 423–424, 490). $\Delta t$ was already in the proof of Lemma 1; the edit brings it into the definition.
  "Retuning" keeps it from being read as a time step.
- "Closes" (edit 7): lines 760 and 765 use it for an equation in the recorded variable alone; "closures" in the
  footnote at 227 are approximations. The source read says "formally closed" of the Mori–Zwanzig equation.
- "Noise" (edit 7): elsewhere $\sigma\,dW$.
- $p$ (edits 8, 9, 13): bare $p$ at 231, $p_c$ at 335, 342, 474 and 477 (there for $\Lambda_k$), and an unrelated
  $p>4$ in the footnote at 738. No clash; the bare one has no owner.
- "(Hellinger)" at 232 and "(differentiability in quadratic mean)" at 335: the distance and differentiability in it.
  Consistent.
- "Focus", "narrow", "wide" (edit 12): later uses agree. The source says "focus parameter" and "full" or "widest".
- "Stationary distribution" (edit 10): the paper's word for the law of the record is "regularity"; "stationary
  distribution" is used in Example B. No clash.

## Numerical checks run for this note

Scripts were run from a scratch folder and are not in the project. Predictions were written in each script before
it ran.

- Ornstein–Uhlenbeck, $dX=-\theta X\,dt+\sigma\,dW$, $\theta=1$, $\sigma=0.7$, $T=5$, exact steps of $0.002$,
  40 000 runs from the stationary law, one seed (numpy `default_rng(7122026)`). Per step, with $F=-\theta x$: score
  increment $-x\,(dx+\theta x\,dt)/\sigma^2$; log-ratio increment
  $(F_\theta-F_{\theta'})\,dx/\sigma^2-(F_\theta^2-F_{\theta'}^2)\,dt/(2\sigma^2)$; score of the start
  $1/(2\theta)-x_0^2/\sigma^2$. Standard errors: $\sqrt{2/N}$ times the variance; for the mean, its sample standard
  error.
  - Variance of the score given $X(0)$, per unit length: predicted $0.5$; found $0.4941\pm0.0035$.
  - The same with the starting density in the likelihood: predicted $0.6$; found $0.5995\pm0.0042$.
  - Mean log ratio, $\theta$ over $\theta'=1.3$, under $\theta$: predicted $0.1125$; found $0.1135\pm0.0027$.
- Definition 2 on random matrices (seed `default_rng(3)`; one draw each of sizes $6\times(3+2)$ and $2\times(3+1)$,
  statistics by coordinates of $\pi$ plus tuning coordinates): the least-squares
  identity holds to $10^{-15}$; the least change per unit of $\Delta\pi$ equals the square root of the least
  eigenvalue of $J_\pi^{\top}J_\pi$ ($0.6471$ both ways; $0$ both ways).
  - One prediction was not met: that in the $2\times(3+1)$ case the last of the two singular values would be nonzero.
    It is $0$, because $I-P$ lowers the rank. The two counts differ only with no tuning direction and fewer statistics
    than coordinates of $\pi$, as in Example S with $\pi=\theta$: $J_\pi=(0,\ 1)$, singular value $1$, least change $0$.
