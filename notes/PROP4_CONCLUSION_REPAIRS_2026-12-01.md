reviewed: false

# Proposition 4, §5, Limits and Conclusion: repairs (2026-12-01)

Drafted repairs for `paper/core.tex`. The paper is not edited. Sources of the gaps: `notes/prose_pass_2026-11-30/pass2/E_s5.record.md`
(Gaps 1–12, Flagged), `pass2/F_limits_concl.record.md` (G1–G8), `pass2/A_opening_s1.record.md` (Gap 5),
`C_s3.cuts.md` and `E_s5.cuts.md` (Flagged). Every old string was copied from core.tex as it stands today, not from the records.
The records quote a pass-2 output that was not applied. For example, core.tex still has "Then, for a scalar $g$,".

**How the pairs were checked.**
- `/tmp/p4_repairs/pairs.py` holds the 17 pairs. `/tmp/p4_repairs/check_pairs.py` checks that each old string occurs exactly once in core.tex and that the spans are disjoint. It then applies all 17 to a copy, `/tmp/p4_repairs/core_patched.tex`.
- That copy compiles with XeLaTeX with no errors (one run; bibliography not rebuilt).
- The pair blocks below were generated from `pairs.py`. They were then re-extracted from this file and checked again: count 1 each, disjoint.

**How the mathematics was checked.**
- `/tmp/p4_repairs/checks.py` holds the numerical checks; its output is in `/tmp/p4_repairs/out.txt`. Each run was wrapped in `perl -e 'alarm shift; exec @ARGV' 120`.
- Unless stated otherwise, $\kappa_g$ is computed from its definition (eq:condg): maximise $|Dg\,v|$ subject to $\|Jv\|\le1$, with a push along $\ker J$ of size up to $R$. The closed form is not used for this.
- A value that grows with $R$ ($R=10,10^2,10^3,10^4$) is infinite.
- Hand arguments are mine. They are marked ⟦HAND⟧ and have not been checked by Lean or by an independent hand.

Types used: **false** (fails under the paper's own stated setting), **missing hypothesis**, **order** (a setting used before it is stated), **missing definition**, **missing step** (in a proof).

## Summary

| id | where | gap | type |
|---|---|---|---|
| R1 | Opening ¶3 | Prop 4's result stated without its hypotheses | missing hypothesis |
| R2 | §3.7 diameter chain | cites the pointwise Lemma bound over a set that runs the length of a fibre | missing hypothesis (outside §5; leans on Prop 4) |
| R3 | §5.1 cases display | the line $\theta+tv$ leaves the fibre | **false** |
| R4 | §5.2 opening | $s$ and $\ell$ not defined; the coordinates need $D\rho$ onto | missing definition, missing hypothesis |
| R5 | eq:efficient | "exactly" needs $I_{\mathcal C}$ and $L_\perp$ positive definite | missing hypothesis |
| R6 | after eq:efficient | singular case holds only as a form; the bound is for unbiased estimators | missing hypothesis |
| R7 | §5.2 ¶2 | "the data metric" used at $\epsilon>0$ | term stretched |
| R8 | gather* before Prop 4 | whole-record setting, tolerance level, $D_{\ker}g\neq0$, $L_\perp$ positive definite | missing hypotheses |
| R9 | Prop 4 statement | $(c,k)$ coordinates need $D\rho$ onto | missing hypothesis |
| R10 | Prop 4(ii) last clause | "which is $c_g$" needs the whole-record setting given after the proof | order |
| R11 | Prop 4, the bound | constant rank theorem cited for smooth maps | missing hypothesis |
| R12 | Prop 4, the bound | "its largest value" need not exist | **false** (ill-defined) |
| R13 | proof of (ii) | $L$ invertible not said | missing step |
| R14 | proof, the bound | mean-value step unwritten | missing step |
| R15 | Limits item 1 | "without a jump" argued only in a linear model with a bounded fibre | missing hypothesis |
| R16 | Conclusion S1–S2 | $\Lambda$ injective; "locally, under constant rank" | missing hypothesis |
| R17 | Conclusion grid | rows split on $g\in\mathcal A_\rho$, Prop 4 splits on $D_{\ker}g$ at $\theta$; bound and pointwise value conflated | **false** |

---

## R1. Opening: the condition number of a claim

- **Gap** (A Gap 5). "finite when the claim does not vary along the directions the reduction forgets" uses two hypotheses of Prop 4. One is $A$ positive definite: the observables fix the reduced coefficients. The other is $L_\perp$ positive definite in (ii). With $L_\perp$ singular, Limits item 2 covers it.
- **Type.** Missing hypothesis. The sentence cites Prop 4, which carries both hypotheses.
- **Counterexamples** (the sentence without the hypotheses).
  - *Observables do not fix $c$.* Take $\rho=(\theta_1,\theta_2)$ on $\mathbb R^3$, the observable $\theta_1$ and $g=\theta_2$. Then $g$ is constant on the fibres, but $\kappa_g$ is 10, 100, 1000, 10000 for $R=10,\dots,10^4$: infinite.
  - *Leak imitates a change of $c$.* Take one observable $\theta_1+\epsilon\theta_2$, so $A=C=L=1$ and $L_\perp=0$. At $\epsilon=0.1$ the claim $g=\theta_1\in\mathcal A_\rho$ has $\kappa_g$ = 2, 10.9, 100.5, 996: infinite.
  - *With both hypotheses* ($A=1$, $L_\perp=1$, $\epsilon=0.1$): $\kappa_g=1.414$.
- **Hand.** ⟦HAND⟧ The phrase "no leak imitates a change of them" is Limits item 2's case $C^\top n\neq0$ for $n\in\ker L_\perp$. Excluding it leaves $L_\perp$ positive definite, or singular only along directions with $C^\top n=0$. On those directions $w\,n=-\epsilon D_{\mathcal C}g\,A^{-1}C^\top n=0$ for every $g\in\mathcal A_\rho$, so $\kappa_g$ stays finite.

**R1: old** (occurs once in core.tex)

````latex
and it has a condition number of its own: finite when the claim does not vary along the directions the reduction forgets, infinite or large when it does (Proposition~\ref{prop:forward}).
````

**R1: new**

````latex
and it has a condition number of its own. When the observables fix the reduced coefficients and no leak imitates a change of them, that number is finite when the claim does not vary along the directions the reduction forgets, infinite or large when it does (Proposition~\ref{prop:forward}).
````

## R2. §3.7: the diameter chain

- **Gap** (C Flagged 10). The second step cites eq:forwardg. That bound is to first order in $\Delta\theta$, with $\kappa_g$ taken at the point. But at $\epsilon=0$, $\Theta_{\tol}(y)$ contains the whole fibre, and the fibre is not small.
- **Type.** Missing hypothesis. The paper's own caveat after Lemma 1 (l.202) names the same example. The right result to cite is eq:forwardrho, whose hypotheses keep $\Theta_{\tol}(y)$ inside one constant-rank neighbourhood. This is outside §5 but rests on Prop 4.
- **Counterexample.** Take $\rho=\theta_1$, observable $\theta_1$, $g=\theta_2^2$, $\theta=0$ and $\varphi(y)=0$. Then $\kappa_g(0)=0$. Over the fibre segment $|\theta_2|\le R$ the diameter of $g$ is $R^2$: 1, 100, 10000 for $R=1,10,100$.
- **Hand.** ⟦HAND⟧ Under Prop 4's hypotheses $Dg$ vanishes on $\ker J$ near $\theta$, and that excludes $\theta_2^2$.
- **What the repair changes.** Under those hypotheses $g$ is constant on the fibre piece, so the left side of the chain is 0, and the display then says only that the diameter over $\Theta_{\tol}(y)$ is at most $2\kappa_g\tol$. The chain as written was meant for a $g$ that varies on the fibre, and for such a $g$ the bound is $\infty$ at $\epsilon=0$. The author may prefer to cut the second step instead. That choice is left open.

**R2: old** (occurs once in core.tex)

````latex
For $\theta\in\Theta_{\tol}(y)$, by the last clause of Proposition~\ref{prop:kernel} and by \eqref{eq:forwardg},
````

**R2: new**

````latex
For $\theta\in\Theta_{\tol}(y)$, by the last clause of Proposition~\ref{prop:kernel} and by \eqref{eq:forwardrho} under the hypotheses of Proposition~\ref{prop:forward},
````

## R3. §5.1: the grade of a kernel direction

- **Gap** (E Gap 1). $\|\Delta\varphi\|_v$ takes $\sup_t$ along the whole line $\theta+tv$. A $v\in\ker D\rho(\theta)$ is only tangent to the fibre. Appendix A shows the line leaving it.
- **Type.** False as worded at $\epsilon=0$.
- **Counterexample.** Example A at $\epsilon=0$ with $\varepsilon_0=a=b=1$, $v=(0,a,-b,0)\in\ker D\rho$ and the reduced observable $x_*^2=\varepsilon_0/ab$. Then $|\Delta\varphi|$ is 0.067, 0.333, 4.263 and 49.25 at $t=0.25$, $0.5$, $0.9$ and $0.99$. The supremum is infinite, not 0. Along $v=e_\gamma$, which stays in the fibre, it is 0.
- **Hand.** ⟦HAND⟧ If $\theta+tv$ stays in the fibre, then $\Psi(\theta+tv)=\Lambda(\rho(\theta))$ at $\epsilon=0$, and the grade is exact.

**R3: old** (occurs once in core.tex)

````latex
For $v\in\ker D\rho$,
````

**R3: new**

````latex
For $v\in\ker D\rho$ with $\theta+tv$ in the fibre of $\theta$ for every $t$,
````

## R4. §5.2: the scores $s$ and $\ell$, and the coordinates

- **Gap** (E cuts Flagged 1–2; E Gap 8 for this sentence).
  - "the reduced score $s$ of eq:fisher": eq:fisher defines no score.
  - $C=\mathbb E[\ell s^\top]$ uses an unindexed $\ell$, but only $\ell_v$ is defined.
  - The factor $T$ in eq:blocks makes $s$, $\ell$ and $I_{\mathcal C}$ quantities per unit length. The text does not say so.
  - The split into reduced coefficients and kernel needs a chart with $c=\rho$, so $D\rho$ must be onto.
- **Type.** Missing definition; missing hypothesis.
- **Proposed definition** (reviewed: false). $s$ is the score in $c$ of the reduced model for a unit length of record, with covariance $I_{\mathcal C}$. $\ell=(\ell_v)$ over a basis of $\ker D\rho$. This fits Appendix A: there the "scores" $x$ and $-x^3$ are the drift derivatives, whose stationary second moments, weighted by $1/D$, are the Fisher information per unit time.
- **Check** (a unit record $y\sim N(c+\epsilon k,\,1+\epsilon k)$ at $k=0$, with $z=y-c$, so $s=z$ and $\ell=z+(z^2-1)/2$).
  - The leak here both imitates and does not: $C=0.997$, $L=1.494$, $L_\perp=0.500$, against exact values 1, 1.5 and 0.5 ($2\times10^6$ draws).
  - The blocks $\mathbb E[ss]$, $\epsilon\,\mathbb E[\ell s]$ and $\epsilon^2\mathbb E[\ell\ell]$ against the exact Fisher information:
    - at $\epsilon=0.1$: $(0.9992, 0.0997, 0.0149)$ against $(1, 0.1, 0.015)$;
    - at $\epsilon=0.01$: $(0.9992, 0.0100, 0.0001)$ against $(1, 0.01, 0.00015)$.
  - Coordinates: $\rho=\theta_1^3$ gives $\det\partial(c,k)/\partial\theta=0$ at 0, so it is not a chart; $\rho=\theta_1$ gives 1.

**R4: old** (occurs once in core.tex)

````latex
To leading order the score of the record is $\epsilon\,\ell_v$ along $v\in\ker D\rho$, with $\ell_v$ the \emph{leak score}, and the reduced score $s$ of \eqref{eq:fisher} along the reduced coefficients. In coordinates that split $\Theta$ into reduced coefficients and kernel the Fisher information
````

**R4: new**

````latex
To leading order the score of a unit length of record is $\epsilon\,\ell_v$ along $v\in\ker D\rho$, with $\ell_v$ the \emph{leak score}, and the reduced score $s$ along the reduced coefficients: the score in $c$ of the reduced model $\Lambda(c)$ for that length, with covariance $I_{\mathcal{C}}$ as in \eqref{eq:fisher}. Write $\ell$ for the vector of the $\ell_v$ over a basis of $\ker D\rho$. With $D\rho$ onto near $\theta$, in coordinates that split $\Theta$ into reduced coefficients and kernel the Fisher information
````

## R5. eq:efficient, "exactly"

- **Gap** (E Gap 3). Inverting by the Schur complement needs $I_{\mathcal C}$ and $L_\perp$ invertible.
- **Type.** Missing hypothesis.
- **Check.** In the Gaussian unit record of R4 with $T=50$ and $\epsilon=0.1$, the kernel block of $I_T^{-1}$ is $4.0000$, and $1/(T\epsilon^2L_\perp)$ is $4.0000$. With $L_\perp$ singular (next item), $I_T$ is not invertible.

**R5: old** (occurs once in core.tex)

````latex
The kernel block of the inverse is exactly
````

**R5: new**

````latex
With $I_{\mathcal{C}}$ and $L_\perp$ positive definite the kernel block of the inverse is exactly
````

## R6. Singular $L_\perp$, and the information bound

- **Gap** (E Gaps 3–4).
  - "the inverse is taken on its range": with $L_\perp$ singular, $I_T$ has no inverse. The kernel block of its pseudo-inverse is not $L_\perp^{+}/(T\epsilon^2)$ as a matrix. The two agree as a quadratic form on the range of $L_\perp$, and that form is what eq:leakrate uses.
  - eq:leakrate is the Cramér–Rao bound. It needs an unbiased estimator. The constant estimator has variance 0.
- **Type.** Missing hypothesis. For a biased estimator the inequality is false as worded.
- **Check** ($\dim c=1$, $\dim k=2$, $L_\perp$ of rank 1, $\epsilon=0.1$, $T=1$).
  - The kernel block of $\mathrm{pinv}(I_T)$ is $\begin{psmallmatrix}49.906&50.000\\50.000&50.094\end{psmallmatrix}$, against $\begin{psmallmatrix}50&50\\50&50\end{psmallmatrix}$ for $\mathrm{pinv}(L_\perp)/(T\epsilon^2)$: they differ as matrices.
  - Take $d$ in the range of $L_\perp$. A search for $\sup(h\cdot v)^2/(v^\top I_Tv)$ with $h=(0,d)$, which is independent of the formula, gives $40.500000$. The formula $d\,L_\perp^{+}d^\top/(T\epsilon^2)$ gives $40.500000$.
- **Hand.** ⟦HAND⟧
  - $\ker I_T=\{(-\epsilon A^{-1}C^\top k,\,k):k\in\ker L_\perp\}$, so $(0,d)$ is in the range of $I_T$ exactly when $d\perp\ker L_\perp$.
  - Minimising $v^\top I_Tv$ over $u$ at fixed $k$ leaves $T\epsilon^2k^\top L_\perp k$.
  - So the supremum is $d\,L_\perp^{+}d^\top/(T\epsilon^2)$.

**R6: old** (occurs once in core.tex)

````latex
the inverse is taken on its range. So a functional $g\notin\mathcal{A}_\rho$ has the information bound
````

**R6: new**

````latex
the inverse is taken on its range, and \eqref{eq:efficient} holds as a quadratic form on that range. So an unbiased estimator $\hat g$ of a functional $g\notin\mathcal{A}_\rho$ has the information bound
````

## R7. "the data metric scaled by $T$"

- **Gap** (E cuts Flagged 6). "The data metric" is defined at $\epsilon=0$ as $I_0=D\rho^\top I_{\mathcal C}D\rho$ (eq:datametric). Calling all three blocks of eq:blocks by that name stretches the term to $\epsilon>0$.
- **Type.** Term stretched. The repair cuts the appositive; nothing else changes.
- **Check.** In the unit-record toy of R4 at $\epsilon=0.1$, the information per unit length is $I_1=(1,\,0.1;\,0.1,\,0.015)$, against the data metric $I_0=D\rho^\top I_{\mathcal C}D\rho=\mathrm{diag}(1,0)$. They differ in the cross and leak blocks.

**R7: old** (occurs once in core.tex)

````latex
Using this needs the three blocks of \eqref{eq:blocks}, the data metric scaled by $T$, with their constants.
````

**R7: new**

````latex
Using this needs the three blocks of \eqref{eq:blocks} with their constants.
````

## R8. The whole-record identities before Prop 4

- **Gap** (E Gaps 5, 6, 7; the brief's "§5.2's whole-record identities").
  - $J^\top J=I_1=I_T/T$ is derived in §2.3 from eq:pathdistance. That needs noise with $\sigma$ known and invertible, drift parameters, the whole state recorded and a stationary record. A reduction records part of the state (Examples A, C). So the repair states this as the setting and does not claim to derive it.
  - $\tol=T^{-1/2}$ holds only for a tolerance at one standard deviation. §2.4 sets it "at a stated level of confidence".
  - $c_g^2/(\epsilon^2T)=(\kappa_g\tol)^2$ uses Prop 4(ii) with $L_\perp$ positive definite and $D_{\ker}g\neq0$. $\kappa_g^2=Dg\,I_1^{-1}Dg^\top$ also needs $I_{\mathcal C}$ positive definite.
- **Type.** Missing hypotheses. The line already writes $I_1^{-1}$, which presumes $I_{\mathcal C}$ and $L_\perp$ positive definite, so the cases below show why the hypotheses must be stated, not that the line is false.
- **Counterexamples.**
  - *Singular $L_\perp$.* $A=1$, $C=0$, $L=\mathrm{diag}(1,0)$, $\epsilon=0.1$, $g=k_2$. Then $\kappa_g$ = 10, 100, 1000, 10000: infinite. But $c_g^2=0$ with the inverse on the range.
  - *$D_{\ker}g=0$.* $g=c$ gives $c_g=0$ but $\kappa_g=1.0$.
  - *A 95% tolerance.* $\tol=1.96\,T^{-1/2}$, so $(\kappa_g\tol)^2=3.84\,c_g^2/(\epsilon^2T)$.
  - *Not stationary.* For an Ornstein–Uhlenbeck process $dX=-X\,dt+dW$ started at $X_0=0$, $I_T/T$ is $0.2838$, $0.4750$ and $0.4975$ at $T=1$, 10 and 100. Monte Carlo (Euler–Maruyama, step 0.01; 2000 paths at $T=1$ and 10, 300 at $T=100$) gives $0.2854$, $0.4747$ and $0.5021$. The stationary value is $I_1=0.5$. So $J^\top J=I_T/T$ fails at finite $T$ from a fixed start. It holds to leading order in $T$.
- **Hand.** ⟦HAND⟧ Suppose $J^\top J=I_1=I_T/T$, with $I_{\mathcal C}$ and $L_\perp$ positive definite. Then Prop 4(ii) has $A=I_{\mathcal C}$, and its $L_\perp$ is that of eq:efficient. $(\kappa_g\tol)^2=\kappa_g^2/T$, and the $\epsilon^{-2}$ term of eq:split is $D_{\ker}g\,L_\perp^{-1}D_{\ker}g^\top=c_g^2$ to leading order.

**R8: old** (occurs once in core.tex)

````latex
Take for the observable in \eqref{eq:condg} the whole record in the units of \eqref{eq:beta}. Then, for a scalar $g$,
````

**R8: new**

````latex
Take for the observable in \eqref{eq:condg} the whole record in the units of \eqref{eq:beta}. Let $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ and $I_T=T\,I_1$, as \eqref{eq:pathdistance} gives for a stationary record of the whole state, and let the tolerance be one standard deviation. Then, for a scalar $g$ with $D_{\ker}g\neq0$, and $I_{\mathcal{C}}$ and $L_\perp$ positive definite,
````

## R9. Prop 4: the coordinates $(c,k)$

- **Gap** (E Gap 8; brief's first item). A chart with $c=\rho$ as coordinates exists near $\theta$ only if $D\rho$ is onto there.
- **Type.** Missing hypothesis.
- **Check.** For $\rho=\theta_1^3$, $\det\partial(c,k)/\partial\theta=0$ at 0; for $\rho=\theta_1$ it is 1. ⟦HAND⟧ With $D\rho$ onto, the submersion theorem gives $(c,k)$ with $c=\rho$, and the $k$-lines span $\ker D\rho$.

**R9: old** (occurs once in core.tex)

````latex
In coordinates $(c,k)$ near $\theta$, with $c=\rho(\theta)$ the reduced coefficients and $k$ along the fibres, write
````

**R9: new**

````latex
Let $D\rho$ be onto near $\theta$. In coordinates $(c,k)$ near $\theta$, with $c=\rho(\theta)$ the reduced coefficients and $k$ along the fibres, write
````

## R10. Prop 4(ii): "which is $c_g$ of eq:leakrate"

- **Gap** (E Gap 11; brief's third item). The identification needs $A=I_{\mathcal C}$, with $C$ and $L$ those of eq:blocks. The text gives this only in the display after the proof.
- **Type.** Order. The repair keys the clause to the same condition that R8 states.
- **Check.** See R8. In the grid example of R17, $\epsilon\kappa_g=1.000$ for $g=\theta_2$ at $\epsilon=0.1$ and $0.01$, and $c_g=L_\perp^{-1/2}=1$.

**R10: old** (occurs once in core.tex)

````latex
as $\epsilon\to0$ with the blocks held fixed, which is $c_g$ of \eqref{eq:leakrate}.
````

**R10: new**

````latex
as $\epsilon\to0$ with the blocks held fixed, which is $c_g$ of \eqref{eq:leakrate} when $J^{\top}J=I_T/T$.
````

## R11. Prop 4, the bound: smoothness of the binding function

- **Gap** (E Gap 9). The proof uses the constant rank theorem, cited for smooth maps (Lee Thm 4.12). The binding function is assumed only to have a Jacobian. The standing assumptions of §3 cover $\rho$, not $\varphi\circ\Psi$.
- **Type.** Missing hypothesis.
- **Check.** None computed: this is the cited theorem's hypothesis, an exception to checking each repair by computation. ⟦HAND⟧ A $C^1$ constant rank theorem would also serve, but the cited form is smooth.

**R11: old** (occurs once in core.tex)

````latex
Let $J$ have constant rank and $Dg$ vanish on $\ker J$ near $\theta$.
````

**R11: new**

````latex
Let the binding function be smooth, $J$ have constant rank and $Dg$ vanish on $\ker J$ near $\theta$.
````

## R12. Prop 4: "its largest value on that neighbourhood"

- **Gap** (brief's second item; E Gap 10).
- **Type.** False as worded (ill-defined): the maximum need not exist.
- **Counterexamples.**
  - Take the binding function $\theta$ on $\mathbb R$, $J=1$, and $g=\theta^2$ on $(-1/2,1/2)$. Then $\kappa_g=2|\theta|$, whose supremum 1 is attained at no point of the open interval (0.99998 on a grid).
  - $g=x^2\sin(1/x^2)$ is differentiable on $\mathbb R$, but $|g'|$ is 35.4, 50.1, 61.4, 70.9 and 79.3 at points tending to 0: unbounded.
- **Hand.** ⟦HAND⟧ The supremum always exists in $[0,\infty]$, and the bound holds with it (R14). An infinite supremum makes the bound empty, not false. So no "assumed finite" is needed.

**R12: old** (occurs once in core.tex)

````latex
with $\cond_g$ its largest value on that neighbourhood.
````

**R12: new**

````latex
with $\cond_g$ its supremum on that neighbourhood.
````

## R13. Proof of (ii): $L$ invertible

- **Gap** (E Flagged 2; E cuts Flagged 4). The proof writes $(A-C^\top L^{-1}C)^{-1}$ and never says $L$ is invertible.
- **Type.** Missing step.
- **Hand.** ⟦HAND⟧ $L=L_\perp+CA^{-1}C^\top$, and the second term is positive semidefinite, so $L\succeq L_\perp\succ0$.
- **Check.** Over 1000 random positive definite block sets, the least value of $\lambda_{\min}(L)-\lambda_{\min}(L_\perp)$ was $7.0\times10^{-9}\ge0$.

**R13: old** (occurs once in core.tex)

````latex
which is \eqref{eq:split}. With $D_{\ker}g=0$ the two terms sum to
````

**R13: new**

````latex
which is \eqref{eq:split}. $L=L_\perp+CA^{-1}C^{\top}$ is positive definite, so invertible. With $D_{\ker}g=0$ the two terms sum to
````

## R14. Proof of the bound: the mean-value step

- **Gap** (brief's last item; E Flagged 3). The proof passes from "values within $2\tol$" to $\|\Delta g\|\le2\kappa_g\tol$ without the step between.
- **Type.** Missing step. Nothing else in the proof changes.
- **Hand.** ⟦HAND⟧
  - On the cube $g=h\circ(\varphi\circ\Psi)$, and at each point $\|Dh\|$ on the image piece is $\kappa_g$.
  - In the constant-rank coordinates the image piece is $\psi(\text{cube})$, with $\psi$ an embedding.
  - Join the preimages of the two values $a$, $b$ by a segment in the cube. Its image has length $\|a-b\|+o(\|a-b\|)$, and $\|a-b\|\le2\tol$. The two points converge together as $\tol\to0$, since both lie within $\tol$ of $\varphi(y)$.
  - The mean value inequality along that curve gives the bound, with $\kappa_g$ the supremum.
- **Check** (curved image: binding function $(\theta_1,\theta_1^2)$, $\ker J=e_2$, $g=\sin3\theta_1+\theta_1$ near $\theta_1=0.3$). The ratio $\operatorname{diam}g(\Theta_{\tol})/(2\sup\kappa_g\tol)$:

  | $\tol$ | data on the image | data off the image by $\tol/2$ |
  |---|---|---|
  | $10^{-1}$ | 0.781 | 0.715 |
  | $10^{-2}$ | 0.972 | 0.848 |
  | $10^{-3}$ | 0.9971 | 0.8641 |
  | $10^{-4}$ | 0.99971 | 0.86583 |

  The ratio is always at most 1. It tends to 1 when the data lie on the image (the bound is sharp), and to $\sqrt3/2$ when they lie off it by $\tol/2$ (chord $\sqrt3\,\tol$).

**R14: old** (occurs once in core.tex)

````latex
so within $2\tol$ of each other. That is \eqref{eq:forwardrho}.
````

**R14: new**

````latex
so within $2\tol$ of each other. In the coordinates of that theorem the piece is the image of a cube, so a path in it joins the two values with length at most $2\tol$ to first order in $\tol$. Along it $g$ changes by at most $\cond_g$ times the length. That is \eqref{eq:forwardrho}.
````

## R15. Limits item 1: "without a jump"

- **Gap** (F G6). There is no proof in the paper. Table `tab:checks` reports a check only in the two-parameter linear toy with a bounded fibre (`notes/check_forward_error_through_reduction.py` part (5): forward error over $\tol$ of 2.000, 2.000, 1.823, 1.463 and 1.414 at $\epsilon=0.05$, 0.02, 0.01, 0.001 and 0).
- **Type.** Missing hypothesis. The repair narrows the claim to what is shown.
- **F's `\CHECK` repair is not used.** The project reserves `\CHECK` for unread sources.
- **Check** (my own: binding function $(u+\epsilon k,\ \epsilon k)$, $|k|\le1$, $\tol=0.01$, $g=u$). $\operatorname{diam}g/\tol$:

  | $\epsilon$ | 0 | $10^{-4}$ | $10^{-3}$ | $3\cdot10^{-3}$ | $10^{-2}$ | $3\cdot10^{-2}$ | 0.1 | 1 |
  |---|---|---|---|---|---|---|---|---|
  | $\operatorname{diam}g/\tol$ | 2.0000 | 2.0199 | 2.1900 | 2.5079 | 2.8284 | 2.8284 | 2.8284 | 2.8284 |

  This runs continuously from $2\kappa^{(i)}=2$ to $2\kappa^{(ii)}=2\sqrt2$.
- **Hand.** ⟦HAND⟧ With a linear binding function and a compact fibre, $\Theta_{\tol}(y)$ is a compact convex set with interior. It moves continuously in the Hausdorff metric with $\epsilon$, so the supremum of a linear $g$ over it is continuous.

**R15: old** (occurs once in core.tex)

````latex
at a fixed tolerance the backward error passes from one to the other without a jump.
````

**R15: new**

````latex
in a linear model with a bounded fibre, at a fixed tolerance the backward error passes from one to the other without a jump.
````

## R16. Conclusion, sentences 1–2

- **Gap** (F G1, G2).
  - S1 uses $\Lambda$ injective. It is the hypothesis of Prop 2, used in its "If" half.
  - S2 cites eq:rank, which characterises local identification under constant rank. "That set" in S1 is the global $\mathcal A_\rho$.
- **Type.** Missing hypothesis.
- **Counterexample** (S1 without injectivity). $\Lambda(c)=N(c^2,1)$, $\rho=\theta_1$, $g=\theta_1\in\mathcal A_\rho$. The points $\theta=(1,0)$ and $(-1,0)$ give the same law, but $g$ takes the values $1$ and $-1$. So $g$ is not identified.
- **Check** (S2 needs "locally"). $\rho=\theta_1^2$ on $\theta_1\neq0$ and $g=\theta_1$: $D\rho(1)=2$, so $[D\rho;Dg]$ has rank 1, the rank of $D\rho$. So eq:rank holds and $g$ is locally identified at $\theta_1=1$. But $\rho(1)=\rho(-1)$ while $g$ takes the values $1$ and $-1$, so $g\notin\mathcal A_\rho$. The qualifier copies the hypotheses of Prop 3.

**R16: old** (occurs once in core.tex)

````latex
Statistics of a reduced model identify the functionals of the full model in $\mathcal{A}_\rho$ and no others, up to the leak. Independent measurements and families of conditions enlarge that set by \eqref{eq:rank}.
````

**R16: new**

````latex
Statistics of a reduced model with $\Lambda$ injective identify the functionals of the full model in $\mathcal{A}_\rho$ and no others, up to the leak. Independent measurements and families of conditions enlarge it, locally and under constant rank, by \eqref{eq:rank}.
````

## R17. Conclusion: the bound and the grid

- **Gap** (F G3, G4; the brief's grid and "omits hypotheses" items).
  - Prop 4 splits on $D_{\ker}g$ at $\theta$; the grid splits on $g\in\mathcal A_\rho$.
  - The sentence also runs together two different $\kappa_g$. The bound's $\kappa_g$ is the supremum over a constant-rank neighbourhood, and its hypotheses exclude the $\infty$ cells. The grid's is the value at a point.
  - It omits $A$ positive definite, $L_\perp$ positive definite, "scalar", "first order" and the single neighbourhood.
  - The gloss "the reduced model's own" in (i) is pointwise too; the repair keeps the grid pointwise throughout.
- **Type.** False as worded: row $g\notin\mathcal A_\rho$, column $\epsilon=0$, says $\infty$.
- **Counterexample** ($\rho=\theta_1$, $c=\theta_1$, $k=\theta_2$, at $\theta=0$). $g=\theta_1+\theta_2^2\notin\mathcal A_\rho$ has $\kappa_g=1$ at $\epsilon=0$ and $1.414$ at $\epsilon=0.1$ and $0.01$. Both are finite, not $\infty$ and not of order $1/\epsilon$. The brief's $g=\theta_2^2$ gives $\kappa_g=0$ in both columns, but that is forced by $Dg(0)=0$.
- **Check: one example per cell, $\kappa_g$ from the definition.**
  - At $\epsilon=0$ the observable is $\theta_1$, so $J=(1,0)$ and $A=1$.
  - At $\epsilon>0$ the observables are $(\theta_1+\epsilon\theta_2,\ \epsilon\theta_2)$, so $A=1$, $C=1$, $L=2$ and $L_\perp=1$.

  | claim | $D_{\ker}g$ | $\epsilon=0$ ($R=10..10^4$) | $\epsilon=0.1$ | $\epsilon=0.01$ |
  |---|---|---|---|---|
  | $3\theta_1\in\mathcal A_\rho$ | 0 | 3, 3, 3, 3 (own: 3) | 4.243 (≥3; closed form $3\sqrt2$) | 4.243 |
  | $\theta_2$ | ≠0 | 10, 100, 1000, 10000 ($\infty$) | 10.000 ($\epsilon\kappa_g=1.000=c_g$) | 100.000 ($\epsilon\kappa_g=1.000$) |
  | $\theta_2^2$ at 0, $\notin\mathcal A_\rho$ | 0 | 0 | 0 | 0 |
  | $\theta_1+\theta_2^2$ at 0, $\notin\mathcal A_\rho$ | 0 | 1 | 1.414 | 1.414 |
  | $\theta_2^2$ at $\theta_2=0.1$ | ≠0 | 2, 20, 200, 2000 ($\infty$) | — | — |

- **Hand.** ⟦HAND⟧ "Every differentiable $g\in\mathcal A_\rho$ has $D_{\ker}g=0$": with $D\rho$ onto, each $v\in\ker D\rho$ is $\gamma'(0)$ for a curve $\gamma$ in the fibre, and $g\circ\gamma$ is constant. No differentiability of $g'$ is needed.

**R17: old** (occurs once in core.tex)

````latex
A fit within $\tol$ bounds the backward error of a claim $g$ by $2\cond_g\,\tol$ (Proposition~\ref{prop:forward}), where $\cond_g$ is
\[
\begin{array}{lll}
 & \epsilon=0 & \epsilon>0\\[2pt]
g\in\mathcal{A}_\rho: & \text{the reduced model's own} & \text{at least that}\\
g\notin\mathcal{A}_\rho: & \infty & \text{of order }1/\epsilon\ \text{where the leak reaches }g .
\end{array}
\]
````

**R17: new**

````latex
Where $\Theta_{\tol}(y)$ lies in one neighbourhood of constant rank, a fit within $\tol$ bounds the backward error of a scalar claim $g$ by $2\cond_g\,\tol$ to first order, with $\cond_g$ its supremum there (Proposition~\ref{prop:forward}). At a point, with $A$ positive definite and $L_\perp$ positive definite where $\epsilon>0$, $\cond_g$ is
\[
\begin{array}{lll}
 & \epsilon=0 & \epsilon>0\\[2pt]
D_{\ker}g=0: & \text{the reduced model's own} & \text{at least that}\\
D_{\ker}g\neq0: & \infty & \text{of order }1/\epsilon\ \text{where the leak reaches }g .
\end{array}
\]
Every differentiable $g\in\mathcal{A}_\rho$ has $D_{\ker}g=0$. A $g\notin\mathcal{A}_\rho$ can have it at a point, as $\theta_1+\theta_2^{2}$ at $\theta_2=0$ with $\rho=\theta_1$.
````

---

## Not repaired

- **E Gap 2 (the factor $T$ needs stationarity).**
  - Why not: to leading order in $T$ the factor holds for an ergodic record from any start. The OU numbers in R8 give $I_T/T$ of 0.284, 0.475 and 0.4975, tending to 0.5. The exact finite-$T$ use is in the gather*, and R8 states stationarity there.
- **E Gap 4, the clause "$D_{\ker}g$ in the range of $L_\perp$".**
  - Why not: with the inverse taken on the range the bound is weaker but still true. ⟦HAND⟧ If $D_{\ker}g$ has a part in $\ker L_\perp$, the Cramér–Rao supremum is infinite, and no unbiased estimator has finite variance. Only unbiasedness was added (R6).
- **E Gap 12, (i) "the condition number of the claim in the reduced model".**
  - Why not: at $\epsilon=0$ every statistic is a reduced observable (Prop 2 says so), and in $(c,k)$ coordinates $J=(D\varphi',0)$.
  - Check: $\rho=\theta_1+\theta_2^2$, $\varphi'=(c,c^3)$, $g=\sin\rho$. $J$ in $(c,k)$ is $(1,0;\,2.3763,0)$, and $A=6.64680=D\varphi'^\top D\varphi'$. $\kappa_g$ from the definition is $0.24413$; $|\cos c|/\|D\varphi'\|$ is $0.24413$.
- **E cuts Flagged 3 (the grade of an $O(\epsilon)$ forward error).** The next sentence in the text ("The tolerance decides…") already covers it.
- **E record Flagged 4, eq:leakrate stated for $g\notin\mathcal A_\rho$ when it is $D_{\ker}g(\theta)$ that matters.** Not false: $c_g=0$ makes the bound void, not wrong.
- **F G5 (Limits item 1 needs $L_\perp$ positive definite).**
  - Why not: the statement is true without it, under item 2's convention.
  - ⟦HAND⟧ For $g\in\mathcal A_\rho$, $w=-\epsilon D_{\mathcal C}g\,A^{-1}C^\top$. If $w\neq0$, then either $w$ meets $\ker L_\perp$ and $\kappa_g=\infty$, or $w\in\operatorname{range}L_\perp$ and $wL_\perp^{+}w^\top>0$. Either way the inequality is strict.
  - Check, non-degenerate: $\dim c=\dim k=2$, $\epsilon=0.05$, $L_\perp=nn^\top$ and $C=nr^\top$, so $C\neq0$ and $w$ lies in the range of $L_\perp$. $\kappa_g$ is finite in all 300 cases ($Dg$ vanishes on $\ker J$, computed). Where $a$ is chosen with $aA^{-1}r=0$, $\kappa_g$ equals the (i) value in 150 of 150 (relative $10^{-6}$). Otherwise it is strictly larger in 150 of 150. (A first run with $C=0$ for every equality case was degenerate and is not counted.)
- **F G7 (item 2: eq:split with the inverse on the range).**
  - Why not: it is true. ⟦HAND⟧ With $A$ positive definite, the block formula with $L_\perp^{+}$ is a generalised inverse of $J^\top J$, by the $LDL^\top$ factorisation. $Dg\,M^{-}Dg^\top$ does not depend on the choice when $Dg^\top\in\operatorname{range}M$.
  - Existing check: `notes/check_forward_error_through_reduction.py` part (9) agrees in 400 of 400 cases, with worst gap $1.1\times10^{-13}$ (rerun today).
  - F's repair adds a new term and a `\CHECK`, so it is not used.
- **F G8 (Limits item 3).** The text already carries the caveat and a `\CHECK`.
- **F Flagged 2 ("Proposition 4 is to first order").** Cases (i) and (ii) are exact; only eq:forwardrho is first order. This is a wording choice for the author: "The bound of Proposition~\ref{prop:forward} is to first order". It is not false enough to force a change.
- **§2.4 display "Every backward error, not the smallest"** (in no reviewer list; outside scope).
  - It has the same defect as R2: $\sup\{\|g(\theta)-g(\theta')\|\}\le2\kappa_g\tol$ "by eq:forwardg", over a $\Theta_{\tol}(y)$ that can run the length of a fibre.
  - Counterexample as in R2: diameter $R^2$ against $2\kappa_g(0)\tol=0$.
  - The caveat after Lemma 1 (l.202) names the example, so this is a missing hypothesis. The same fix (cite eq:forwardrho under Prop 4's hypotheses) would serve, but it is a forward reference from §2 to §5. The decision is left to the author.
- **Other flagged items, by source.**
  - E record Flagged 1 → R4 and R7. Flagged 2 → R13. Flagged 3 → R14.
  - E record Flagged 5 (the Notes paragraph carries §5.1's citations). This is about where credit sits, not Prop 4's mathematics.
  - E record Flagged 6 (the $O(\epsilon)$ of eq:flowobs needs a Lipschitz functional). Not Prop 4.
  - E cuts Flagged 1–2 → R4. Flagged 4 → R13. Flagged 5 → R14. Flagged 6 → R7.
  - F Flagged 1 (an optional Notes paragraph for Limits). Credit, not mathematics.
  - F Flagged 3 ("reduced claims" against "reduced-model claim"). A term, outside Prop 4.
  - F Flagged 4, carried over:
    - "met only if" in item 2 is true but weaker than the "iff" that holds;
    - $n$ is both a null direction and the sample size, and $\gamma$ is both the criterion's parameters and Example A's rate;
    - Prop 1 has no constant-rank hypothesis although Limits ¶1 says it does.
    These are wording and notation, not falsity; left to the author.
  - F Flagged 5 (the two $L_\perp$ agree only for the whole record). R10 covers it: the clause "which is $c_g$" is now keyed to $J^\top J=I_T/T$.
- **Opening Gaps 1–4, 6, 7; C Flagged 1–9, 11, 12.** These do not concern Prop 4.
- **The display after the proof** ("whole record, units above: $A=I_{\mathcal C}$ …"). It is now partly redundant with R8 and R10. It is left as it is, since cutting it is a structural choice.
