# B_s2 (§2 "The definition"): pass 2 record

reviewed: false

## 1. Word counts
Running prose only. Displays, figures, Definitions, the Lemma, its proof and the Notes paragraph are left out. Math in `$…$` counts as
one token, and so does each `\ref`/`\eqref` or cite. `\CHECK{}` text is left out.

- Running prose before: 986. After: 940.
- Notes paragraph: 64.

Pass 1 gave 925 "after" for this same text, so its counter differed from mine by about 60 tokens. Both of my figures come from
the same script.

## 2. Citations moved
All six moved into one Notes paragraph at the end of §2.4. Entries are in order of first appearance. Each `\parencite` became a
`\textcite`, following the brief's own example (`higham1992`). Keys, locators and `\CHECK` marks are unchanged.

| # | From | Note entry |
|---|---|---|
| 1 | §2.1, "An error is written as a change `\parencite[\S2]{corless2016}`:" | "Errors written as changes: `\textcite[\S2]{corless2016}`." |
| 2 | §2.1, "A condition number is written $\kappa$, as in `\textcite{arioli2004}`." | "The symbol $\kappa$ for a condition number: `\textcite{arioli2004}`." |
| 3 | §2.2, "…a structured backward error `\parencite[(2.1)]{higham1992}`." | "Structured backward error \eqref{eq:structured}: `\textcite[(2.1)]{higham1992}`." |
| 4 | §2.2, the whole sentence "This is the nonlinear variation-of-constants formula of Alekseev and Gröbner, as stated by `\textcite[(2)]{hudde2024}` `\CHECK{…}`; `\textcite[(4)]{corless2025}` uses it." It was pure credit. | "Residual carried forward \eqref{eq:carried}: the nonlinear variation-of-constants formula … as stated by `\textcite[(2)]{hudde2024}` `\CHECK{…}`; `\textcite[(4)]{corless2025}` uses it." |
| 5 | §2.2, "by Girsanov's theorem `\parencite[(A.8)--(A.9)]{dupuis2015}`". "by Girsanov's theorem" stays in the body. | "Relative entropy \eqref{eq:pathdistance} by Girsanov's theorem: `\textcite[(A.8)--(A.9)]{dupuis2015}`." |
| 6 | §2.3, the whole sentence "Backward error analysis reads \eqref{eq:beta} and \eqref{eq:forward} as what a fit establishes `\parencite{fillion2014,fillion2018}` `\CHECK{bodies unread}` (Figure~\ref{fig:classical})." It was pure credit. | "Reading \eqref{eq:beta} and \eqref{eq:forward} as what a fit establishes: `\textcite{fillion2014,fillion2018}` `\CHECK{bodies unread}` (Figure~\ref{fig:classical})." |

Kept in place: the citations in the Figure~\ref{fig:classical} caption (`corless2016`, `higham2002`). The Lemma's proof has none.

Checked by script:
- Every (key, locator) pair and both `\CHECK` strings from the input are in the output. Each mark sits right after its cite.
- No cite remains in the body outside the caption.
- The `\label` list is identical.
- The two Definitions, the Lemma, the proof and the figure are byte-identical to the input.
- The file ends in a blank line.

Test compile: I spliced the output into a copy of `core.tex` in `/tmp` and ran xelatex, biber, xelatex, xelatex with
`TEXINPUTS=.:paper:`. It built 21 pages with no errors and no undefined citations or references.

## 3. Standing assumptions written
None. My reasons, by subsection:
- **§2.1, Objects:** it holds definitions only and no scope condition.
- **§2.2, The errors on the state:** no condition holds for the whole subsection.
  - The first part has no noise, and its parameters include the start (the term $U_\theta(t,0)\,\partial_\theta x_\theta(0)$ of \eqref{eq:sensitivity}).
  - The last paragraph has noise, drift parameters only, the whole state on $[0,T]$, and a stationary record.
  - A standing assumption at the head would change what one half means.
- **§2.3, Forward error, backward error, condition:** its one whole-unit condition, norms from inner products, is already inside Definition~\ref{def:cond}. Definitions are not to be edited.
- **§2.4, A statistic and a tolerance:**
  - "$J$ has constant rank" is stated once, in "A statistic".
  - Making it standing would close part of Gap 8, which concerns the meaning of the last display. So it is recorded as a gap instead.
  - Noise applies to "A tolerance" and "Every backward error" but not to "A statistic".

## 4. Order-notation changes
One change:
- Old: "To first order the right side of \eqref{eq:structured} is $\partial_\theta F_\theta(\hat x(t))\,\Delta\theta$."
- New: "The right side of \eqref{eq:structured} is $\partial_\theta F_\theta(\hat x(t))\,\Delta\theta+o(\|\Delta\theta\|)$."
- This is inline math, not a display.

Not changed:
- **"For the structured residual \eqref{eq:structured}, to first order,"** before \eqref{eq:sensitivity}: that display is the exact sensitivity equation for $\partial_\theta x_\theta$ ⟦HAND, unverified⟧. A $+o(\cdot)$ inside it would be false. The words qualify the derivation (see Flagged 2).
- **"to first order every $\Delta\theta\in\ker J$ is one"** (§2.4): there is no display and no formula to carry the order.
- **The Lemma's "To first order":** it is inside a statement, so it was not edited.
- **The last display of §2.4:** the text states no order for it (Gap 8).

## 5. Gaps
1. **The start term in \eqref{eq:sensitivity}.**
   - **Used:** the sentence derives \eqref{eq:sensitivity} "for the structured residual" from \eqref{eq:carried}. Its second term $U_\theta(t,0)\,\partial_\theta x_\theta(0)$ is a change of start.
   - **Where:** §2.2, the sentence before \eqref{eq:sensitivity}.
   - **Missing:** \eqref{eq:carried} is stated under $\hat x(0)=x_\theta(0)$. With $\hat x=x_{\theta'}$ it gives only the integral term. The start term needs the derivative of the solution in its initial state, which \eqref{eq:carried} does not state. ⟦HAND, unverified⟧. Pass 1 cut the gloss "The second term is for the parameters that set the start."; the repair partly restores it.
   - **Repair:** after "with $U_\theta$ taken along $x_\theta$." add
     `The integral is \eqref{eq:carried} with $\hat x=x_{\theta'}$; the second term is the change of start, which \eqref{eq:carried} with $\hat x(0)=x_\theta(0)$ leaves out.`

2. **\eqref{eq:carried} "path by path" with noise.**
   - **Used:** \eqref{eq:carried} for a computed trajectory driven by the same noise as the exact one.
   - **Where:** §2.2, second sentence of "With noise…".
   - **Missing:** \eqref{eq:carried} needs a $C^1$ curve and $U_\theta$ the derivative of the solution of $\dot x=F_\theta(x)$. A path driven by $W$ is not differentiable.
     - With additive noise and one path $W$ for both, put $Y=X-\sigma W$. It solves $\dot Y=F_\theta(Y+\sigma W(t))$, and the formula holds for $Y$. There $U_\theta$ is the derivative of the noisy solution along that path, not of the noiseless one. ⟦HAND, unverified⟧
     - The text states neither this reading of $U_\theta$ nor any derivation or cite.
   - **Repair:** `For a computed trajectory driven by the same noise as the exact one, \eqref{eq:carried} holds path by path, with $r_\theta$ what is left after the noise and $U_\theta(t,s)$ the derivative of the noisy solution for that path.`

3. **The initial law in \eqref{eq:pathdistance}.**
   - **Used:** the relative entropy of the laws of records on $[0,T]$ equals $\frac{T}{2}\mathbb{E}_\theta|\sigma^{-1}(F_{\theta'}-F_\theta)|^2$.
   - **Where:** §2.2, the sentence before \eqref{eq:pathdistance}.
   - **Missing:** Girsanov's theorem gives this for path laws with the same initial law, or given $X(0)$. For a stationary record the initial laws are the two stationary laws. Their relative entropy adds a term that does not grow with $T$. ⟦HAND, unverified⟧. I have not read what \textcite[(A.8)--(A.9)]{dupuis2015} states on this point.
   - **Repair:** `If the record is stationary, by Girsanov's theorem the relative entropy, given $X(0)$, of the distribution of records under $\theta$ from that under $\theta'$ is`

4. **The whole-record display after the Lemma inherits unstated hypotheses.**
   - **Used:** $\Delta\varphi(\theta)=-\int_0^tU_\theta r_\theta\,ds$ is \eqref{eq:carried}. That needs no noise, so that $\Psi(\theta)$ is the trajectory $x_\theta$. It also needs $\hat x(0)=x_\theta(0)$ and a $C^1$ curve, and a statistic that reads the state at the record times, so that no $D\varphi$ appears. $J=D\varphi\,\partial_\theta x_\theta$ is \eqref{eq:sensitivity}, also without noise.
   - **Where:** §2.3, last paragraph.
   - **Missing:** "without noise" and $\hat x(0)=x_\theta(0)$. They hold only by context from §2.2.
   - **Repair:** `With the whole record for the statistic, without noise and with $\hat x(0)=x_\theta(0)$, at the times of the record, by \eqref{eq:carried} and \eqref{eq:sensitivity},`

5. **The noisy clause of the same paragraph.**
   - **Used:** $\|J\Delta\theta\|^2=\Delta\theta^\top I_1\Delta\theta$ "by \eqref{eq:pathdistance}". This needs the hypotheses of \eqref{eq:pathdistance}: drift parameters only, the whole state recorded, a stationary record, and $\sigma$ known and invertible. It also needs the unit of the norm from the paragraph after Definition~\ref{def:errors}.
   - **Where:** §2.3, last line.
   - **Missing:** those hypotheses. §2.1 makes the parameters include the starting state, which \eqref{eq:pathdistance} excludes.
   - **Repair:** `and with noise, for drift parameters and a stationary record of the whole state, $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ by \eqref{eq:pathdistance}.`

6. **"A claim $g$ is the same across them exactly when $Dg$ vanishes on $\ker J$."**
   - **Used:** read as "$g$ is constant on $\Theta_0(y)$ near $\theta$", the claim needs $Dg$ to vanish on $\ker J$ on a neighbourhood of constant rank, and a connected piece. These are the conditions of the remark after the Lemma and the local part of Proposition~\ref{prop:target}. Read as "across the $\Delta\theta\in\ker J$, to first order", the claim is pointwise and true.
   - **Where:** §2.4, "A statistic".
   - **Missing:** the qualifier that says which reading is meant.
   - **Repair:** `A claim $g$ is the same across them to first order exactly when $Dg$ vanishes on $\ker J$; otherwise \eqref{eq:condg} is infinite.`

7. **The system in the model class.**
   - **Used:** the system's regularity is $\Psi(\theta^*)$ for some $\theta^*\in\Theta$. Here $\theta^*$ first appears in the section.
   - **Where:** §2.4, "A tolerance", first sentence, and everything after it.
   - **Missing:** this is said as a fact and not set as an assumption.
   - **Repair:** `Let the system lie in the model class, with parameters $\theta^{*}$. A record of it with noise is one draw from its regularity $\Psi(\theta^{*})$, so its statistic differs from the system's own value by the sampling variability.`

8. **The "Every backward error" display.**
   - **Used:**
     - The first step uses $\theta^*\in\Theta_{\tol}(y)$. That holds only at the stated level of confidence ("A tolerance").
     - The second step cites \eqref{eq:forwardg}. That is a first-order bound in $\Delta\theta$, with $\cond_g$ at one point. A supremum over $\Theta_{\tol}(y)$ needs the hypotheses of \eqref{eq:forwardrho} in Proposition~\ref{prop:forward}:
       - $J$ of constant rank and $Dg$ vanishing on $\ker J$ near $\theta$;
       - $\Theta_{\tol}(y)$ inside such a neighbourhood;
       - $\cond_g$ its largest value there;
       - first order in $\tol$.
     - The remark after the Lemma says the pointwise condition is not enough.
   - **Where:** §2.4, last display and the line after it.
   - **Missing:** the confidence level, the order, the neighbourhood hypothesis, and the point at which $\cond_g$ is taken.
   - **Scope of the repair:** Proposition~\ref{prop:forward} is stated for a scalar $g$, while the display and \eqref{eq:forwardg} allow values in $\mathbb{R}^q$. The repair below holds for scalar $g$ only. Whether to narrow the claim or extend the Proposition is the author's call.
   - **Repair:** replace `So for $\hat\theta\in\Theta_{\tol}(y)$ and a claim $g$,` by `So for $\hat\theta\in\Theta_{\tol}(y)$ and a claim $g$, at the stated level of confidence and to first order in $\tol$,`. Replace `the second step by \eqref{eq:forwardg}.` by `the second step by \eqref{eq:forwardrho}, under the hypotheses of Proposition~\ref{prop:forward}.`

9. **Lemma~\ref{lem:bound}: $g$ is not introduced, and $\sigma$ can fail to exist.**
   - **Used:** \eqref{eq:forwardg} and the last clause use a differentiable $g$ with values in $\mathbb{R}^q$, with inner-product norms, as in Definition~\ref{def:cond}. The proof takes "$\sigma$ the least nonzero singular value of $J$".
   - **Where:** the Lemma's statement and the last step of its proof.
   - **Missing:**
     - The statement names $g$ without introducing it.
     - When $J=0$ there is no nonzero singular value. The case is trivial: $Dg=0$ and $\cond_g=0$ ⟦HAND, unverified⟧.
   - **Repair (statement, on the author's word):** `Let $g$ be as in Definition~\ref{def:cond}, $\theta'\in\Theta_{\tol}(y)$ and $\Delta\theta=\theta'-\theta$.` In the proof, before "let $v_\perp$", add: `If $J=0$ then $Dg=0$ and $\cond_g=0$.`
   - **The rest:** the Lemma's main chain, from $\sigma_{\min}(J_\pi)\|\Delta\pi\|$ to the triangle inequality, is clean. Each step uses only Definition~\ref{def:cond} and first order.

**Checked and found clean.** The claims below were checked by hand ⟦HAND, unverified⟧:
- **The iff chain before the structured backward error:** given the Lipschitz hypothesis and \eqref{eq:residualshift}; see Flagged 6 on wording.
- **The right side of \eqref{eq:structured}:** it is $\partial_\theta F_\theta\,\Delta\theta+o(\|\Delta\theta\|)$ pointwise in $t$.
- **An unstructured residual:** its infinite structured backward error is the convention $\inf\emptyset=\infty$.
- **\eqref{eq:carried}:** under its stated hypotheses, as the Alekseev--Gröbner form. The source itself is unread (its `\CHECK` stands).
- **The shift of $R_\theta$:** exact from its definition. $R_{\theta'}=\sigma W$ under $\theta'$.
- **The second equality of \eqref{eq:pathdistance}:** the algebra $|\sigma^{-1}\partial_\theta F\,\Delta\theta|^2=\Delta\theta^\top\partial_\theta F^\top(\sigma\sigma^\top)^{-1}\partial_\theta F\,\Delta\theta$ holds. The $o$-term assumes enough integrability to pass the limit through $\mathbb{E}_\theta$, and the text does not state it.
- **The Lemma's main chain and its last clause,** apart from Gap 9.
- **The example after the Lemma:** binding function $\theta_1$ and $g=\theta_2^2$. $Dg=(0,2\theta_2)$ vanishes on $\ker J=\mathrm{span}\,e_2$ at $0$ only.
- **"tangent space $\ker J$ where $J$ has constant rank":** this is the constant rank theorem.
- **The first step of the last display of §2.4:** given both points in $\Theta_{\tol}(y)$; see Gap 8 for the confidence level.

## 6. Flagged (reported, not fixed)
1. **$\sigma$ means two things.** It is the noise matrix in §2.2 and the least nonzero singular value of $J$ in the Lemma's proof. This is unchanged from pass 1.
2. **"to first order" before \eqref{eq:sensitivity}:** the display is an exact identity ⟦HAND, unverified⟧. The words qualify its derivation from \eqref{eq:carried}, not the display.
3. **"At zero tolerance it bounds the backward error by $\cond$ times the forward error":** by \eqref{eq:settled} the bounded quantity is $\Delta\pi$, the backward error in the coordinates $\pi$, not $\Delta\theta$.
4. **$\Delta\pi$ is used in \eqref{eq:settled} before it is defined** in \eqref{eq:forward}. Both are inside the Lemma, which was not edited.
5. **$J$ is defined twice for the whole record:** $D\varphi\,\partial_\theta x_\theta$ without noise, and through $I_1$ with noise. How they relate is not said. Gap 5 covers part of this.
6. **(structured) is existential in $\theta'$** ("for some model $\theta'$"). In the iff chain $\theta'$ is fixed, so "\eqref{eq:structured}" there means "\eqref{eq:structured} with this $\theta'$".
7. **Cite command:** the Notes use `\textcite` throughout, following the brief's example. Other sections should match.
8. **The norm on the parameters is not fixed anywhere.** Definition~\ref{def:errors} fixes the norm on the values of $\varphi$, and the paragraph after it gives that norm's unit. Definition~\ref{def:cond} says "the norms come from inner products" but does not name the norm on $\Pi$ or on the values of $g$. $\cond$, \eqref{eq:settled} and the Lemma's last step (the orthogonal part $v_\perp$) depend on it. Every statement leaves it free.
9. **The Fillion entry:** the body sentence said "Backward error analysis reads…". The note credits the reading to Fillion directly. Its Figure~\ref{fig:classical} pointer moved with it. The figure is still cited from §1.
