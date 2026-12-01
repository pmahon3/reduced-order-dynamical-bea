"""Repair pairs for core.tex. Each entry: (id, old, new). Old strings copied from core.tex."""
PAIRS = [
("R1", r"""and it has a condition number of its own: finite when the claim does not vary along the directions the reduction forgets, infinite or large when it does (Proposition~\ref{prop:forward}).""",
 r"""and it has a condition number of its own. When the observables fix the reduced coefficients and no leak imitates a change of them, that number is finite when the claim does not vary along the directions the reduction forgets, infinite or large when it does (Proposition~\ref{prop:forward})."""),

("R2", r"""For $\theta\in\Theta_{\tol}(y)$, by the last clause of Proposition~\ref{prop:kernel} and by \eqref{eq:forwardg},""",
 r"""For $\theta\in\Theta_{\tol}(y)$, by the last clause of Proposition~\ref{prop:kernel} and by \eqref{eq:forwardrho} under the hypotheses of Proposition~\ref{prop:forward},"""),

("R3", r"""For $v\in\ker D\rho$,""",
 r"""For $v\in\ker D\rho$ with $\theta+tv$ in the fibre of $\theta$ for every $t$,"""),

("R4", r"""To leading order the score of the record is $\epsilon\,\ell_v$ along $v\in\ker D\rho$, with $\ell_v$ the \emph{leak score}, and the reduced score $s$ of \eqref{eq:fisher} along the reduced coefficients. In coordinates that split $\Theta$ into reduced coefficients and kernel the Fisher information""",
 r"""To leading order the score of a unit length of record is $\epsilon\,\ell_v$ along $v\in\ker D\rho$, with $\ell_v$ the \emph{leak score}, and the reduced score $s$ along the reduced coefficients: the score in $c$ of the reduced model $\Lambda(c)$ for that length, with covariance $I_{\mathcal{C}}$ as in \eqref{eq:fisher}. Write $\ell$ for the vector of the $\ell_v$ over a basis of $\ker D\rho$. With $D\rho$ onto near $\theta$, in coordinates that split $\Theta$ into reduced coefficients and kernel the Fisher information"""),

("R5", r"""The kernel block of the inverse is exactly""",
 r"""With $I_{\mathcal{C}}$ and $L_\perp$ positive definite the kernel block of the inverse is exactly"""),

("R6", r"""the inverse is taken on its range. So a functional $g\notin\mathcal{A}_\rho$ has the information bound""",
 r"""the inverse is taken on its range, and \eqref{eq:efficient} holds as a quadratic form on that range. So an unbiased estimator $\hat g$ of a functional $g\notin\mathcal{A}_\rho$ has the information bound"""),

("R7", r"""Using this needs the three blocks of \eqref{eq:blocks}, the data metric scaled by $T$, with their constants.""",
 r"""Using this needs the three blocks of \eqref{eq:blocks} with their constants."""),

("R8", r"""Take for the observable in \eqref{eq:condg} the whole record in the units of \eqref{eq:beta}. Then, for a scalar $g$,""",
 r"""Take for the observable in \eqref{eq:condg} the whole record in the units of \eqref{eq:beta}. Let $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ and $I_T=T\,I_1$, as \eqref{eq:pathdistance} gives for a stationary record of the whole state, and let the tolerance be one standard deviation. Then, for a scalar $g$ with $D_{\ker}g\neq0$, and $I_{\mathcal{C}}$ and $L_\perp$ positive definite,"""),

("R9", r"""In coordinates $(c,k)$ near $\theta$, with $c=\rho(\theta)$ the reduced coefficients and $k$ along the fibres, write""",
 r"""Let $D\rho$ be onto near $\theta$. In coordinates $(c,k)$ near $\theta$, with $c=\rho(\theta)$ the reduced coefficients and $k$ along the fibres, write"""),

("R10", r"""as $\epsilon\to0$ with the blocks held fixed, which is $c_g$ of \eqref{eq:leakrate}.""",
 r"""as $\epsilon\to0$ with the blocks held fixed, which is $c_g$ of \eqref{eq:leakrate} when $J^{\top}J=I_T/T$."""),

("R11", r"""Let $J$ have constant rank and $Dg$ vanish on $\ker J$ near $\theta$.""",
 r"""Let the binding function be smooth, $J$ have constant rank and $Dg$ vanish on $\ker J$ near $\theta$."""),

("R12", r"""with $\cond_g$ its largest value on that neighbourhood.""",
 r"""with $\cond_g$ its supremum on that neighbourhood."""),

("R13", r"""which is \eqref{eq:split}. With $D_{\ker}g=0$ the two terms sum to""",
 r"""which is \eqref{eq:split}. $L=L_\perp+CA^{-1}C^{\top}$ is positive definite, so invertible. With $D_{\ker}g=0$ the two terms sum to"""),

("R14", r"""so within $2\tol$ of each other. That is \eqref{eq:forwardrho}.""",
 r"""so within $2\tol$ of each other. In the coordinates of that theorem the piece is the image of a cube, so a path in it joins the two values with length at most $2\tol$ to first order in $\tol$. Along it $g$ changes by at most $\cond_g$ times the length. That is \eqref{eq:forwardrho}."""),

("R15", r"""at a fixed tolerance the backward error passes from one to the other without a jump.""",
 r"""in a linear model with a bounded fibre, at a fixed tolerance the backward error passes from one to the other without a jump."""),

("R16", r"""Statistics of a reduced model identify the functionals of the full model in $\mathcal{A}_\rho$ and no others, up to the leak. Independent measurements and families of conditions enlarge that set by \eqref{eq:rank}.""",
 r"""Statistics of a reduced model with $\Lambda$ injective identify the functionals of the full model in $\mathcal{A}_\rho$ and no others, up to the leak. Independent measurements and families of conditions enlarge it, locally and under constant rank, by \eqref{eq:rank}."""),

("R17", r"""A fit within $\tol$ bounds the backward error of a claim $g$ by $2\cond_g\,\tol$ (Proposition~\ref{prop:forward}), where $\cond_g$ is
\[
\begin{array}{lll}
 & \epsilon=0 & \epsilon>0\\[2pt]
g\in\mathcal{A}_\rho: & \text{the reduced model's own} & \text{at least that}\\
g\notin\mathcal{A}_\rho: & \infty & \text{of order }1/\epsilon\ \text{where the leak reaches }g .
\end{array}
\]""",
 r"""Where $\Theta_{\tol}(y)$ lies in one neighbourhood of constant rank, a fit within $\tol$ bounds the backward error of a scalar claim $g$ by $2\cond_g\,\tol$ to first order, with $\cond_g$ its supremum there (Proposition~\ref{prop:forward}). At a point, with $A$ positive definite and $L_\perp$ positive definite where $\epsilon>0$, $\cond_g$ is
\[
\begin{array}{lll}
 & \epsilon=0 & \epsilon>0\\[2pt]
D_{\ker}g=0: & \text{the reduced model's own} & \text{at least that}\\
D_{\ker}g\neq0: & \infty & \text{of order }1/\epsilon\ \text{where the leak reaches }g .
\end{array}
\]
Every differentiable $g\in\mathcal{A}_\rho$ has $D_{\ker}g=0$. A $g\notin\mathcal{A}_\rho$ can have it at a point, as $\theta_1+\theta_2^{2}$ at $\theta_2=0$ with $\rho=\theta_1$."""),
]
