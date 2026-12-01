"""All repair pairs for §2 of core.tex. Checks: each old occurs once; spans disjoint; all apply.
Writes the applied copy to /tmp/s2_repairs/core_repaired.tex (core.tex itself is not touched)
and the fenced pair blocks to /tmp/s2_repairs/pairs.md."""
import sys
CORE = "/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex"

PAIRS = [
("R1", "Gap 1, start term of eq:sensitivity",
r"""For the structured residual \eqref{eq:structured}, to first order,""",
r"""Let $F_\theta$ and the start be continuously differentiable in $\theta$ too, and take $\hat x=x_{\theta'}$ from the start $x_\theta(0)$. The residual of $\hat x$ is structured \eqref{eq:structured}, and \eqref{eq:carried} gives the integral below to first order in $\Delta\theta$. A change of the start is carried forward by $U_\theta(t,0)$. So"""),

("R2", "Gap 2, path by path with noise (body)",
r"""For a computed trajectory driven by the same noise as the exact one, \eqref{eq:carried} holds path by path, with $r_\theta$ what is left after the noise.""",
r"""For a computed trajectory driven by the same noise as the exact one, from the same start, \eqref{eq:carried} holds almost surely at each time, with $r_\theta$ what is left after the noise. Then $U_\theta(t,s)$ is the derivative of the noisy solution on that path, started at time $s$ where the computed trajectory is. That solution must be twice continuously differentiable in its start, with bounded moments."""),

("R3", "Gap 2, path by path with noise (Notes)",
r"""\textcite[(4)]{corless2025} uses it.""",
r"""\textcite[(4)]{corless2025} uses it. With the same noise, path by path: \textcite[Thm~1.1]{hudde2024} with $f$ the identity and $B=\sigma$, where its Skorohod integral and its second-order term vanish. It asks that the computed trajectory be an It\^o process on the same Brownian motion with predictable drift, that the solution be twice continuously differentiable in its start, and its moment bounds (5)--(6) for some $p>4$."""),

("R4", "Gap 3, initial law in eq:pathdistance",
r"""If the record is stationary, by Girsanov's theorem the relative entropy of the distribution of records under $\theta$ from that under $\theta'$ is""",
r"""If the record is stationary, by Girsanov's theorem the relative entropy, given $X(0)$, of the distribution of records under $\theta$ from that under $\theta'$ is"""),

("R5", "Gap 4, whole-record display, no noise and same start",
r"""With the whole record for the statistic, at the times of the record, by \eqref{eq:carried} and \eqref{eq:sensitivity},""",
r"""With the whole record for the statistic, without noise and with $\hat x(0)=x_\theta(0)$, at the times of the record, by \eqref{eq:carried} and \eqref{eq:sensitivity},"""),

("R6", "Gap 5, whole-record display, the noise clause",
r"""and with noise $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ by \eqref{eq:pathdistance}.""",
r"""and with noise, for drift parameters and a stationary record of the whole state given $X(0)$, $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$ by \eqref{eq:pathdistance}."""),

("R7", "Gap 6, 'the same across them'",
r"""A claim $g$ is the same across them exactly when $Dg$ vanishes on $\ker J$;""",
r"""A claim $g$ is the same across them to first order exactly when $Dg$ vanishes on $\ker J$;"""),

("R8", "Gap 7, the system in the model class",
r"""\emph{A tolerance.} A record of a system with noise is one draw from its regularity $\Psi(\theta^{*})$,""",
r"""\emph{A tolerance.} Let the system lie in the model class, with parameters $\theta^{*}\in\Theta$. A record of it with noise is one draw from its regularity $\Psi(\theta^{*})$,"""),

("R9", "Gap 8, 'Every backward error' display: lead-in",
r"""So for $\hat\theta\in\Theta_{\tol}(y)$ and a claim $g$,""",
r"""So for $\hat\theta\in\Theta_{\tol}(y)$ and a scalar claim $g$, at the stated level of confidence and to first order in $\tol$,"""),

("R10", "Gap 8, 'Every backward error' display: second step",
r"""the second step by \eqref{eq:forwardg}.""",
r"""the second step by \eqref{eq:forwardrho}. That needs $J$ of constant rank and $Dg$ vanishing on $\ker J$ on a neighbourhood of the kind the constant rank theorem gives, $\Theta_{\tol}(y)$ inside it, and $\cond_g$ its largest value there."""),

("R11", "Gap 9, g in Lemma 1",
r"""Let $\theta'\in\Theta_{\tol}(y)$ and $\Delta\theta=\theta'-\theta$.""",
r"""Let $g$ be as in Definition~\ref{def:cond}, $\theta'\in\Theta_{\tol}(y)$ and $\Delta\theta=\theta'-\theta$."""),

("R12", "Gap 9, J = 0 and the singular value in Lemma 1's proof",
r"""If $Dg$ vanishes on $\ker J$, let $v_\perp$ be the part of $v$ orthogonal to $\ker J$ and $\sigma$ the least nonzero singular value of $J$. Then
\[
\|Dg\,v\|=\|Dg\,v_\perp\|\le\|Dg\|\,\|Jv\|/\sigma,\qquad\text{so}\qquad\cond_g\le\|Dg\|/\sigma .
\]""",
r"""If $Dg$ vanishes on $\ker J$ and $J=0$, then $Dg=0$ and $\cond_g=0$. If $Dg$ vanishes on $\ker J$ and $J\neq0$, let $v_\perp$ be the part of $v$ orthogonal to $\ker J$ and $\eta$ the least nonzero singular value of $J$. Then
\[
\|Dg\,v\|=\|Dg\,v_\perp\|\le\|Dg\|\,\|Jv\|/\eta,\qquad\text{so}\qquad\cond_g\le\|Dg\|/\eta .
\]"""),

("R13", "Gap 10, the norm on the parameters",
r"""Let the norms come from inner products.""",
r"""Let the norms come from inner products, with those on $\Theta$ and $\Pi$ chosen and stated."""),
]

src = open(CORE).read()
ok = True
spans = []
for tag, what, old, new in PAIRS:
    c = src.count(old)
    i = src.find(old)
    print(f"{tag:4s} count={c} span=({i},{i+len(old)}) {what}")
    ok &= (c == 1)
    spans.append((i, i+len(old), tag))
spans.sort()
for a, b in zip(spans, spans[1:]):
    if a[1] > b[0]:
        print("OVERLAP", a, b); ok = False
out = src
for tag, what, old, new in PAIRS:
    assert out.count(old) == 1, tag
    out = out.replace(old, new)
for tag, what, old, new in PAIRS:
    assert out.count(new) == 1, ("new not unique after apply", tag)
print("all counts 1, disjoint, applied:", ok)
print("sigma uses left in proof region:", out[out.find(r"\begin{proof}"):out.find(r"\end{proof}")].count(r"\sigma") , "(only \\sigma_{\\min} expected)")
open("/tmp/s2_repairs/core_repaired.tex", "w").write(out)
with open("/tmp/s2_repairs/pairs.md", "w") as f:
    for tag, what, old, new in PAIRS:
        f.write(f"#### {tag}: {what}\n\nOld:\n```latex\n{old}\n```\nNew:\n```latex\n{new}\n```\n\n")
sys.exit(0 if ok else 1)
