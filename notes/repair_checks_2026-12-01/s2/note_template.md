reviewed: false

# §2 "The definition": repairs drafted 2026-12-01

These repairs are for `paper/core.tex` §2. The paper itself is not edited. Each repair is an exact old→new pair.
- **Gaps:** from `notes/prose_pass_2026-11-30/pass2/B_s2.record.md` (Gaps 1–9, Flagged) and `notes/prose_pass_2026-11-30/B_s2.cuts.md` (Flagged).
- **Scripts:** in `/tmp/s2_repairs/`. Each was run under `perl -e 'alarm shift; exec @ARGV' 120 python3 …`.
- **Pair mechanics:** `pairs.py` holds all the pairs, and the blocks below are generated from it.
  - Each old string occurs exactly once in core.tex (Python `count == 1`).
  - The 13 old spans are pairwise disjoint.
  - All 13 apply together, and each new string is unique afterwards.
  - The repaired copy (`/tmp/s2_repairs/core_repaired.tex`) built with xelatex, biber, xelatex ×2. It came to 22 pages, with no errors and no undefined references or citations.
- **Hand checks** are flagged ⟦HAND⟧. None has been checked by anyone other than the drafter.

Count: **10 gaps, 13 pairs.** Five statements are false as worded: Gaps 2, 3, 6 (on one reading) and 8, plus the second half of Gap 9.

---

## Gap 1. The start term of eq:sensitivity

**Type.** A step is missing from the derivation. The display is true.
- \eqref{eq:carried} assumes $\hat x(0)=x_\theta(0)$. Applied to $\hat x=x_{\theta'}$, it gives only the integral term.
- The term $U_\theta(t,0)\,\partial_\theta x_\theta(0)$ comes from moving the start, which the text never states.
- The words "to first order" qualify the derivation, not the exact display (Flagged 2). The repair drops them and says "So".

**Counterexample to deriving it from eq:carried alone.** Let a parameter move only the start ($\theta_3$ below).
- Its residual is $0$, so \eqref{eq:carried} would give no change.
- The true change is $U(t,0)$ times the change of start.

{R1}

**Check ⟦HAND⟧.**
- Take $\hat x=x_{\theta'}$ with $x_{\theta'}(0)=x_\theta(0)$.
- Its residual in $\theta$ is $F_{\theta'}(x_{\theta'})-F_\theta(x_{\theta'})$, which is structured.
- Then \eqref{eq:carried} gives $x_{\theta'}(t)-x_\theta(t)=\int_0^tU_\theta(t,s)\,[\partial_\theta F_\theta(x_{\theta'}(s))\Delta\theta+o]\,ds$, with $U_\theta$ along $x_{\theta'}$.
- As $\Delta\theta\to0$, $U_\theta$ along $x_{\theta'}$ tends to $U_\theta$ along $x_\theta$. This needs $F$ to be $C^1$ jointly, the hypothesis R1 adds.
- A change $\delta$ of the start alone moves $x_\theta(t)$ by $U_\theta(t,0)\delta+o(\delta)$, by the definition of $U$.
- Adding the two gives the display.

**Check (Python, `c1_sensitivity.py`).**
- Setting: $\dot x=-\theta_1x+\theta_2x^2$, $x(0)=\theta_3$, $\theta=(1,0.5,0.4)$, $t=2$.
- $U(t,s)=\exp\int_s^tF'(x)$ along $x_\theta$.

| | $\theta_1$ | $\theta_2$ | $\theta_3$ |
|---|---|---|---|
| central finite difference | −0.14030782 | 0.02737142 | 0.19784706 |
| integral term | −0.14030782 | 0.02737142 | 0 |
| start term $U(t,0)\,\partial_\theta x(0)$ | 0 | 0 | 0.19784706 |

- **Integral plus start term:** largest error $6.6\times10^{-11}$.
- **Integral term alone:** off by $0.198$ in $\theta_3$.
- **A start-only change of $10^{-3}$:** the residual is $0$. The true change is $1.9795\times10^{-4}$, against $U(t,0)\cdot10^{-3}=1.9785\times10^{-4}$.

---

## Gap 2. eq:carried "path by path" with noise

**Type.**
- **No source.** The sentence cites nothing.
- **False as worded.** $U_\theta$ is defined in the noiseless paragraph as the derivative of the solution of $\dot x=F_\theta(x)$. With that $U_\theta$ the identity fails for a nonlinear drift.
- **What holds.** It holds with $U_\theta$ the derivative of the *noisy* flow on that path, almost surely. The source is below.

**The source, read at the page.** Hudde, Hutzenthaler, Jentzen, Mazzonetto, *On the Itô–Alekseev–Gröbner formula for stochastic differential equations*, arXiv:1812.09857v2 (27 May 2024). Read from `notes/literature/hudde_2018_ito_alekseev_groebner/hudde_2018_ito_alekseev_groebner_arxiv_1812.09857.pdf`.
- **Pages read:** PDF pages 1–3. Theorem 1.1 is on **p. 2**. Remark (i) after it is on **p. 3**.
- **Transcription:** made from the rendered page image. It was then checked against the PDF text layer (`pdftotext -f 2 -l 3`). The text layer agrees on these points:
  - $q\in[0,\frac p2-2)$;
  - the exponents $\frac{4p}{p-2(q+2)}$ and $\frac{2p}{p-2(q+2)}$ and the index order $r\le s\le t$ in (6);
  - "adapted" for $X$ and "predictable" for $A$, $Y$ and $B$;
  - the two filtrations.

  Notation is as on the page.

> **Theorem 1.1** (Itô–Alekseev–Gröbner formula). Let $d,m,k\in\mathbb N$, $T,c\in(0,\infty)$, $p\in(4,\infty)$, $q\in[0,\frac p2-2)$, $\xi\in\mathbb R^d$, let $(\Omega,\mathcal F,\mathbb P)$ be a probability space, let $W:[0,T]\times\Omega\to\mathbb R^m$ be a standard Brownian motion with continuous sample paths, let $\mathcal N=\{A\in\mathcal F:\mathbb P(A)=0\}$, let $\mu\in C([0,T]\times\mathbb R^d,\mathbb R^d)$, $\sigma\in C([0,T]\times\mathbb R^d,\mathbb R^{d\times m})$, let $X^{\cdot}_{\cdot,\cdot}=(X^x_{s,t})_{s\in[0,t],t\in[0,T],x\in\mathbb R^d}:\{(s,t)\in[0,T]^2:s\le t\}\times\mathbb R^d\times\Omega\to\mathbb R^d$ be a continuous random field, assume that for all $s\in[0,T]$, $\omega\in\Omega$ it holds that $(\mathbb R^d\ni x\mapsto X^x_{s,T}(\omega)\in\mathbb R^d)\in C^2(\mathbb R^d,\mathbb R^d)$, assume that for all $\omega\in\Omega$ it holds that $\frac{\partial^2}{\partial x^2}X^{\cdot}_{\cdot,T}(\omega)\in C([0,T]\times\mathbb R^d,L^{(2)}(\mathbb R^d,\mathbb R^d))$, assume that for all $s\in[0,T]$, $x\in\mathbb R^d$ the stochastic process $[s,T]\times\Omega\ni(t,\omega)\mapsto X^x_{s,t}(\omega)\in\mathbb R^d$ is $(\mathfrak S(\mathcal N\cup\mathfrak S(W_r-W_s:r\in[s,t])))_{t\in[s,T]}$-adapted, assume that for all $s\in[0,T]$, $t\in[s,T]$, $x\in\mathbb R^d$ it holds $\mathbb P$-a.s. that
> (3) $X^x_{s,t}=x+\int_s^t\mu(r,X^x_{s,r})\,dr+\int_s^t\sigma(r,X^x_{s,r})\,dW_r$,
> assume that for all $s\in[0,T]$, $t\in[s,T]$, $x\in\mathbb R^d$ it holds $\mathbb P$-a.s. that $X^{X^x_{s,t}}_{t,T}=X^x_{s,T}$, let $A,Y:[0,T]\times\Omega\to\mathbb R^d$, $B:[0,T]\times\Omega\to\mathbb R^{d\times m}$ be $(\mathfrak S(\mathcal N\cup\mathfrak S(W_r:r\in[0,t])))_{t\in[0,T]}$-predictable stochastic processes, assume that $Y$ has continuous sample paths, assume that $\int_0^T\mathbb E[\|A_s\|^p_{\mathbb R^d}+\|Y_s\|^p_{\mathbb R^d}+\|B_s\|^p_{L(\mathbb R^m,\mathbb R^d)}]\,ds<\infty$, assume that for all $t\in[0,T]$ it holds $\mathbb P$-a.s. that
> (4) $Y_t=\xi+\int_0^tA_s\,ds+\int_0^tB_s\,dW_s$,
> assume that
> (5) $\sup_{s,t\in[0,T],s\le t}\mathbb E\bigl[\|\mu(t,X^{Y_s}_{s,t})\|^p_{\mathbb R^d}+\|\sigma(t,X^{Y_s}_{s,t})\|^p_{L(\mathbb R^m,\mathbb R^d)}\bigr]<\infty$,
> assume that
> (6) $\sup_{r,s,t\in[0,T],r\le s\le t}\mathbb E\Bigl[\|X^{X^{Y_r}_{r,s}}_{t,T}\|^p_{\mathbb R^d}+\|\frac{\partial}{\partial x}X^{X^{Y_r}_{r,s}}_{t,T}\|^{\frac{4p}{p-2(q+2)}}_{L(\mathbb R^d,\mathbb R^d)}+\|\frac{\partial^2}{\partial x^2}X^{X^{Y_r}_{r,s}}_{t,T}\|^{\frac{2p}{p-2(q+2)}}_{L^{(2)}(\mathbb R^d,\mathbb R^d)}\Bigr]<\infty$,
> and let $f\in C^2(\mathbb R^d,\mathbb R^k)$ satisfy that for all $x\in\mathbb R^d$ it holds that
> (7) $\max\bigl\{\frac{\|f(x)\|_{\mathbb R^k}}{1+\|x\|_{\mathbb R^d}},\|f'(x)\|_{L(\mathbb R^d,\mathbb R^k)},\|f''(x)\|_{L^{(2)}(\mathbb R^d,\mathbb R^k)}\bigr\}\le c(1+\|x\|^q_{\mathbb R^d})$.
> Then the stochastic process $\bigl(f'(X^{Y_r}_{r,T})\frac{\partial}{\partial x}X^{Y_r}_{r,T}(\sigma(r,Y_r)-B_r)\bigr)_{r\in[0,T]}$ is Skorohod-integrable and it holds $\mathbb P$-a.s. that
> (8) $f(X^{Y_0}_{0,T})-f(Y_T)=\int_0^Tf'(X^{Y_r}_{r,T})\frac{\partial}{\partial x}X^{Y_r}_{r,T}\bigl(\mu(r,Y_r)-A_r\bigr)dr+\int_0^Tf'(X^{Y_r}_{r,T})\frac{\partial}{\partial x}X^{Y_r}_{r,T}\bigl(\sigma(r,Y_r)-B_r\bigr)\delta W_r$
> $\quad+\frac12\sum_{i,j=1}^d\int_0^T\bigl(\sigma(r,Y_r)[\sigma(r,Y_r)]^*-B_r[B_r]^*\bigr)_{i,j}\Bigl(f''(X^{Y_r}_{r,T})\bigl(\frac{\partial}{\partial x}X^{Y_r}_{r,T}e^{(d)}_i,\frac{\partial}{\partial x}X^{Y_r}_{r,T}e^{(d)}_j\bigr)+f'(X^{Y_r}_{r,T})\frac{\partial^2}{\partial x^2}X^{Y_r}_{r,T}(e^{(d)}_i,e^{(d)}_j)\Bigr)dr.$

The source covers computed trajectories itself. P. 3 has two lists with an item (i). The one quoted is in the list of possible applications, after "Theorem 1.1 can be applied to any approximation of an SDE which is an Itô process with respect to the same Wiener process driving the SDE", gives as item (i):
> "strong convergence rates for time-discrete numerical approximations of SDEs (e.g., the Euler–Maruyama approximation with $N\in\mathbb N$ time discretization steps is given by $A_t=\mu(\frac{kT}{N},Y_{\frac{kT}{N}})$ and $B_t=\sigma(\frac{kT}{N},Y_{\frac{kT}{N}})$ for all $t\in[\frac{kT}{N},\frac{(k+1)T}{N})$, $k\in\mathbb N_0\cap[0,N)$)".

**Does it cover the paper's case? Yes ⟦HAND⟧.**
- **The setting.** Additive noise means $\mu(r,x)=F_\theta(x)$ and $\sigma(r,x)=\sigma$, a constant matrix. Take $k=d$ and $f=\mathrm{id}$.
- **(7) holds** with $c=1$ and $q=0$:
  - $\|x\|/(1+\|x\|)\le1\le2$;
  - $\|f'\|=1$;
  - $f''=0$.
- **The exponent.** $q=0<p/2-2$ holds because $p>4$.
- **The computed trajectory.** It is driven by the same noise, so $B_r=\sigma$ (Euler–Maruyama: $B_t=\sigma(\cdot)=\sigma$).
- **The noise terms vanish.** $\sigma(r,Y_r)-B_r=0$, so the Skorohod integrand is $0$ and the Skorohod integral vanishes. $\sigma\sigma^*-B_rB_r^*=0$, so the second-order term vanishes.
- **What (8) becomes:** $X^{Y_0}_{0,T}-Y_T=\int_0^T\frac{\partial}{\partial x}X^{Y_r}_{r,T}\bigl(F_\theta(Y_r)-A_r\bigr)dr$ $\mathbb P$-a.s.
- **The sign matches the paper.** Write $r_\theta(r)=A_r-F_\theta(Y_r)$, which is "what is left after the noise": $dY-F_\theta(Y)\,dt-\sigma\,dW$. Then $Y_T-X^{Y_0}_{0,T}=\int_0^TU_\theta(T,r)\,r_\theta(r)\,dr$, which is \eqref{eq:carried} with $\hat x=Y$.
- **The start.** $X^{Y_0}_{0,T}$ is the exact solution from the computed trajectory's start. That is the "from the same start" in R2.
- **What $U_\theta$ is.** $U_\theta(T,r)=\frac{\partial}{\partial x}X^{x}_{r,T}\big|_{x=Y_r}$ is the derivative of the **noisy** flow, started at time $r$ at $Y_r$.
- **The time.** The theorem fixes $T$, and the statement holds $\mathbb P$-a.s. for that $T$. Applied at each $t$ it gives "almost surely at each time".
- **Hypotheses the paper does not state:**
  - $x\mapsto X^x_{s,T}$ is $C^2$, with $\partial_x^2X$ continuous;
  - $A$ and $Y$ are predictable, and $Y$ has continuous paths;
  - $p$-th moments of $A$, $Y$ and $B$ are integrable;
  - (5) and (6) hold for some $p>4$.
- **When the hypotheses are met ⟦HAND, unverified⟧.** For additive noise the flow solves a random ODE $\dot Z=F(Z+\sigma W(t))$. So $F\in C^2$ gives a $C^2$ flow. Moment bounds hold, for example, for $F$ with bounded derivatives.

{R2}

{R3}

**Check (Python, `c2_pathwise_noise.py`).**
- **Setting:** $dX=F(X)\,dt+0.5\,dW$, $x_0=0.3$, $T=2$.
- **The computed trajectory:** Euler–Maruyama with step $0.1$, taken as the Itô process with $A_r=F(Y_{k\tau})$ and the same $W$.
- **The flows:** the exact and the variational flows from every $(r,Y_r)$ were integrated by RK4 for $Z=X-\sigma W$, with $W$ linear between fine nodes. The fine grid has $M$ steps per Euler step, refined from one Brownian path.
- **What is compared:** LHS $=Y_T-X_T$ against RHS $=\int U(T,r)\,r_\theta(r)\,dr$, with $U$ from the noisy flow and from the noiseless flow.

Nonlinear $F=x-x^3$:

| seed | $M$ | $Y_T-X_T$ | RHS, noisy $U$ (error) | RHS, noiseless $U$ (error) |
|---|---|---|---|---|
| 1 | 25 | −3.6804e−2 | −3.6672e−2 (1.3e−4) | −1.2827e−2 (2.4e−2) |
| 1 | 100 | −3.4582e−2 | −3.4546e−2 (3.6e−5) | −1.2513e−2 (2.2e−2) |
| 1 | 400 | −3.4887e−2 | −3.4878e−2 (9.6e−6) | −1.2992e−2 (2.2e−2) |
| 2 | 400 | +4.6818e−2 | +4.6823e−2 (4.7e−6) | +3.2099e−2 (1.5e−2) |
| 3 | 400 | +1.4010e−2 | +1.4030e−2 (1.9e−5) | +1.0284e−2 (3.7e−3) |

- **Noisy $U$:** the error falls by about 4 each time $M$ grows by 4, so it is first order in the fine step.
- **Noiseless $U$:** the error stays at 27–64% of the left side whatever $M$ is. That is the counterexample to the sentence as worded.
- **Scope of this check.** With $W$ linear between fine nodes, it computes the deterministic formula on a smoothed path, refined. It separates the noisy $U$ from the noiseless one. It is not an independent test of the theorem; the theorem is the source.
- **OU ($F=-x$):** both $U$ agree, since $U=e^{-(t-s)}$ either way. The errors are $1.0\times10^{-6}$, $6.4\times10^{-8}$ and $4.0\times10^{-9}$ (seed 1). OU cannot tell the two readings apart.

---

## Gap 3. eq:pathdistance omits the initial law

**Type.** False as worded for a stationary record.
- Girsanov's theorem gives the displayed value for the path law **given $X(0)$**.
- The stationary initial laws differ, and the unconditional relative entropy adds $\mathrm{KL}(\pi_\theta\|\pi_{\theta'})$. That term is $O(1)$ in $T$ and $O(\|\Delta\theta\|^2)$.

**Counterexample and check (Python, `c3_initial_law.py`).** Independent route: the exact relative entropy of the sampled stationary Gaussian Markov chain, the initial law plus $n$ transition terms, with $h\to0$. Girsanov is not used.
- **Setting:** OU $dX=-\theta X\,dt+0.5\,dW$ with $\theta=1$ and $\theta'=1.3$.
- **Initial term:** $\mathrm{KL}(N(0,\tfrac{\sigma^2}{2\theta})\|N(0,\tfrac{\sigma^2}{2\theta'}))=\tfrac12(1.3-1-\ln1.3)=0.018818$.

| $T$ | exact sampled-path KL ($h=10^{-4}$) | of which initial | conditional | the display $T\Delta\theta^2/(4\theta)$ |
|---|---|---|---|---|
| 1 | 0.041318 | 0.018818 | 0.022500 | 0.022500 |
| 10 | 0.243818 | 0.018818 | 0.225000 | 0.225000 |
| 50 | 1.143818 | 0.018818 | 1.125000 | 1.125000 |

The conditional part equals the display to six decimals. The display misses the whole KL by 46% at $T=1$. The same holds at $h=10^{-3}$.

{R4}

⟦HAND⟧
- Chain rule of relative entropy: $\mathrm{KL}(P_\theta\|P_{\theta'})=\mathrm{KL}(\pi_\theta\|\pi_{\theta'})+\mathbb E_{\pi_\theta}\mathrm{KL}(P^x_\theta\|P^x_{\theta'})$.
- The second term is $\frac T2\mathbb E_\theta|\sigma^{-1}(F_{\theta'}-F_\theta)|^2$ by Girsanov and stationarity. This assumes a Novikov-type condition, which is not stated (see the end).
- The alternative repair keeps the unconditional law and adds "$+\,\mathrm{KL}(\pi_\theta\|\pi_{\theta'})$, which does not grow with $T$". "Given $X(0)$" was chosen as the smaller change. It also agrees with "the information about a forgotten start stops growing" in §4.2.

**The paper's own check agrees with R4.**
- `notes/check_residual_with_noise.py` accumulates the Girsanov log-likelihood ratio along each path from a stationary start. It adds no initial-density term.
- So its mean, $1.18\pm0.09$ against $1.125$ (Table `tab:checks`), estimates the relative entropy **given $X(0)$**.
- Its docstring says "for a stationary start". The code path is conditional, which is R4's wording.
- The unconditional target would be $1.144$, also within its error, so the run cannot tell the two apart.

---

## Gaps 4 and 5. The whole-record display after Lemma 1

**Type.** Hypotheses are missing; they hold only by context.
- **$\Delta\varphi(\theta)=-\int U_\theta r_\theta$** is \eqref{eq:carried}. It needs no noise, so that $\Psi(\theta)$ is the trajectory, and $\hat x(0)=x_\theta(0)$.
- **The noise identity** needs the hypotheses of \eqref{eq:pathdistance}:
  - drift parameters;
  - the whole state;
  - a stationary record;
  - after R4, given $X(0)$.
- §2.1 lets the parameters include the start, which \eqref{eq:pathdistance} excludes.

**Check ⟦HAND⟧.**
- **R5:** With no noise, $\Psi(\theta)$ is the trajectory $x_\theta$, so $\Delta\varphi(\theta)=x_\theta-\hat x$ at the record times. With $\hat x(0)=x_\theta(0)$ and a $C^1$ curve, \eqref{eq:carried} gives $-\int U_\theta r_\theta$.
- **R6:** With noise, the unit of the norm is set by \eqref{eq:pathdistance}. That display holds only under its hypotheses, which R6 now names.

**Counterexample (Python, `c4_to_c7.py`).**
- **Setting:** $\dot x=\theta x$, $\theta=0.5$, a record from $\hat\theta=0.6$, $t=2$.
- **Same start, $\hat x(0)=x_\theta(0)=1$:** $\Delta\varphi=-0.601835$ and $-\int U r=-0.601835$ (difference $5\times10^{-14}$).
- **Different start, $\hat x(0)=1.1$:** $\Delta\varphi=-0.933847$ but $-\int U r=-0.662019$.
- **$J$ by \eqref{eq:sensitivity}:** $t x_0e^{\theta t}=5.436564$; the finite difference is also $5.436564$.
- **The noise clause:** checked by Gap 3's numbers. The display equals the KL only given $X(0)$.

{R5}

{R6}

---

## Gap 6. "A claim $g$ is the same across them exactly when $Dg$ vanishes on $\ker J$"

**Type.** Ambiguous. It is false on the reading "constant on $\Theta_0(y)$".
- **Read pointwise and to first order:** true ⟦HAND⟧.
- **Read as "$g$ takes one value on $\Theta_0(y)$ near $\theta$":** the "if" direction fails.

**Counterexample.** The paper's own: binding function $\theta_1$ and $g=\theta_2^2$ at $\theta=0$.
- $Dg(0)=(0,0)$ vanishes on $\ker J=\mathrm{span}\,e_2$.
- On $\Theta_0=\{\theta_1=0\}$, $g(0,s)=s^2$ is not constant.
- Python: $g(0,s)-g(0,0)=10^{-2},10^{-4},10^{-6}$ at $s=10^{-1},10^{-2},10^{-3}$. It is second order, so it is "the same to first order".

{R7}

---

## Gap 7. $\theta^*\in\Theta$ is presupposed

**Type.** An assumption is unstated. $\theta^*$ first appears here, and the sentence states as a fact that the system's regularity is $\Psi(\theta^*)$.

**Example (Python).**
- **Setting:** model $N(\theta,1)$ with $\Theta=(-\infty,0)$, system $N(1,1)$, $n=100$, tol $0.196$.
- **Result:** $\Theta_{\tol}(y)$ is empty in $200000/200000$ replicates.
- **Consequence:** there is no $\theta^*$, and the display that follows bounds nothing.

⟦HAND⟧ With the system in the class, $y$ is a draw from $\Psi(\theta^*)$. The tolerance statement $\|\varphi(y)-\varphi(\Psi(\theta^*))\|\le\tol$ is then a statement about that draw. Without it, $\theta^*$ is undefined.

{R8}

---

## Gap 8. The "Every backward error" display

**Type.** False as worded. Three things are missing:
- the confidence level of its first step;
- first order in $\tol$;
- the neighbourhood hypotheses of the bound.

The display cites \eqref{eq:forwardg}, which is pointwise in $\Delta\theta$ with $\cond_g$ taken at one point. A supremum over $\Theta_{\tol}(y)$ needs \eqref{eq:forwardrho}: constant rank, connected level sets, and $\cond_g$ maximised over a neighbourhood.

**Counterexamples (Python, `c4_to_c7.py`), with $\tol=0.01$.**
- **(i) Binding function $\theta_1$ on $(-1,1)^2$, $g=\theta_2^2$, $\hat\theta=0$:**
  - $\cond_g(\hat\theta)=0$, so the right side is $0$.
  - $\sup|g-g'|$ over $\Theta_{\tol}$ is $1.000$.
- **(ii) Binding function $\theta^2$ on $\Theta=\mathbb R\setminus\{0\}$ (open), $g=\theta$, $\varphi(y)=1$:**
  - $J$ has constant rank 1 everywhere, and $\ker J=0$, so the pointwise condition holds everywhere.
  - The diameter of $g$ over $\Theta_{\tol}$ is $2.00998$, against $2\max\cond_g\,\tol=0.01005$. The level sets are disconnected.
  - On $\Theta=(0,\infty)$ the diameter is $0.0100001\le0.0100504$.
- **(iii) Confidence:** $y\sim N(\theta^*,1/n)$, $n=100$, $\tol=1.96/\sqrt n$. Then $\theta^*\in\Theta_{\tol}(y)$ in $0.9501$ of $2\times10^5$ replicates. The first step holds only at that level.

{R9}

{R10}

A shorter variant of R10 is "the second step by \eqref{eq:forwardrho}, under its hypotheses." That relies on the reader finding the hypotheses in Proposition `prop:forward`, two sections on. The choice is the author's.

**Check ⟦HAND⟧.** Under R10's hypotheses:
- The constant rank theorem gives connected level sets with tangent space $\ker J$. $Dg$ vanishes there, so $g$ is a function of the value of the binding function, with differential at most $\cond_g$.
- Two points of $\Theta_{\tol}(y)$ have values within $2\tol$ of each other.
- So $|g(\theta)-g(\theta')|\le2\cond_g\tol$ to first order in $\tol$.
- The first step needs $\theta^*\in\Theta_{\tol}(y)$, which holds at the confidence level.

**Scope.**
- Proposition `prop:forward` is stated for a scalar $g$, so R9 narrows the claim to "a scalar claim".
- ⟦HAND, unverified⟧ The proof of \eqref{eq:forwardrho} extends to $\mathbb R^q$ with the operator norm, to first order. That extension would be a change to the Proposition, which is out of scope.
- R10 states the hypotheses inline. Proposition `prop:forward` comes later and is framed in reduction coordinates, which its bound does not use.

---

## Gap 9. Lemma 1: $g$ not introduced; $\sigma$ undefined at $J=0$; $\sigma$ also names the noise matrix

**Type.**
- **$g$:** used without being introduced.
- **The proof:** it has a hole. At $J=0$ there is no nonzero singular value. The conclusion still holds there, since $Dg=0$ and $\cond_g=0$ ⟦HAND⟧.
- **The symbol clash:** σ also names the noise matrix. The singular value is renamed $\eta$; `grep -F '\eta'` finds 0 uses in core.tex. `\sigma_{\min}` is left alone.

{R11}

{R12}

⟦HAND⟧
- **R11:** \eqref{eq:forwardg} and the last clause use $g$ and $\cond_g$ exactly as Definition `def:cond` gives them. Pointing there adds no hypothesis.
- **R12:** in the case $J=0$, $\ker J$ is the whole space, so "$Dg$ vanishes on $\ker J$" gives $Dg=0$. Then $\cond_g=\sup\{0\}=0$.
- **R12, the case $J\neq0$:** $\|Jv\|=\|Jv_\perp\|\ge\eta\|v_\perp\|$, which is the step unchanged.

**Check (Python, `c4_to_c7.py`).**
- **2000 random rank-2 $J\in\mathbb R^{3\times5}$, with $Dg=MJ$:** the largest $\cond_g/(\|Dg\|/\eta)$ is $1.0000$, so the bound is never exceeded and is attained.
- **One case:** $\cond_g=1.16866$, and the sampled supremum over $2\times10^5$ directions is also $1.16866$.
- **$J=0$:** there are no nonzero singular values. $Dg$ vanishing on $\ker J=\mathbb R^n$ forces $Dg=0$, so $\cond_g=0$.

---

## Gap 10. No norm on the parameters is fixed

**Type.** Undefined: the quantities depend on a choice that is not stated. Precisely:
- **$\cond=1/\sigma_{\min}(J_\pi)$ and \eqref{eq:settled}** depend on the norm on $\Pi$.
- **$\cond_g$ of \eqref{eq:condg}** depends only on the norms on the values of $\varphi$ and $g$. \eqref{eq:condg} names no norm on $\Theta$ ⟦HAND⟧, so it is invariant under any invertible linear change of parameter coordinates. With $v=L\tilde v$, the constraint $\|JL\tilde v\|\le1$ ranges over the same $v$, and $DgL\tilde v=Dg\,v$.
- **The proof of Lemma 1** uses $v_\perp$, $\|Dg\|$ and $\eta$, which need an inner product on $\Theta$. Its conclusion does not depend on which.

**Check (Python).**
- **Rescaling the second coordinate of $\Pi$ by 1000:** $\cond$ goes from $1.3563$ to $0.9484$.
- **$\cond_g$:** it stays $2.068837$ under the same rescaling and under a random linear change of coordinates.

{R13}

This edits Definition `def:cond` minimally, at the gap only.

---

## Not repaired

- **Flagged 3** (B_s2.record): "At zero tolerance it bounds the backward error by $\cond$ times the forward error". The bounded quantity is $\Delta\pi$, not $\Delta\theta$. This is a wording point and was not asked for.
- **Flagged 4:** $\Delta\pi$ is used in \eqref{eq:settled} before \eqref{eq:forward} defines it. It sits inside Lemma 1, which is not a listed gap.
- **Flagged 5:** $J$ is defined twice for the whole record (noise and no noise). R6 states the hypotheses of the noisy one. How the two relate is not written.
- **Flagged 6:** \eqref{eq:structured} is existential in $\theta'$, and the iff chain fixes $\theta'$. This is wording.
- **Flagged 7 and 9:** the cite command and the Fillion entry are editorial.
- **Integrability:** the $o(\|\Delta\theta\|^2)$ in \eqref{eq:pathdistance} needs it, and Girsanov needs a Novikov-type condition. Neither is stated.
- **The same uses outside §2:**
  - §3.7's display $\operatorname{diam}g(\Theta_{\tol}(y))\le2\cond_g\tol$ "by \eqref{eq:forwardg}" has the same gap as Gap 8.
  - The Conclusion's "bounds the backward error of a claim $g$ by $2\cond_g\tol$" relies on Proposition `prop:forward` and is fine as worded. §3.7 should cite \eqref{eq:forwardrho} under its hypotheses.
- **The vector-valued claim in the "Every backward error" display:** R9 narrows it to scalar $g$ rather than extend Proposition `prop:forward`. Extending it is the author's call.
- **The `\CHECK` on the Alekseev–Gröbner (2) entry:** left as is. Its unread items are the original papers and Hairer–Nørsett–Wanner. Only Theorem 1.1, remark (i) and (2) of Hudde et al. were read here.
- **The Dupuis locator.** The Notes credit \eqref{eq:pathdistance} to \textcite[(A.8)--(A.9)]{dupuis2015}. The source is not in `notes/literature/` and was not read, so the locator is unverified against R4's wording "given $X(0)$". It may want a `\CHECK`.
- **The docstring of `notes/check_residual_with_noise.py`:** it says "for a stationary start" while computing the conditional quantity (see under Gap 3).
