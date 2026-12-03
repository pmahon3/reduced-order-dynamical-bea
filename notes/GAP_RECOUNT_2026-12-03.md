reviewed: false

# Recount of the smaller gaps in core.tex (2026-12-03)

This note re-counts the gaps listed before the repair rounds, checked against `paper/core.tex` as it stands on 2026-12-03 (856 lines). It reads and reports only. The paper is not edited.

**Sources merged** (abbreviations used in the Sources column):
- `Arec`…`Frec`: `notes/prose_pass_2026-11-30/pass2/<X>.record.md`, its Gaps (G) and Flagged (F) sections.
- `Acut`…`Fcut`: `notes/prose_pass_2026-11-30/<X>.cuts.md`, Flagged.
- `PROPS`: `notes/PROPS1-3_HAND_CHECK_2026-12-01.md`.
- `S2`: `notes/S2_REPAIRS_2026-12-01.md`. `P4`: `notes/PROP4_CONCLUSION_REPAIRS_2026-12-01.md`. In both, `NR` is the "Not repaired" list and `R<n>` is a repair.
- `RV`: `notes/REPAIRS_VERIFY_2026-12-01.md`. `RV2`: `notes/REPAIRS_VERIFY_2_2026-12-01.md`.
- `AH`: `notes/APPENDIX_HYPOTHESES_CHECK_2026-12-01.md`. `AV`: `notes/APPENDIX_VERIFY_2026-12-01.md`. `GR`: `notes/GRADES_REVERSAL_CHECK.md`.

**Rules applied.**
- Status follows the current text alone. **CLOSED**: the text now fixes the gap, and the fixing words are quoted. **OPEN**: the defect is still there, and the current words are quoted. **OBSOLETE**: the passage is gone.
- A gap that a later note *declined* as true, where the text is unchanged, is OPEN. The decline and its basis are noted. Every decline rests on ⟦HAND⟧ work in a `reviewed: false` note.
- A source left unread but already marked with a `\CHECK` at the citation counts as CLOSED: the text discloses it. The reading is still owed. An unread source with no `\CHECK` is OPEN (d), and its repair is a `\CHECK` mark.
- Duplicates: the same defect in the same passage is one row, with all its sources listed. The same defect in two passages is two rows. Where two defects sit in one sentence they share one pair, and the second row says so.
- (a) against (b): a repair that changes what is asserted is (a). A repair that only adds a condition is (b).
- Each repair states its provenance. It is either the source note's own wording, reworded here, or drafted here. The last two are flagged ⟦HAND, unverified⟧. Source wording has its notation brought up to date: `\tol` is now `\unc`, $U_\theta$ is now $\Phi_\theta$, the neighbourhood $U$ is now $V$, and $\sigma$ in Lemma 1 is now $\eta$.
- No pair here has been graded by a verify note. Every pair is a proposal for an independent check.
- In the tables, `\|` inside a quote stands for `|` (markdown table escaping).

**How it was checked.** The script `/tmp/gap_recount/build.py` (outside the project) runs four checks.
- Every quote occurs in core.tex.
- Every old string occurs exactly once (Python `count == 1`).
- The old spans are pairwise disjoint.
- After all pairs are applied to a copy (`/tmp/gap_recount/core_patched.tex`), every new string is unique.
The patched copy was compiled once with XeLaTeX and gave no `!` errors. The bibliography was not rebuilt. A second script re-extracted every old string from this file and found each once in core.tex.

## Counts

135 merged items: **CLOSED 72**, **OPEN 61**, **OBSOLETE 2**.

| OPEN group | count |
|---|---|
| (a) false or overstated as worded | 9 |
| (b) missing hypothesis or qualifier | 20 |
| (c) undefined term or notation clash | 8 |
| (d) uncited claim | 5 |
| (e) style or clarity only | 19 |

42 old→new pairs cover the OPEN (a)–(d) items. G54 and G55 share one pair, and so do G110 and G111. G42 and G112 have two pairs each.
16 source items are not about the text of core.tex. They are listed under Exclusions and are outside the counts.

## OPEN (a) false or overstated as worded (9)

### G01. Opening ¶2
- **Sources:** Arec G1
- **Defect:** The bound is on $\Delta\pi$, not the whole distance, and carries $+\unc$.
- **Current text:** `Its backward error is the distance to another model the record admits, bounded to first order by the forward error times the condition number of the fit.`
- **Note:** The "true model" part of the gap is fixed ("another model the record admits"). The other two parts remain: eq:settled bounds $\|\Delta\pi\|$ by $\cond(\|\Delta\varphi(\theta)\|+\unc)$.
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Its backward error is the distance to another model the record admits, bounded to first order by the forward error times the condition number of the fit.
```
  New:
```latex
Its backward error is the distance to another model the record admits. The part of it that says which full model one has is bounded to first order by the forward error plus the data uncertainty, times the condition number of the fit.
```

### G02. Opening ¶2
- **Sources:** Arec G2
- **Defect:** $\cond$ is one number; it is infinite only when a forgotten direction moves $\pi$.
- **Current text:** `Along any direction the reduction forgets that number is infinite for an exact reduction and at best large for an approximate one.`
- **Note:** Same defect in §3 is G19 (separate passage, separate pair).
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
Along any direction the reduction forgets that number is infinite for an exact reduction and at best large for an approximate one.
```
  New:
```latex
Along any direction the reduction forgets that changes which full model one has, that number is infinite for an exact reduction and at best large for an approximate one.
```

### G07. Opening ¶3
- **Sources:** Arec G6, Arec F3
- **Defect:** (i) The degeneracy holds only at $\epsilon=0$. (ii) The power of a class test (Chernoff information between two classes) is not a function of the Fisher metric.
- **Current text:** `All four read the Fisher metric of the data, and that metric is degenerate along the fibres.`
- **Note:** One pair covers both defects.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
All four read the Fisher metric of the data, and that metric is degenerate along the fibres.
```
  New:
```latex
Three of them read the Fisher metric of the data, and the power of a class test reads the Chernoff information between two reduced distributions. That metric is degenerate along the fibres of an exact reduction and nearly so with a leak.
```

### G27. §2.4 after Lemma 1
- **Sources:** Brec F3, S2 NR
- **Defect:** The quantity bounded at zero data uncertainty is $\Delta\pi$, not $\Delta\theta$.
- **Current text:** `At zero data uncertainty it bounds the backward error by $\cond$ times the forward error`
- **Note:** Declined in S2 as "wording, not asked for". The text is unchanged.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
At zero data uncertainty it bounds the backward error by $\cond$ times the forward error
```
  New:
```latex
At zero data uncertainty it bounds the backward error in the coordinates $\pi$ by $\cond$ times the forward error
```

### G19. §3 kernel subsection
- **Sources:** Crec G9, Ccut F2
- **Defect:** "$\cond=\infty$ along $\ker D\rho$": $\cond$ is one number, infinite only when some $v\in\ker D\rho$ moves $\pi$.
- **Current text:** `and $\cond=\infty$ along $\ker D\rho$ at $\epsilon=0$.`
- **Note:** Counterexample in Crec G9: $\pi=\theta_1$, $\rho=\theta_1$, $J=(a,0)$ gives $\cond=1/|a|$.
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
and $\cond=\infty$ along $\ker D\rho$ at $\epsilon=0$.
```
  New:
```latex
and $\cond=\infty$ at $\epsilon=0$ when some $v\in\ker D\rho$ moves $\pi$.
```

### G50. §3 eq:kernelprediction
- **Sources:** Crec G12, Ccut F8
- **Defect:** The second half fails for a single reduced observable whose $D\varphi'$ kills $D\rho\,v$.
- **Current text:** `For the reduced observables $\varphi$ it predicts`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
For the reduced observables $\varphi$ it predicts
```
  New:
```latex
For reduced observables $\varphi$ with $D\varphi'$ injective it predicts
```

### G52. §3 sub:ex3
- **Sources:** Crec G14, Ccut F6
- **Defect:** "along a fibre the posterior equals the prior" holds for the posterior conditioned on $\rho(\theta)$ at $\epsilon=0$, not for a marginal.
- **Current text:** `along a fibre the posterior equals the prior, so a posterior statement about a functional outside the identified algebra is a prior statement.`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
along a fibre the posterior equals the prior, so a posterior statement about a functional outside the identified algebra is a prior statement.
```
  New:
```latex
at $\epsilon=0$, conditioned on a fibre the posterior equals the prior, so a posterior statement about a functional outside the identified algebra is, given $\rho(\theta)$, a prior statement.
```

### G113. Limits ¶2
- **Sources:** Frec F2, P4 NR
- **Defect:** "Proposition 4 is to first order": cases (i) and (ii) are exact formulas. Only eq:forwardrho is first order.
- **Current text:** `Proposition~\ref{prop:forward} is to first order and has three limits.`
- **Note:** P4 left this to the author as "not false enough to force a change". Read literally, it is false of (i) and (ii).
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Proposition~\ref{prop:forward} is to first order and has three limits.
```
  New:
```latex
The bound \eqref{eq:forwardrho} is to first order, and Proposition~\ref{prop:forward} has three limits.
```

### G116. Limits ¶1
- **Sources:** Frec F4, Fcut F7
- **Defect:** "Propositions 1 to 3 … under constant-rank hypotheses": Proposition 1 and the global part of Proposition 2 have no such hypothesis.
- **Current text:** `Propositions~\ref{prop:kernel} to~\ref{prop:rank} are stated at $\epsilon=0$ under constant-rank hypotheses.`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Propositions~\ref{prop:kernel} to~\ref{prop:rank} are stated at $\epsilon=0$ under constant-rank hypotheses.
```
  New:
```latex
Propositions~\ref{prop:kernel} to~\ref{prop:rank} are stated at $\epsilon=0$, their local forms under constant-rank hypotheses.
```

## OPEN (b) missing hypothesis or qualifier (20)

### G03. Opening ¶2
- **Sources:** Arec G3
- **Defect:** "The fibres are the orbits" holds only at $\epsilon=0$.
- **Current text:** `The fibres of the reduction are the orbits.`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
The fibres of the reduction are the orbits.
```
  New:
```latex
For an exact reduction the fibres of the reduction are the orbits.
```

### G05. Opening ¶3
- **Sources:** Arec G4, Arec F2, Acut F2
- **Defect:** The sorting needs $\epsilon=0$ and $\Lambda$ injective, and "the theorem" is ambiguous (Lehmann or Proposition 2).
- **Current text:** `Relative to a target functional the theorem sorts claims into those the record identifies and those it does not.`
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Relative to a target functional the theorem sorts claims into those the record identifies and those it does not.
```
  New:
```latex
For an exact reduction whose coefficients the reduced model's distribution determines, Proposition~\ref{prop:target} sorts claims relative to a target functional into those the record identifies and those it does not.
```

### G08. §1 ¶2
- **Sources:** Arec G7
- **Defect:** A scheme outputs points. The residual needs an interpolating curve, and depends on which one.
- **Current text:** `For a differential equation $\dot x=F(x)$ solved by a numerical scheme the computed trajectory exactly solves`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
For a differential equation $\dot x=F(x)$ solved by a numerical scheme the computed trajectory exactly solves
```
  New:
```latex
For a differential equation $\dot x=F(x)$ solved by a numerical scheme a differentiable curve through the computed trajectory exactly solves
```

### G09. §1 ¶2
- **Sources:** Arec F5
- **Defect:** The Rigal–Gaches expression (Higham and Higham 1992, (1.2)) is $\|r\|/(\|E\|\,\|y\|+\|f\|)$, with $E$ and $f$ arbitrary allowances. It is "a weighted size of the data" only when the allowances are the matrix and the right-hand side themselves, and the weight is the size of the solution. The text omits that condition.
- **Current text:** `equals the residual divided by a weighted size of the data`
- **Note:** Read at the page today (p. 162 of the shelf PDF, `notes/literature/higham_higham_1992/`): (1.1) has "$\|\Delta A\|\le\epsilon\|E\|$, $\|\Delta b\|\le\epsilon\|f\|$ … the matrix E and the vector f are arbitrary", and (1.2) is as above.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
equals the residual divided by a weighted size of the data
```
  New:
```latex
equals the residual divided by a size of the data weighted by that solution, when each change is measured against the matrix or the right-hand side itself
```

### G34. §2.2 eq:pathdistance
- **Sources:** Brec "checked clean" (o-term), S2 NR (integrability)
- **Defect:** Girsanov needs a Novikov-type condition, and the $o(\|\Delta\theta\|^2)$ term needs integrability to pass the limit through $\mathbb{E}_\theta$. Neither is stated.
- **Current text:** `If the record is stationary, by Girsanov's theorem`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
If the record is stationary, by Girsanov's theorem
```
  New:
```latex
If the record is stationary and the drifts are regular enough for Girsanov's theorem (a Novikov-type condition) and for the expansion below, by Girsanov's theorem
```

### G38. §3 after eq:fisher
- **Sources:** PROPS (Prop 1: "the paper asserts eq:fisher with no regularity anywhere")
- **Defect:** The general sentence still calls eq:fisher the chain rule with no regularity. The counterexample in Proposition 1 refutes it as worded.
- **Current text:** `In exact form \eqref{eq:fisher} is the chain rule for Fisher information.`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
In exact form \eqref{eq:fisher} is the chain rule for Fisher information.
```
  New:
```latex
In exact form, with the root density of $\Lambda(c)$ differentiable in $L^{2}$ in $c$, \eqref{eq:fisher} is the chain rule for Fisher information.
```

### G42. Prop. 2 local, Prop. 3
- **Sources:** PROPS (Prop 2 gap a; Prop 3 gap b)
- **Defect:** $g$ is never stated to be differentiable. Only $\rho$, $\rho_k$ and $h$ are, by the standing assumptions.
- **Current text:** `Locally: at a point near which $D\rho$ and $[D\rho;\,Dg]$ have constant rank,`
- **Note:** Weak: "$Dg$" in the hypothesis presupposes it. Two pairs.
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair (1).** Old:
```latex
Locally: at a point near which $D\rho$ and $[D\rho;\,Dg]$ have constant rank,
```
  New:
```latex
Locally: at a point near which $g$ is differentiable and $D\rho$ and $[D\rho;\,Dg]$ have constant rank,
```
- **Repair (2).** Old:
```latex
let $\theta\in\Theta_{\mathrm{adm}}$ be a point near which the stacked matrix
```
  New:
```latex
let $\theta\in\Theta_{\mathrm{adm}}$ be a point near which $g$ is differentiable and the stacked matrix
```

### G47. §3.1
- **Sources:** Crec G6
- **Defect:** Differentiating the $O(\epsilon)$ term (eq:kernel, eq:fisher) needs its derivative to be $O(\epsilon)$. Example: $\theta_1+\epsilon\sin(\theta_2/\epsilon)$.
- **Current text:** `the error of the reduced model as an approximation to the full one.`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
the error of the reduced model as an approximation to the full one.
```
  New:
```latex
the error of the reduced model as an approximation to the full one. It is taken with its first derivatives in $\theta$ of order $\epsilon$, here and in \eqref{eq:flowobs}.
```

### G48. §3 after eq:fisher
- **Sources:** Crec G10, Ccut F3
- **Defect:** "its null space contains $\ker D\rho$" holds only at $\epsilon=0$, since eq:fisher carries $+O(\epsilon)$.
- **Current text:** `so its null space contains $\ker D\rho$ and its small eigenvalues`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
so its null space contains $\ker D\rho$ and its small eigenvalues
```
  New:
```latex
so at $\epsilon=0$ its null space contains $\ker D\rho$, and its small eigenvalues
```

### G49. §3 eq:datametric lead-in
- **Sources:** Crec G11, Ccut F7
- **Defect:** "$D\rho$ fixes the rank of the metric" needs $I_{\mathcal{C}}$ nonsingular. Example: $N(c^3,1)$ at 0.
- **Current text:** `At $\epsilon=0$, $D\rho$ also fixes the rank`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
At $\epsilon=0$, $D\rho$ also fixes the rank
```
  New:
```latex
At $\epsilon=0$, with $I_{\mathcal{C}}$ nonsingular, $D\rho$ also fixes the rank
```

### G53. §3 sub:ex6
- **Sources:** Crec G7(a)
- **Defect:** "identified if $g\in\mathcal{A}_\rho$" needs $\epsilon=0$ and $\Lambda$ injective. Example: $\Lambda(c)$ independent of $c_2$.
- **Current text:** `A discrete functional $g$, such as bistability or the number of basins, is identified if $g\in\mathcal{A}_\rho$.`
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
A discrete functional $g$, such as bistability or the number of basins, is identified if $g\in\mathcal{A}_\rho$.
```
  New:
```latex
At $\epsilon=0$ with $\Lambda$ injective a discrete functional $g$, such as bistability or the number of basins, is identified if $g\in\mathcal{A}_\rho$ (Proposition~\ref{prop:target}).
```

### G54. §3 sub:ex6
- **Sources:** Crec G7(b)
- **Defect:** The Chernoff exponent is for simple hypotheses $c=c_0$ against $c=c_1$. The test displayed is composite, and $c_0$, $c_1$ are never defined.
- **Current text:** `For $T$ independent blocks its error exponent is the Chernoff information`
- **Note:** Shares one pair with G55.
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Such a test needs its power at the record lengths used, which is seldom reported. For $T$ independent blocks its error exponent is the Chernoff information between $\Lambda(c_0)$ and $\Lambda(c_1)$.
```
  New:
```latex
Such a test needs its power at the record lengths used, which is seldom reported \CHECK{unsupported: no survey behind it}. For $T$ independent blocks and simple hypotheses $c=c_0$ against $c=c_1$ its error exponent is the Chernoff information between $\Lambda(c_0)$ and $\Lambda(c_1)$ \CHECK{source for the Chernoff exponent not cited}.
```

### G56. §3 eq:sort
- **Sources:** Crec G8
- **Defect:** eq:sort reads at a point. Proposition 2 needs the condition on a neighbourhood of constant rank. Example: $g=\theta_2^2$ at 0.
- **Current text:** `\text{a reduced-model claim if } Dg\,(\ker D\rho)=0,`
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
\text{a reduced-model claim if } Dg\,(\ker D\rho)=0,
```
  New:
```latex
\text{a reduced-model claim if } Dg\,(\ker D\rho)=0\ \text{near }\theta,\ \text{with }D\rho\text{ of constant rank there},
```

### G59. §3 end of sub:ex3
- **Sources:** Crec F5
- **Defect:** "With equality … finite on a neighbourhood" needs $\ker J=\ker D\rho$ on the neighbourhood, not only at $\theta$.
- **Current text:** `With equality the local condition`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
With equality the local condition
```
  New:
```latex
With equality on a neighbourhood the local condition
```

### G67. §4 after eq:jointfibre
- **Sources:** Drec G3, Dcut F5
- **Defect:** "the identified algebra is the functionals constant on $\mathcal{F}$" needs $\epsilon=0$ and each $\Lambda_k$ injective, and it redefines eq:algebra.
- **Current text:** `and the identified algebra is the functionals constant on $\mathcal{F}$.`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
and the identified algebra is the functionals constant on $\mathcal{F}$.
```
  New:
```latex
and, at $\epsilon=0$ with each $\Lambda_k$ injective, the identified functionals are those constant on every $\mathcal{F}(\theta)$.
```

### G68. §4 eq:jointmetric
- **Sources:** Drec G4
- **Defect:** Summing the information over conditions needs independent records.
- **Current text:** `The data metric of the joint experiment is`
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
The data metric of the joint experiment is
```
  New:
```latex
With the records of the $K$ conditions independent, the data metric of the joint experiment is
```

### G79. §5.2 eq:blocks
- **Sources:** Erec G2, P4 NR (declined)
- **Defect:** The factor $T$ needs a stationary or ergodic record.
- **Current text:** `The factor $T$ is for parameters the dynamics does not forget;`
- **Note:** P4 declined it: to leading order the factor holds for an ergodic record from any start ⟦HAND⟧, with OU numbers 0.284, 0.475, 0.4975 → 0.5. The text still does not say ergodic. The repair adds only that word.
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
The factor $T$ is for parameters the dynamics does not forget;
```
  New:
```latex
The factor $T$ is for an ergodic record and for parameters the dynamics does not forget;
```

### G90. Prop. 4(i)
- **Sources:** Erec G12, P4 NR (declined)
- **Defect:** "the condition number of the claim in the reduced model" presumes reduced observables.
- **Current text:** `the condition number of the claim in the reduced model.`
- **Note:** P4 declined it as true: at $\epsilon=0$ every statistic is a reduced observable (Proposition 2 says so), and a numerical check gives 0.24413 both ways ⟦HAND⟧. If that decline is accepted, the repair is optional. It only makes the reading explicit.
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
the condition number of the claim in the reduced model.
```
  New:
```latex
the condition number of the claim in the reduced model, every statistic being a reduced observable at $\epsilon=0$.
```

### G105. Limits item 1
- **Sources:** Frec G5, P4 NR (declined)
- **Defect:** The comparison of (ii) with (i) assumes $L_\perp$ positive definite without saying so.
- **Current text:** `For $g\in\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$`
- **Note:** P4 declined it as true under item 2's convention: if $w$ meets $\ker L_\perp$ then $\cond_g=\infty$, so the inequality is still strict. This rests on ⟦HAND⟧ and 300 numerical cases, unreviewed. Accept that and the repair is optional.
- **Provenance of the repair:** the source note's own repair, notation brought up to date.
- **Repair.** Old:
```latex
For $g\in\mathcal{A}_\rho$ the value in (ii) is at least that in (i) at every $\epsilon>0$
```
  New:
```latex
For $g\in\mathcal{A}_\rho$ and $L_\perp$ positive definite the value in (ii) is at least that in (i) at every $\epsilon>0$
```

### G133. Appendix C, §5.2 cell
- **Sources:** AV (R4: "a frequency cutoff is not a sampling")
- **Defect:** §5.2 now defines $I_1$ "at its sampling". The C cell reports a Whittle integral on $|\omega|\le50$, a cutoff and not a sampling, so it does not meet that hypothesis literally. AV notes the cell's conclusion (infinite bound) does not need it.
- **Current text:** `has rank four at the checked point, and the response`
- **Note:** The repair states the mismatch; it does not import the sampled check (`notes/repair_checks_2026-12-01/appendix/c_checks.py` §4), which no one has rerun independently.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
has rank four at the checked point, and the response
```
  New:
```latex
has rank four at the checked point (a cutoff, not the sampling of \S\ref{sub:ex5}), and the response
```

## OPEN (c) undefined term or notation clash (8)

### G28. Lemma 1
- **Sources:** Brec F4, S2 NR
- **Defect:** $\Delta\pi$ is used in eq:settled before eq:forward defines it.
- **Current text:** `$\theta'\in\Theta_{\unc}(y)$ and $\Delta\theta=\theta'-\theta$. To first order`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
$\theta'\in\Theta_{\unc}(y)$ and $\Delta\theta=\theta'-\theta$. To first order
```
  New:
```latex
$\theta'\in\Theta_{\unc}(y)$, $\Delta\theta=\theta'-\theta$ and $\Delta\pi=\pi(\theta')-\pi(\theta)$. To first order
```

### G43. Prop. 2 statement
- **Sources:** Crec F4
- **Defect:** "locally identified" does not name the family of statistics.
- **Current text:** `$g$ is locally identified if and only if $Dg\,v=0$`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
$g$ is locally identified if and only if $Dg\,v=0$
```
  New:
```latex
$g$ is locally identified by reduced observables if and only if $Dg\,v=0$
```

### G70. §4 definition
- **Sources:** Drec F2
- **Defect:** $\Lambda_k$ and $I_{\mathcal{C},k}$ are never introduced. The definition gives each condition only its $\rho_k$.
- **Current text:** `each with its own reduction $\rho_k$:`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
each with its own reduction $\rho_k$:
```
  New:
```latex
each with its own reduction $\rho_k$, reduced model $\Lambda_k$ and reduced information $I_{\mathcal{C},k}$:
```

### G107. Limits item 1
- **Sources:** Fcut F2, Frec G6 (part)
- **Defect:** "not small against the fibre" gives no measure of the fibre's size, and the claim that the limits do not commute rests on it.
- **Current text:** `Where the reach \eqref{eq:reach} is not small against the fibre,`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Where the reach \eqref{eq:reach} is not small against the fibre,
```
  New:
```latex
Where the reach \eqref{eq:reach}, of order $\unc/\epsilon$, is not small against the extent of the fibre inside one neighbourhood of constant rank,
```

### G111. Limits items 2–3
- **Sources:** Frec F4, Fcut F4
- **Defect:** $n$ is a null direction in item 2 and the sample size in item 3.
- **Current text:** `n\in\ker L_\perp`
- **Note:** Shares one pair with G110 (listed there).

### G112. Limits item 3
- **Sources:** Frec F4, Fcut F4
- **Defect:** $\gamma$ is the criterion's further parameters here and Example A's fast rate elsewhere.
- **Current text:** `with $k$ for the criterion's further parameters $\gamma$, that displacement`
- **Note:** `\vartheta` occurs nowhere in core.tex today.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair (1).** Old:
```latex
with $k$ for the criterion's further parameters $\gamma$, that displacement
```
  New:
```latex
with $k$ for the criterion's further parameters $\vartheta$, that displacement
```
- **Repair (2).** Old:
```latex
\omega^{\top}(\gamma-\gamma_0)
```
  New:
```latex
\omega^{\top}(\vartheta-\vartheta_0)
```

### G114. Limits last ¶
- **Sources:** Frec F3
- **Defect:** "reduced claims" against the defined term "reduced-model claim".
- **Current text:** `Nothing here bears on the reduced claims themselves.`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
Nothing here bears on the reduced claims themselves.
```
  New:
```latex
Nothing here bears on the reduced-model claims themselves.
```

### G134. Appendix A vs §2.1
- **Sources:** AV ("A conflict outside the repairs")
- **Defect:** §2.1 puts the start in $\theta$. A's $\theta=(\varepsilon_0,a,b,\gamma)$ omits it, and the first bullet now rescales $z(0)$ as if it were a parameter.
- **Current text:** `with $\theta=(\varepsilon_0,a,b,\gamma)$, $ab>0$ and $\gamma>0$.`
- **Note:** Partly met: the bullet now reads "except along the rescaling $(a,b,z(0))\mapsto(\lambda a,b/\lambda,\lambda z(0))$".
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
with $\theta=(\varepsilon_0,a,b,\gamma)$, $ab>0$ and $\gamma>0$.
```
  New:
```latex
with $\theta=(\varepsilon_0,a,b,\gamma)$, the start added for a record that is not stationary, $ab>0$ and $\gamma>0$.
```

## OPEN (d) uncited claim (5)

### G55. §3 sub:ex6
- **Sources:** Crec F8, Ccut F9
- **Defect:** The Chernoff error exponent has no citation, and "seldom reported" is unsupported.
- **Current text:** `which is seldom reported`
- **Note:** Shares one pair with G54 (listed there).

### G64. Prop. 2 and 4 proofs
- **Sources:** RV (not checked: "Lee Thm 4.12: not read")
- **Defect:** Lee 2012 Thm 4.12 is cited unread and carries no `\CHECK`. It is not in `notes/literature/`. The `refs.bib` entry exists (2nd ed., GTM 218).
- **Current text:** `By the constant rank theorem \parencite[Thm 4.12]{lee2012} there are coordinates`
- **Note:** One mark at the first citation.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
By the constant rank theorem \parencite[Thm 4.12]{lee2012} there are coordinates
```
  New:
```latex
By the constant rank theorem \parencite[Thm 4.12]{lee2012} \CHECK{Lee 2012, Thm 4.12: unread} there are coordinates
```

### G71. §4 Notes
- **Sources:** Drec F3, Dcut F3
- **Defect:** "the estimability criterion" has no owner. The existing `\CHECK` concerns Rothenberg only.
- **Current text:** `the row-span form for a functional is the estimability criterion \CHECK{confirm whether Rothenberg 1971 states the functional form}`
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
the row-span form for a functional is the estimability criterion \CHECK{confirm whether Rothenberg 1971 states the functional form}
```
  New:
```latex
the row-span form for a functional is the estimability criterion \CHECK{confirm whether Rothenberg 1971 states the functional form; no source cited for estimability}
```

### G108. Limits item 2
- **Sources:** Frec G7, P4 NR (declined)
- **Defect:** "eq:split holds with the inverse taken on the range" has neither proof nor citation in the text. The only support is a numerical check in Table 3.
- **Current text:** `and \eqref{eq:split} then holds with the inverse taken on the range.`
- **Note:** P4 declined it as true by the generalised Schur complement ⟦HAND⟧, with a 400/400 numerical check. The repair names the method and marks the missing source.
- **Provenance of the repair:** reworded here from the source note's proposal ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
and \eqref{eq:split} then holds with the inverse taken on the range.
```
  New:
```latex
and \eqref{eq:split} then holds with the inverse taken on the range, by the generalised Schur complement \CHECK{source for the generalised block inverse not cited; checked numerically, Table~\ref{tab:checks}}.
```

### G110. Limits item 3
- **Sources:** Frec F1
- **Defect:** In Limits, the content of the review (the criterion's asymptotics) is reported with no citation. Only the `\CHECK` names "the 2026 review".
- **Current text:** `The criterion's asymptotics hold the model fixed and let the misspecification shrink as $n^{-1/2}$`
- **Note:** Shares one pair with G111.
- **Provenance of the repair:** drafted here; no source note proposed wording ⟦HAND, unverified⟧.
- **Repair.** Old:
```latex
let the misspecification shrink as $n^{-1/2}$;
```
  New:
```latex
let the misspecification shrink as the inverse square root of the sample size \parencite{claeskens2026};
```

## OPEN (e) style or clarity only (19)

No pairs were asked for these.

| id | where | sources | defect | current text |
|---|---|---|---|---|
| G10 | Opening ¶2 | Arec F1 | The choice of which citation stays inline (backward error analysis inline, Lehmann in the Notes) is a judgement call. | `Backward error analysis says what is at stake \parencite{corless2016,fillion2014,fillion2018}` |
| G11 | Opening ¶4 | Arec F7, Acut F4 | `\path{archive/}` points to a repository folder that a reader cannot reach. | `Two questions are set aside (\path{archive/})` |
| G29 | §2.3 and §5.2 | Brec F5, Bcut F6, S2 NR | $J$ is defined twice for the whole record (without noise; through $I_1$ with noise), and the relation is not said. The settings are disjoint (noise or none), and RV2 found the two senses of $I_1$ agree where both apply. No clash, only an unsaid relation. | `Let $\\|J\Delta\theta\\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$` |
| G30 | §2.2 iff chain | Brec F6, S2 NR | eq:structured is existential in $\theta'$, but the iff chain fixes $\theta'$. | `\theta'\ \text{reproduces}\ \hat x\iff r_{\theta'}=0\iff\eqref{eq:structured}` |
| G31 | Notes throughout | Brec F7, Crec F7, Drec F6, S2 NR | The Notes mix `\parencite` and `\textcite`; `\parencite` after a colon renders as "…: (Haken 1980)". | `Eliminating fast variables: \parencite{haken1980}.` |
| G39 | Prop. 1 | PROPS (Prop 1, non-identification) | The point $\theta'$ named in the hypothesis is not used in the non-identification step. The source calls this harmless. | `let $\theta'$ lie in the fibre of $\theta$, $\rho(\theta')=\rho(\theta)$` |
| G40 | Prop. 2 statement | Crec G2, Ccut F5(a), PROPS (Prop 2 gap b) | The hypothesis "$[D\rho;Dg]$ has constant rank" is idle for the stated equivalence. It feeds only the pointwise remark, which sits in the proof. The statement is true but weaker than it could be. The proof now explains the hypothesis: "With $[D\rho;\,Dg]$ of constant rank as well, the condition at the point suffices". No pair is proposed, to avoid overlap with G42. | `Locally: at a point near which $D\rho$ and $[D\rho;\,Dg]$ have constant rank` |
| G44 | Prop. 2 proof, If | Crec G5, Ccut F4, PROPS | The step from equivalence for every statistic to equal regularities (indicator statistics) is left implicit. It is correct. | `At $\epsilon=0$ every statistic is a reduced observable, so the regularities of the record are equal` |
| G45 | Prop. 2 proof, Locally | PROPS (Prop 2 local) | "coordinates near $\theta$ in which $\rho$ is a linear projection" hides that a chart on $\mathcal{C}$ is used, and that its injectivity carries the slice step. | `there are coordinates near $\theta$ in which $\rho$ is a linear projection` |
| G57 | §3.1 | Crec F2 | "to a finite set of coefficients" can be read as $\mathcal{C}$ being a finite set. The standing assumption now settles the meaning. | `to a finite set of coefficients` |
| G58 | Def. 4 against Def. 3 | Crec F3 | "Identified by reduced observables" restates Def. 3 with $A=\Theta$. That gives the definition two homes. | `It is \emph{identified by reduced observables} if` |
| G61 | labels | Crec F9, Ccut F11 | The labels eq:sort, eq:datametric and sec:content are never `\ref`'d. fig:bf no longer exists. Counted by grep today: `ref{eq:sort}` 0, `ref{eq:datametric}` 0, `ref{sec:content}` 0, `label{fig:bf}` 0. | `\label{eq:sort}` |
| G72 | §4 | Drec F4, Dcut F4 | Forward reference: eq:jointmetric is used before it is displayed. | `For the data metric \eqref{eq:jointmetric} and any $v$` |
| G78 | §5.1 / Example A | RV2 (Edit 3, "a referee may ask") | In Example A, $\epsilon=1/\gamma$ is itself a coordinate. $V$ must keep $\gamma$ bounded away from 0 and $\infty$, and $\epsilon=0$ is a limit, not a point of $\Theta$. | `with $\gamma$ free on each fibre and $\epsilon=0$ the limit $\gamma\to\infty$` |
| G95 | §5.2 eq:leakrate | Erec F4, P4 NR | The bound is stated for $g\notin\mathcal{A}_\rho$, but its content is $D_{\ker}g(\theta)$. A $g\notin\mathcal{A}_\rho$ with $D_{\ker}g=0$ gives a void bound. Not false. | `of a functional $g\notin\mathcal{A}_\rho$ has the information bound` |
| G96 | §5 Notes | Erec F5 | The Notes paragraph at the end of §5.2 also carries the credit for §5.1 (jirsa2020). | `Exact and approximate grades: one theory of reductions calls them a strong and a weak invariance \parencite{jirsa2020}.` |
| G100 | after Prop. 4 | P4 NR (display after the proof) | The display after the proof is partly redundant with the whole-record setting before Proposition 4. | `\text{whole record, units above: } A=I_{\mathcal{C}},\ C,L \text{ of \eqref{eq:blocks}};` |
| G115 | Limits item 2 grid | Frec F4, Fcut F3 | "met only if" is true but weaker than the "iff" that holds. | `\text{met only if }D_{\mathcal{C}}g\,A^{-1}C^{\top}n=0` |
| G118 | Limits item 1 | RV (cross-checks: "left alone") | "needs $\Theta_{\unc}(y)$ inside one neighbourhood of constant rank" is weaker than Proposition 4's "of the kind the constant rank theorem gives". RV judged it true as a necessary condition. | `\eqref{eq:forwardrho} needs $\Theta_{\unc}(y)$ inside one neighbourhood of constant rank.` |

## OBSOLETE (2)

| id | where | sources | gap | what is there now |
|---|---|---|---|---|
| G51 | §3 (sub:ex7) diameter chain | Crec G13, Ccut F10, S2 NR, P4-R2, RV (P4-R2 note), RV2 Edit 1 | The chain $\operatorname{diam}\le2\cond_g\unc$ "by eq:forwardg" over a fibre. | `By \eqref{eq:algebra} the diameter \eqref{eq:diam} of $g$ is zero over every fibre exactly when $g\in\mathcal{A}_\rho$.` The chain was cut (RV2 Edit 1, ACCEPT). The quote is the surviving sentence. |
| G73 | §4 | Dcut F2 | A cut clause ("the rank condition says this metric is non-degenerate in the direction of $g$") omitted $Dh$. | `the data metric has the null space of the stacked $D\rho_k$` The clause was not restored. The text that replaced it names only the stacked $D\rho_k$, which is correct. |

## CLOSED (72)

| id | where | sources | gap | fixing words |
|---|---|---|---|---|
| G04 | Opening Notes | Arec F6 | The Lehmann reading was carried over without reading Lehmann and Romano ch. 6 in that pass. | `Lehmann's theorem: \parencite[ch.~6]{lehmann2005}.` Closed by the records, not by a change of text. `notes/prior_art_targets.md` says "Lehmann & Romano ch. 6 (read, v3)", and `notes/LEAK_MAP_2026-11-23.md` says "Lehmann read". Arec F6 also has a remark marked ⟦HAND, unverified⟧: with the group of fibre-preserving bijections the theorem holds trivially. That remark still stands. |
| G06 | Opening ¶3 | Arec G5, Acut F3, P4-R1, RV (P4-R1 fix) | The condition-number sentence lacked its hypotheses, and "leak" was used before its definition. | `When the observables fix the reduced coefficients and the error of an approximate reduction does not imitate a change of them` Acut F3 also named constant rank. It is not needed: cases (i) and (ii) of Proposition 4 are pointwise. |
| G12 | Opening / Conclusion | Acut F1 | Risk: the condition-number result might be cut from both the Opening and the Conclusion. | `that number is finite when the claim does not vary along the directions the reduction forgets` Both copies remain (Conclusion: the grid after "$\cond_g$ is"). |
| G13 | §2.2 eq:sensitivity | Brec G1, S2-R1, RV (S2-R1 fix) | The start term of eq:sensitivity was not derived from eq:carried. | `take for $\hat x$ the solution of $\dot x=F_{\theta'}(x)$ from $x_\theta(0)$` |
| G14 | §2.2 noise | Brec G2, Bcut F4, S2-R2, S2-R3, RV (S2-R2, S2-R3 fixes) | eq:carried "path by path" with noise: the derivative was the noiseless one, and the claim was neither derived nor cited. | `\eqref{eq:carried} holds almost surely at each time, with $r_\theta$ what is left after the noise. Then $\Phi_\theta(t,s)$ is the derivative of the noisy solution on that path` Also present: "It holds when that solution is twice continuously differentiable in its start" and, in the Notes, "With the same noise, almost surely:". |
| G15 | §2.2 eq:pathdistance | Brec G3, Bcut F5, S2-R4 | eq:pathdistance omitted the relative entropy of the initial laws. | `the relative entropy, given $X(0)$, of the distribution of records` |
| G16 | §2 Notes, Dupuis locator | S2 NR, RV (not checked) | The Dupuis (A.8)–(A.9) locator was not checked against "given $X(0)$". | `\textcite[(A.8)--(A.9)]{dupuis2015}` The text is consistent with the source as recorded in `doc/LOG.md` (the Dupuis entry, read at the page from arXiv:1503.05136). There (A.8) is the conditional term "plus the relative entropy of the starting laws". That record is an LLM reading. It has not been independently checked, and the source is not in `notes/literature/`. |
| G17 | §2.3 whole-record display | Brec G4, S2-R5 | The whole-record display lacked "without noise" and the same start. | `without noise and with $\hat x(0)=x_\theta(0)$` |
| G18 | §2.3 noise clause | Brec G5, S2-R6, RV (P4-R8 fix) | The noise clause lacked the hypotheses of eq:pathdistance. | `for drift parameters and a stationary record of the whole state given $X(0)$` |
| G20 | §2.4 "the same across them" | Brec G6, Bcut F3, S2-R7 | The pointwise criterion was stated as constancy on $\Theta_0(y)$. | `A claim is the same across $\Theta_0(y)$ to first order exactly when $Dg$ vanishes on $\ker J$.` |
| G21 | §2.4 system in the class | Brec G7, S2-R8 | $\theta^*\in\Theta$ was presupposed. | `A model that reproduces the system's regularity, if there is one, lies in $\Theta_{\unc}(y)$ at that level, so the bound covers it; none is assumed to exist.` $\theta^*$ no longer appears; the existence is explicitly not assumed. |
| G22 | §2.4 diameter display | Brec G8, Bcut F2, S2-R9, S2-R10, RV (S2-R10 fix), P4 NR (§2.4 display) | "Every backward error" display: confidence level, order, neighbourhood, and the point at which $\cond_g$ is taken. | `For a scalar claim $g$, at the stated level of confidence and to first order in $\unc$,` Also: "by \eqref{eq:forwardrho}. It holds with the binding function smooth, $J$ of constant rank …, and $\cond_g$ its supremum there." |
| G23 | §2.4 scalar claim | S2 NR (vector-valued claim) | Extending to vector $g$ versus narrowing to scalar $g$ was left to the author. | `For a scalar claim $g$` Narrowed to a scalar claim. |
| G24 | Lemma 1 | Brec G9, S2-R11, S2-R12 | $g$ was not introduced, and the case $J=0$ was missing. | `Let $g$ be as in Definition~\ref{def:cond}` Also: "If $Dg$ vanishes on $\ker J$ and $J=0$, then $Dg=0$ and $\cond_g=0$." |
| G25 | Lemma 1 proof | Brec F1, Bcut F1 | $\sigma$ meant both the noise matrix and a singular value. | `$\eta$ the least nonzero singular value of $J$` |
| G26 | §2.2 before eq:sensitivity | Brec F2 | "to first order" was attached to an exact display. | `gives the integral below to first order in $\Delta\theta$` The qualifier now attaches to the derivation, not to the display. |
| G32 | Def. 2 | Brec F8, S2-R13 | No norm on the parameters was fixed. | `with those on $\Theta$ and $\Pi$ chosen and stated` |
| G33 | §2 Notes, Fillion entry | Brec F9, S2 NR | Editorial: the Fillion credit and the Figure 1 pointer moved to the Notes. | `\textcite{fillion2014,fillion2018} \CHECK{Fillion and Corless 2014, Fillion and Moir 2018: bodies unread} (Figure~\ref{fig:classical})` Figure 1 is still cited from §1 ("(Figure~\ref{fig:classical})"). Nothing is left to fix. |
| G35 | §2 Notes, Alekseev–Gröbner | S2 NR | The original Alekseev–Gröbner papers and Hairer–Nørsett–Wanner are unread. | `\CHECK{Alekseev--Gr\"obner formula: the original papers and Hairer, N{\o}rsett and Wanner, Thm I.14.5, unread}` Rule applied (see top): a `\CHECK` at the citation counts as the text disclosing the gap. The reading is still owed. |
| G36 | Prop. 1 | Crec G1, Crec F11, Ccut F1 | Nothing made the fibre non-trivial at $\theta$. | `let $\theta$ not be an isolated point of its fibre` |
| G37 | Prop. 1, Fisher clause | Crec G15, PROPS (Prop 1) | The Fisher clause needed regularity of $\Lambda$ (counterexample $\rho=\theta_1^3$, $\Lambda(c)=N(c^{1/3},1)$). | `For the third claim let $c\mapsto\sqrt{p_c}$, the root density of $\Lambda(c)$, be differentiable in $L^{2}$ at $\rho(\theta)$.` |
| G41 | Prop. 2 proof, Locally | Crec G3, Ccut F5(b,c) | The proof treated only the fibre through $\theta$, and its use of $\Lambda$ injective was unsaid. | `Each fibre meets $V$ in one slice, connected, with tangent space $\ker D\rho$` Also: "With $\Lambda$ injective, observational equivalence is $\rho(\theta')=\rho(\theta'')$". |
| G46 | §3 standing assumptions | Crec G4, Crec F2 (part), PROPS (regularity table) | No smoothness or openness was stated for $\Theta$, $\mathcal{C}$ and $\rho$; Lee Thm 4.12 is for smooth maps. | `\emph{Standing assumptions.} $\Theta$ and $\mathcal{C}$ are open sets of Euclidean spaces, and the reduction $\rho$ defined below is smooth.` §4: "\emph{Standing assumptions.} Each $\rho_k$ and $h$ is smooth." |
| G60 | §3 figure | Crec F6, Ccut F11 (part) | Figure 2 was referenced only from the Notes. | `pulled back to a union of whole fibres (Figure~\ref{fig:reduction})` |
| G62 | §3 Notes, Fillion 2021 | Crec F10, Ccut F12 | "the identified algebra" was used before Def. 4. | `A reading of the identified algebra \eqref{eq:algebra}` It now sits in the §3 Notes, after the definition. |
| G63 | Prop. 2 proof, Locally | PROPS (Prop 2 repair 2), Crec G4 | Lee Thm 4.12 is stated for smooth maps, but no smoothness was assumed. | `the reduction $\rho$ defined below is smooth` The citation's own reading is G64. |
| G65 | Prop. 3 | Drec G1, Dcut F1, Drec F5, PROPS (Prop 3) | Local injectivity of $\Lambda_k$ was missing ($f(c)=c+c^2\sin(1/c)$). | `let each $\Lambda_k$ be injective near $\rho_k(\theta)$` |
| G66 | Prop. 3 proof | Drec G2 | The remark "The only if needs constant rank of $R$ alone" was false for a neighbourhood in $\Theta$. | `\emph{From $\Theta_{\mathrm{adm}}$ to a neighbourhood.}` |
| G69 | Table 3, Prop. 3 row | Drec F1 | The Lean hypothesis hΛ was not stated. | `assuming every $\Lambda_k$ injective` |
| G74 | Prop. 3 proof and after | PROPS (Prop 3 gaps c, d, e; repair 5) | Quantifier order; the unstated converse; "nonsingular there" was ambiguous; $f(0)=0$ was missing. | `with $V$ shrunk into the neighbourhood of \eqref{eq:rank}` Also: "Conversely two points of one slice have equal $\rho_k$"; "nonsingular at $\rho_k(\theta)$"; "and $f(0)=0$". |
| G75 | Prop. 3 | PROPS (Prop 3 gap a) | The $I_{\mathcal{C},k}$ hypothesis was idle in the statement. | `Where each $I_{\mathcal{C},k}$ is nonsingular at $\rho_k(\theta)$, the data metric has the null space of the stacked $D\rho_k$.` Option B was taken: the metric claim now sits after the proof. |
| G76 | §5.1 cases display | Erec G1, P4-R3 | The line $\theta+tv$ can leave the fibre. | `For $v\in\ker D\rho$ with $\theta+tv$ in the fibre of $\theta$ whenever it lies in $V$` |
| G77 | §5.1 grades | RV (P4-R3 residual), RV2 Edit 3 fix, Erec F6 | The $O(\epsilon)$ had to be uniform on a bounded set, and the grade depends on that set. | `Fix a bounded neighbourhood $V$ of $\theta$ on which the leak and the $O(\epsilon)$ of \eqref{eq:flowobs} for $\varphi$ are uniform. The grade depends on $V$ as well as on $\unc$.` This also closes Erec F6 (the $O(\epsilon)$ of eq:flowobs for a general statistic): uniformity is now assumed for $\varphi$. |
| G80 | §5.2 eq:efficient | Erec G3, P4-R5 | "exactly" needed $I_{\mathcal{C}}$ and $L_\perp$ positive definite. | `With $I_{\mathcal{C}}$ and $L_\perp$ positive definite the kernel block of the inverse is exactly` |
| G81 | §5.2 eq:leakrate | Erec G4, P4-R6, P4 NR (range clause) | The singular case holds only as a quadratic form; Cramér–Rao needs unbiasedness. | `So an unbiased estimator $\hat g$ of a functional $g\notin\mathcal{A}_\rho$ has the information bound` Also: "\eqref{eq:efficient} holds as a quadratic form on that range". The range condition is now in the resolution sentence (G100). |
| G82 | §5.2 gather* | Erec G5 | $\unc=T^{-1/2}$ needed the tolerance at one standard deviation. | `let $\unc$ be one standard deviation, $k=1$` |
| G83 | §5.2 gather* | Erec G6 | The gather* needed $D_{\ker}g\neq0$ and $L_\perp$ positive definite. | `for a scalar $g$ with $D_{\ker}g\neq0$, and $I_{\mathcal{C}}$ and $L_\perp$ positive definite` |
| G84 | §5.2 whole-record setting | Erec G7, P4-R8, RV (P4-R8 fix), RV2 Edit 2 and fixes (a), (b) | $J^\top J=I_1$ needed the whole-record setting. The bracket of eq:blocks had to be tied to $I_1$, and the limit had to be finite. | `at its sampling, where the limit is finite. To leading order in $\epsilon$ it is the bracket of \eqref{eq:blocks}.` |
| G85 | §5.2 | RV2 (optional: drop "given $X(0)$") | "given $X(0)$" was idle at the end of the $I_1$ sentence. | `With the whole state recorded, drift parameters and a stationary record, \eqref{eq:pathdistance} gives $I_1$ in closed form.` |
| G86 | Prop. 4 coordinates | Erec G8, P4-R9 | The $(c,k)$ coordinates need $D\rho$ onto. | `Let $D\rho$ be onto near $\theta$.` |
| G87 | Prop. 4 bound | Erec G9, P4-R11 | Lee Thm 4.12 needs a smooth binding function. | `Let the binding function be smooth, $J$ have constant rank` |
| G88 | Prop. 4 bound | Erec G10, P4-R12 | "its largest value" need not exist. | `with $\cond_g$ its supremum on that neighbourhood` |
| G89 | Prop. 4(ii) | Erec G11, P4-R10, Frec F5 | "which is $c_g$" needed the whole-record setting, and the two $L_\perp$ had to agree. | `which is $c_g$ of \eqref{eq:leakrate} when $J^{\top}J=I_1$` |
| G91 | §5.2 scores | Erec F1, Ecut F1, Ecut F2, P4-R4, RV (P4-R4 fix) | $s$ was undefined, $\ell$ was used against $\ell_v$, and $I_{\mathcal{C}}$ was taken per record versus per length. | `Write $\ell$ for the vector of the $\ell_v$ over a basis of $\ker D\rho$.` Also: "the reduced score $s$ … with covariance $I_{\mathcal{C}}$, the information of \eqref{eq:fisher} for that length". |
| G92 | §5.2 | Erec F1, Ecut F6, P4-R7 | "the data metric" was stretched to $\epsilon>0$. | `a stiff block, a leak block of order $\epsilon^{2}$ and a cross block of order $\epsilon$.` "data metric" no longer appears in §5. |
| G93 | Prop. 4 proof (ii) | Erec F2, Ecut F4, P4-R13 | That $L$ is invertible was unsaid. | `$L=L_\perp+CA^{-1}C^{\top}$ is positive definite, so invertible.` |
| G94 | Prop. 4 proof, bound | Erec F3, Ecut F5, P4-R14 | The mean-value step was unwritten. | `so a path in it joins the two values with length at most $2\unc$ to first order in $\unc$` |
| G97 | §5.1 display | Ecut F3, GR (§2, "not in scope but noted") | An $O(\epsilon)$ forward error can still grade "none". | `(approximate while at most }\unc\text{)` |
| G98 | §5.1 | GR R1 | The grade reads $L$, while resolution needs $L_\perp$; the threshold was wrong in the mixed case. | `The grade reads the leak within one fibre, $L$ of \eqref{eq:blocksJ} to first order` |
| G99 | §5.2 | GR R2 | "Where the leak reaches $g$ the record resolves it" was false (counterexample $\theta_1+\epsilon\theta_2$). | `Where $D_{\ker}g$ lies in the range of $L_\perp$ the record resolves $g$ once $\epsilon\sqrt{T}$ is large.` |
| G101 | Conclusion S1 | Frec G1, Fcut F6, P4-R16 | $\Lambda$ injective was missing. | `Statistics of a reduced model with $\Lambda$ injective identify` |
| G102 | Conclusion S2 | Frec G2, P4-R16 | "locally, under constant rank" was missing. | `enlarge it, locally and under constant rank, by \eqref{eq:rank}` |
| G103 | Conclusion bound | Frec G3, P4-R17, RV (P4-R17 fix 1), S2 NR | The bound lacked the hypotheses of Proposition 4. | `Where $\Theta_{\unc}(y)$ lies in one neighbourhood of the kind the constant rank theorem gives, a fit within $\unc$ bounds the backward error of a scalar claim $g$` |
| G104 | Conclusion grid | Frec G4, Fcut F5, P4-R17, RV (P4-R17 fix 2) | The rows split on $g\in\mathcal{A}_\rho$, and $L_\perp$ positive definite was missing. | `Where $D\rho$ is onto, every differentiable $g\in\mathcal{A}_\rho$ has $D_{\ker}g=0$.` Rows are now "$D_{\ker}g=0$" and "$D_{\ker}g\neq0$"; also "with $A$ positive definite and $L_\perp$ positive definite where $\epsilon>0$". |
| G106 | Limits item 1 | Frec G6, P4-R15 | "without a jump" was argued only in a linear model with a bounded fibre. | `in a linear model with a bounded fibre, at fixed $\unc$ the backward error passes from one to the other without a jump` RV did not recompute P4-R15. It relied on the paper's linear toy. |
| G109 | Limits item 3 | Frec G8 | The FIC bias identity outside the $n^{-1/2}$ frame is unproved. | `\CHECK{focused information criterion: an inference from the 2026 review; the 2003 paper unread}` Surfaced in the text by the caveat and the `\CHECK`. |
| G117 | Limits ¶1 | Fcut F1 | "the kernel fails with it" did not say which statement fails. | `\eqref{eq:kernel} fails with it` Rendered as eq:kernel. The author's confirmation of that reading is listed under Exclusions. |
| G119 | Appendix | AH R1, AV R1 | C under a push: "μ′ and σ_z as well" was false | `With $\mu$ known the scaling is fixed.` |
| G120 | Appendix | AH R2, AV R2 | C: Λ not injective on the common-root set | `Where the numerator and the denominator of \eqref{eq:sxx} share a root, as at $\mu=0$` |
| G121 | Appendix | AH R3, AV R3-fix | C: domain | `$\alpha\delta-\mu\mu'>0$, $\sigma_x>0$ and $\sigma_z>0$` |
| G122 | Appendix | AH R4 | C: the frequency cutoff named | `The Whittle information of \eqref{eq:sxx} on $\|\omega\|\le50$` |
| G123 | Appendix | AH R5, AV R5 | A: L_⊥ singular along the rescaling | `so $L_\perp$ vanishes along it and only $\gamma$ is left (Limits)` |
| G124 | Appendix | AH R6, AV R6 | A: domain | `$ab>0$ and $\gamma>0$` |
| G125 | Appendix | AH R6b | A: the empty clause "away from ab = 0" removed | `so $\operatorname{sgn}\varepsilon_0$, $ab$ and $x_*^2=\varepsilon_0/ab$ are identified` |
| G126 | Appendix | AH R7, AV R7-fix | A: the ε qualifier | `$\gamma$, $a$ and $b$ are not at $\epsilon=0$; in a stationary record $a$ and $b$ are not at any $\epsilon$.` |
| G127 | Appendix | AH R9, AV R9 | B: domain and record | `at a known inverse temperature $\beta_{\mathrm{th}}$, with $b>0$ and $k>0$, and record $m$ drawn independently at equilibrium` |
| G128 | Appendix | AH R10, AV R10 | B: temperatures | `Two temperatures identify $a_0$ and $T_c$ where $a_0\neq0$` |
| G129 | Appendix | AH R11, AV R11 | S: the norms | `With the twenty recorded states stacked into one vector and Euclidean norms` |
| G130 | Appendix | AH R11b | S: checks table, stacked | `over 20 steps, stacked` |
| G131 | Appendix | AH R12 | S: logistic and eq:carried | `for a continuously differentiable curve through the record and numerically for the polygon` |
| G132 | Appendix | AH R13 | Checks table: χ rename | `$g\circ\chi$ is constant on the piece iff $Dg\circ D\chi=0$ on it` |
| G135 | Appendix A grid, sub:ex7 | RV2 (side finding) | "Changing $\gamma$ leaves the long-run distribution of $x$ unchanged" overstated it: the change is $O(1/\gamma)$. | `unchanged to leading order in $1/\gamma$` |

## Exclusions (16, outside the counts)

- **Arec F4.** The input did not match the last pass's cut record. This is about the records, not core.tex.
- **Crec F1.** Same kind: input against the cuts record.
- **Acut F5.** The Opening ¶4 "virtue" sentence was cut, a judgement call. A cut sentence is not a gap.
- **S2 NR (docstring).** The docstring of `notes/check_residual_with_noise.py` says "stationary start". This is a script, not the paper.
- **AH (checks table, Prop 2 global).** Lean not recompiled. The statement-audit card is owed (`notes/LEAN_CARDS_props1-3_2026-12-01.md`). This is process.
- **AH UNCHECKABLE rows.** Not rerun: γ·TV ≈ 0.45, the eq:leakynoise density, Conjecture 1, the Lean receipts. Also the A §5.2 I_1 row, where the text already says "This counts the drift". These are checks owed, not text defects.
- **AH "Hypotheses no example applies".** Hudde Thm 1.1, the constant-rank neighbourhood of eq:forwardrho, the unbiased estimator, [Dρ;Dg] for unnamed functionals. Coverage notes, not text defects.
- **AH R4b, R8.** Withdrawn by the drafter.
- **AV (R4 evidence).** "The sampled check exists only in tmp" is out of date. This is about the notes.
- **RV (not checked).** P4-R15 not recomputed; P4-R16's counterexample checked by hand only. These are verification debts (see G106, G101). Lee Thm 4.12 is G64. The Dupuis locator is G16.
- **RV (draw counts).** Sample sizes of the verifier's own checks.
- **RV2 Edit 1 note.** "Prop. 1's last clause is no longer cited by name … not a defect."
- **GR optional sentence.** The example sentence "With ρ=θ₁ and φ∘Ψ=θ₁+εθ₂, θ₂ is never resolved" was optional and is not a gap.
- **P4 NR ("Opening Gaps…; C Flagged… do not concern Prop 4").** Routing lines only. Each item is entered from its own record.
- **AV (R6, R7, R9 evidence).** Verification debts: the stationary law at $ab>0$ with noise is ⟦HAND, unverified⟧; global identification of $\gamma$ at $\epsilon>0$ was not checked; the drafter's Langevin finding for B was not rechecked.
- **Fcut F1 (author confirmation).** The author should confirm that "eq:kernel fails with it" is the intended reading. This is a question for the user; the text is closed (G117).
