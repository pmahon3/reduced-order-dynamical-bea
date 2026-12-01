# D_s4 (§4 "Several conditions", Proposition 3): record

## 1. Word counts
Method: words containing a letter, after removing `equation`, `definition`, `proposition` and `proof` environments,
`\[...\]` displays, `\parencite`/`\textcite`/`\eqref`/`\ref`/`\label`, headings and other commands; inline math counts
as one token; `\CHECK{}` text is counted.

| | before | after |
|---|---|---|
| Running prose (outside displays, statements, proofs, Notes) | 158 | 107 |
| Notes and references paragraph | — | 89 |

The earlier record (`notes/prose_pass_2026-11-30/D_s4.cuts.md`) gave 140 "after". The input here is longer: the hostile
check restored "Under the constant-rank hypothesis of Proposition~\ref{prop:rank} the tangent space of
$\mathcal{F}(\theta)$ is" (13 words). The other 5 words of difference are unreconciled.

Excluding inline math: 149 before, 99 after.

## 2. Citations moved
| Citation (with mark) | From | To note entry |
|---|---|---|
| `\parencite{molinari2020}` | running text after the diameter display ("…, as a further assumption can only shrink an identification region") | "Shrinking of $\mathcal{F}(\theta)$" |
| `\parencite{rothenberg1971}` + `\CHECK{confirm whether Rothenberg 1971 states the functional form}` | proof of Proposition 3, paragraph *Owner* (credit, not a step's support; whole paragraph moved) | "Rank condition \eqref{eq:rank}". Now `\textcite` so the entry reads; key unchanged, no locator. The scope remark ("his theorems concern $\theta$ itself, and the row-span form for a functional is the estimability criterion") follows the mark. |
| `\CHECK{structural identifiability, Chis et al.\ 2011; Villaverde}` (stands in for a citation; no key) | running text, "It has a literature for ordinary differential equation models" | "Experimental design for identifiability" (sentence moved whole: its only job was credit) |
| `\parencite{transtrum2016}` + `\CHECK{the rest of that literature unread}` | same sentence | "Experimental design for identifiability" |

Body after the moves: "so a further condition or constraint can only shrink it." The *Owner* paragraph is gone from the
proof. "Applying \eqref{eq:rank} needs … experimental design for identifiability." is followed directly by "The data
metric of the joint experiment is".

Checked by script: Definition and Proposition byte-identical to input; label set identical; the three citation keys and
three `\CHECK` strings each appear once; braces, `$`, `\[ \]` and environments balance.

## 3. Standing assumptions
None written. No condition holds for the whole section: $\epsilon=0$ is in the Proposition only, and the prose after the
proof speaks of "a statistic that reads the leak" ($\epsilon>0$). "Under the constant-rank hypothesis of
Proposition~\ref{prop:rank}" occurs once and stays inline. Writing $\epsilon=0$ (or injectivity) as a standing
assumption would close Gaps 3 and 4, so it is not written.

## 4. Order-notation changes
None. The section carries no "to first order", "up to the leak" or similar wording.

## 5. Gaps

**Gap 1. Proposition 3, "if" direction: jointly equivalent points near $\theta$ are never shown to lie on one joint
fibre. CONFIRMED. With no smoothness stated for $\Lambda_k$, the statement as worded is false for a $\Lambda_k$ that
is differentiable but not $C^{1}$.** ⟦HAND⟧, with a numerical check.
- *Used.* The "if" direction needs: whenever $\theta',\theta''\in\Theta_{\mathrm{adm}}\cap U$ are observationally
  equivalent in every condition, $\Lambda_k(\rho_k(\theta'))=\Lambda_k(\rho_k(\theta''))$ for all $k$ implies
  $\rho_k(\theta')=\rho_k(\theta'')$, so both lie on one level set of $(\rho_1,\dots,\rho_K,h)$. That is local
  injectivity of each $\Lambda_k$ near $\rho_k(\theta)$. Definition~\ref{def:local} quantifies over all pairs in
  $A\cap U$, so this is needed for level sets through every nearby point, not only $\mathcal{F}(\theta)$; and $U$ must
  be one where each such level set meets $U$ in a connected piece (a constant-rank chart).
- *Where.* Proof, *The fibre* treats only $\mathcal{F}(\theta)$. *Joint equivalence* proves that the joint metric and
  the stacked $D\rho_k$ share a null space. That is an infinitesimal fact. It is not in the statement and does not give
  the finite one.
- *Missing.* Local injectivity of $\Lambda_k$. The statement has "$I_{\mathcal{C},k}$ nonsingular there" (at the point).
  That does not give it. Counterexample: $\Theta=\mathbb{R}$, $K=1$, $h\equiv0$, $\rho=\mathrm{id}$, $g=\mathrm{id}$,
  $\theta=0$, $\Lambda(c)=N(f(c),1)$ with $f(c)=c+c^{2}\sin(1/c)$, $f(0)=0$.
  - Hypotheses hold. $\epsilon=0$ ($\Psi=\Lambda\circ\rho$ exactly). $R=[1;0]$ and $[R;Dg]=[1;0;1]$ have rank 1
    everywhere. $I_{\mathcal{C}}(0)=f'(0)^{2}=1$. $Dg=1\in\operatorname{rowspan}R$ everywhere.
  - Conclusion fails. $f'(c)=1-\cos(1/c)+2c\sin(1/c)$. At $1/c=2\pi n-s$ this is $\approx s^{2}/2-2cs<0$ for
    $0<s<4c$. So with $a_n=1/(2\pi n)<b_n=1/(2\pi n-2a_n)$, $f(a_n)>f(b_n)$, while $f(0)=0<f(a_n)$. $f$ is continuous
    and not monotone on $[0,b_n]$, so not injective there. There are $c\neq c'$ in $[0,b_n]$, $b_n\to0$, with
    $\Lambda(c)=\Lambda(c')$ and $g(c)\neq g(c')$. $g$ is not locally identified at $0$.
  - Numerical check (mpmath, 40 digits): $f(a_n)-f(b_n)=3.0\times10^{-4},\ 1.1\times10^{-6},\ 2.7\times10^{-9},\
    2.7\times10^{-14}$ for $n=1,3,10,100$.
  - What the example turns on: $f$ is differentiable but not $C^{1}$ at $0$. If instead $c\mapsto\sqrt{p_c}$ is
    $C^{1}$ into $L^{2}$, nonsingular $I_{\mathcal{C}}$ at one point means its derivative $D$ there is injective, say
    $\|Du\|\ge m\|u\|$. Near that point
    $\|\sqrt{p_c}-\sqrt{p_{c'}}\|\ge\|D(c-c')\|-\sup\|D_{\cdot}-D\|\,\|c-c'\|\ge\tfrac m2\|c-c'\|$, so
    $\Lambda$ is injective there. ⟦HAND⟧. Then "nonsingular there" suffices and only the proof step is missing. The
    paper states no regularity for $\Lambda_k$. Either way the proof never makes the link.
- *Repair* (statement, mirroring Proposition~\ref{prop:target}): replace
  `and let each reduced information matrix $I_{\mathcal{C},k}$ be nonsingular there.`
  with
  `and let each $\Lambda_k$ be injective on a neighbourhood of $\rho_k(\theta)$.`
  and add to the proof, after *The fibre*:
  ```latex
  \emph{Equivalent points.} Take $U$ a neighbourhood of $\theta$ on which the constant rank theorem \parencite[Thm 4.12]{lee2012} applies to $(\rho_1,\dots,\rho_K,h)$ and each $\rho_k(U)$ lies where $\Lambda_k$ is injective. If $\theta',\theta''\in\Theta_{\mathrm{adm}}\cap U$ are equivalent in every condition then $\Lambda_k(\rho_k(\theta'))=\Lambda_k(\rho_k(\theta''))$, so $\rho_k(\theta')=\rho_k(\theta'')$ for every $k$, and $h(\theta')=h(\theta'')=0$. They lie on one level set, connected in $U$.
  ```
  The last sentence of that paragraph should continue: `By the first step, applied to the level set through
  $\theta'$, $g(\theta')=g(\theta'')$.` With this repair the $I_{\mathcal{C},k}$ hypothesis and the *Joint
  equivalence* step feed nothing in the conclusion. They could stay as a remark on \eqref{eq:jointmetric} outside the
  proof.
- *Alternative repair* (keeps $I_{\mathcal{C},k}$): add to the statement
  `with each $c\mapsto\Lambda_k(c)$ continuously differentiable as a map of square-root densities into $L^{2}$`,
  and to the proof, before *Equivalent points*, a sentence deriving local injectivity of $\Lambda_k$ from it by the
  bound above. The *Equivalent points* paragraph then follows unchanged.

**Gap 2. Proposition 3, "only if": the proof reaches \eqref{eq:rank} only on $\Theta_{\mathrm{adm}}$, and the remark
"The ``only if'' needs constant rank of $R$ alone" is false for a neighbourhood in $\Theta$.** ⟦HAND⟧
- *Used.* Identification on $\Theta_{\mathrm{adm}}\cap U$ constrains $g$ only on level sets with $h=0$. So the argument
  gives $Dg$ annihilating $\ker R$ at points of $\Theta_{\mathrm{adm}}$ near $\theta$. "On a neighbourhood of $\theta$"
  reads as open in $\Theta$.
- *Where.* Proof, end of *The fibre*.
- *Missing.* The step from $\Theta_{\mathrm{adm}}$ to a neighbourhood in $\Theta$. Constant rank of $[R;Dg]$ supplies it
  (rank $[R;Dg]$ equals rank $R$ at $\theta$, hence near $\theta$), but the proof never invokes that hypothesis.
  Counterexample to the remark: $\Theta=\mathbb{R}^{2}$, $K=1$, $\rho_1=\theta_2$, $h=\theta_2$, $g=\theta_1\theta_2$,
  $\theta=0$. $R=\bigl[\begin{smallmatrix}0&1\\0&1\end{smallmatrix}\bigr]$ has rank 1 everywhere. $g\equiv0$ on
  $\Theta_{\mathrm{adm}}=\{\theta_2=0\}$, so it is identified there. $Dg=(\theta_2,\theta_1)$ lies in
  $\operatorname{span}\{(0,1)\}$ only where $\theta_2=0$. $[R;Dg]$ has rank 2 off the axis, so the Proposition's own
  hypothesis excludes this case; only the remark fails.
- *Repair* (proof): replace `The ``only if'' needs constant rank of $R$ alone.` with
  ```latex
  The ``only if'' gives \eqref{eq:rank} at the points of $\Theta_{\mathrm{adm}}$ near $\theta$ from constant rank of $R$ alone. Constant rank of $[R;Dg]$, equal to that of $R$ at $\theta$, extends it to a neighbourhood of $\theta$.
  ```
  Alternative (statement): "on a neighbourhood of $\theta$ in $\Theta_{\mathrm{adm}}$", and drop the $[R;Dg]$ hypothesis.

**Gap 3. "the identified algebra is the functionals constant on $\mathcal{F}$" (after \eqref{eq:jointfibre}).**
- *Used.* That identified functionals and functionals constant on every joint fibre coincide.
- *Missing.* $\epsilon=0$ and each $\Lambda_k$ injective. The Lean receipt `identifiedOn_iff_factorsOn` assumes exactly
  that (`hΛ : ∀ k, Function.Injective (Λ k)`). It also redefines the term of \eqref{eq:algebra} (earlier Flagged 5).
- *Repair:*
  `and, at $\epsilon=0$ with each $\Lambda_k$ injective, the identified functionals are those constant on every $\mathcal{F}(\theta)$.`

**Gap 4. \eqref{eq:jointmetric}, "The data metric of the joint experiment is".**
- *Used.* The joint Fisher information is the sum over conditions of $D\rho_k^{\top}I_{\mathcal{C},k}D\rho_k$. That
  needs $\epsilon=0$ and additivity across conditions, i.e. independent records. $\epsilon=0$ is carried by the
  notation: $I_0$ in \eqref{eq:datametric} is introduced "At $\epsilon=0$".
- *Missing.* Independence of the records across conditions.
- *Repair:* `With the records of the $K$ conditions independent, the data metric of the joint experiment is`

## 6. Flagged
1. **Lean receipt.** `IdentifiedAlgebra.identifiedOn_iff_factorsOn` has the hypothesis `hΛ` (every $\Lambda_k$
   injective). Neither Proposition 3 nor its row in Table~\ref{tab:checks} (core.tex line 795) states it.
2. **$\Lambda_k$ and $I_{\mathcal{C},k}$ are never introduced.** The Definition gives each condition only its $\rho_k$.
   The Proposition and proof use $I_{\mathcal{C},k}$; the proof uses $\Lambda_k$.
3. **"The row-span form for a functional is the estimability criterion" has no owner** (carried from the earlier record,
   Flagged 3). It now sits in the Notes.
4. **Forward reference.** The proof uses \eqref{eq:jointmetric}, displayed after the proof (earlier Flagged 4). Moving
   the display above the Proposition would fix it; that is structural, not done.
5. **Regularity of $\Lambda_k$.** Nothing in the paper says how smooth $\Lambda_k$ is. Once the information is
   continuous (for instance a $C^{1}$ square-root-density map), nonsingularity at the point is an open condition and
   gives a regular point in Rothenberg's sense. Without it, "nonsingular there" is too weak (Gap 1).
6. **Note entry names.** The Rothenberg citation is now `\textcite`, as in the brief's own example. Keys and (absent)
   locators unchanged.
