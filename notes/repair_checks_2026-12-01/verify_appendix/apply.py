import sys
src=open('core_orig.tex').read()
P=[
("R1", r"With $\mu$ known the four spectral combinations give $\mu'$ and $\sigma_z$ as well. One interventional condition therefore cuts the scaling direction of the fibre entirely. The trade between $\alpha$ and $\delta$ survives it.",
       r"With $\mu$ known the scaling is fixed. One interventional condition therefore cuts the scaling direction of the fibre entirely. The trade between $\alpha$ and $\delta$ survives it, and along it $\mu'$ and $\sigma_z$ still vary."),
("R2", r"and the fibre is two-dimensional.",
       r"and the fibre is two-dimensional. Where the numerator and the denominator of \eqref{eq:sxx} share a root, as at $\mu=0$, the record has one pole and does not determine $\rho(\theta)$. Proposition~\ref{prop:target} applies off that set."),
("R3", r"with record $x$. The stationary",
       r"with record $x$, $\alpha+\delta>0$, $\alpha\delta-\mu\mu'>0$ and $\sigma_x>0$. The stationary"),
("R4", r"The Whittle information of \eqref{eq:sxx} has rank four at the checked point",
       r"A continuous record fixes $\sigma_x$ exactly by its quadratic variation. The Whittle information of \eqref{eq:sxx} on $|\omega|\le50$ has rank four at the checked point"),
("R5", r"With $\varepsilon_0$ and $ab$ unknown and $\sigma$ known only $L_\perp$ counts.",
       r"The rescaling $(a,b,z)\mapsto(\lambda a,b/\lambda,\lambda z)$ leaves the law of $x$ exactly unchanged, so $L_\perp$ vanishes along it and only $\gamma$ is left (Limits). With $\varepsilon_0$ and $ab$ unknown and $\sigma$ known only $L_\perp$ counts."),
("R6", r"with $\theta=(\varepsilon_0,a,b,\gamma)$. The fast",
       r"with $\theta=(\varepsilon_0,a,b,\gamma)$, $ab>0$ and $\gamma>0$. The fast"),
("R6b", r"so, away from $ab=0$ where the fibre fails to be a manifold, $\operatorname{sgn}\varepsilon_0$",
        r"so $\operatorname{sgn}\varepsilon_0$"),
("R7", r"$\gamma$, $a$ and $b$ are not.", r"$a$ and $b$ are not, in a stationary record at any $\epsilon$; $\gamma$ is not at $\epsilon=0$."),
("R9", r"stationary distribution $\propto e^{-\beta_{\mathrm{th}}F}$ at inverse temperature $\beta_{\mathrm{th}}$ and record $m$.",
       r"stationary distribution $\propto e^{-\beta_{\mathrm{th}}F}$ at a known inverse temperature $\beta_{\mathrm{th}}$, with $b>0$ and $k>0$, and record $m$ drawn independently at equilibrium."),
("R10", r"Temperatures are conditions with $\rho_T(\theta)=(a_0(T-T_c),\,b)$. Two temperatures identify $a_0$ and $T_c$ and no single temperature does.",
        r"Temperatures are conditions with $\theta=(a_0,T_c,b,c,k)$ and $\rho_T(\theta)=(a_0(T-T_c),\,b)$. Two temperatures identify $a_0$ and $T_c$ where $a_0\neq0$, and no single temperature does."),
("R11", r"Over twenty steps the two sides of \eqref{eq:settled} are $0.0499$ and $0.0518$ (Table~\ref{tab:checks}).",
        r"With the twenty recorded states stacked into one vector and Euclidean norms, the two sides of \eqref{eq:settled} are $0.0499$ and $0.0518$ (Table~\ref{tab:checks})."),
("R11b", r"the forward error of the intended model $0.28$ over 20 steps",
         r"the forward error of the intended model $0.28$ over 20 steps, stacked"),
("R12", r"Equation \eqref{eq:carried} holds for it all the same: it asks nothing of the form of the residual.",
        r"Equation \eqref{eq:carried} holds for it all the same, for a continuously differentiable curve through the record and numerically for the polygon (Table~\ref{tab:checks}): it asks nothing of the form of the residual."),
("R13", r"$g\circ\gamma$ is constant on the piece iff $Dg\circ D\gamma=0$ on it; $Dg\circ D\gamma=0$ iff $Dg$ kills the range of $D\gamma$",
        r"$g\circ\chi$ is constant on the piece iff $Dg\circ D\chi=0$ on it; $Dg\circ D\chi=0$ iff $Dg$ kills the range of $D\chi$"),
]
for k,o,n in P:
    c=src.count(o); print(k,"count",c)
    assert c==1,k
    src=src.replace(o,n)
# R7 old string count in original for the record
print("R7 old count", open('core_orig.tex').read().count(r"$\gamma$, $a$ and $b$ are not."))
open('core_repaired.tex','w').write(src)
F=[("R3-fix", r"$\alpha\delta-\mu\mu'>0$ and $\sigma_x>0$.", r"$\alpha\delta-\mu\mu'>0$, $\sigma_x>0$ and $\sigma_z>0$."),
   ("R7-fix", r"$a$ and $b$ are not, in a stationary record at any $\epsilon$; $\gamma$ is not at $\epsilon=0$.", r"$\gamma$, $a$ and $b$ are not at $\epsilon=0$; in a stationary record $a$ and $b$ are not at any $\epsilon$.")]
for k,o,n in F:
    c=src.count(o); print(k,"count in repaired copy",c); assert c==1,k
    src=src.replace(o,n)
open('core_fixed.tex','w').write(src)
