reviewed: false

# Text cut from `paper/core.tex` in the content-cut pass of 2026-12-03

Verbatim LaTeX of every passage removed or shortened. Where it was is in each heading. The checks tables (old §A.6) are in `notes/CHECKS.md`, not here. Record of the pass: `notes/STRUCTURE_PASS_2026-12-03.md`, "Pass 2".

## §2.6 Class-level claims as tests (merged with §2.7 into one subsection)

Whole old subsection, verbatim. Removed: the heading, the $H_0$/$H_1$ display and the sentence "The class is identified; the full model that realises it is still a fibre." The rest stays, joined.

```latex
\subsection{Class-level claims as tests}\label{sub:ex6}
At $\epsilon=0$ with $\Lambda$ injective a discrete functional $g$, such as bistability or the number of basins, is identified if $g\in\mathcal{A}_\rho$ (Proposition~\ref{prop:target}). Estimating it from a finite record is a hypothesis test
\[
H_0:\ g(\theta)=g_0\quad\text{against}\quad H_1:\ g(\theta)=g_1,\qquad\text{with statistic }\varphi\text{ and a surrogate null},
\]
whose null is the reduced model with the class removed. The class is identified; the full model that realises it is still a fibre.
Such a test needs its power at the record lengths used. For $T$ independent blocks and simple hypotheses $c=c_0$ against $c=c_1$, the best exponent in $T$ of the average error over all tests is the Chernoff information between $\Lambda(c_0)$ and $\Lambda(c_1)$ for one block \CHECK{Chernoff 1952; Cover and Thomas 2006, Thm~11.9.1: recalled, unread}.
```

## §2.7 The fibre as a prediction (merged into §2.6)

Whole old subsection, verbatim. Removed: the heading; "in a model directly and in a real system through its parts"; "The prediction has content for a claim that is not a reduced observable: the record under another condition, or a response.". The two displays stay.

```latex
\subsection{The fibre as a prediction}\label{sec:content}\label{sub:ex7}
A theory that regards the many-to-one as a virtue holds that the degeneracy manifold, the fibre, confers robustness. For reduced observables $\varphi$ with $D\varphi'$ injective it predicts
\begin{equation}
v\in\ker D\rho(\theta)\ \Rightarrow\ \frac{d}{dt}\,\varphi\bigl(\Psi(\theta+tv)\bigr)\Big|_{t=0}=O(\epsilon),\qquad
v\notin\ker D\rho(\theta)\ \Rightarrow\ \frac{d}{dt}\,\varphi\bigl(\Psi(\theta+tv)\bigr)\Big|_{t=0}\neq0 .
\label{eq:kernelprediction}
\end{equation}
Acting on $\theta$ tests it: in a model directly and in a real system through its parts. A single record never does. The prediction has content for a claim that is not a reduced observable: the record under another condition, or a response. By \eqref{eq:algebra} the diameter \eqref{eq:diam} of $g$ is zero over every fibre exactly when $g\in\mathcal{A}_\rho$. With no leak and $\Lambda$ injective the fibre is the set of parameters observationally equivalent to $\theta$ (Proposition~\ref{prop:target}), and $g$ of it is the identification region of the claim. That the details make no difference to $g$ then reads, against an allowance $m$,
\[
\operatorname{diam}\,g\bigl(\rho^{-1}(\rho(\theta))\bigr)\le m .
\]
```

## §5 Limits, item 3 "Which model is fitted"

Whole old item, verbatim. The bias display, its scope ("for $g\in\mathcal{A}_\rho$", the slice $k=k_0$), the shrinking-misspecification and full-rank locators and "not decided here" stay in the item; the fixed-size sentence and its two locators (§8, p. 914; §5.5, pp. 907–908) moved to the Notes of §4.3.

```latex
\item \emph{Which model is fitted.} Proposition~\ref{prop:forward} concerns a fit of the full model. If the reduced model is fitted instead, the part of the leak that a change of the reduced coefficients imitates leaves the forward error alone and displaces the fitted claim. In the focused information criterion \eqref{eq:fic}, that displacement is the narrow model's bias:
\[
\omega^{\top}(k-k_0)=\epsilon\,D_{\mathcal{C}}g\,A^{-1}C^{\top}(k-k_0)\qquad\text{for }g\in\mathcal{A}_\rho .
\]
This is exact when the reduced model is the slice $k=k_0$ of the full one on which the leak vanishes; a reduced model need not be such a slice. The criterion's asymptotics hold the model fixed, let the misspecification shrink as the inverse square root of the sample size \parencite[(2.1)]{claeskens2003} and take an information matrix of full rank \parencite[\S2.1, p.~901]{claeskens2003}; here it is singular at $\epsilon=0$. A misspecification of fixed size lies outside them, and modelling bias then dominates once the sample is large \parencite[\S8, p.~914]{claeskens2003}, except for a focus linear in the mean parameters of a linear regression model, where the criterion's formula (3.1) gives the mean squared error exactly at every sample size \parencite[\S5.5, pp.~907--908]{claeskens2003}. Whether the criterion's asymptotics cover $\epsilon\to0$ for a leak nonlinear in $k$ is not decided here.
```

## Appendix A.1 Example S, the logistic paragraph

Whole old paragraph, verbatim. Cut to one sentence; the modified equation and "it asks nothing of the form of the residual" are gone.

```latex
Euler's scheme on $\dot x=\theta x(1-x)$ follows, to first order in $\tau$, the equation $\dot x=\theta x(1-x)-\tfrac{\tau}{2}\theta^{2}x(1-x)(1-2x)$. No change of $\theta$ makes the added term. The residual is not structured, and the best model in the family leaves $62\%$ of the forward error (Table~\ref{tab:checks}). Equation \eqref{eq:carried} holds for it all the same, for a continuously differentiable curve through the record and numerically for the polygon (Table~\ref{tab:checks}): it asks nothing of the form of the residual.
```

## Appendix A.5, Table tab:examples: the two Example A cells and the caption

Old cells and caption sentence, verbatim. The cells now hold the folded content of the two paragraphs below.

```latex
\S\ref{sub:ex4} Two conditions & See below. &
...
\S\ref{sub:ex5} Information about the fibre & See below. &
...
\caption{The three examples against the sections of the body. Two entries for A are longer and follow the table.}
```

## Appendix A.5, paragraph "A, two conditions" (after Table tab:examples)

Whole paragraph, verbatim. Folded into the grid cell "Two conditions" for A, which keeps $\rho_2$, the matrix $R$ with its rank and kernel, the identification of $a$ and $b$ with sign, the caveat on the time rescaling, "$\gamma$ enters none of the $\rho_k$" and the calibration of the unit of $z$. Removed: the reduced equation of the second condition, "fixed-point positions alone give $a$ and $\varepsilon_0/b$", "so relaxation rates or autocorrelations are needed too", "and the reduced model only at $O(1/\gamma)$ through \eqref{eq:correction}", the $a$, $b$ display (now inline).

```latex
\paragraph{A, two conditions (\S\ref{sub:ex4}).}
Add a second condition in which a known input $u$ drives the fast variable: $\dot z=-\gamma(z-ax^2-u)$. Then $z\approx ax^2+u$ and
\[
\dot x=(\varepsilon_0-bu)\,x-ab\,x^3,\qquad \rho_2(\theta)=(\varepsilon_0-bu,\;ab).
\]
In the coordinates $(\varepsilon_0,a,b,\gamma)$ the stacked Jacobian and its kernel are
\[
R=\begin{bmatrix}1&0&0&0\\0&b&a&0\\1&0&-u&0\\0&b&a&0\end{bmatrix},\quad
\operatorname{rank}R=3\ \ (u\neq0,\ b\neq0),\quad \ker R=\operatorname{span}\,e_\gamma ,
\]
and the two conditions together identify
\[
b=\frac{\varepsilon_0-(\varepsilon_0-bu)}{u},\qquad a=\frac{ab}{b},
\]
linearly and with sign. This presumes the reduced observables recover both coefficients in each condition; fixed-point positions alone give $a$ and $\varepsilon_0/b$ and miss the time rescaling $(\varepsilon_0,b)\mapsto\lambda(\varepsilon_0,b)$, so relaxation rates or autocorrelations are needed too. The rate $\gamma$ enters none of the $\rho_k$ and the reduced model only at $O(1/\gamma)$ through \eqref{eq:correction}. The direction the second condition removes is the rescaling of $z$, which only changes the unit of the hidden variable. The input $u$ is stated in that unit, so the condition calibrates it and does not touch $\gamma$.
```

## Appendix A.5, paragraph "A, information about the fibre" (after Table tab:examples)

Whole paragraph, verbatim. Folded into the grid cell "Information about the fibre" for A, which keeps the rescaling with $L_\perp$ vanishing along it, the $I_{\gamma\gamma}$ display with its hypotheses (coarser than $1/\gamma$, $\sigma$ known, the Kutoyants citation, "unchecked against a simulation of a coarsely sampled record"), the $7.5\%$ (drift only), the $\gamma^{-3}$ law, $84\%$ to $99\%$, 26 times, $0.3\%$ and their status. Removed: the three channels; the deterministic regime; the $(a,b)$-plane sentence; the $\gamma$-derivative of the drift; the small-$\sigma$ density; the scores and the part of $x^5$ off their span; the $40\%$ against $6\%$; the noise-amplitude sentence (kept as "counting the drift only"); "from the fast filter acting on a rough path"; the third bullet (relaxation rate near one fixed point, excursions).

```latex
\paragraph{A, information about the fibre (\S\ref{sub:ex5}).}
$\gamma$ enters the record through the initial transient, through the change of slow speed in \eqref{eq:correction} and, in a record finer than $1/\gamma$, through the filtered fast fluctuations. Three regimes:
\begin{itemize}
\item a deterministic record that settles at a fixed point carries $O(1)$ information about $\gamma$, as about every parameter except along the rescaling $(a,b,z(0))\mapsto(\lambda a,b/\lambda,\lambda z(0))$;
\item a stationary record with process noise $\sigma$ on $x$ carries $O(T)$, at an order set by its sampling (Table~\ref{tab:rows}). The rescaling $(a,b,z)\mapsto(\lambda a,b/\lambda,\lambda z)$ leaves the law of $x$ exactly unchanged, so $L_\perp$ vanishes along it and only $\gamma$ is left (Limits). In the plane of $a$ and $b$, with the other coordinates fixed, the fibres are its orbits, the hyperbolas $ab=\text{const}$, and the level sets of the claim $g=a$ cross them.
\begin{itemize}
\item \emph{Sampled coarser than $1/\gamma$, with $\sigma$ known.} The Fisher information of a drift parameter is $T$ times the stationary mean of the squared $\gamma$-derivative of the drift over the squared noise amplitude \parencite{kutoyants2004}, and for \eqref{eq:leakynoise} that derivative is $-(2abx^{2}\dot x_0+3ab\sigma^{2}x)/\gamma^{2}$, so the $\gamma\gamma$ entry of the leak block is
\[
I_{\gamma\gamma}(T)\;\approx\;\frac{T}{\gamma^{4}}\;\mathbb{E}_\pi\!\left[\frac{\bigl(2ab\,x^{2}\dot x_0+3ab\,\sigma^{2}x\bigr)^{2}}{\sigma^{2}(1+2abx^{2}/\gamma)^{2}}\right].
\]
This reads the effective equation with the continuous-record formula; its numbers are unchecked against a simulation of a coarsely sampled record. Per unit of $\log\gamma$ it is of order $\epsilon^{2}$ with $\epsilon=1/\gamma$, the first row of Table~\ref{tab:rows}. For small $\sigma$ its density is $\propto x^{4}\dot x_0^{2}\pi$, which vanishes at the fixed points and is largest where the slow flow is fast, and the $\sigma^{2}$ term fills in near the fixed points. With $\varepsilon_0$ and $ab$ unknown only $L_\perp$ counts. Their scores are $x$ and $-x^{3}$ to leading order and $-\gamma^{2}\partial_\gamma f=3ab\sigma^{2}x+2ab\varepsilon_0x^{3}-2a^{2}b^{2}x^{5}$, so what remains is the part of $x^{5}$ off their span. At $\gamma=10$ with the values of Figure~\ref{fig:leak} it is $7.5\%$ of the display, and $40\%$ of it lies at $|x|<0.7$ between the wells against $6\%$ for the display. This counts the drift. The noise amplitude in \eqref{eq:leakynoise} also depends on $\gamma$, and how much of that a record resolves depends on its time resolution.
\item \emph{Recorded continuously.} A record finer than $1/\gamma$ sees the filtered fast fluctuations directly. The $\gamma\gamma$ entry falls as $\gamma^{-3}$, so it is of order $\epsilon$ per unit of $\log\gamma$, the second row of Table~\ref{tab:rows}. Its efficient part, after the scores of $\varepsilon_0$ and $ab$, is $84\%$ to $99\%$ of it for $\gamma$ from $10$ to $160$. At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is about 26 times the display above. The law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$, from the fast filter acting on a rough path, fits the simulation to $0.3\%$ at $\gamma=160$ (Monte Carlo, Table~\ref{tab:checks2}).
\end{itemize}
\item in a record sampled coarser than $1/\gamma$, near one fixed point the information arrives through the relaxation rate $2\varepsilon_0(1+2\varepsilon_0/\gamma)$ and is confounded with $\varepsilon_0$. $\gamma$ separates only on excursions over which the speed factor varies and transitions between basins are the largest of these.
\end{itemize}
```
