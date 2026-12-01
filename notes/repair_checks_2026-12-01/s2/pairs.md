#### R1: Gap 1, start term of eq:sensitivity

Old:
```latex
For the structured residual \eqref{eq:structured}, to first order,
```
New:
```latex
Let $F_\theta$ and the start be continuously differentiable in $\theta$ too, and take $\hat x=x_{\theta'}$ from the start $x_\theta(0)$. The residual of $\hat x$ is structured \eqref{eq:structured}, and \eqref{eq:carried} gives the integral below to first order in $\Delta\theta$. A change of the start is carried forward by $U_\theta(t,0)$. So
```

#### R2: Gap 2, path by path with noise (body)

Old:
```latex
For a computed trajectory driven by the same noise as the exact one, \eqref{eq:carried} holds path by path, with $r_\theta$ what is left after the noise.
```
New:
```latex
For a computed trajectory driven by the same noise as the exact one, from the same start, \eqref{eq:carried} holds almost surely at each time, with $r_\theta$ what is left after the noise. Then $U_\theta(t,s)$ is the derivative of the noisy solution on that path, started at time $s$ where the computed trajectory is. That solution must be twice continuously differentiable in its start, with bounded moments.
```

#### R3: Gap 2, path by path with noise (Notes)

Old:
```latex
\textcite[(4)]{corless2025} uses it.
```
New:
```latex
\textcite[(4)]{corless2025} uses it. With the same noise, path by path: \textcite[Thm~1.1]{hudde2024} with $f$ the identity and $B=\sigma$, where its Skorohod integral and its second-order term vanish. It asks that the computed trajectory be an It\^o process on the same Brownian motion with predictable drift, that the solution be twice continuously differentiable in its start, and its moment bounds (5)--(6) for some $p>4$.
```

#### R4: Gap 3, initial law in eq:pathdistance

Old:
```latex
If the record is stationary, by Girsanov's theorem the relative entropy of the distribution of records under $\theta$ from that under $\theta'$ is
```
New:
```latex
If the record is stationary, by Girsanov's theorem the relative entropy, given $X(0)$, of the distribution of records under $\theta$ from that under $\theta'$ is
```

#### R5: Gap 4, whole-record display, no noise and same start

Old:
```latex
With the whole record for the statistic, at the times of the record, by \eqref{eq:carried} and \eqref{eq:sensitivity},
```
New:
```latex
With the whole record for the statistic, without noise and with $\hat x(0)=x_\theta(0)$, at the times of the record, by \eqref{eq:carried} and \eqref{eq:sensitivity},
```

#### R6: Gap 5, whole-record display, the noise clause

Old:
```latex
and with noise $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ by \eqref{eq:pathdistance}.
```
New:
```latex
and with noise, for drift parameters and a stationary record of the whole state given $X(0)$, $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ by \eqref{eq:pathdistance}.
```

#### R7: Gap 6, 'the same across them'

Old:
```latex
A claim $g$ is the same across them exactly when $Dg$ vanishes on $\ker J$;
```
New:
```latex
A claim $g$ is the same across them to first order exactly when $Dg$ vanishes on $\ker J$;
```

#### R8: Gap 7, the system in the model class

Old:
```latex
\emph{A tolerance.} A record of a system with noise is one draw from its regularity $\Psi(\theta^{*})$,
```
New:
```latex
\emph{A tolerance.} Let the system lie in the model class, with parameters $\theta^{*}\in\Theta$. A record of it with noise is one draw from its regularity $\Psi(\theta^{*})$,
```

#### R9: Gap 8, 'Every backward error' display: lead-in

Old:
```latex
So for $\hat\theta\in\Theta_{\tol}(y)$ and a claim $g$,
```
New:
```latex
So for $\hat\theta\in\Theta_{\tol}(y)$ and a scalar claim $g$, at the stated level of confidence and to first order in $\tol$,
```

#### R10: Gap 8, 'Every backward error' display: second step

Old:
```latex
the second step by \eqref{eq:forwardg}.
```
New:
```latex
the second step by \eqref{eq:forwardrho}. That needs $J$ of constant rank and $Dg$ vanishing on $\ker J$ on a neighbourhood of the kind the constant rank theorem gives, $\Theta_{\tol}(y)$ inside it, and $\cond_g$ its largest value there.
```

#### R11: Gap 9, g in Lemma 1

Old:
```latex
Let $\theta'\in\Theta_{\tol}(y)$ and $\Delta\theta=\theta'-\theta$.
```
New:
```latex
Let $g$ be as in Definition~\ref{def:cond}, $\theta'\in\Theta_{\tol}(y)$ and $\Delta\theta=\theta'-\theta$.
```

#### R12: Gap 9, J = 0 and the singular value in Lemma 1's proof

Old:
```latex
If $Dg$ vanishes on $\ker J$, let $v_\perp$ be the part of $v$ orthogonal to $\ker J$ and $\sigma$ the least nonzero singular value of $J$. Then
\[
\|Dg\,v\|=\|Dg\,v_\perp\|\le\|Dg\|\,\|Jv\|/\sigma,\qquad\text{so}\qquad\cond_g\le\|Dg\|/\sigma .
\]
```
New:
```latex
If $Dg$ vanishes on $\ker J$ and $J=0$, then $Dg=0$ and $\cond_g=0$. If $Dg$ vanishes on $\ker J$ and $J\neq0$, let $v_\perp$ be the part of $v$ orthogonal to $\ker J$ and $\eta$ the least nonzero singular value of $J$. Then
\[
\|Dg\,v\|=\|Dg\,v_\perp\|\le\|Dg\|\,\|Jv\|/\eta,\qquad\text{so}\qquad\cond_g\le\|Dg\|/\eta .
\]
```

#### R13: Gap 10, the norm on the parameters

Old:
```latex
Let the norms come from inner products.
```
New:
```latex
Let the norms come from inner products, with those on $\Theta$ and $\Pi$ chosen and stated.
```

