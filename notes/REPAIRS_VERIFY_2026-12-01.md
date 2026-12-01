reviewed: false

# Hostile check of the 30 drafted repairs (2026-12-01)

Repairs checked: `notes/S2_REPAIRS_2026-12-01.md` (S2-R1 to R13) and `notes/PROP4_CONCLUSION_REPAIRS_2026-12-01.md` (P4-R1 to R17), as applied in `~/.claude/jobs/898b1db8/tmp/core_both_repairs.tex`.
No .tex file in the project was edited.

**Scripts.** Mine, written fresh, in `~/.claude/jobs/898b1db8/tmp/verify_repairs/`. The drafters' scripts were not used. Each was run under `perl -e 'alarm shift; exec @ARGV' 120`.
- `kap.py`: $\kappa_g$ from its definition (eq:condg). SLSQP maximises $|Dg\,v|$ subject to $\|Jv\|\le1$ and $\|v\|\le R$. No closed form is used. A value that grows with $R$ is read as $\infty$.
- `v1_pathwise.py`, `v2_initial_law.py`, `v3_7.py`, `v7_grid.py`, `v_extra.py`.
- `fixes.py`: applies the fixes below to a copy, `build/core_fixed.tex`.

**Hand work.** My hand arguments are marked ⟦HAND⟧. Nobody else has checked them.

**Compile.**
- `core_both_repairs.tex`, with `refs.bib` and `fig_leak.pdf`: xelatex, biber, then xelatex twice. 22 pages, no `!` errors, no undefined references or citations.
- The copy with all fixes below applied (`build/core_fixed.tex`) gives the same result.

**Grades.** 22 ACCEPT, 8 ACCEPT WITH FIX, 0 REJECT.

## The seven "false as worded" claims, rebuilt independently

| claim | my counterexample | result |
|---|---|---|
| §2 path-wise formula with noise (S2-R2) | $F=\sin2x-0.5x$, $\sigma=0.7$, $T=1.5$, Euler–Maruyama with 30 steps. $U$ is a central finite difference of the flow, not the variational equation. | **Noisy-flow $U$:** the error halves as the grid doubles (3.6e-5, 2.0e-5, 1.0e-5 for seed 11). **Noiseless $U$:** the error stays near 5.4e-3, about 23% of $Y_T-X_T=2.38\times10^{-2}$. Seeds 12 and 13 agree. The defect is real if $U$ is read as the noiseless derivative, which is what §2 defines. |
| initial-law term in eq:pathdistance (S2-R4) | Stationary OU with $\sigma=0.8$, $\theta=1$, $\theta'=1.5$. The KL of the full Gaussian vector of samples comes from dense covariances (log-determinant and trace), with no chain rule and no Girsanov. | Full KL minus the display is $0.04727$ at $T=1$, 2 and 4. This equals $\mathrm{KL}(\pi_\theta\Vert \pi_{\theta'})=0.04727$. The defect is real. |
| "exactly when $Dg$ vanishes on $\ker J$" (S2-R7) | Binding function $\theta_1$, $g=\theta_1+\theta_2^2$ at 0. | $Dg(0)e_2=0$, yet $g(0,s)-g(0,0)=s^2\neq0$. Real on the reading "constant on $\Theta_0$". |
| "Every backward error" display (S2-R9/R10) | (a) Binding function $\theta_1$ on $(-2,2)^2$, $g=\sin^2\theta_2$, $\hat\theta=0$, $\tol=0.01$. (b) Binding function $\cos\theta$ on $(0.3,3)\cup(3.3,6)$, $g=\theta$, $\varphi(y)=0$. | (a) $\kappa_g(0)=0$ for every $R$, but the diameter over $\Theta_{\tol}$ is $1.000$. (b) The rank is constant (1). The diameter is $3.16$, against $2\sup\kappa_g\tol=0.14$. On the connected piece the diameter is $0.01999\le0.02000$. Confidence: $P(\theta^*\in\Theta_{\tol})=0.9508$ at $1.96/\sqrt n$. Real. |
| §5.1 cases display (P4-R3) | $\rho=\theta_1+\theta_2^2$, $\varphi'=\mathrm{id}$, $\epsilon=0$, $v=e_2\in\ker D\rho(0)$. | $\lvert\Delta\varphi\rvert=t^2$ along the line, which is unbounded, so the grade is "none", not "exact". In Example A, $ab$ along the line is $ab(1-t^2)$. Real. |
| "largest value" in Prop 4 (P4-R12) | Binding function $\theta$ on $(-1,1)$, $g=\theta^3/3$, so $\kappa_g=\theta^2$. | The supremum 1 is attained nowhere. With the supremum the bound holds: diameter $0.01941\le0.02$ on $\Theta_{\tol}=[0.975,0.995]$. For $g=x^2\sin(1/x^2)$, $\lvert g'\rvert$ is unbounded (17, 35, 190, 493 at points tending to 0). Real. |
| Conclusion grid (P4-R17) | $\rho=\theta_1$. At $\epsilon>0$ the observables are $(\theta_1+\epsilon\theta_2,\,2\epsilon\theta_2)$, so $A=1$, $C=1$, $L=5$ and $L_\perp=4$. | $g=\theta_1+\theta_2^2\notin\mathcal A_\rho$ at 0 has $\kappa_g=1$ at $\epsilon=0$, where the old grid says $\infty$. Real. The repaired grid holds in every cell: $\theta_1$ gives 1, then $1.118\ge1$; $\theta_2$ gives $\infty$, then 5 and 50, with $\epsilon\kappa_g\to0.5=c_g$. |

## Grades, one row per repair

### §2 (S2_REPAIRS)

| id | grade | evidence and reason |
|---|---|---|
| S2-R1 start term | **ACCEPT WITH FIX** | The gap is real: eq:carried gives only the integral term. The repaired derivation is right ⟦HAND⟧. But "$\hat x=x_{\theta'}$ from the start $x_\theta(0)$" redefines $x_{\theta'}$, which is the model $\theta'$'s own solution from its own start, since the start is a parameter. **Old:** `take $\hat x=x_{\theta'}$ from the start $x_\theta(0)$` → **New:** `take for $\hat x$ the solution of $\dot x=F_{\theta'}(x)$ from $x_\theta(0)$` |
| S2-R2 path-wise with noise (body) | **ACCEPT WITH FIX** | The defect is real (table above). The new $U$ (derivative of the noisy flow, from $(s,\hat x(s))$) and the sign match Hudde (8) with $f=\mathrm{id}$ and $B=\sigma$. I read p.2 myself and the transcription is accurate. But "That solution **must** be $C^2$…, with bounded moments" turns Hudde's sufficient conditions into necessary ones. Hudde p.3 (i) itself says the classical formula needs only $C^{0,1}$. ⟦HAND⟧ With additive noise, $Z=X-\sigma W$ solves an ODE on each path, so the identity holds path by path for $F\in C^1$. My `v1` computes exactly this. **Old:** `That solution must be twice continuously differentiable in its start, with bounded moments.` → **New:** `It holds when that solution is twice continuously differentiable in its start, with bounded moments.` |
| S2-R3 Notes, Hudde Thm 1.1 | **ACCEPT WITH FIX** | The citation is accurate: Thm 1.1 is on p.2, and $\sigma-B=0$ kills the Skorohod term and the second-order term. Two problems. "path by path" contradicts the body's "almost surely at each time" (the theorem is P-a.s. at fixed $T$). And "its moment bounds (5)–(6)" omits the $p$-th moment integrability of $A,Y,B$. **Old:** `With the same noise, path by path:` → **New:** `With the same noise, almost surely:`. **Old:** `and its moment bounds (5)--(6) for some $p>4$` → **New:** `and moment bounds, its (5)--(6) among them, for some $p>4$` |
| S2-R4 given $X(0)$ | ACCEPT | Rebuilt (table above). The conditional KL equals the display. Knock-on: P4-R8 must say the same (see there). |
| S2-R5 whole-record, no noise and same start | ACCEPT | Without noise $\Delta\varphi=x_\theta-\hat x=-\int U r$ needs $\hat x(0)=x_\theta(0)$ ⟦HAND⟧. |
| S2-R6 noise clause | ACCEPT | It is consistent with S2-R4. |
| S2-R7 "to first order" | ACCEPT | Rebuilt (table above). The repaired statement is trivially true pointwise. |
| S2-R8 system in the class | ACCEPT | $\theta^*$ is otherwise undefined. It contradicts nothing: the Limits item "Which model is fitted" concerns the fitted model, not the system. |
| S2-R9 lead-in | ACCEPT | "scalar", the confidence level and first order are all needed (table above). |
| S2-R10 second step via eq:forwardrho | **ACCEPT WITH FIX** | The counterexamples are rebuilt. But the hypothesis list reintroduces "its largest value there", which P4-R12 replaces as ill-defined. It also omits the smoothness that P4-R11 adds. **Old:** `and $\cond_g$ its largest value there.` → **New:** `and $\cond_g$ its supremum there.`. **Old:** `That needs $J$ of constant rank` → **New:** `It holds with the binding function smooth, $J$ of constant rank`. "That needs" had the same slide from sufficient to necessary as S2-R2: constant rank is not necessary. Smoothness is the hypothesis of the cited Lee Thm 4.12 (P4-R11); a $C^1$ version would also serve |
| S2-R11 $g$ in Lemma 1 | ACCEPT | It adds no hypothesis. |
| S2-R12 $J=0$, $\sigma\to\eta$ | ACCEPT | At $J=0$, $\ker J$ is everything, so $Dg=0$ and $\kappa_g=0$. $\eta$ is used nowhere else (2 lines, both in this proof). |
| S2-R13 norms on $\Theta,\Pi$ | ACCEPT | $\kappa$ depends on the norm on $\Pi$, and the proof's $v_\perp$, $\Vert Dg\Vert $ and $\eta$ need one on $\Theta$. |

### §3.7, §5, Limits, Conclusion (PROP4_CONCLUSION_REPAIRS)

| id | grade | evidence and reason |
|---|---|---|
| P4-R1 Opening | **ACCEPT WITH FIX** | Matches Prop 4. $A$ positive definite is "fix the reduced coefficients". "No leak imitates" allows a singular $L_\perp$ only along $C^\top n=0$, where $w\,n=0$ for $D_{\ker}g=0$ ⟦HAND⟧. But "leak" is first defined in §3.1, so the Opening would use it before its definition. **Old:** `and no leak imitates a change of them` → **New:** `and the error of an approximate reduction does not imitate a change of them` |
| P4-R2 §3.7 chain | ACCEPT | The old chain is false (case (a) above: $\kappa_g(0)=0$, diameter 1). **Note:** under Prop 4's hypotheses at $\epsilon=0$ the fibre lies in a constant-rank cube, so $g$ is constant on it, and the chain then reads $0\le\cdot\le\cdot$. It is true but carries no information on the fibre. The author may prefer to cut the second step. |
| P4-R3 §5.1 cases | ACCEPT | Rebuilt (table above). The new condition ("$\theta+tv$ in the fibre for every $t$") is sufficient. It restricts the display to straight fibres. This agrees with the Appendix grid row "Lines and fibres". **Residual, also in the original:** the $\epsilon>0$ row is $O(\epsilon)$ only if the $O(\epsilon)$ of eq:factor is uniform along the fibre. In my toy, observables $(\theta_1+\epsilon\theta_2,\,2\epsilon\theta_2)$ with $v=e_2$, the line stays in the fibre, yet $\sup_t\lVert\Delta\varphi\rVert=\sup_t\sqrt5\,\epsilon\lvert t\rvert=\infty$ on an unbounded fibre ⟦HAND⟧. That is a choice for the author: "uniformly" in eq:factor, or a bounded $t$. |
| P4-R4 $s$ and $\ell$ | **ACCEPT WITH FIX** | The definitions of $s$ and $\ell$ are coherent with eq:blocks, and $D\rho$ onto is needed for $c=\rho$ as coordinates. But $I_{\mathcal C}$ is per unit length in eq:blocks and per record in eq:fisher, so "as in \eqref{eq:fisher}" conflates the two. **Old:** `with covariance $I_{\mathcal{C}}$ as in \eqref{eq:fisher}` → **New:** `with covariance $I_{\mathcal{C}}$, the information of \eqref{eq:fisher} for that length` |
| P4-R5 "exactly" | ACCEPT | Schur complement. $L_\perp$ is positive semidefinite, so positive definite is the same as invertible. |
| P4-R6 singular $L_\perp$, unbiased | ACCEPT | My own case: $\dim c=1$, $\dim k=3$, $L_\perp$ of rank 2. As matrices the pseudo-inverse block differs from $L_\perp^+/(T\epsilon^2)$ (max gap 0.018). As quadratic forms on the range they agree to $10^{-14}$ (3 random $d$). Cramér–Rao needs unbiasedness. |
| P4-R7 cut "data metric" | ACCEPT | eq:datametric is the $\epsilon=0$ object. |
| P4-R8 whole-record setting | **ACCEPT WITH FIX** | The hypotheses are needed. Without $D_{\ker}g\neq0$ the last line fails, since $c_g=0$ while $\kappa_g$ is finite. But "as eq:pathdistance gives for a stationary record" now contradicts S2-R4: after S2-R4, eq:pathdistance gives $I_T=TI_1$ only given $X(0)$. OU check: $I_T$ given $X(0)$ is 0.5, 5 and 50 at $T=1$, 10 and 100; unconditionally it is 1.0, 5.5 and 50.5. "Drift parameters" is also missing. **Old:** `as \eqref{eq:pathdistance} gives for a stationary record of the whole state,` → **New:** `as \eqref{eq:pathdistance} gives for drift parameters and a stationary record of the whole state given $X(0)$,`. **Note (honest distance):** a reduction records part of the state (A, C). The setting is assumed here, not shown to hold in any example. |
| P4-R9 $D\rho$ onto | ACCEPT | Necessary for $c=\rho$ to be a coordinate block. The submersion theorem makes it sufficient. |
| P4-R10 "when $J^\top J=I_T/T$" | ACCEPT | Then $A=I_{\mathcal C}$ and the $C,L$ of eq:blocks, so the two $L_\perp$ coincide. Grid check: $\epsilon\kappa_g\to0.5=L_\perp^{-1/2}$. |
| P4-R11 smooth binding function | ACCEPT | This is the hypothesis of Lee Thm 4.12 as cited. |
| P4-R12 supremum | ACCEPT | Rebuilt (table above). |
| P4-R13 $L$ invertible | ACCEPT | $L=L_\perp+CA^{-1}C^\top\succeq L_\perp\succ0$. The dimensions check. |
| P4-R14 mean-value step | ACCEPT | ⟦HAND⟧ The image of a cube under projection then embedding contains a path of length $\Vert a-b\Vert (1+o(1))$. Along it $\lvert\Delta g\rvert\le\sup\Vert Dh\text{ on }T\Vert\cdot$length, and $\Vert Dh\text{ on }T\Vert=\kappa_g$ because $\operatorname{range}J$ is the tangent space. Check: binding function $(\cos\theta_1,\sin\theta_1)$, $g=\theta_1$. The ratio of diameter to $2\kappa_g\tol$ is 1.0017, 1.0001 and 1.000004 at $\tol=0.2$, 0.05 and 0.01: above 1 only at second order, as "to first order" allows. |
| P4-R15 linear, bounded fibre | ACCEPT | It narrows the claim to what the paper's own check covers. |
| P4-R16 Conclusion S1–S2 | ACCEPT | The counterexample $\Lambda(c)=N(c^2,1)$ is valid by hand. "Locally, under constant rank" matches Prop 3. ("enlarge it": the referent is $\mathcal A_\rho$; this is clear enough.) |
| P4-R17 Conclusion grid | **ACCEPT WITH FIX** | The grid is rebuilt (table above) and is right. Two new sentences are too strong. (1) "one neighbourhood of constant rank" is weaker than Prop 4's "of the kind the constant rank theorem gives". Case (b) above has rank 1 throughout, yet the diameter is 3.16 against a bound of 0.14. (2) "Every differentiable $g\in\mathcal A_\rho$ has $D_{\ker}g=0$" fails where $D\rho$ is not onto. Take $\rho=\theta_1^3$ and $g=\theta_1=\rho^{1/3}\in\mathcal A_\rho$: at 0, $\ker D\rho=\mathbb R^2$ and $Dg\,e_1=1$. With $\varphi'=\mathrm{id}$, $\kappa_g(0)=\infty$ (10 and 100 at $R=10$ and 100). **Old:** `Where $\Theta_{\tol}(y)$ lies in one neighbourhood of constant rank, a fit` → **New:** `Where $\Theta_{\tol}(y)$ lies in one neighbourhood of the kind the constant rank theorem gives, a fit`. **Old:** `Every differentiable $g\in\mathcal{A}_\rho$ has $D_{\ker}g=0$.` → **New:** `Where $D\rho$ is onto, every differentiable $g\in\mathcal{A}_\rho$ has $D_{\ker}g=0$.` |

Each old string above occurs exactly once in `core_both_repairs.tex` (`fixes.py` asserts this). The fixed copy compiles clean.

## Scope and unverified items

- **What `v1` tests.** It is a path-wise ODE check on a Brownian path that is piecewise linear between fine nodes (3 seeds, one path each, 3 grids). It separates the noisy-flow $U$ from the noiseless one. It does not test Hudde Thm 1.1 itself; the theorem is the source.
- **Draw counts.**
  - The confidence figure 0.9508 comes from 400000 draws.
  - The P4-R6 range check uses 3 random $d$ on one random block set.
  - Everything else is deterministic or uses a grid.
- **Not checked by me.**
  - The Dupuis (A.8)–(A.9) locator against "given $X(0)$": the source is not on the shelf.
  - Lee Thm 4.12: not read.
  - P4-R15: not recomputed; I relied on the paper's linear toy and the drafter's table.
  - P4-R16's counterexample: checked by hand only.
- **Author decisions, though graded ACCEPT.**
  - P4-R2: under Prop 4's hypotheses the left side of the §3.7 chain is identically 0. Keep the step or cut it.
  - P4-R8: the whole-record setting of the whole state is assumed, not shown to hold in any reduction example (A and C record part of the state).
  - P4-R3: the uniformity residual above.

## Cross-checks

- **Opening, Limits and Conclusion against Prop 4 as repaired.** The Opening (P4-R1) and the grid (P4-R17) agree with (i) and (ii). After the P4-R17 fix, the Conclusion's bound carries Prop 4's neighbourhood.
- **Not a repair, same defect as P4-R17(1).** Limits item 1 still says "inside one neighbourhood of constant rank". It is true there as a necessary condition ("needs"), so it is left alone.
- **Appendix A, fig:leak, tab:checks.** Read against the repairs. The scores $x$ and $-x^3$ are drift derivatives per unit time, which fits P4-R4. The tab:checks row "residual with noise" (1.18 against 1.125) estimates the conditional quantity, which fits S2-R4. No "path by path" or "data metric" use remains that a repair contradicts.
- **Order of definitions.** "leak" in the Opening (P4-R1) is handled by the fix above. $s$ and $\ell$ are now defined at first use. $\theta^*$ is defined before its display. $\eta$ is new and local to one proof. No term is used before its new definition.
- **References.** All new \eqref and \ref targets exist. S2-R10 and P4-R2 refer forward to eq:forwardrho; that compiles and reads correctly.
- **Voice.** No severe violation. P4-R8 and P4-R17 are long, but each sentence has one job.
