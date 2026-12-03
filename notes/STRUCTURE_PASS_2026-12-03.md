reviewed: false

# Structural and concision pass on `paper/core.tex` (2026-12-03)

Request (author's words): "a structural narrative pass, shift as much prose to presentation as possible, and do a
concision pass across scales to cut down on prose/length", with the correction of `BLOCKS_REVERSAL_CHECK.md` "folded
into the structural pass". Snapshot before the pass: `/Users/pmahon/.claude/jobs/898b1db8/tmp/pass/core_before_pass.tex`
(scratch; not in the project). Scratch folder of this pass: `/Users/pmahon/.claude/jobs/898b1db8/tmp/pass/`.

## 1. Outline

Before:

```
Opening
1 The concept in numerical analysis            sec:concept
2 The definition                               sec:definition
  2.1 Objects
  2.2 The errors on the state                  sub:base
  2.3 The models a record admits               sub:bea
3 A reduction                                  sec:face
  3.1 The reduction as a factorisation
  3.2 Reduced observables                      sub:ex1
  3.3 The kernel of the reduction is the kernel of every reduced observable
  3.4 Non-identification along the fibre       sub:ex2
  3.5 Target functionals and the identified algebra   sub:ex3
  3.6 Class-level claims as tests              sub:ex6
  3.7 The fibre as a prediction                sec:content, sub:ex7
4 Several conditions                           sub:ex4
5 A leak                                       sec:leak
  5.1 Exact, approximate, none                 sub:grades
  5.2 Finite-sample resolution                 sub:ex5
6 Limits
7 Conclusion (with the grid of kappa_g)
A Examples                                     app:examples
  A.1 Example S   app:exS     A.2 Example A   app:exA     A.3 Example B   app:exB     A.4 Example C   app:exC
  A.5 The examples against the body            app:grid   (Table tab:examples; paragraphs "A, two conditions", "A, information about the fibre")
  A.6 Checks                                   app:checks (Table tab:checks, one float, overflowed its page by 138 pt)
```

After:

```
Opening (question; Lehmann reading; the grid of kappa_g, moved from the Conclusion)
1 Backward error                               sec:definition
  1.1 The concept in numerical analysis        sec:concept
  1.2 Objects (a table: term | symbol | what it is)
  1.3 The errors on the state                  sub:base
  1.4 The models a record admits               sub:bea
2 A reduction                                  sec:face        (subsections unchanged: sub:ex1, sub:ex2, sub:ex3, sub:ex6, sub:ex7)
3 Several conditions                           sub:ex4         (eq:jointmetric moved up; one Remark on injectivity)
4 A leak                                       sec:leak
  4.1 Exact, approximate, none                 sub:grades
  4.2 Information                              sub:ex5         (new Table tab:rows: the two sampling rows)
  4.3 The condition number of a claim          sub:cond (new)  (Proposition 4 and what follows)
5 Limits
6 Conclusion (four sentences, no grid)
A Examples                                     (same subsections)
  A.6 Checks                                   app:checks (Table tab:checks: the body and Example S; Table tab:checks2: the information and Examples A to C)
```

Labels: none removed. New: `sub:cond`, `tab:rows`, `tab:checks2`. Two labels are no longer referenced but kept:
`eq:kernelprediction` (its one reference sat in a dropped sentence) and `eq:jointmetric` (its one reference sat in the
sentence that now follows the display directly).

## 2. Ledger

Every removed or rewritten sentence that carried a hypothesis, claim, number, status marker or citation. Pure
connective cuts that carried none of these are not listed. A mechanical check (`diffcheck.py` in the scratch folder)
compared snapshot and result: citations with locators, no loss; `\CHECK` marks, 6 → 6; script and Lean paths, none
lost; labels, none lost; numerals, none lost (only additions from the correction). Qualifier counts that fell are
accounted for below: "constant rank" 20 → 17, "to first order" 14 → 12, "stationary" 15 → 14, "standard" 8 → 7.

### Opening

- Old: "A claim is a functional of it with a meaning fixed outside the class, and it has a condition number of its
  own." New: "A claim is a functional $g$ of it with a meaning fixed outside the class, and it has a condition number
  $\cond_g$ of its own."
- Old: "When the observables fix the reduced coefficients and the error of an approximate reduction does not imitate a
  change of them, that number is finite when the claim does not vary along the directions the reduction forgets,
  infinite or large when it does (Proposition~\ref{prop:forward})." New: "Proposition~\ref{prop:forward} gives
  $\cond_g$ at a point. Let the observables fix the reduced coefficients ($A$ positive definite) and, where the
  reduction has an error of size $\epsilon>0$, let that error not imitate a change of them ($L_\perp$ positive
  definite). Write $D_{\ker}g$ for the derivative of $g$ along the directions the reduction forgets. Then $\cond_g$
  is" + the grid (finite / infinite / large is now the grid's entries).
- Old: "Applying it needs four things one rarely has: the reduction's differential; the power of a class test; the
  reductions under each experimental condition; the finite-sample information." Dropped (approved move). Each item
  has a home in the body: the reduction's differential, §2.5 "The computation needs $D\rho$:" + itemize; the power of
  a class test, §2.6 "Such a test needs its power at the record lengths used."; the reductions under each condition,
  §3 "Applying \eqref{eq:rank} needs the $\rho_k$, $Dh$ and a way to decide when a family of conditions spans the
  directions a claim requires"; the finite-sample information, §4.2 "Using this needs the three blocks of
  \eqref{eq:blocks} with their constants. Simulation-based inference can estimate them; in the cases I know they are
  not reported."
- Old: "Three of them read the Fisher metric of the data. The power of a class test instead reads a divergence between
  two reduced distributions." Dropped: a gloss on the dropped list. The divergence lives in §2.6 (Chernoff
  information between $\Lambda(c_0)$ and $\Lambda(c_1)$, `\CHECK` kept).
- Old: "The Fisher metric is degenerate along the fibres of an exact reduction and nearly so with a leak." Lives in
  §2.3: "so at $\epsilon=0$, with the root density of $\Lambda(c)$ differentiable in $L^{2}$ in $c$, its null space
  contains $\ker D\rho$. Its small eigenvalues lie along the directions the reduction nearly forgets".
- Grid and the two sentences after it moved here from the Conclusion (see Conclusion below). Its hypotheses moved
  with it: "at a point", "$A$ positive definite", "$L_\perp$ positive definite where $\epsilon>0$" (the last as "where
  the reduction has an error of size $\epsilon>0$ … ($L_\perp$ positive definite)").

### §1 Backward error (old §1 and §2)

- Old (§1): "For a differential equation $\dot x=F(x)$ solved by a numerical scheme a differentiable curve through the
  computed trajectory exactly solves $\dot x=F(x)+r(t)$, with residual $r$ \parencite{corless2025}." Lives in §1.3:
  "Its \emph{residual} in the model $\theta$ \parencite{corless2025} is [display] … So $\hat x$ solves $\dot
  x=F_\theta(x)+r_\theta(t)$ exactly". Citation moved, not lost.
- Old (§1): "The backward error is then a change of the equation." Lives in §1.3: "the backward error is a change of
  the equation."
- Old (§1): "Put on the starting condition instead, with the equation left alone, it is shadowing." Moved to §1.3:
  "Put on the start instead, with the equation left alone, it is shadowing."
- Old §2.1 Objects paragraph, sentence by sentence → the Objects table (row: term | symbol | what it is):
  - "The record $y\in Y$ is the time series the model is observed through." → row *record*.
  - "It is drawn from a probability distribution on $Y$, its regularity, a point of $\mathcal{P}(Y)$." → row
    *regularity*: "a point of $\mathcal{P}(Y)$ | the probability distribution on $Y$ the record is drawn from".
  - "A statistic is a measurable $\varphi:Y\to\mathbb{R}^k$." → row *statistic*.
  - "Its value $\varphi(y)$ comes with a data uncertainty $\unc$: a bound on how far $\varphi(y)$ can lie from the value
    of the system that produced the record, in a norm on the values of $\varphi$." → row *data uncertainty*, verbatim.
  - "Write $B_{\unc}(\varphi(y))$ for the closed ball of that radius about $\varphi(y)$." → row "$B_{\unc}(\varphi(y))$ |
    the closed ball of radius $\unc$ about $\varphi(y)$".
  - "$\unc$ belongs to the record, not to any model." Kept as prose under the table, verbatim.
  - "With noise it is evaluated from the sampling variability of $\varphi(y)$, as an expanded uncertainty
    $\unc=k\,u_\varphi$: $u_\varphi$ is the standard deviation of $\varphi(y)$ and $k$ a stated coverage factor, which
    fixes the level of confidence." → row *data uncertainty*: "With noise, from the sampling variability of
    $\varphi(y)$: an expanded uncertainty $\unc=k\,u_\varphi$, with $u_\varphi$ the standard deviation of $\varphi(y)$
    and $k$ a stated coverage factor, which fixes the level of confidence."
  - "Without noise it is evaluated from how the record was made: the resolution of the measurement or of what is
    reported, or the accuracy of the scheme that produced it." → same row: "Without noise, from how the record was
    made: the resolution of the measurement or of what is reported, or the accuracy of the scheme that produced it".
  - "The model $\Psi:\Theta\to\mathcal{P}(Y)$ takes the parameters … they generate. The parameters are everything the
    model is given, the starting state included." → row *model*, verbatim.
  - "The binding function is $\varphi\circ\Psi$, with Jacobian $J$, where $\varphi(\Psi(\theta))$ is a fixed functional
    of the regularity of $\varphi(Y)$ such as its mean." → row *binding function*.
  - "Two parameters are observationally equivalent with respect to $\varphi$ if the regularities of $\varphi(Y)$ under
    them are equal." → row *observationally equivalent*: "two parameters under which the regularities of $\varphi(Y)$
    are equal (with respect to $\varphi$)".
  - "A model is selected by the value $\varphi(y)$ of a single record $y$." → row *selected*: "a model chosen by the
    value $\varphi(y)$ of a single record $y$".
  - "Write $\pi:\Theta\to\Pi$ for the coordinates that say which full model one has; the rest tune it." → row "which
    full model | $\pi:\Theta\to\Pi$ | the coordinates that say which full model one has; the rest, $t$, tune it".
  - "An error is written as a change: $\Delta\theta$ for a change of the parameters, a backward error, and
    $\Delta\varphi$ for the change it makes in a statistic, a forward error. A condition number is written $\kappa$."
    → rows *backward error* "a change of the parameters (errors are written as changes)", *forward error* "the change
    $\Delta\theta$ makes in a statistic", *condition number* $\kappa$. Note "Errors written as changes" kept.
- Old (§2.2): "So $\hat x$ solves $\dot x=F_\theta(x)+r_\theta(t)$ exactly, the backward error of
  \S\ref{sec:concept}: a change of the equation." New: "So $\hat x$ solves $\dot x=F_\theta(x)+r_\theta(t)$ exactly:
  the backward error is a change of the equation." (pointer to §1.1 dropped; it is the preceding subsection.)
- Old: "the first by uniqueness of the solution of the Lipschitz equation $\dot x=F_{\theta'}(x)$, the second by
  \eqref{eq:residualshift}." New: "the first by uniqueness of the solution of the Lipschitz equation, the second by
  \eqref{eq:residualshift}." (The equation is the one in the display just above; Lipschitz kept.)
- Old: "For a computed trajectory driven by the same noise as the exact one, from the same start, \eqref{eq:carried}
  holds almost surely at each time, with $r_\theta$ what is left after the noise. Then $\Phi_\theta(t,s)$ is the
  derivative of the noisy solution on that path, started at time $s$ where the computed trajectory is. It holds when
  that solution is twice continuously differentiable in its start, with bounded moments." New: "For a computed
  trajectory driven by the same noise as the exact one, from the same start, \eqref{eq:carried} holds almost surely at
  each time when the noisy solution is twice continuously differentiable in its start, with bounded moments. There
  $r_\theta$ is what is left after the noise, and $\Phi_\theta(t,s)$ the derivative of the noisy solution on that
  path, started at time $s$ where the computed trajectory is." (claim, then conditions; nothing dropped.)
- Old: "For a record of a system no intended model is given and the noise is unknown, and what is compared is two
  distributions." New: "A record of a system has no intended model and unknown noise, so what is compared is two
  distributions."
- Grid for the three settings (§2.2 move 4): not made. The settings differ in two sentences only ("So a model fits
  when its residual is noise of the kind it says, not when it is zero" and the scheme case's "reproduces ⟺ $r=0$"), and
  a grid with the hypotheses in cells was longer than the prose.
- Old (§2.3): "A record of a system with noise is one draw from the system's regularity, so its statistic differs from
  the system's own value by the sampling variability, by at most $\unc$ at the stated level of confidence." New: "With
  noise the record is one draw from the system's regularity. Its statistic differs from the system's own value by the
  sampling variability, by at most $\unc$ at the stated level of confidence."
- Old: "The system itself does not reproduce the statistic exactly, so equality cannot test a fit: a model fits when its
  residual is its own noise (\S\ref{sub:base}). The level set gives way to the inverse image of the ball about the
  data." New: "So equality cannot test a fit (\S\ref{sub:base}), and the level set gives way to the inverse image of
  the ball about the data." "A model fits when its residual is its own noise" lives in §1.3: "So a model fits when its
  residual is noise of the kind it says, not when it is zero."
- "Every backward error, not the smallest", old: "The standard question, whether some nearby input is solved exactly,
  is answered by the smallest backward error. Here the question is about the system, and the record says only which
  models it admits: those in $\Theta_{\unc}(y)$. A backward error is no longer one change. Already on $\Theta_0(y)$, to
  first order, every $\Delta\theta\in\ker J$ is one. So the record fixes a claim only to within its spread over
  $\Theta_{\unc}(y)$." New (three sentences): "The smallest backward error answers whether some nearby input is solved
  exactly. A record says only which models it admits, and already on $\Theta_0(y)$, to first order, every
  $\Delta\theta\in\ker J$ is a backward error. So the record fixes a claim only to within its spread over
  $\Theta_{\unc}(y)$." ("those in $\Theta_{\unc}(y)$" is Definition 1's last line.)
- Units paragraph, old: "The condition numbers below measure $\Theta_{\unc}(y)$ per unit of $\unc$. They are in the units
  of the norm on the values of $\varphi$: with noise the statistic's sampling variability over a unit length of record,
  as in \eqref{eq:pathdistance} for the whole record; without noise a norm chosen and stated.
  Proposition~\ref{prop:forward} is in the same units; Propositions~\ref{prop:kernel} to~\ref{prop:rank} hold for any
  norm." New, inside Definition 2: "The norm on the values of $\varphi$ sets the units: with noise, the statistic's
  sampling variability over a unit length of record, as in \eqref{eq:pathdistance} for the whole record; without noise,
  a norm chosen and stated." and after it: "They measure $\Theta_{\unc}(y)$ per unit of $\unc$.
  Proposition~\ref{prop:forward} is in these units; Propositions~\ref{prop:kernel} to~\ref{prop:rank} hold for any
  norm."
- Old: "A claim about the full model needs a bound on the backward error in the coordinates $\pi$." Dropped:
  motivation only; the content is Definition 2 ($\cond$ on $\pi$) and \eqref{eq:settled}.
- Diameter paragraph, old: "For a scalar claim $g$, at the stated level of confidence and to first order in $\unc$,
  $\operatorname{diam}\,g(\Theta_{\unc}(y))\le2\cond_g\,\unc$ by \eqref{eq:forwardrho}. It holds with the binding
  function smooth, $J$ of constant rank and $Dg$ vanishing on $\ker J$ on a neighbourhood of the kind the constant rank
  theorem gives, $\Theta_{\unc}(y)$ inside it, and $\cond_g$ its supremum there." Removed (approved move); its home is
  Proposition 4 / \eqref{eq:forwardrho}, which already had: scalar $g$; "Let the binding function be smooth, $J$ have
  constant rank and $Dg$ vanish on $\ker J$ near $\theta$. Where $\Theta_{\unc}(y)$ lies in a neighbourhood of $\theta$
  of the kind the constant rank theorem gives, … to first order in $\unc$ … with $\cond_g$ its supremum on that
  neighbourhood." The one missing hypothesis was moved there: Proposition 4 now reads "…of the kind the constant rank
  theorem gives, at the stated level of confidence and to first order in $\unc$".
- Old: "A model that reproduces the system's regularity, if there is one, lies in $\Theta_{\unc}(y)$ at that level, so
  the bound covers it; none is assumed to exist." Moved to right after Proposition 4: "A model that reproduces the
  system's regularity, if there is one, lies in $\Theta_{\unc}(y)$ at the stated level of confidence, so
  \eqref{eq:forwardrho} covers it; none is assumed to exist."

### §2 A reduction (old §3)

- Old (§3.5): "Proposition~\ref{prop:kernel} concerns $\theta$, a coordinate on the model class: reparametrise the
  class and the same regularity has a different $\theta$. A claim concerns a functional $g(\theta)$ fixed by something
  other than the model's own chart, such as a transition temperature or a coupling constant that a separate experiment
  measures. A coordinate of $\theta$ given a meaning outside the chart, as that coupling is, is a functional like any
  other. ``Identify $\theta$'' demands that every such functional be identified at once. No claim needs that and the
  demand does not say which functionals fail." New (approved move, two sentences): "Proposition~\ref{prop:kernel}
  concerns $\theta$, a coordinate on the model class. A claim concerns a functional $g(\theta)$ fixed outside the
  model's own chart, such as a transition temperature or a coupling constant that a separate experiment measures."
  The rest repeats the Opening: "Stated about the full parameter the theorem proves too much. The parameter is a
  coordinate on the model class. A claim is a functional $g$ of it with a meaning fixed outside the class". The
  posterior sentence ("… given $\rho(\theta)$, a prior statement") is kept verbatim.
- Proof of Proposition 1, old: "$\theta$ is not isolated in its fibre, so every neighbourhood $V$ of $\theta$ holds a
  point $\theta'\neq\theta$ of it, equivalent to $\theta$. So the identity map is identified on the fibre meet $V$ for
  no $V$ (Definition~\ref{def:local}), and on the fibre for the same reason: no reduced observable identifies $\theta$
  within its fibre, locally or globally." New: "$\theta$ is not isolated in its fibre, so every neighbourhood $V$ of
  $\theta$ holds such a point $\theta'\neq\theta$. So the identity map is identified neither on the fibre nor on its
  meet with any $V$ (Definition~\ref{def:local}): no reduced observable identifies $\theta$ within its fibre, locally or
  globally." ("such a point" = a point of the fibre equivalent to $\theta$, from the sentence before.)
- Proof of Proposition 2, *Only if*, old: "Two points $\theta,\theta'$ of one fibre have
  $\Psi(\theta)=\Lambda(\rho(\theta))=\Lambda(\rho(\theta'))=\Psi(\theta')$, so they are observationally equivalent with
  respect to every statistic and $g(\theta)=g(\theta')$." New: "Two points $\theta,\theta'$ of one fibre are
  observationally equivalent with respect to every statistic (first step of the proof of
  Proposition~\ref{prop:kernel}), so $g(\theta)=g(\theta')$." (The chain of equalities is that step's display.)
- §3.7, old: "A theory that regards the many-to-one as a virtue holds that the degeneracy manifold confers robustness.
  The degeneracy manifold is the fibre, so the claim is about $\ker D\rho$." New: "A theory that regards the
  many-to-one as a virtue holds that the degeneracy manifold, the fibre, confers robustness."
- Old: "Read this way the many-to-one is the theory's empirical content and not an embarrassment to it." Dropped:
  aside (approved move).
- Old: "Whether any theory of this kind has tested its robustness claim this way I have not checked." Dropped:
  aside (approved move, named in the request).
- Old: "For the reduced observables the first half of \eqref{eq:kernelprediction} is \eqref{eq:kernel}." Dropped: it
  restates \eqref{eq:kernel}, whose display is the first half.
- Old: "The prediction has content for a claim that is not one of them: the record under another condition, or a
  response." New: "The prediction has content for a claim that is not a reduced observable: the record under another
  condition, or a response."
- Old: "It is a statement about a claim whose meaning is fixed outside the model's own chart (\S\ref{sub:ex3})."
  Dropped: restates §2.5's first sentence.
- Kept in §2.7: the prediction display, the test sentence ("Acting on $\theta$ tests it … A single record never
  does."), the diameter statement with its hypotheses ("With no leak and $\Lambda$ injective …").

### §3 Several conditions (old §4)

- \eqref{eq:jointmetric} with its hypothesis ("With the records of the $K$ conditions independent") moved ahead of the
  paragraph that uses it (approved move), unchanged.
- Old: "Where each $I_{\mathcal{C},k}$ is nonsingular at $\rho_k(\theta)$, the data metric has the null space of the
  stacked $D\rho_k$. For the data metric \eqref{eq:jointmetric} and any $v$ [display]. Each term is non-negative and
  each $I_{\mathcal{C},k}$ is nonsingular, so [display]. Hence the metric and the stacked $D\rho_k$ have the same null
  space and the same row span." New: "Where each $I_{\mathcal{C},k}$ is nonsingular at $\rho_k(\theta)$, it has the
  null space and the row span of the stacked $D\rho_k$. For any $v$ [one display joining the two], since each term is
  non-negative and each $I_{\mathcal{C},k}$ is nonsingular."
- Old: "Injectivity of $\Lambda_k$ does not give this ($c\mapsto$ a distribution with parameter $c^3$)." and the
  paragraph "A nonsingular $I_{\mathcal{C},k}$ at $\rho_k(\theta)$ does not by itself make $\Lambda_k$ injective near
  it: … It does when $c\mapsto\sqrt{p_c}$ is continuously differentiable into $L^{2}$, since … injective near the
  point." → one Remark: "Injectivity of $\Lambda_k$ and a nonsingular $I_{\mathcal{C},k}$ are different hypotheses.
  Injectivity does not give a nonsingular $I_{\mathcal{C},k}$ ($c\mapsto$ a distribution with parameter $c^3$). A
  nonsingular $I_{\mathcal{C},k}$ at $\rho_k(\theta)$ does not make $\Lambda_k$ injective near it: [the $f$ example,
  verbatim]. It does when [verbatim]." ("by itself" dropped; the Remark's first sentence carries it.)

### §4 A leak (old §5)

- §4.1, old: "A record long enough to bring $\unc$ below that part along $v$ resolves a functional in the approximate
  grade at the rate the leak sets (\S\ref{sub:ex5})." New: "… resolves a functional in the approximate grade, at a rate
  set by the leak and by how finely the record is sampled (Table~\ref{tab:rows})." (correction)
- Old: "Where the leak only shifts the reduced coefficients no record resolves it, even with
  $\|\Delta\varphi\|_v>\unc$." New: "Where the leak only shifts the reduced coefficients no record resolves it at that
  order, even with $\|\Delta\varphi\|_v>\unc$." Weakened to match §4.2's "the record resolves nothing at this order. It
  may at a higher order or never." and the check's $\epsilon^4$ in the linear pair with the noise level free.
- Old: "The data uncertainty has to be reported before the leak can be read against anything." Dropped: duplicate of
  the paragraph's first sentence, "The data uncertainty decides whether a leak of that size counts."
- §4.2 and §4.3: see §3 of this record (the correction) for every sentence of eq:blocks to eq:fic. Other items:
  - Old: "Where the information comes from matters more than the constant: which statistics resolve the fibre in a
    long record depends on where $L_\perp$ accumulates, a property of the reduction (Figure~\ref{fig:leak})." New:
    "Which statistics resolve the fibre in a long record depends on where $L_\perp$ accumulates, a property of the
    reduction (Figure~\ref{fig:leak}, for a coarse record)." Evaluative clause dropped; scope added.
  - Old display after Proposition 4: "whole record, units above: $A=I_{\mathcal{C}}$, $C,L$ of \eqref{eq:blocks};
    reduced observables, $\epsilon=0$: $A=D\varphi'^{\top}D\varphi'$, positive definite when $D\varphi'$ is injective
    (\S\ref{sub:ex3})." New: whole-record half in "The whole record" paragraph: "Then $A=I_{\mathcal{C}}$, $C$ is that
    of \eqref{eq:blocks}, $\epsilon^{2}L=K$"; reduced-observable half: "For reduced observables at $\epsilon=0$,
    $A=D\varphi'^{\top}D\varphi'$, positive definite when $D\varphi'$ is injective (\S\ref{sub:ex3})."
  - Old order: the $I_1$ paragraph stood before Proposition 4. New: Proposition 4 first (claim first), then "The whole
    record", "The reach", "The focused information criterion", the identifiability vocabulary, each as an italic run-in.
  - Notes: split. §4.1 notes: Chis et al.; Jirsa (grades). §4.2 notes: Andrews and Cheng with all locators; Hashemi.
    §4.3 notes: the "None of Proposition 4 is new" paragraph, unchanged.

### §5 Limits

- Item 1, old: "Where the reach \eqref{eq:reach}, of order $\unc/\epsilon$, is not small against …" New: "Where the
  reach \eqref{eq:reach} is not small against …". The order now lives at \eqref{eq:reach}, with both rows.
- Old: "$\Theta_{\unc}(y)$ leaves that neighbourhood. Where it is not small …" New: "$\Theta_{\unc}(y)$ leaves it.
  Where the reach is not small …".
- Old: "For $g\in\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$, with equality if
  and only if $D_{\mathcal{C}}g\,A^{-1}C^{\top}=0$;" Dropped as a second home. Lives in Proposition 4(ii): "If
  $D_{\ker}g=0$ … the value is at least that of (i), with equality if and only if $D_{\mathcal{C}}g\,A^{-1}C^{\top}=0$"
  ($\epsilon>0$ is case (ii)'s hypothesis; $g\in\mathcal{A}_\rho$ gives $D_{\ker}g=0$ where $D\rho$ is onto, which
  Proposition 4 assumes).
- Old: "…; in a linear model with a bounded fibre, at fixed $\unc$ the backward error passes from one to the other
  without a jump." (second clause of the sentence that began "For $g\in\mathcal{A}_\rho$".) New: "For
  $g\in\mathcal{A}_\rho$, in a linear model with a bounded fibre, at fixed $\unc$ the backward error passes from (ii)
  to (i) without a jump." The scope "For $g\in\mathcal{A}_\rho$" is kept on this clause.
- Item 3, old: "This is exact when the reduced model is the slice $k=k_0$ of the full one on which the leak vanishes. A
  reduced model need not be such a slice." New: one sentence, joined by a semicolon.
- Old: "The criterion's asymptotics hold the model fixed and let the misspecification shrink as the inverse square root
  of the sample size \parencite[(2.1)]{claeskens2003}, with an information matrix of full rank
  \parencite[\S2.1, p.~901]{claeskens2003}; here it is singular at $\epsilon=0$." New: "The criterion's asymptotics
  hold the model fixed, let the misspecification shrink as the inverse square root of the sample size
  \parencite[(2.1)]{claeskens2003} and take an information matrix of full rank \parencite[\S2.1, p.~901]{claeskens2003};
  here it is singular at $\epsilon=0$."
- Old: "A misspecification of fixed size lies outside them: modelling bias then dominates once the sample is large
  \parencite[\S8, p.~914]{claeskens2003}. The exception is a focus linear in the mean parameters of a linear regression
  model, where the criterion's formula (3.1) gives the mean squared error exactly at every sample size
  \parencite[\S5.5, pp.~907--908]{claeskens2003}." New: "A misspecification of fixed size lies outside them, and
  modelling bias then dominates once the sample is large \parencite[\S8, p.~914]{claeskens2003}, except for a focus
  linear in the mean parameters of a linear regression model, where the criterion's formula (3.1) gives the mean
  squared error exactly at every sample size \parencite[\S5.5, pp.~907--908]{claeskens2003}." (wording of the claim
  verbatim.)
- Old: "Whether the criterion's asymptotics cover $\epsilon\to0$ for a leak that is nonlinear in $k$ is not decided
  here." New: "… for a leak nonlinear in $k$ is not decided here."
- Last paragraph, old: "…and its one worked rate on a conjectured generator (Conjecture~\ref{conj:leaky})." New:
  "…and its worked rate for a coarse record on a conjectured generator (Conjecture~\ref{conj:leaky})." The
  continuous-record rate for Example A is now a Monte Carlo of the full system, not of the conjectured generator.
- Old: "\eqref{eq:leakrate} holds when $\epsilon\sqrt{T}$ is large." (correction, §3 below).
- Kept as a fact, verbatim: "One estimator on one simulated system attains it at one sampling interval and is biased
  at a shorter one, still two dozen fast times long (\path{notes/estimator_plan.md})." Not linked to the two rows.

### §6 Conclusion

- Old: "Where $\Theta_{\unc}(y)$ lies in one neighbourhood of the kind the constant rank theorem gives, a fit within
  $\unc$ bounds the backward error of a scalar claim $g$ by $2\cond_g\,\unc$ to first order, with $\cond_g$ its
  supremum there (Proposition~\ref{prop:forward})." Dropped as a second home: Proposition 4 and \eqref{eq:forwardrho}
  state it with these hypotheses.
- Old: "At a point, with $A$ positive definite and $L_\perp$ positive definite where $\epsilon>0$, $\cond_g$ is [grid]"
  + "Where $D\rho$ is onto, every differentiable $g\in\mathcal{A}_\rho$ has $D_{\ker}g=0$. A $g\notin\mathcal{A}_\rho$
  can have it at a point, as $\theta_1+\theta_2^{2}$ at $\theta_2=0$ with $\rho=\theta_1$. How much such a claim varies
  over a fibre is its diameter there (\S\ref{sub:ex7})." Moved to the Opening, verbatim except the grid's ε>0 entry
  (correction, §3 below) and a gloss, since the Opening comes before the definitions: "Where the reduction's
  differential $D\rho$ is onto, every differentiable $g$ in its identified algebra $\mathcal{A}_\rho$
  (\S\ref{sub:ex3}) has $D_{\ker}g=0$."
- Kept, verbatim: the first two sentences and "All of this is assembled from known pieces." Three sentences in all;
  nothing added.

### Appendix

- Example S, old: "So the computed record is the exact record of the model $\hat\theta$ at the times of the steps. The
  intended model does not reproduce it: the difference of the two trajectories is the scheme's forward error. And
  $\hat\theta-\theta_0$ is the scheme's backward error in the standard sense: a growth rate of $0.050$ and a frequency
  lower by $0.33\%$ at $\tau=0.1$. It does not depend on the length of the record. The forward error grows with it."
  New: "So the computed record is the exact record of the model $\hat\theta$ at the times of the steps. Its difference
  from the intended model's trajectory is the scheme's forward error, and $\hat\theta-\theta_0$ its backward error in
  the standard sense: a growth rate of $0.050$ and a frequency lower by $0.33\%$ at $\tau=0.1$. The backward error does
  not depend on the length of the record; the forward error grows with it." ("The intended model does not reproduce
  it" is implied by a nonzero forward error.)
- Old: "In the notation of \S\ref{sub:bea}, $\Delta\varphi(\hat\theta)=0$, $\Delta\varphi(\theta_0)$ is the scheme's
  forward error and $\Delta\theta=\hat\theta-\theta_0$ its backward error." New: "In the notation of \S\ref{sub:bea},
  $\Delta\varphi(\hat\theta)=0$." The rest repeats the paragraph above.
- Example A, old: "This is for a stationary record. When the record is not stationary, $\rho$ also carries $x(0)$ and
  each fibre fixes it; $z(0)$ stays free." New: "This is for a stationary record; otherwise $\rho$ also carries $x(0)$,
  which each fibre fixes, and $z(0)$ stays free."
- Conjecture 1, old: "It passes three checks. On a linear slow--fast pair it is exact through relative $O(\epsilon)$
  and wrong in sign without the cross term $2D\langle\nabla_x\Phi\rangle$. With a deterministic fast sector it is
  \eqref{eq:correction}. With slow noise it is \eqref{eq:leakynoise}, whose stationary density matches a pre-registered
  Monte Carlo of the full system to the next order." New: "It passes three checks (Table~\ref{tab:checks2})." The three
  checks moved verbatim into that row's reach column, which before said only "the three checks named after it".
- "A, two conditions", old: "The direction the second condition removes is the rescaling of $z$, which only changes
  the unit the hidden variable is measured in. The input $u$ is stated in that unit, so the condition calibrates it. It
  does not touch $\gamma$." New: "The direction the second condition removes is the rescaling of $z$, which only
  changes the unit of the hidden variable. The input $u$ is stated in that unit, so the condition calibrates it and does
  not touch $\gamma$."
- "A, information about the fibre", lead sentence. Old: "$\gamma$ enters the record through the initial transient and
  through the change of slow speed in \eqref{eq:correction}." New: "…through the initial transient, through the change
  of slow speed in \eqref{eq:correction} and, in a record finer than $1/\gamma$, through the filtered fast
  fluctuations." The added channel is the paper's own clause ("a record finer than $1/\gamma$ sees the filtered fast
  fluctuations directly"), now also in the continuous sub-bullet.
- Bullet 3, old: "near one fixed point the information arrives through the relaxation rate … and is confounded with
  $\varepsilon_0$. $\gamma$ separates only on excursions …". New: "in a record sampled coarser than $1/\gamma$, near one
  fixed point the information arrives …" (rest verbatim). Scoped because the continuous-record law
  $a^2b^2\mathbb{E}[x^4]/\gamma^3$ weights $x^4$, which does not vanish at the fixed points $x=\pm\sqrt{\varepsilon_0/ab}$,
  so the bullet's "only on excursions" is not shown for a continuous record. ⟦HAND⟧ inference from the check's law; a
  weakening, not a new claim.
- "A, information about the fibre", bullet 2: see §3 below. Reordered: the rescaling sentence and the $(a,b)$-plane sentence,
  which hold for every sampling, moved ahead of the two sampling sub-bullets, verbatim.
- Figure 3 caption: see §3 below.
- Checks: one float split into two (`tab:checks`, `tab:checks2`); the old float ran 138 pt off its page (pre-existing
  LaTeX warning, now gone). Rows unchanged except: the eq:leakrate row (scope, §3); the "A, information about the
  fibre" row (scope, §3); the Conjecture row (checks moved in). Three new rows (§3, §4). Preamble: "The scripts are in
  \path{notes/}." → "The scripts are in \path{notes/} unless the row says otherwise."

## 3. The correction, sentence by sentence

Source: `notes/BLOCKS_REVERSAL_CHECK.md` §4, list "Sentences in core.tex that assert the old claim". Scheme chosen:
eq:blocks, eq:efficient and eq:leakrate are written with a generic kernel block $K$ and its Schur complement $S$, all
exact; Table `tab:rows` (record | kernel block | kernel block of $I_T^{-1}$ | bound | valid, and $g$ resolved, once)
holds the two rows. Proposition 4 is kept as written (option (b), §4 below).

- **l.525–528 eq:blocks.** Old: "$I_T(\theta)=T\begin{pmatrix} I_{\mathcal{C}} & \epsilon C^{\top}\\ \epsilon C &
  \epsilon^{2}L\end{pmatrix}$, $C=\mathbb{E}[\ell s^{\top}]$, $L=\mathbb{E}[\ell\ell^{\top}]$, a stiff block, a leak
  block of order $\epsilon^{2}$ and a cross block of order $\epsilon$." New: "$I_T(\theta)=T\begin{pmatrix}
  I_{\mathcal{C}} & \epsilon C^{\top}\\ \epsilon C & K\end{pmatrix}$: a stiff block $I_{\mathcal{C}}$, the information
  of \eqref{eq:fisher} for a unit length, a cross block of order $\epsilon$ and a kernel block $K$ whose order depends on
  the sampling (Table~\ref{tab:rows})." Table row 1: "sampled at $\Delta$ with $\Delta/\epsilon\gg1$ | $\epsilon^{2}L$";
  row 2: "continuous, or $\Delta\lesssim\epsilon$ | $\epsilon L_{\mathrm{f}}$". The score expansion ($\epsilon\ell_v$,
  $s$, $C=\mathbb{E}[\ell s^\top]$, $L=\mathbb{E}[\ell\ell^\top]$) moved to the "Coarse record" bullet under the table,
  as the derivation of row 1. Hypotheses kept: "with $D\rho$ onto near $\theta$", "block by block to leading order",
  "The factor $T$ is for an ergodic record and for parameters the dynamics does not forget; …" verbatim.
- **Kernel coordinate.** New, once: "The orders in Table~\ref{tab:rows} are per unit of the fibre coordinate in which
  the leak enters at $O(\epsilon)$, such as $\log\gamma$ in Example~A; per unit of $\epsilon$ itself each power drops by
  2."
- **l.530 eq:efficient.** Old: "$(I_T^{-1})_{\ker}=\frac{1}{T\epsilon^{2}}L_\perp^{-1}$, $L_\perp=L-CI_{\mathcal{C}}^{-1}C^{\top}$,
  with $L_\perp$ the covariance of the leak score after regression on the reduced scores, the efficient information for
  the kernel coordinates." New: "$(I_T^{-1})_{\ker}=\frac1T S^{-1}$, $S=K-\epsilon^{2}CI_{\mathcal{C}}^{-1}C^{\top}$,
  with $S$ the efficient information for the kernel coordinates: what their scores carry after regression on the
  reduced scores." Table column "$(I_T^{-1})_{\ker}$": "$L_\perp^{-1}/(\epsilon^{2}T)$" and
  "$L_{\mathrm{f}\perp}^{-1}/(\epsilon T)$"; caption: "$L_\perp=L-CI_{\mathcal{C}}^{-1}C^{\top}$ and
  $L_{\mathrm{f}\perp}=L_{\mathrm{f}}-\epsilon CI_{\mathcal{C}}^{-1}C^{\top}=L_{\mathrm{f}}+O(\epsilon)$." The phrase
  "$L_\perp$ is the covariance of the leak score after regression on the reduced scores" kept in the Coarse-record
  bullet. "With $I_{\mathcal{C}}$ and $L_\perp$ positive definite" → "With $I_{\mathcal{C}}$ and $S$ positive definite"
  (same condition in row 1, since $S=\epsilon^2L_\perp$). The singular-range sentence kept verbatim with "It" now $S$.
- **l.535–538 eq:leakrate.** Old: "$\operatorname{Var}\hat g\ge c_g^{2}/(\epsilon^{2}T)$, $c_g^{2}=D_{\ker}gL_\perp^{-1}D_{\ker}g^{\top}$,
  to leading order in $\epsilon$ and valid when $\epsilon\sqrt{T}$ is large, for the assumed expansion of the score".
  New: "$\operatorname{Var}\hat g\ge\frac1T D_{\ker}gS^{-1}D_{\ker}g^{\top}$, to leading order in $\epsilon$ and for the
  assumed expansion of the score". Table: bound "$c_g^{2}/(\epsilon^{2}T)$" | "valid, and $g$ resolved, once
  $\epsilon\sqrt{T}$ is large" (row 1); "$c_g^{2}/(\epsilon T)$" | "$\epsilon T$ is large" (row 2); caption: "$c_g^{2}=
  D_{\ker}gL_\perp^{-1}D_{\ker}g^{\top}$ in the first row and $D_{\ker}gL_{\mathrm{f}\perp}^{-1}D_{\ker}g^{\top}$ in the
  second." The hypothesis "valid when $\epsilon\sqrt T$ is large" is the table's last column.
- **l.538** "Where $D_{\ker}g$ lies in the range of $L_\perp$ the record resolves $g$ once $\epsilon\sqrt{T}$ is
  large." New: "Where $D_{\ker}g$ lies in the range of the row's $L_\perp$ or $L_{\mathrm{f}\perp}$, the record resolves
  $g$ in the regime the table gives." The next three sentences ("Where it does not … It may at a higher order or never.
  The regimes in $\epsilon\sqrt{T}$ have the form of weak, semi-strong and strong identification …") kept verbatim; the
  last stays tied to $\epsilon\sqrt T$, the coarse row.
- **New (from §4 of the check), the coarse row's conditions.** "$L_\perp$ need not be nonsingular: in a linear
  slow--fast pair with one kernel coordinate it is with the slow noise level known, while with that level a free
  reduced coefficient the leak only shifts the reduced coefficients at this order and the efficient information is of
  order $\epsilon^{4}$. The constant $L$ is not uniform in $\Delta$. With the slow noise level known it grows as
  $\Delta$ shrinks and meets the second row at $\Delta\sim\epsilon$."
- **New, where the continuous information comes from.** "The information comes from frequencies of order $1/\epsilon$,
  where the effective noise level of the reduced model meets the bare one."
- **New, status.** "Both rows are checked numerically on a linear slow--fast pair, by three independent routes between
  them, and the second row for Example~A by Monte Carlo (Table~\ref{tab:checks2})." The Checks row says which routes
  cover which row (Whittle and Kalman as Δ→0 for row 2; Toeplitz, with Kalman agreeing at γΔ ≤ 20, for row 1).
- **l.542** "Let $I_1=\lim I_T/T$ be the information per unit length of what is recorded, at its sampling, where the
  limit is finite. To leading order in $\epsilon$ it is the bracket of \eqref{eq:blocks}." New: "… where the limit is
  finite. To leading order in $\epsilon$ it is the bracket of \eqref{eq:blocks}, with the kernel block of the record's
  row of Table~\ref{tab:rows}." The whole-state sentence ("With the whole state recorded, drift parameters and a
  stationary record, \eqref{eq:pathdistance} gives $I_1$ in closed form.") kept unchanged: the check marks its order as
  ⟦HAND, unverified⟧ and a pointer only. See open item below.
- **l.545** "$c_g^{2}/(\epsilon^{2}T)=(\cond_g\,\unc)^{2}$ to leading order in $\epsilon$". New: "$(\cond_g\unc)^{2}=
  \frac1T D_{\ker}gS^{-1}D_{\ker}g^{\top}$, the bound \eqref{eq:leakrate}, to leading order in $\epsilon$", followed by
  "In the first row of Table~\ref{tab:rows} $L$ is fixed as $\epsilon\to0$ and $\epsilon\cond_g\to c_g$. In the second
  $L=L_{\mathrm{f}}/\epsilon$, so $\epsilon^{2}L_\perp=\epsilon L_{\mathrm{f}\perp}$ and [display $\cond_g^{2}=
  D_{\mathcal{C}}gI_{\mathcal{C}}^{-1}D_{\mathcal{C}}g^{\top}+\epsilon^{-1}wL_{\mathrm{f}\perp}^{-1}w^{\top}$]. If
  $D_{\ker}g\neq0$, then $\sqrt{\epsilon}\cond_g\to(D_{\ker}gL_{\mathrm{f}}^{-1}D_{\ker}g^{\top})^{1/2}$ as
  $\epsilon\to0$ with $L_{\mathrm{f}}$ held fixed. If $D_{\ker}g=0$, the value is $D_{\mathcal{C}}g(I_{\mathcal{C}}-\epsilon
  C^{\top}L_{\mathrm{f}}^{-1}C)^{-1}D_{\mathcal{C}}g^{\top}$, and $\epsilon$ does not cancel."
- **l.562** "…which is $c_g$ of \eqref{eq:leakrate} when $J^{\top}J=I_1$." New: "…which is $c_g$ of the first row of
  Table~\ref{tab:rows} when $J^{\top}J=I_1$."
- **l.597** "whole record, units above: $A=I_{\mathcal{C}}$, $C,L$ of \eqref{eq:blocks}". New: "Then
  $A=I_{\mathcal{C}}$, $C$ is that of \eqref{eq:blocks}, $\epsilon^{2}L=K$".
- **l.602–605 eq:reach.** Display unchanged ($\epsilon\|L_\perp^{1/2}\Delta k\|\le2\unc$, exact for any $L$). Old: "so
  the union of fibres of \eqref{eq:tube} closes to a length of order $\unc/\epsilon$ along them." New: "so for the whole
  record the union of fibres of \eqref{eq:tube} closes along them to a length of order $\unc/\epsilon$ for a coarse
  record and $\unc/\sqrt{\epsilon}$ for a continuous one, where $\epsilon L_\perp^{1/2}=\sqrt{\epsilon}\,L_{\mathrm{f}\perp}^{1/2}$."
- **l.610 eq:fic.** Display unchanged ($Q=\epsilon^{-2}L_\perp^{-1}$, exact for any $L$). Added: "with
  $Q=\epsilon^{-1}L_{\mathrm{f}\perp}^{-1}$ for the whole of a continuous record."
- **l.648 Limits.** Old: "\eqref{eq:leakrate} holds when $\epsilon\sqrt{T}$ is large." New: "\eqref{eq:leakrate} holds
  in the regime its row of Table~\ref{tab:rows} gives: $\epsilon\sqrt{T}$ large for a coarse record, $\epsilon T$ large
  for a continuous one."
- **l.656 grid.** Old ε>0 entry: "of order $1/\epsilon$ where the leak reaches $g$". New (grid now in the Opening):
  "where the leak reaches $g$: of order $1/\epsilon$ for a record sampled at an interval $\Delta\gg\epsilon$,
  $1/\sqrt{\epsilon}$ for a continuous record".
- **l.520 (§5.1 pointer).** See §4 ledger above: "…at a rate set by the leak and by how finely the record is sampled
  (Table~\ref{tab:rows})."
- **l.795–799 Example A bullet.** Old: "a stationary record with process noise $\sigma$ on $x$ carries $O(T)$. The
  Fisher information … [display $I_{\gamma\gamma}(T)\approx\ldots$]. Per unit of $\log\gamma$ this is of order
  $\epsilon^{2}$ with $\epsilon=1/\gamma$, the scaling of \eqref{eq:blocks}. … At $\gamma=10$ … $7.5\%$ … $40\%$ …
  $6\%$ … This counts the drift. The noise amplitude … depends on its time resolution; a record finer than $1/\gamma$
  sees the filtered fast fluctuations directly;" New: parent bullet "a stationary record with process noise $\sigma$ on
  $x$ carries $O(T)$, at an order set by its sampling (Table~\ref{tab:rows})." + two sub-bullets:
  - "*Sampled coarser than $1/\gamma$, with $\sigma$ known.*" [Kutoyants sentence and display, verbatim] "This reads the
    effective equation with the continuous-record formula; its numbers are unchecked against a simulation of a coarsely
    sampled record. Per unit of $\log\gamma$ it is of order $\epsilon^{2}$ with $\epsilon=1/\gamma$, the first row of
    Table~\ref{tab:rows}." [density sentence, scores sentence, 7.5% / 40% / 6% sentence, "This counts the drift.", noise
    amplitude sentence: verbatim; "With $\varepsilon_0$ and $ab$ unknown and $\sigma$ known only $L_\perp$ counts." →
    "With $\varepsilon_0$ and $ab$ unknown only $L_\perp$ counts.", σ known now in the sub-bullet's heading.]
  - "*Recorded continuously.* A record finer than $1/\gamma$ sees the filtered fast fluctuations directly. The
    $\gamma\gamma$ entry falls as $\gamma^{-3}$, so it is of order $\epsilon$ per unit of $\log\gamma$, the second row
    of Table~\ref{tab:rows}. Its efficient part, after the scores of $\varepsilon_0$ and $ab$, is $84\%$ to $99\%$ of it
    for $\gamma$ from $10$ to $160$. At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is about 26
    times the display above. The law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$, from the fast filter acting on a rough
    path, fits the simulation to $0.3\%$ at $\gamma=160$ (Monte Carlo, Table~\ref{tab:checks2})." The law is ⟦HAND⟧ in
    the check; the paper says "fits … at γ = 160", not "is". At γ = 10 it is about 20% off (1.01e−3 against 8.37e−4),
    which is why the γ is named. "$\gamma^{-3}$" is the fitted −2.96.
- **l.805 Figure 3 caption.** Old: "(b) The stationary density $\pi(x)$ of the effective equation …". New: "(b) For a
  record sampled coarser than $1/\gamma$: the stationary density $\pi(x)$ of the effective equation …", rest verbatim.
- **Checks rows.**
  - Old "\eqref{eq:leakrate} as $\cond_g=c_g/\epsilon$ | Lean … | the $2\times2$ case; general blocks". New:
    "\eqref{eq:leakrate} as $\cond_g=c_g/\epsilon$, first row of Table~\ref{tab:rows} | Lean … | the $2\times2$ case of
    that row, kernel block $\epsilon^{2}a$; general blocks". Lean names unchanged.
  - Old "A, information about the fibre | … | the $\gamma$-derivative of the drift; the $7.5\%$, which rises to $14\%$
    at $\gamma=80$; …". New: "…the $\gamma$-derivative of the drift; for a coarse record, from the effective equation
    \eqref{eq:leakynoise}, the $7.5\%$, which rises to $14\%$ at $\gamma=80$; …".
  - New row "Table~\ref{tab:rows}, a linear slow--fast pair | `whittle.py`, `kalman.py`, `toeplitz.py`, `freqsplit.py` |
    …model, coordinate, γ range; row 2: Whittle and Kalman as Δ→0 agree to a relative 2×10⁻⁴ (1.8112e−2 against
    1.8116e−2 at γ = 10; 7.7266e−4 against 7.7278e−4 at γ = 320), slopes −0.95 to −0.99, cross
    block as γ⁻¹, 69% at γ/10<ω<γ; row 1 (Δ fixed, γΔ ≥ 10): Toeplitz, Kalman agreeing at γΔ ≤ 20, kernel block
    γ^−1.81 to γ^−1.94, efficient part ε² with the slow noise level known, ε⁴ with it free. Scripts in the check's
    record, \path{notes/BLOCKS_REVERSAL_CHECK.md}". Numbers from the check §2: slopes of L over γΔ ≥ 10 rows, −1.81 to
    −1.94 (Δ ∈ {0.25, 0.5, 1}, B ∈ {0, 1}).
  - New row "A, a continuous record | `exampleA_continuous.py`, `exampleA_continuous_halfdt.py`,
    `anchor_linear_mc.py` | Monte Carlo, σ = 0.45, ε₀ = a = b = 1, 200 runs of 20 slow times, step 0.02/γ, γ = 10, 40,
    160: I_γγ ∝ γ^−2.96; efficient share 0.84, 0.95, 0.99; 26 times the display at γ = 160; the loop matches the exact
    Whittle value on the linear pair to 0.4%; halving the step moves Example A by 0.2%. Scripts in the check's record,
    \path{notes/BLOCKS_REVERSAL_CHECK.md}".
  - New row "Proposition 4, second row of Table~\ref{tab:rows} | `check_prop4_generic.py`, a scratch script | … the
    script and its output are in \path{notes/STRUCTURE_PASS_2026-12-03.md}" (§4 below).
- **Not changed, on purpose.** "for the assumed expansion of the score" (eq:leakrate) and "The approximate grade rests
  on an expansion of the score in $\epsilon$ that is assumed and not derived" (Limits) stay and cover both rows.
  Limits item 1's "Between lie the regimes of weak, semi-strong and strong identification" stays as written.

**Open, not settled by this pass.** "With the whole state recorded, drift parameters and a stationary record,
\eqref{eq:pathdistance} gives $I_1$ in closed form" now sits next to "with the kernel block of the record's row". A
whole-state record is in neither row; the check's ⟦HAND, unverified⟧ note says its kernel block looks larger than
either (order 1/ε, or exact identification of γ). Left as the check's pointer.

## 4. Proposition 4: choice, hand derivation, numeric check

**Choice: (b).** Proposition 4, its proof, the Lean pointer and Limits item 2 stay as written. A display for the
continuous row follows Proposition 4 under "The whole record".

Why (b) is exact, not an approximation. ⟦HAND⟧ At fixed $\epsilon>0$ any kernel block $K$ of $J^\top J$ can be written
$\epsilon^2L$ with $L:=K/\epsilon^2$. Proposition 4's algebra uses only $A$ and $L_\perp=L-CA^{-1}C^\top$ positive
definite, so eq:split holds for every $K$:

- $L_\perp = K/\epsilon^2 - CA^{-1}C^\top = S/\epsilon^2$ with $S=K-\epsilon^2CA^{-1}C^\top$ (the Schur complement of
  $A$), so $\epsilon^{-2}wL_\perp^{-1}w^\top = wS^{-1}w^\top$ and
  $\kappa_g^2 = D_{\mathcal C}g\,A^{-1}D_{\mathcal C}g^\top + w\,S^{-1}w^\top$, $w=D_{\ker}g-\epsilon D_{\mathcal C}gA^{-1}C^\top$.
  Direct check of the inverse: $(J^\top J)^{-1} = \begin{pmatrix}A^{-1}+\epsilon^2A^{-1}C^\top S^{-1}CA^{-1} &
  -\epsilon A^{-1}C^\top S^{-1}\\ -\epsilon S^{-1}CA^{-1} & S^{-1}\end{pmatrix}$; the quadratic form in
  $(D_{\mathcal C}g, D_{\ker}g)$ is $D_{\mathcal C}gA^{-1}D_{\mathcal C}g^\top + \epsilon^2 aS^{-1}a^\top -
  2\epsilon aS^{-1}D_{\ker}g^\top + D_{\ker}gS^{-1}D_{\ker}g^\top$ with $a=D_{\mathcal C}gA^{-1}C^\top$, which is
  $D_{\mathcal C}gA^{-1}D_{\mathcal C}g^\top + (D_{\ker}g-\epsilon a)S^{-1}(D_{\ker}g-\epsilon a)^\top$.
- Continuous row, $K=\epsilon L_{\mathrm f}$: $L=L_{\mathrm f}/\epsilon$, $S=\epsilon(L_{\mathrm f}-\epsilon
  CA^{-1}C^\top)=\epsilon L_{\mathrm f\perp}$, so $\kappa_g^2 = D_{\mathcal C}gA^{-1}D_{\mathcal C}g^\top +
  \epsilon^{-1}wL_{\mathrm f\perp}^{-1}w^\top$. Then $\epsilon\kappa_g^2 = \epsilon D_{\mathcal C}gA^{-1}D_{\mathcal C}g^\top
  + wL_{\mathrm f\perp}^{-1}w^\top \to D_{\ker}gL_{\mathrm f}^{-1}D_{\ker}g^\top$ as $\epsilon\to0$ with $L_{\mathrm f}$
  fixed, since $w\to D_{\ker}g$ and $L_{\mathrm f\perp}\to L_{\mathrm f}$.
- $D_{\ker}g=0$: Proposition 4 gives $D_{\mathcal C}g(A-C^\top L^{-1}C)^{-1}D_{\mathcal C}g^\top$; with
  $L^{-1}=\epsilon L_{\mathrm f}^{-1}$ this is $D_{\mathcal C}g(A-\epsilon C^\top L_{\mathrm f}^{-1}C)^{-1}D_{\mathcal C}g^\top$,
  so ε no longer cancels. The inequality "at least that of (i), equality iff $D_{\mathcal C}gA^{-1}C^\top=0$" is an
  identity at fixed ε, so it holds in both rows.
- Proposition 4's sentences "ε enters only through the blocks" and "εκ_g → … as ε → 0 with the blocks held fixed"
  are true as stated. They describe the coarse row, where $L$ is the block held fixed. The new text says so ("In the
  first row … $L$ is fixed as $\epsilon\to0$").
- Reach: $\epsilon L_\perp^{1/2} = S^{1/2} = \sqrt\epsilon L_{\mathrm f\perp}^{1/2}$, so the projection of the
  compatible ellipsoid on the kernel coordinates, $\{k: k^\top Sk\le(2U)^2\}$, has length of order $U/\epsilon$ (row 1)
  or $U/\sqrt\epsilon$ (row 2). FIC: $Q=(M^{-1})_{kk}=S^{-1}=\epsilon^{-2}L_\perp^{-1}=\epsilon^{-1}L_{\mathrm f\perp}^{-1}$.
- Lean: `leaky_condition_number` states the 2×2 form with kernel block $\epsilon^2a$ (first row), and
  `leaky_condition_number_limit` its ε → 0 value. Neither covers the continuous row's limit. The Checks table says so.

Why not (a): restating Proposition 4 with a generic K would have changed the proof, Limits item 2
(`diag(A, ε²L_⊥)`, "a singular $L_\perp$") and the scope of four Checks rows, for no gain in content, since (b) is
already exact.

**Numeric check** (`/Users/pmahon/.claude/jobs/898b1db8/tmp/pass/check_prop4_generic.py`, run with
`perl -e 'alarm shift; exec @ARGV' 120 python3 …`, a few seconds, well under 200 MB). Output:

```
limits as eps -> 0 (blocks held fixed):
  eps=1e-01  coarse eps*kappa/c_g = 0.955426   continuous sqrt(eps)*kappa/c_g = 4.769841
  eps=1e-02  coarse eps*kappa/c_g = 0.981531   continuous sqrt(eps)*kappa/c_g = 1.011918
  eps=1e-03  coarse eps*kappa/c_g = 0.998029   continuous sqrt(eps)*kappa/c_g = 1.001091
  eps=1e-04  coarse eps*kappa/c_g = 0.999802   continuous sqrt(eps)*kappa/c_g = 1.000108
max relative discrepancies: {'split': '5.6e-15', 'sup': '3.3e-15', 'dk0': '7.0e-15', 'Efac': '1.8e-15', 'reach': '3.8e-15', 'fic': '5.5e-15'}
random feasible v exceeding the split value: 0
trials skipped (S not positive definite): 16
Dk=0 value >= reduced value in all trials: True
equality when Dc A^-1 C^T = 0: True
option (b): eq:split with L = K/eps^2, continuous-row display, Dk=0 continuous value; max rel diff 2.0e-15
singular S: split with pseudo-inverse vs sup, max rel diff 2.4e-14 ; null-direction failures 0
```

What it tests: the generic split against $DgM^{-1}Dg^\top$ and against 20 000 random feasible directions per trial (300
random block sets, sizes 1–3, ε from 0.01 to 1, coarse, continuous and generic K); the attained maximiser; the
$D_{\ker}g=0$ value and its inequality and equality case; the $E$ factorisation of Limits item 2; the reach as a
projection; the FIC form; option (b) (eq:split fed $L=K/\epsilon^2$, the continuous display, the continuous
$D_{\ker}g=0$ value), 200 trials; the singular-S case with a pseudo-inverse and the unbounded null direction, 100 trials;
the two limits. The script is a reimplementation of the algebra, so it is a check of the algebra, not of the blocks'
orders, which come from the reversal check.

Script:

```python
"""Numeric check of Proposition 4 restated with a generic kernel block K.

J^T J = [[A, eps C^T], [eps C, K]], S = K - eps^2 C A^{-1} C^T,
kappa_g^2 = sup{ (Dg v)^2 : v^T M v <= 1 } = Dg M^{-1} Dg^T
          = Dc A^{-1} Dc^T + w S^{-1} w^T,  w = Dk - eps Dc A^{-1} C^T.
Checks, on random blocks:
 1. the split formula against Dg M^{-1} Dg^T, the attained maximiser and 20000 random feasible directions;
 2. Dk = 0: equals Dc (A - eps^2 C^T K^{-1} C)^{-1} Dc^T, >= Dc A^{-1} Dc^T, equality iff Dc A^{-1} C^T = 0;
 3. coarse row K = eps^2 L: eps*kappa_g -> sqrt(Dk Lperp^{-1} Dk^T), Lperp = L - C A^{-1} C^T;
    continuous row K = eps L_f: sqrt(eps)*kappa_g -> sqrt(Dk L_f^{-1} Dk^T);
 4. E factorisation J^T J = E diag(A, S) E^T, Dg E^{-T} = (Dc, w);
 5. reach: projection of {v^T M v <= r^2} on the kernel coordinates is {k^T S k <= r^2};
 6. focused information criterion: tau0^2 + omega^T Q omega with Q = (M^{-1})_kk = S^{-1}, omega = -w^T.
"""
import numpy as np

rng = np.random.default_rng(20261203)

def spd(n):
    X = rng.standard_normal((n, n))
    return X @ X.T + 0.5 * np.eye(n)

def blocks(p, q, eps, kind):
    A = spd(p)
    C = rng.standard_normal((q, p))
    if kind == 'coarse':
        # L chosen so that Lperp = L - C A^-1 C^T is positive definite
        Lperp = spd(q)
        L = Lperp + C @ np.linalg.solve(A, C.T)
        K = eps**2 * L
        return A, C, K, dict(L=L, Lperp=Lperp)
    elif kind == 'cont':
        Lf = spd(q)
        K = eps * Lf
        return A, C, K, dict(Lf=Lf)
    else:
        S = spd(q)
        K = S + eps**2 * C @ np.linalg.solve(A, C.T)
        return A, C, K, {}

def assemble(A, C, K, eps):
    return np.block([[A, eps * C.T], [eps * C, K]])

maxrel = {k: 0.0 for k in ['split', 'sup', 'dk0', 'Efac', 'reach', 'fic']}
ineq_ok = True
skipped = 0
sup_violated = 0
eq_case_ok = True
for trial in range(300):
    p, q = rng.integers(1, 4), rng.integers(1, 4)
    eps = 10 ** rng.uniform(-2, 0)
    kind = ['coarse', 'cont', 'generic'][trial % 3]
    A, C, K, extra = blocks(p, q, eps, kind)
    M = assemble(A, C, K, eps)
    S = K - eps**2 * C @ np.linalg.solve(A, C.T)
    if np.linalg.eigvalsh(S).min() <= 0:
        skipped += 1
        continue
    Dc = rng.standard_normal(p); Dk = rng.standard_normal(q)
    Dg = np.concatenate([Dc, Dk])
    w = Dk - eps * Dc @ np.linalg.solve(A, C.T)
    k2_inv = Dg @ np.linalg.solve(M, Dg)
    k2_split = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.solve(S, w)
    maxrel['split'] = max(maxrel['split'], abs(k2_inv - k2_split) / k2_inv)
    # direct sup, on a subset: attained maximiser and random feasible directions with v^T M v = 1
    if trial < 90:
        Lc = np.linalg.cholesky(M)
        U = rng.standard_normal((20000, p + q)); U /= np.linalg.norm(U, axis=1)[:, None]
        V = np.linalg.solve(Lc.T, U.T).T                  # v^T M v = 1
        rand_max = (V @ Dg).max()
        vstar = np.linalg.solve(M, Dg); vstar /= np.sqrt(vstar @ M @ vstar)
        attained = Dg @ vstar
        if rand_max > np.sqrt(k2_split) * (1 + 1e-12):
            sup_violated += 1
        maxrel['sup'] = max(maxrel['sup'], abs(attained**2 - k2_split) / k2_split)
    # Dk = 0
    Dg0 = np.concatenate([Dc, np.zeros(q)])
    k2_0 = Dg0 @ np.linalg.solve(M, Dg0)
    alt = Dc @ np.linalg.solve(A - eps**2 * C.T @ np.linalg.solve(K, C), Dc)
    maxrel['dk0'] = max(maxrel['dk0'], abs(k2_0 - alt) / alt)
    if k2_0 < Dc @ np.linalg.solve(A, Dc) - 1e-12:
        ineq_ok = False
    # E factorisation
    E = np.block([[np.eye(p), np.zeros((p, q))], [eps * C @ np.linalg.inv(A), np.eye(q)]])
    D = np.block([[A, np.zeros((p, q))], [np.zeros((q, p)), S]])
    maxrel['Efac'] = max(maxrel['Efac'], np.abs(E @ D @ E.T - M).max() / np.abs(M).max())
    DgE = Dg @ np.linalg.inv(E.T)
    maxrel['Efac'] = max(maxrel['Efac'], np.abs(DgE - np.concatenate([Dc, w])).max())
    # reach: projection of ellipsoid on kernel coordinates; support function in direction e
    e = rng.standard_normal(q)
    Minv = np.linalg.inv(M)
    supp_proj = np.sqrt(e @ Minv[p:, p:] @ e)          # max e.k over v^T M v <= 1
    supp_S = np.sqrt(e @ np.linalg.solve(S, e))        # max e.k over k^T S k <= 1
    maxrel['reach'] = max(maxrel['reach'], abs(supp_proj - supp_S) / supp_S)
    # FIC
    Q = Minv[p:, p:]
    omega = -w
    fic = Dc @ np.linalg.solve(A, Dc) + omega @ Q @ omega
    maxrel['fic'] = max(maxrel['fic'], abs(fic - k2_split) / k2_split)

# equality case: Dc A^-1 C^T = 0
for trial in range(50):
    p, q = 3, 2
    A, C, K, _ = blocks(p, q, 0.3, 'generic')
    # pick Dc with Dc A^-1 C^T = 0: Dc = A n with C n = 0 ... n in ker C
    _, _, Vt = np.linalg.svd(C)
    n = Vt[-1]
    Dc = A @ n
    assert np.allclose(Dc @ np.linalg.solve(A, C.T), 0)
    M = assemble(A, C, K, 0.3)
    Dg0 = np.concatenate([Dc, np.zeros(q)])
    if abs(Dg0 @ np.linalg.solve(M, Dg0) - Dc @ np.linalg.solve(A, Dc)) > 1e-10:
        eq_case_ok = False

# limits
print('limits as eps -> 0 (blocks held fixed):')
p, q = 2, 2
A = spd(p); C = rng.standard_normal((q, p)); Lperp = spd(q)
L = Lperp + C @ np.linalg.solve(A, C.T); Lf = spd(q)
Dc = rng.standard_normal(p); Dk = rng.standard_normal(q)
Dg = np.concatenate([Dc, Dk])
target_c = np.sqrt(Dk @ np.linalg.solve(Lperp, Dk))
target_f = np.sqrt(Dk @ np.linalg.solve(Lf, Dk))
for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
    kc = np.sqrt(Dg @ np.linalg.solve(assemble(A, C, eps**2 * L, eps), Dg))
    kf = np.sqrt(Dg @ np.linalg.solve(assemble(A, C, eps * Lf, eps), Dg))
    print(f'  eps={eps:.0e}  coarse eps*kappa/c_g = {eps*kc/target_c:.6f}   '
          f'continuous sqrt(eps)*kappa/c_g = {np.sqrt(eps)*kf/target_f:.6f}')

print('max relative discrepancies:', {k: f'{v:.1e}' for k, v in maxrel.items()})
print('random feasible v exceeding the split value:', sup_violated)
print('trials skipped (S not positive definite):', skipped)
print('Dk=0 value >= reduced value in all trials:', ineq_ok)
print('equality when Dc A^-1 C^T = 0:', eq_case_ok)

# Option (b): Proposition 4 as written, fed L := K / eps^2, reproduces the generic formula
maxdiff = 0.0
for trial in range(200):
    p, q = rng.integers(1, 4), rng.integers(1, 4)
    eps = 10 ** rng.uniform(-2, 0)
    A = spd(p); C = rng.standard_normal((q, p)); S = spd(q)
    K = S + eps**2 * C @ np.linalg.solve(A, C.T)
    L = K / eps**2
    Lperp = L - C @ np.linalg.solve(A, C.T)
    Dc = rng.standard_normal(p); Dk = rng.standard_normal(q)
    w = Dk - eps * Dc @ np.linalg.solve(A, C.T)
    as_written = Dc @ np.linalg.solve(A, Dc) + eps**-2 * w @ np.linalg.solve(Lperp, w)
    generic = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.solve(S, w)
    maxdiff = max(maxdiff, abs(as_written - generic) / generic)
    # continuous row: K = eps L_f, so L = L_f/eps and eps^2 L_perp = eps L_fperp
    Lf = K / eps
    Lfperp = Lf - eps * C @ np.linalg.solve(A, C.T)
    cont = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.solve(Lfperp, w) / eps
    maxdiff = max(maxdiff, abs(cont - generic) / generic)
    # Dk = 0 in the continuous row: Dc (A - eps C^T Lf^-1 C)^-1 Dc^T
    M = np.block([[A, eps * C.T], [eps * C, K]])
    Dg0 = np.concatenate([Dc, np.zeros(q)])
    v0 = Dg0 @ np.linalg.solve(M, Dg0)
    alt = Dc @ np.linalg.solve(A - eps * C.T @ np.linalg.solve(Lf, C), Dc)
    maxdiff = max(maxdiff, abs(v0 - alt) / alt)
print('option (b): eq:split with L = K/eps^2, continuous-row display, Dk=0 continuous value; max rel diff', f'{maxdiff:.1e}')

# singular S: kappa_g finite iff w n = 0 for n in ker S, and then the split with pseudo-inverse
viol = 0; maxrel_sing = 0.0
for trial in range(100):
    p, q = 2, 3
    eps = 10 ** rng.uniform(-2, 0)
    A = spd(p); C = rng.standard_normal((q, p))
    X = rng.standard_normal((q, q - 1)); S = X @ X.T            # rank q-1
    n = np.linalg.svd(S)[2][-1]
    K = S + eps**2 * C @ np.linalg.solve(A, C.T)
    M = np.block([[A, eps * C.T], [eps * C, K]])
    Dc = rng.standard_normal(p)
    # choose Dk so that w n = 0: w = Dk - eps Dc A^-1 C^T; project a random w off n
    w = rng.standard_normal(q); w -= (w @ n) * n
    Dk = w + eps * Dc @ np.linalg.solve(A, C.T)
    Dg = np.concatenate([Dc, Dk])
    split = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.pinv(S) @ w
    # sup over v^T M v <= 1 restricted to range: use pinv of M (Dg in range of M)
    sup = Dg @ np.linalg.pinv(M) @ Dg
    maxrel_sing = max(maxrel_sing, abs(sup - split) / split)
    # with w n != 0 the sup is infinite: direction along E^-T(0, n) has M-norm 0 and Dg != 0
    Dg_bad = np.concatenate([Dc, Dk + n])
    E = np.block([[np.eye(p), np.zeros((p, q))], [eps * C @ np.linalg.inv(A), np.eye(q)]])
    v = np.linalg.solve(E.T, np.concatenate([np.zeros(p), n]))
    if not (abs(v @ M @ v) < 1e-10 and abs(Dg_bad @ v) > 1e-6):
        viol += 1
print('singular S: split with pseudo-inverse vs sup, max rel diff', f'{maxrel_sing:.1e}', '; null-direction failures', viol)
```

## 5. Word and page counts

Method (`/Users/pmahon/.claude/jobs/898b1db8/tmp/pass/wc.py`): strip comments (not `\%`), display math, inline math,
tikz, citation/ref/label/path commands with their arguments, and other LaTeX commands; count words of two or more
letters. "Prose" excludes `notes` environments, table and figure floats and in-text `tabular`s (counted under
"tab/fig").

| section (before → after) | prose before | prose after | notes before | notes after | tab/fig before | tab/fig after |
|---|---|---|---|---|---|---|
| Opening | 416 | 388 | 2 | 2 | 0 | 24 |
| §1 The concept (merged into Backward error) | 205 | — | 0 | — | 0 | — |
| §2 The definition → §1 Backward error | 1293 | 1106 | 190 | 190 | 62 | 272 |
| A reduction | 1513 | 1394 | 256 | 256 | 129 | 129 |
| Several conditions | 502 | 490 | 243 | 243 | 0 | 0 |
| A leak | 1158 | 1417 | 172 | 172 | 0 | 47 |
| Limits | 455 | 447 | 0 | 0 | 0 | 0 |
| Conclusion | 110 | 44 | 0 | 0 | 0 | 0 |
| Examples (appendix) | 1252 | 1307 | 0 | 0 | 1083 | 1334 |
| **Total** | **6904** | **6593** | 863 | 863 | 1274 | 1806 |

- Old §1 + §2 (1498) → new §1 (1106): −26%.
- Prose: 6904 → 6593, −311 words, −4.5%. About 280 of those words moved into tables (the Objects table, about 210; the
  Opening grid; the Conjecture's three checks), so they were relocated, not cut.
- All counted words (prose + notes + tables and captions): 9041 → 9262, +2.4%.
- The correction added about 280 prose words net (the two-row reading in §4.2, the continuous-row lines after
  Proposition 4, the Example A continuous sub-bullet, the scoping sentences).
- The 25% target was not reached, by a wide margin. What was run: the approved structural moves, then one
  sentence-level pass over the Opening, §1, §2.5–2.7, §3, §4.1, Limits, Conclusion, Example S, Example A's text and
  the Conjecture paragraph. Not reached by a sentence pass: §2.1–2.4, the proofs (about 800 prose words), Example C,
  "A, two conditions" beyond one sentence, and the notes. No further cuts were made to chase the number.
- Pages: 23 before, 25 after (A4, the same preamble). The increase comes from the new rows table, the Objects table,
  three new Checks rows, and splitting the Checks float, which before ran 138 pt off its page.
- Build (fresh scratch directory, xelatex, biber, xelatex, xelatex): no errors, no undefined references. Warnings: only
  the pre-existing duplicate bib key `machta2013` and the two overfull bibliography lines (Chis; Corless). The
  pre-existing "Float too large" warning is gone. `paper/core.pdf` replaced with this build.

## 6. For the independent reader: changes outside the check's list, and doubts

- Two weakenings that the check did not name. §4.1: "no record resolves it *at that order*". Limits: "its worked rate
  *for a coarse record* on a conjectured generator". Example A bullet 3 is scoped to a coarse record, a ⟦HAND⟧ inference.
- The estimator sentence in Limits ("One estimator … attains it at one sampling interval and is biased at a shorter
  one …") is verbatim. "attains it" now follows a sentence that gives two regimes. I did not decide which row that
  estimator's sampling falls in.
- The whole-state sentence of "The whole record" sits next to "with the kernel block of the record's row". A
  whole-state record is in neither row (check §3, ⟦HAND, unverified⟧). It is left as a pointer.
- The Checks float was split in two. The paper now cites a scratch script (`check_prop4_generic.py`) and this record,
  as well as the check's scratch scripts through `notes/BLOCKS_REVERSAL_CHECK.md`. These are reachable only through
  `reviewed: false` records.
- The Opening grid uses $A$, $L_\perp$, $\epsilon$ and $D_{\ker}g$ before they are defined. Each is glossed in words
  where it is used.
- "Three independent routes between them" (§4.2) is per the check: Whittle and Kalman (Δ → 0) for the continuous row;
  Toeplitz, with Kalman agreeing at γΔ ≤ 20, for the coarse row. The Checks row says which route covers which row.

## Pass 2: content cuts (2026-12-03)

The author's four cuts: the checks tables out of the paper; Example A's two long paragraphs folded into the examples
grid; §2.6, §2.7 and Limits item 3 shrunk; Example S's logistic paragraph cut to one sentence. Snapshot before this
pass: `/Users/pmahon/.claude/jobs/898b1db8/tmp/pass/cut/core_before_cut.tex` (scratch; no `.bak` in the project).
Removed text, verbatim: `notes/CUT_DETAIL_2026-12-03.md`. Checks tables, as Markdown: `notes/CHECKS.md`.

Mechanical check (`diffcheck.py`, snapshot against result): citations with locators, none lost; `\CHECK` marks 6 → 6;
labels lost only `app:checks`, `tab:checks`, `tab:checks2` (no reference to them remains), gained `tab:examples2`; no
unresolved reference. Qualifier counts that fell, each accounted for: "injective" 18 → 17 and "constant rank" 17 → 15
(Checks rows for Propositions 2 and 3); "onjecture" 11 → 10 (Checks row); "stationary" 14 → 12 (two Checks rows; "stationary mean" in the
Example A paragraph, now $\mathbb{E}_\pi$ in the kept display; +1 from the restored Conjecture sentence); "to first order" 12 → 11 (Example S's modified equation, cut);
"to leading order" 6 → 5 (Example A's scores, cut).

### Ledger

**§2.6 and §2.7, merged.** One subsection, "Class-level claims as tests; the fibre as a prediction", carrying all
three labels `sub:ex6`, `sec:content`, `sub:ex7` (the Opening and the grid cite them).

- Old: "Estimating it from a finite record is a hypothesis test [display $H_0:\ g(\theta)=g_0$ against $H_1:\
  g(\theta)=g_1$, with statistic $\varphi$ and a surrogate null] whose null is the reduced model with the class
  removed." New: "Estimating it from a finite record is a hypothesis test whose null is the reduced model with the
  class removed." Display moved to notes/CUT_DETAIL….
- Old: "The class is identified; the full model that realises it is still a fibre." Moved to notes/CUT_DETAIL….
- Kept verbatim: "At $\epsilon=0$ with $\Lambda$ injective a discrete functional $g$ … is identified if
  $g\in\mathcal{A}_\rho$ (Proposition~\ref{prop:target})."; "Such a test needs its power at the record lengths used."
  (pass 1's home for the Opening's dropped item); the Chernoff sentence with its `\CHECK`.
- Old: "A theory that regards the many-to-one as a virtue holds that the degeneracy manifold, the fibre, confers
  robustness. For reduced observables $\varphi$ with $D\varphi'$ injective it predicts" + eq:kernelprediction. Kept
  verbatim (the §2 notes "Many-to-one as a virtue, and the degeneracy manifold…" anchor here).
- Old: "Acting on $\theta$ tests it: in a model directly and in a real system through its parts. A single record never
  does." New: "Acting on $\theta$ tests it; a single record never does." "in a model directly and in a real system
  through its parts" moved to notes/CUT_DETAIL….
- Old: "The prediction has content for a claim that is not a reduced observable: the record under another condition, or
  a response." Moved to notes/CUT_DETAIL….
- Old: "With no leak and $\Lambda$ injective the fibre is the set of parameters observationally equivalent to $\theta$
  (Proposition~\ref{prop:target}), and $g$ of it is the identification region of the claim. That the details make no
  difference to $g$ then reads, against an allowance $m$," New: "With no leak and $\Lambda$ injective the fibre is the set
  of parameters observationally equivalent to $\theta$ (Proposition~\ref{prop:target}), $g$ of it is the identification
  region of the claim, and that the details make no difference to $g$ reads, against an allowance $m$," + the display.
  Only "then" and one sentence break go. The §2 notes on the identification region (Molinari) still anchor here.
- Kept verbatim: "By \eqref{eq:algebra} the diameter \eqref{eq:diam} of $g$ is zero over every fibre exactly when
  $g\in\mathcal{A}_\rho$."

**§4.2 and §4.3, status added where a claim rests on a check (no table reference there before).**

- Old: "…the information about a forgotten start stops growing with the record." New: "… (checked numerically on one
  linear system, \path{notes/check_parameter_against_state.py})."
- Old: "…and the efficient information is of order $\epsilon^{4}$." New: "… (checked numerically,
  \path{notes/blocks_reversal/})."
- After "If $D_{\ker}g=0$, the value is … and $\epsilon$ does not cancel." new sentence: "The display, its limit and
  this value are checked numerically on random blocks (\path{notes/check_prop4_generic.py})." (the continuous-row
  display after Proposition 4, per that script's row).
- New sentence after eq:reach: "\eqref{eq:reach} is checked numerically (\path{notes/check_reach_along_fibre.py})."

**Limits item 3, "Which model is fitted".**

- Old: "Proposition~\ref{prop:forward} concerns a fit of the full model. If the reduced model is fitted instead, the
  part of the leak that a change of the reduced coefficients imitates leaves the forward error alone and displaces the
  fitted claim. In the focused information criterion \eqref{eq:fic}, that displacement is the narrow model's bias:"
  New: "Proposition~\ref{prop:forward} concerns a fit of the full model; if the reduced model is fitted instead, the
  part of the leak that a change of the reduced coefficients imitates leaves the forward error alone and displaces the
  fitted claim by the narrow model's bias in the focused information criterion \eqref{eq:fic}," + the display,
  unchanged, with "for $g\in\mathcal{A}_\rho$".
- Old: "This is exact when the reduced model is the slice $k=k_0$ of the full one on which the leak vanishes; a reduced
  model need not be such a slice." New: "exact when the reduced model is the slice $k=k_0$ of the full one on which
  the leak vanishes, which it need not be."
- Old: "The criterion's asymptotics hold the model fixed, let the misspecification shrink as the inverse square root of
  the sample size \parencite[(2.1)]{claeskens2003} and take an information matrix of full rank \parencite[\S2.1,
  p.~901]{claeskens2003}; here it is singular at $\epsilon=0$." New: "The criterion's asymptotics hold the model
  fixed, let the misspecification shrink as the inverse square root of the sample size \parencite[(2.1)]{claeskens2003}
  and take an information matrix of full rank \parencite[\S2.1, p.~901]{claeskens2003}, singular here at
  $\epsilon=0$;"
- Old: "A misspecification of fixed size lies outside them, and modelling bias then dominates once the sample is large
  \parencite[\S8, p.~914]{claeskens2003}, except for a focus linear in the mean parameters of a linear regression
  model, where the criterion's formula (3.1) gives the mean squared error exactly at every sample size
  \parencite[\S5.5, pp.~907--908]{claeskens2003}." Moved to the §4.3 notes, after the focused-information-criterion
  entry, verbatim except "outside them" → "outside the criterion's asymptotics".
- Old: "Whether the criterion's asymptotics cover $\epsilon\to0$ for a leak nonlinear in $k$ is not decided here."
  New: "whether they cover $\epsilon\to0$ for a leak nonlinear in $k$ is not decided here."

**Appendix A.1, Example S.**

- Old (logistic paragraph): "Euler's scheme on $\dot x=\theta x(1-x)$ follows, to first order in $\tau$, the equation
  $\dot x=\theta x(1-x)-\tfrac{\tau}{2}\theta^{2}x(1-x)(1-2x)$. No change of $\theta$ makes the added term. The residual
  is not structured, and the best model in the family leaves $62\%$ of the forward error (Table~\ref{tab:checks}).
  Equation \eqref{eq:carried} holds for it all the same, for a continuously differentiable curve through the record and
  numerically for the polygon (Table~\ref{tab:checks}): it asks nothing of the form of the residual." New: "For
  Euler's scheme on $\dot x=\theta x(1-x)$ the residual is not structured, the best model in the family leaves $62\%$ of
  the forward error (checked numerically, \path{notes/check_backward_error_on_state.py}), and \eqref{eq:carried} still
  holds, for a continuously differentiable curve through the record and numerically for the polygon
  (\path{notes/check_forward_error_chain_rule.py})." The modified equation, "No change of $\theta$ makes the added
  term" and "it asks nothing of the form of the residual" moved to notes/CUT_DETAIL…. The 62% was re-run this pass:
  3.30e-03 / 5.36e-03 (script prints "62% of the first").

**Appendix A.2, Conjecture 1.**

- Old: "It passes three checks (Table~\ref{tab:checks2})." New: "It passes three numerical checks
  (\path{notes/check_averaging_correction.py}, \path{notes/check_exampleA_density.py}): on a linear slow--fast pair it
  is exact through relative $O(\epsilon)$ and wrong in sign without the cross term $2D\langle\nabla_x\Phi\rangle$;
  with a deterministic fast sector it is \eqref{eq:correction}; with slow noise it is \eqref{eq:leakynoise}, whose
  stationary density matches a pre-registered Monte Carlo of the full system to the next order." The three clauses are
  pass 1's text, which pass 1 moved into the Checks row; with the table gone they come back so the conjecture's
  evidence and the status of eq:leakynoise stay in the paper.

**Appendix A.5, the grid (Table tab:examples).** Split into two floats (`tab:examples`: rows §2.2–§2.7;
`tab:examples2`: rows §3 and §4.2, caption "The three examples against the sections of the body, continued: several
conditions and the leak."). The single float ran 193 pt off its page after the fold.

- Caption, old: "The three examples against the sections of the body. Two entries for A are longer and follow the
  table." New: "The three examples against the sections of the body."
- C, information cell: "has rank four at the checked point (the band…" → "has rank four at the checked point
  (\path{notes/check_efficient_information.py}; the band…".
- "A, two conditions" (paragraph, moved verbatim to notes/CUT_DETAIL…) → cell. Where each kept item now lives:
  - "Add a second condition in which a known input $u$ drives the fast variable: $\dot z=-\gamma(z-ax^2-u)$." + the
    $\rho_2$ display → "A known input $u$ on the fast variable, $\dot z=-\gamma(z-ax^2-u)$, is a second condition with
    $\rho_2(\theta)=(\varepsilon_0-bu,\,ab)$." The reduced equation $\dot x=(\varepsilon_0-bu)x-abx^3$ and "$z\approx
    ax^2+u$": moved to notes/CUT_DETAIL….
  - The stacked $R$, "$\operatorname{rank}R=3\ (u\neq0,\ b\neq0)$, $\ker R=\operatorname{span}\,e_\gamma$" → the cell's
    one display (the matrix) + "has rank 3 ($u\neq0$, $b\neq0$) and $\ker R=\operatorname{span}\,e_\gamma$."
  - The $a$, $b$ display + "linearly and with sign" → "The two conditions identify
    $b=\bigl(\varepsilon_0-(\varepsilon_0-bu)\bigr)/u$ and $a=ab/b$, linearly and with sign,"
  - "This presumes the reduced observables recover both coefficients in each condition; fixed-point positions alone
    give $a$ and $\varepsilon_0/b$ and miss the time rescaling $(\varepsilon_0,b)\mapsto\lambda(\varepsilon_0,b)$, so
    relaxation rates or autocorrelations are needed too." → "if the reduced observables recover both coefficients in
    each condition: fixed points alone miss the time rescaling $(\varepsilon_0,b)\mapsto\lambda(\varepsilon_0,b)$."
    "give $a$ and $\varepsilon_0/b$" and "so relaxation rates or autocorrelations are needed too": moved to
    notes/CUT_DETAIL….
  - "The rate $\gamma$ enters none of the $\rho_k$ and the reduced model only at $O(1/\gamma)$ through
    \eqref{eq:correction}." → "$\gamma$ enters none of the $\rho_k$." The $O(1/\gamma)$ entry through eq:correction
    lives in §A.2 ("+O(\gamma^{-2})" in eq:correction itself) and in the information cell ("the effective equation
    \eqref{eq:leakynoise}").
  - "The direction the second condition removes is the rescaling of $z$, which only changes the unit of the hidden
    variable. The input $u$ is stated in that unit, so the condition calibrates it and does not touch $\gamma$." → "The
    direction the second condition removes is the rescaling of $z$. The input $u$ is stated in the unit of $z$, so the
    condition calibrates that unit and does not touch $\gamma$."
- "A, information about the fibre" (paragraph, moved verbatim to notes/CUT_DETAIL…) → cell. Where each kept item now
  lives:
  - "a stationary record with process noise $\sigma$ on $x$ … The rescaling $(a,b,z)\mapsto(\lambda a,b/\lambda,\lambda
    z)$ leaves the law of $x$ exactly unchanged, so $L_\perp$ vanishes along it and only $\gamma$ is left (Limits)." →
    "In a stationary record with process noise $\sigma$ on $x$ the rescaling … leaves the law of $x$ exactly
    unchanged, so $L_\perp$ vanishes along it and only $\gamma$ is left (Limits)."
  - "Sampled coarser than $1/\gamma$, with $\sigma$ known. The Fisher information of a drift parameter is $T$ times the
    stationary mean of the squared $\gamma$-derivative of the drift over the squared noise amplitude
    \parencite{kutoyants2004}, and for \eqref{eq:leakynoise} that derivative is …, so the $\gamma\gamma$ entry of the
    leak block is" + display → "Sampled coarser than $1/\gamma$, with $\sigma$ known, the effective equation
    \eqref{eq:leakynoise} read with the continuous-record formula \parencite{kutoyants2004} gives" + the same display
    (the cell's one display, broken over two lines). The explicit $\gamma$-derivative (Lean
    `drift_deriv_gamma_noise`, now named only in notes/CHECKS.md) moved to notes/CUT_DETAIL….
  - "This reads the effective equation with the continuous-record formula; its numbers are unchecked against a
    simulation of a coarsely sampled record. Per unit of $\log\gamma$ it is of order $\epsilon^{2}$ with
    $\epsilon=1/\gamma$, the first row of Table~\ref{tab:rows}." → "of order $\epsilon^{2}$ per unit of $\log\gamma$,
    the first row of Table~\ref{tab:rows}. Its numbers are unchecked against a simulation of a coarsely sampled
    record."
  - "At $\gamma=10$ with the values of Figure~\ref{fig:leak} it is $7.5\%$ of the display … This counts the drift." →
    "At $\gamma=10$, with the values of Figure~\ref{fig:leak}, its efficient part is $7.5\%$ of the display, counting
    the drift only (\path{notes/check_efficient_information.py})." "and $40\%$ of it lies at $|x|<0.7$ between the
    wells against $6\%$ for the display", the scores sentence and "The noise amplitude in \eqref{eq:leakynoise} also
    depends on $\gamma$, and how much of that a record resolves depends on its time resolution." moved to
    notes/CUT_DETAIL… ("counting the drift only" keeps the scope).
  - "The $\gamma\gamma$ entry falls as $\gamma^{-3}$, so it is of order $\epsilon$ per unit of $\log\gamma$, the second
    row of Table~\ref{tab:rows}. Its efficient part, after the scores of $\varepsilon_0$ and $ab$, is $84\%$ to $99\%$
    of it for $\gamma$ from $10$ to $160$. At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is
    about 26 times the display above. The law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$, from the fast filter acting on
    a rough path, fits the simulation to $0.3\%$ at $\gamma=160$ (Monte Carlo, Table~\ref{tab:checks2})." → "Recorded
    continuously, the entry falls as $\gamma^{-3}$, of order $\epsilon$ per unit of $\log\gamma$, the second row. Its
    efficient part is $84\%$ to $99\%$ of it for $\gamma$ from $10$ to $160$, at $\gamma=160$, with the values of
    Figure~\ref{fig:leak}, the entry is about 26 times the display, and the law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$ fits the simulation to $0.3\%$ (Monte
    Carlo, \path{notes/blocks_reversal/exampleA_continuous.py})." Dropped qualifiers: "after the scores of
    $\varepsilon_0$ and $ab$" (the definition of the efficient part, §4.2); "at $\gamma=160$" for the 0.3% now reads from the clause before it.
  - Moved to notes/CUT_DETAIL… entirely: the three channels by which $\gamma$ enters; the deterministic regime ($O(1)$
    information, rescaling $(a,b,z(0))$); "a stationary record … carries $O(T)$"; the $(a,b)$-plane sentence; the
    small-$\sigma$ density sentence; the third bullet (relaxation rate $2\varepsilon_0(1+2\varepsilon_0/\gamma)$ near
    one fixed point, separation on excursions).

**Appendix A.6, Checks.** Subsection, both tables and the preamble ("The Lean 4 statements (with Mathlib) are in a
separate repository. The scripts are in \path{notes/} unless the row says otherwise.") moved to notes/CHECKS.md. New
last sentence of the appendix: "Machine and numerical checks, and how far each reaches, are listed in
\path{notes/CHECKS.md}; the Lean 4 statements are in a separate repository."

**Checks rows judged proof-backed, no inline status added:** Proposition 2 global and local, Proposition 3 (Lean; the
paper proves them); Proposition 4 and eq:leakrate as $\kappa_g=c_g/\epsilon$ (proved in the paper; Lean and scripts
confirm); S, the residual on the state for the oscillator (algebra in the text); the residual with noise (shift by
integration, eq:pathdistance cited to Dupuis et al.); B, the exact reduction (stated, a Gaussian integral); C, the four
combinations and the trade (stated from eq:sxx); eq:leakynoise (its status now in the Conjecture sentence).

### Inline status: former table references, old → new

| where | old | new |
|---|---|---|
| §1.3, eq:carried for a curve with corners | "is checked numerically (Table~\ref{tab:checks}), not derived" | "is checked numerically (\path{notes/check_forward_error_chain_rule.py}), not derived" |
| §4.2, both rows of Table tab:rows | "…and the second row for Example~A by Monte Carlo (Table~\ref{tab:checks2})" | "… (\path{notes/blocks_reversal/})" |
| Limits item 2, singular $L_\perp$ | "gives \eqref{eq:split} (checked numerically, Table~\ref{tab:checks})" | "(checked numerically, \path{notes/check_forward_error_through_reduction.py})" |
| §A.1, first-order size at $t=2$ | "against $0.105$ for the forward error itself (Table~\ref{tab:checks})" | "(checked numerically, \path{notes/check_forward_error_chain_rule.py})" |
| §A.1, two sides of eq:settled | "$0.0499$ and $0.0518$ (Table~\ref{tab:checks})" | "(checked numerically, \path{notes/check_settled_case_oscillator.py})" |
| §A.1, logistic, 62% | "(Table~\ref{tab:checks})" | "(checked numerically, \path{notes/check_backward_error_on_state.py})" |
| §A.1, logistic, eq:carried for the polygon | "numerically for the polygon (Table~\ref{tab:checks})" | "numerically for the polygon (\path{notes/check_forward_error_chain_rule.py})" |
| §A.2, Conjecture 1 | "It passes three checks (Table~\ref{tab:checks2})." | "It passes three numerical checks (\path{notes/check_averaging_correction.py}, \path{notes/check_exampleA_density.py}): …" |
| §A.5, A continuous record | "(Monte Carlo, Table~\ref{tab:checks2})" | "(Monte Carlo, \path{notes/blocks_reversal/exampleA_continuous.py})" (now in the grid cell) |

Added where no table reference stood: §4.2 forgotten start; §4.2 $\epsilon^{4}$; §4.3 continuous-row display, its
limit and the $D_{\ker}g=0$ value; §4.3
eq:reach; grid A 7.5%; grid C rank four (all quoted in the ledger above). `grep tab:checks paper/core.tex`: no match.

### Counts

`python3 -I wc.py core.tex` (method as in §5).

| section | prose before | prose after | notes before | notes after | tab/fig before | tab/fig after |
|---|---|---|---|---|---|---|
| Opening | 388 | 388 | 2 | 2 | 24 | 24 |
| Backward error | 1106 | 1105 | 190 | 190 | 272 | 272 |
| A reduction | 1394 | 1352 | 256 | 256 | 129 | 129 |
| Several conditions | 490 | 490 | 243 | 243 | 0 | 0 |
| A leak | 1417 | 1440 | 172 | 217 | 47 | 47 |
| Limits | 447 | 393 | 0 | 0 | 0 | 0 |
| Conclusion | 44 | 44 | 0 | 0 | 0 | 0 |
| Examples (appendix) | 1307 | 818 | 0 | 0 | 1319 | 787 |
| **Total** | **6593** | **6030** | **863** | **908** | **1791** | **1259** |

- Prose −563 (−8.5%); all counted words 9247 → 8197 (−11.4%). The tables/figures fall by 532: the checks tables
  (about 1080) left and the folded Example A cells came in.
- "A leak" notes +45: the Claeskens–Hjort fixed-size sentence moved there from Limits. Prose +23: the status
  parentheticals and the sentence on the continuous-row display.
- Layout: §A.5 now holds only the closing sentence on `notes/CHECKS.md` as running text; its two tables and Figure 3
  float to the next pages.
- Pages: 25 → 22 (A4, same preamble).
- Build (fresh directory `tmp/pass/cut/final`, xelatex, biber, xelatex, xelatex, each under a 180 s alarm): 22 pages,
  no errors, no undefined or multiply defined references. Warnings: only the duplicate `machta2013` key and the two
  overfull bibliography lines (Chis; Corless). `paper/core.pdf` replaced with this build.

### Doubts

- Conjecture 1's three checks are back in the paper (about 60 words), against the direction of the cut. Without them
  the paper said only "passes three checks", and eq:leakynoise, which Figure 3 and the 7.5% use, had no stated
  status. The author may prefer the short form.
- §2.6/§2.7 merged under one heading; the grid rows for §2.6 and §2.7 now print the same number.
- The examples grid was split into two floats to fit the page.
- The `blocks_reversal` claims point at the directory, not one script, where the table named several.
- Added statuses beyond the former table references (eq:reach, forgotten start, $\epsilon^{4}$, C's rank four) are
  status markers only; whether eq:reach "rests on a check" is arguable, since it follows from the factorisation in
  Limits item 2.
- No Lean name remains in the paper; they are only in `notes/CHECKS.md`.
- `notes/CHECKS.md` rows mention "the equation with the added term" (Example S) and "the $\gamma$-derivative of the
  drift" (Example A), which the paper no longer shows; both are in `notes/CUT_DETAIL_2026-12-03.md`.
