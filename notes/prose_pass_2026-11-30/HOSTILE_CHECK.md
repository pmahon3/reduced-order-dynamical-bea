# Hostile check: core_before_prose_pass.tex → core_candidate.tex

Date 2026-11-30. Method: `git diff --no-index --word-diff=plain`. I read all 424 diff lines, every hunk. The appendix,
captions and statement bodies are unchanged. I grepped the appendix and every caption for back-references to cut
material. Line numbers are in `core_candidate.tex`. Algebra I checked myself is marked ⟦HAND⟧.

Summary: 7 must fix, 15 should fix, the rest ok.

---

## Must fix

**1. Line 281: "Without noise" is lost, and so is the reason the reduced observables do not see the change.**
- Old: "Such a direction need not leave the state alone. Without noise it has a structured residual $\partial_\theta F_\theta\,v$ and, by \eqref{eq:sensitivity}, a forward error on the state $\partial_\theta x_\theta\,v$. Equation \eqref{eq:kernel} says that the reduced observables do not see that error, up to the leak."
- New: "Such a direction need not leave the state alone: it moves it by $\partial_\theta x_\theta\,v$ of \eqref{eq:sensitivity}, which the reduced observables do not see, up to the leak."
- Why it changes the assertion: \eqref{eq:sensitivity} is a deterministic formula. With noise the state is a random path, and "moves it by $\partial_\theta x_\theta v$" has no meaning. The new sentence asserts it in every case (category 1). "Which the reduced observables do not see" has also lost its source, \eqref{eq:kernel} (category 4).
- Repair:
  ```latex
  Such a direction need not leave the state alone: without noise it moves it by $\partial_\theta x_\theta\,v$ of \eqref{eq:sensitivity}, which by \eqref{eq:kernel} the reduced observables do not see, up to the leak.
  ```

**2. Line 408: bistability and the number of basins became members of $\mathcal{A}_\rho$.**
- Old: "Many functionals of interest are discrete: bistable or not; which bifurcation occurs at onset; how many basins there are. A discrete $g\in\mathcal{A}_\rho$ is identified."
- New: "A discrete $g\in\mathcal{A}_\rho$, such as bistability or the number of basins, is identified."
- Why it changes the assertion: the old text named these as discrete functionals of interest. It did not say they lie in $\mathcal{A}_\rho$. The new appositive gives them as examples of $g\in\mathcal{A}_\rho$. That asserts, for every reduction, that bistability and the basin count factor through $\rho$. Nothing shows this. Example A's table row supports it for that one example only (category 2: the claim is stronger).
- Repair:
  ```latex
  A discrete functional $g$, such as bistability or the number of basins, is identified if $g\in\mathcal{A}_\rho$.
  ```

**3. Line 602 (Limits, item 1): "at least … with equality iff" became "exceeds … unless".**
- Old: "For a claim in $\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$, with equality if and only if $D_{\mathcal{C}}g\,A^{-1}C^{\top}=0$, while at a fixed tolerance …"
- New: "For $g\in\mathcal{A}_\rho$ the value in (ii) exceeds that in (i) at every $\epsilon>0$ unless $D_{\mathcal{C}}g\,A^{-1}C^{\top}=0$; at a fixed tolerance …"
- Why it changes the assertion: "exceeds unless X" says nothing when X holds. The old text said (ii) ≥ (i) always, with equality exactly when X holds. The new text drops "never below" and drops the equality case, so the claim is weaker (category 2). The proof of Proposition 4 states the full form, and the Conclusion's "at least that" depends on it.
- Repair:
  ```latex
  For $g\in\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$, with equality if and only if $D_{\mathcal{C}}g\,A^{-1}C^{\top}=0$; at a fixed tolerance the backward error passes from one to the other without a jump.
  ```

**4. Line 50 (Opening ¶3): the sorting sentence is cut, so "Applying this" now points at a different claim.**
- Old: "… Relative to a target functional the theorem sorts claims into those the record identifies and those it does not. Independent measurements and further conditions enlarge the first set. Applying it needs four things …"
- New: "… A claim … has a condition number of its own: finite when …, infinite or large when it does (Proposition~\ref{prop:forward}). Applying this needs four things …"
- Problems:
  - "Stated about the full parameter the theorem proves too much" no longer has its resolution.
  - The Opening no longer states the main result, which is Proposition 2's sorting.
  - The four requirements now attach to the condition number. One of them, "the power of a class test", concerns discrete claims, which have no $Dg$ and hence no $\cond_g$.
  - "All four read the Fisher metric" has also lost the §3.6 phrase "a length in the same metric" that supported it for the class test. C flagged that phrase as inaccurate. The Opening sentence now has no support for that item either way.
- Repair: insert before "Applying this", and change "this" back to "it":
  ```latex
  Relative to a target functional the theorem sorts claims into those the record identifies and those it does not. Applying it needs four things one rarely has:
  ```

**5. Lines 446–452: the general monotonicity claim shrank, and the Molinari citation now sits beside the narrower claim.**
- Old: "…is at most its diameter over the fibre of any one $\rho_k$: a further condition or constraint can only shrink it, as a further assumption can only shrink an identification region \parencite{molinari2020}."
- New: a display comparing with one $\rho_k$, then "as a further assumption can only shrink an identification region \parencite{molinari2020}."
- Why: "a further condition or constraint" covers adding $\Theta_{\mathrm{adm}}$ or one more condition to any family. The display covers only the comparison with a single $\rho_k$. The Molinari analogy is about adding assumptions, and it now hangs on the single-$k$ inequality (categories 2 and 5). The Conclusion's "Independent measurements and families of conditions enlarge that set" uses the general form.
- Repair: replace line 452 with
  ```latex
  so a further condition or constraint can only shrink it, as a further assumption can only shrink an identification region \parencite{molinari2020}.
  ```

**6. Line 479: the new tangent-space display has no hypothesis.**
- Old: "A family of conditions cuts the fibre in every direction that enters some reduced model and in no other." New: "The tangent space of $\mathcal{F}(\theta)$ is $\ker R=\ker Dh\cap\bigcap_k\ker D\rho_k$."
- Why: the proof gives this only "under constant rank". Outside the proof the display states it without that condition. It also adds $Dh$, which the old sentence did not mention. Adding $Dh$ is correct for $\mathcal{F}$ as defined, but it is a new assertion (category 3).
- Repair:
  ```latex
  Under the constant-rank hypothesis of Proposition~\ref{prop:rank} the tangent space of $\mathcal{F}(\theta)$ is
  ```

**7. Line 621: "reduced claims" became "reduced-model claims", a term defined in \eqref{eq:sort}.**
- Under that term the sentence now says the assumed $\epsilon$-expansion has no bearing on any $g$ with $Dg(\ker D\rho)=0$. Proposition 4(ii) and Limits item 1 compute $\cond_g$ for exactly those $g$ at $\epsilon>0$ from the blocks $C,L$ of \eqref{eq:blocks}, which that expansion defines. So under the defined term the sentence is in tension with item 1. The old phrase was loose but did not commit to this (category 2).
- Repair:
  ```latex
  Nothing here bears on the reduced claims themselves.
  ```

---

## Should fix

**8. The Opening and the Conclusion both lost their only pointer to §\ref{sub:ex7}.**
- The Opening ¶4 lost "A theory that calls the degeneracy a virtue is making a claim about the directions a reduction forgets: that what the system does is the same along them (\S\ref{sub:ex7})" (old line 52).
- The Conclusion lost "How much such a claim varies over a fibre is its diameter there (\S\ref{sub:ex7})" (old line 572).
- §\ref{sub:ex7} is now cited only from the appendix table (line 735). The diameter statement $\operatorname{diam}g(\rho^{-1}(\rho(\theta)))\le m$, "the details make no difference", is not mentioned in the Opening or the Conclusion. Both cutters called their own cut a judgment call (A ¶4, F S6). Together the two cuts remove it from both ends (category 7). This statement is the paper's bridge to the across-levels claim, so restore at least one.
- Repair: append after the Conclusion grid, before "All of this is assembled…" (line 632):
  ```latex
  How much such a claim varies over a fibre is its diameter there (\S\ref{sub:ex7}).
  ```

**9. Line 201: a qualifier moved, and the zero-tolerance reading was cut.**
- Old: "The standard bound runs from the backward error to the forward error (\S\ref{sec:concept}). \eqref{eq:settled} runs the other way, from the statistic to the parameters, so … inverse map, from the statistic to the parameters: the condition number of the fit. At zero tolerance it bounds the backward error by $\cond$ times the forward error (Appendix~\ref{app:exS})."
- New: "\eqref{eq:settled} runs opposite to the standard bound of \S\ref{sec:concept}, from the statistic to the parameters, so $\cond$ is the condition number of the inverse map."
- Problems:
  - "From the statistic to the parameters" now sits right after "the standard bound". It can be read as describing that bound, whose direction is the reverse.
  - The tol = 0 sentence is the only place in the body that states the Opening's headline bound (line 48: "bounded to first order by the forward error times the condition number of the fit"). It was also the body's link to Appendix S's check of the two sides of \eqref{eq:settled}.
- Repair:
  ```latex
  The standard bound runs from the backward error to the forward error (\S\ref{sec:concept}); \eqref{eq:settled} runs from the statistic to the parameters, so $\cond$ is the condition number of the inverse map. At zero tolerance it bounds the backward error by $\cond$ times the forward error (Appendix~\ref{app:exS}).
  ```

**10. Line 214: "not one change" now attaches to each $\Delta\theta$.**
- Old: "So a backward error is no longer one change. To first order every $\Delta\theta\in\ker J$ is one."
- New: "So to first order every $\Delta\theta\in\ker J$ is a backward error, not one change."
- Why: the old point was that the backward error is a set. The new sentence says each element is "not one change", which is garbled.
- Repair:
  ```latex
  So a backward error is no longer one change: to first order every $\Delta\theta\in\ker J$ is one.
  ```

**11. Line 222: "by \eqref{eq:forwardg}" now governs both inequalities.**
- Old: the display, then "the second step being \eqref{eq:forwardg}". New: "…and a claim $g$, by \eqref{eq:forwardg}," before the display.
- Why: the first inequality rests on $\hat\theta,\theta^*\in\Theta_{\tol}(y)$, which the previous sentence gives. \eqref{eq:forwardg} does not give it. Moving the reference credits that step to the wrong source (category 4). B's Flagged 2 (no "to first order", no constant-rank condition) already existed and is not repeated here.
- Repair: delete ", by \eqref{eq:forwardg}," before the display, and end the display with:
  ```latex
  \ \le\ 2\cond_g\,\tol ,
  \]
  the second step by \eqref{eq:forwardg}.
  ```

**12. Line 234: $\epsilon$ is no longer described anywhere in the body.**
- Cut: "An exact marginalisation has none, an asymptotic elimination leaks at the order of its small parameter and a truncation leaks what it truncated." The Conclusion also lost "a leak of size $\epsilon$".
- This was the body's only sentence tying $\epsilon$ to a reduction's small parameter. The body still uses "exact ⟺ $\epsilon=0$" throughout. Appendix A names "the small parameter" for that example only (category 6).
- Repair: after "…as an approximation to the full one." insert
  ```latex
  An exact marginalisation has none, an asymptotic elimination leaks at the order of its small parameter and a truncation leaks what it truncated.
  ```

**13. After \eqref{eq:flowobs} (line 242): a statistic that "reads the leak" is no longer marked as not a reduced observable.**
- Cut: "Whatever the reduced model predicts about the record is a reduced observable. Whatever depends on the leak is not."
- Line 483 ("or by a statistic that reads the leak") and line 522 ("which statistics resolve the fibre") rely on the second sentence. Without it, the $O(\epsilon)$ slack in \eqref{eq:flowobs} leaves open whether such a statistic is a reduced observable (category 7).
- Repair: after \eqref{eq:flowobs} restore
  ```latex
  Whatever depends on the leak is not a reduced observable.
  ```

**14. Line 312: the line marking what is new under "None of this is new" was cut.**
- Old: "What is particular to reductions is that the reduction supplies the fibres (Figure~\ref{fig:reduction})." New: "The reduction supplies the fibres (Figure~\ref{fig:reduction})."
- Why: in a paragraph that assigns credit to Lehmann, Koopmans–Reiersøl and Rothenberg, the old wording separated their part from the paper's. The new sentence no longer draws that line (category 5).
- Repair:
  ```latex
  What is particular to reductions is that the reduction supplies the fibres (Figure~\ref{fig:reduction}).
  ```

**15. Line 376 (proof of Proposition 2, Only if): the relative to $\varphi$ is dropped.**
- Old: "So they are observationally equivalent with respect to every statistic and …". New: "so they are observationally equivalent and …".
- Why: observational equivalence is defined relative to a statistic $\varphi$ (§2.1). Identification needs equivalence with respect to every reduced observable. The bare phrase leaves out which statistic the step uses.
- Repair:
  ```latex
  so they are observationally equivalent with respect to every statistic and $g(\theta)=g(\theta')$.
  ```

**16. Line 443: "The fibre that matters" became "The fibre".**
- "Fibre" was defined as $\rho^{-1}(\rho(\theta))$ (§3.1). The new sentence silently redefines "the fibre" as $\mathcal{F}(\theta)$. The very next display then uses both senses (category 6).
- Repair:
  ```latex
  The fibre that matters is then
  ```

**17. Line 624, the Conclusion grid: three cells have no subject.**
- "the reduced model's own", "at least that" and "of order $1/\epsilon$…" give values of $\cond_g$, but only one cell names $\cond_g$. Read after "bounds … by $2\cond_g\,\tol$", the cells could be taken as values of the bound.
- Repair (finding 22's repair includes this lead-in): end the lead-in with "where $\cond_g$ is" and change the cell `\cond_g=\infty` to `\infty`:
  ```latex
  A fit within $\tol$ bounds the backward error of a claim $g$ by $2\cond_g\,\tol$ \eqref{eq:forwardrho}, where $\cond_g$ is
  ```

**18. Line 614 (Limits, item 3): "it" is now the part of the leak, not the displacement.**
- New: "…the part of the leak that … imitates leaves the forward error alone and displaces the fitted claim. In the focused information criterion \eqref{eq:fic}, …, it is the narrow model's bias:". The grammatical antecedent of "it" is "the part of the leak". The bias is the displacement. The old "this" pointed at the displacement.
- Repair:
  ```latex
  In the focused information criterion \eqref{eq:fic}, with $k$ for their further parameters $\gamma$, that displacement is the narrow model's bias:
  ```

**19. Line 522: "the data metric scaled by $T$" can now attach to "their constants".**
- Old: "All three are the data metric scaled by $T$." New: "…the three blocks of \eqref{eq:blocks} with their constants, the data metric scaled by $T$." E's Flagged 6 notes that the term itself is stretched. That problem already existed. The new ambiguity is which noun the apposition describes.
- Repair:
  ```latex
  Using this needs the three blocks of \eqref{eq:blocks}, the data metric scaled by $T$, with their constants.
  ```

**20. Lines 429–434: the scope of the diameter statement is now only implicit.** (low)
- Cut: "It is a statement about a claim whose meaning is fixed outside the model's own chart (\S\ref{sub:ex3})." Line 357 defines a claim this way, so the scope still holds. But $\operatorname{diam}g\le m$ is the across-levels "details make no difference" statement, and this sentence was its only explicit reminder at that point that $g$ is a claim in the sense of §\ref{sub:ex3} (see also finding 21). Restore it if finding 8 is restored.
- Repair: after the $\le m$ display,
  ```latex
  It is a statement about a claim whose meaning is fixed outside the model's own chart (\S\ref{sub:ex3}).
  ```

**21. Line 357: the sentence that let a coordinate count as a target was cut.**
- Cut: "A coordinate of $\theta$ given a meaning outside the chart, as that coupling is, is a functional like any other."
- Why: the kept sentence says a claim concerns "a functional $g(\theta)$ fixed by something other than the model's own chart". Without the cut sentence that can be read as ruling out coordinates. But coordinates are targets later: line 483 ("A coordinate that enters none of the $\rho_k$ is reached only by…") and the appendix table ("$\gamma$, $a$ and $b$ are not", "not $\mu$ alone", "not $\delta$ alone"). Those uses relied on the cut sentence (category 7).
- Repair: after "…that a separate experiment measures." insert
  ```latex
  A coordinate of $\theta$ given a meaning outside the chart, as that coupling is, is a functional like any other.
  ```

**22. Line 624 (Conclusion): the citation went from Proposition 4 to its equation.**
- Old: "…at most twice the tolerance times its condition number (Proposition~\ref{prop:forward})." New: "…by $2\cond_g\,\tol$ \eqref{eq:forwardrho}".
- Why: the bound holds only under the Proposition's hypotheses: $J$ of constant rank, $Dg$ vanishing on $\ker J$, $\Theta_{\tol}(y)$ inside a constant-rank neighbourhood, first order in $\tol$, and $\cond_g$ its largest value on that neighbourhood (lines 546–551). Citing the Proposition carried them. A bare equation number reads as an unconditional identity. The old sentence also lacked "to first order", so only the change of citation is reported here.
- Repair:
  ```latex
  A fit within $\tol$ bounds the backward error of a claim $g$ by $2\cond_g\,\tol$ (Proposition~\ref{prop:forward}), where $\cond_g$ is
  ```

---

## Ok (checked, no change to the assertion)

- **Line 46**, Opening ¶1: the regularity gloss was cut and the examples merged. Same claim.
- **Line 48**, Opening ¶2: "bounded to first order by the forward error times the condition number of the fit" keeps the "to first order". The claim sentences moved to ¶3.
- **Line 52**: the set-aside sentence keeps both questions and \path{archive/}.
- **Line 55**: the citation \parencite[\S2]{corless2016} still sits on the defining sentence of the backward error. The four features are kept.
- **Line 57**: the linear-system definition was folded into the sentence cited to Higham 1992 (1.1)–(1.2), which states that definition. The ODE residual is now a display; $r$ is fixed by "exactly solves". Shadowing is kept.
- **Lines 65–67**, §2.1: $J$ moved earlier, and the starting state is still included in the parameters. The Corless–Fillion and Arioli credit is kept.
- **Line 70**: the cut "For the record of a scheme, $\Delta\varphi(\theta_0)$ is its forward error…" (old line 193) is stated in Appendix S (line 643).
- **Lines 86–90**: the iff display keeps "started at $\hat x(0)$", Lipschitz uniqueness and \eqref{eq:residualshift}. It quotes \eqref{eq:structured} ("for some θ′") at a fixed θ′, as the old prose did. The Euler examples were cut to the appendix pointer.
- **Line 92 onward**: \eqref{eq:carried} with "checked numerically, not derived" kept. The cut "The second term is for the parameters that set the start" is a gloss.
- **Line 132 onward**: SDE. "Known and invertible", "driven by the same noise", "path by path", "the noise is unknown" and "stationary" are all kept. The Girsanov/Dupuis citation moved in front of its own display. The cut "mean square of the structured residual" is a gloss of \eqref{eq:pathdistance}.
- **Line 156**: the units sentence and "Propositions 1–3 hold for any norm" are kept. Only their order changed.
- **Proof of Lemma 1**: the new display $\|Dg\,\Delta\theta\|\le\cond_g\|J\Delta\theta\|\le2\cond_g\tol$ is the old two clauses, and it needs $\theta\in\Theta_{\tol}$ as \eqref{eq:forwardg} does. The $v_\perp$ display is the old inline text.
- **Line 203**: "With the whole record" is kept. The cut cross-reference is a signpost.
- **Line 212 onward**: §2.4. "Where $J$ has constant rank" is kept. "Otherwise \eqref{eq:condg} is infinite" is kept.
- **Line 216**: the tolerance paragraph keeps "at a stated level of confidence". The pointer back to §2.2 is kept.
- **Lines 228–236**: "Only \eqref{eq:factor} is used, however the coefficients arise" keeps the Haken and Pillai credit. The "virtue" clause is stated with its citations in §3.7. The appendix pointer keeps which example has a leak.
- **Lines 281 and 286**: "at $\epsilon=0$" is kept for $\cond=\infty$. The Machta and Transtrum 2016 sentences are verbatim. C's Flagged 3 already existed.
- **Lines 300–302**: the proof of Proposition 1 keeps every step. "Near or far" is kept.
- **Line 311**: the added pointer (Appendix~\ref{app:grid}) is supported by row §3.4 of that table (Example A: "the line leaves the fibre").
- **Line 314**: Fillion 2018 still carries the quotation and \CHECK.
- **Line 357**, §3.5 ¶1: "A claim concerns a functional … fixed by something other than the model's own chart" keeps the defining condition. Watanabe is still attached to the same clause.
- **Lines 378–384**: the Locally step and the computation \eqref{eq:sort} are kept. The cut "which no one asserts" is an aside.
- **Lines 401–405**: the new display $J=D\varphi'D\rho$, $\ker J\supseteq\ker D\rho$, with equality when $D\varphi'$ is injective, is exactly the old words. "At $\epsilon=0$" and "Injectivity of $\Lambda$ does not give equality" are kept.
- **Line 413**: the Chernoff sentence keeps "for $T$ independent blocks". The cut "a length in the same metric" was flagged by C as inaccurate; see finding 4 for its effect on the Opening.
- **Line 416**: \eqref{eq:kernelprediction} keeps "For the reduced observables $\varphi$". C's Flagged 8 already existed.
- **Lines 430–434**: the diameter chain. The first step uses the last clause of Proposition 1 at $\epsilon=0$, the second uses \eqref{eq:forwardg} to first order, and both qualifiers are stated. Molinari and its \CHECK are kept.
- **Lines 467–473**: Joint equivalence. The new iff display is the old "vanishes only when". The PSD-plus-nonsingular step was implicit before and still is.
- **Line 483**: the "Applying \eqref{eq:rank}" referent is right. The Transtrum 2016 credit and the \CHECKs are kept.
- **Line 486**: the cut "the rank condition says this metric is non-degenerate in the direction of $g$" is a gloss of the proof's Joint equivalence step. D's Flagged 2 says the clause fails when a $Dh$ row is needed. That is D's hand claim, ⟦HAND, unverified⟧.
- **Line 498**: the grade cases display matches the old prose: exact at $\epsilon=0$, exact at $\epsilon>0$ where the leak does not reach, $O(\epsilon)$ where it does. E's Flagged 3 already existed.
- **Line 503**: "to leading order", "along $v\in\ker D\rho$" and the reduced score are kept. "Once $\epsilon>0$" is carried by the factor $\epsilon$.
- **Line 508**: the cut "stiff block … parametric rate" is used nowhere else (grep).
- **Lines 520 and 522**: Andrews et al. with its \CHECK, Hashemi and the Conjecture pointer are kept.
- **Lines 524–528**: the gather display. The relations $J^\top J=I_1=I_T/T$, $\tol=T^{-1/2}$, $\cond_g^2=Dg\,I_1^{-1}Dg^\top$, and $c_g^2/(\epsilon^2T)=(\cond_g\tol)^2$ to leading order in $\epsilon$ are the old inline text. ⟦HAND⟧ check: $Dg\,I_1^{-1}Dg^\top=T\,Dg\,I_T^{-1}Dg^\top\approx\epsilon^{-2}c_g^2$ from \eqref{eq:efficient}, then times $\tol^2=1/T$. It agrees.
- **Line 579**: the block display after Proposition 4 keeps "units above" and "$\epsilon=0$". "Positive definite when $D\varphi'$ is injective" is kept.
- **Line 594**: "\eqref{eq:kernel} fails with it" is F's own reading of "the kernel fails" (F Flag 1). \eqref{eq:kernel} states $\ker D\rho\subseteq\ker J$ up to the leak, which is the content of the old phrase. "Derived or chosen" keeps the scope; only the claim "often chosen" was dropped.
- **Lines 603–612**: the L⊥-singular item. $\cond_g<\infty\iff w\,n=0$ on $\ker L_\perp$ is the old text. The two-row grid matches the old two cases. ⟦HAND⟧ check: for $g\in\mathcal{A}_\rho$, $w\,n=-\epsilon D_{\mathcal C}g\,A^{-1}C^\top n$, which is 0 when $C^\top n=0$. It agrees.
- **Line 616**: the bias display. ⟦HAND⟧ check: $\omega=-w^\top$ and $w=-\epsilon D_{\mathcal C}gA^{-1}C^\top$ for $D_{\ker}g=0$, so $\omega^\top(\gamma-\gamma_0)=\epsilon D_{\mathcal C}gA^{-1}C^\top(k-k_0)$. The sign matches the old inline formula. "Exact when the reduced model is the slice $k=k_0$" and the \CHECK are kept.
- **Line 621**: the added (Conjecture~\ref{conj:leaky}) is right. The conjecture states the $O(\epsilon)$ generator $L_{\mathrm{eff}}$ (line 688).
- **Line 624**: Conclusion. "in $\mathcal{A}_\rho$" is the same as "that factor through the reduction" (\eqref{eq:algebra}). The four grid values match Proposition 4 (i)/(ii) and Limits item 1. "All of this is assembled from known pieces" is kept.
- **Cut sentences with no later use** (grep): §2.4 "It sorts the regularities … into classes", "What matters is the whole set…" (the argument for the choice survives in "the record says only that $\theta^*\in\Theta_{\tol}(y)$") and "A reduction is the case where…" (a signpost). §3.1 "The reduced model is a model in the same sense…": "the reduced model's own" in the Conclusion rests on Proposition 4(i)'s statement ("the condition number of the claim in the reduced model"), not on this sentence. §3.5 "comes down to $D\rho$, not to how the claim is worded", "which no one asserts", "Proposition~\ref{prop:forward} gives its value" and "With fewer observables…" (each follows from the kept display). §3.6 "classification with error rates". "The class" at lines 409–411 keeps the antecedent it had before (the heading and $g=g_1$), with "classification" as the only loss. §4 "In practice two things…" and "So the parts can warrant the full model…" (a summary; the Conclusion carries "enlarge that set"). §5.1 "The leak is the forward error of the reduction itself" and "In this sense … leaky" (glosses). §5.2 "This is the rate at which…" and "With and without a leak … one statement" (signposts). Limits "does more than raise the forward error" (gloss).
- **Line 50**: the added word "experimental" ("each experimental condition") is §4's own term for a condition (its Definition). It is not new content.
