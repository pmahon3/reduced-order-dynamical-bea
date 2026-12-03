"""Proposed old -> new repairs for core.tex (not applied). Checks that each old string occurs exactly once."""
CORE = '/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex'
R = [
    # 1. Example A grid cell: the coarse-record display, its status and the 7.5%
    (r"""Sampled coarser than $1/\gamma$, with $\sigma$ known, the effective equation \eqref{eq:leakynoise} read with the continuous-record formula \parencite{kutoyants2004} gives
\[
\begin{aligned}
&I_{\gamma\gamma}(T)\approx\frac{T}{\gamma^{4}}\,\times\\
&\mathbb{E}_\pi\!\left[\frac{\bigl(2ab\,x^{2}\dot x_0+3ab\,\sigma^{2}x\bigr)^{2}}{\sigma^{2}(1+2abx^{2}/\gamma)^{2}}\right],
\end{aligned}
\]
of order $\epsilon^{2}$ per unit of $\log\gamma$, the first row of Table~\ref{tab:rows}. Its numbers are unchecked against a simulation of a coarsely sampled record. At $\gamma=10$, with the values of Figure~\ref{fig:leak}, its efficient part is $7.5\%$ of the display, counting the drift only (\path{notes/check_efficient_information.py}).""",
     r"""Sampled at a fixed interval coarser than $1/\gamma$, with $\sigma$ known, the effective equation \eqref{eq:leakynoise} depends on $\gamma$ only through $1/\gamma$, in its drift and in its noise amplitude. So, to leading order, $I_{\gamma\gamma}(T)$ is $T/\gamma^{4}$ times a factor set by the interval: of order $\epsilon^{2}$ per unit of $\log\gamma$, the first row of Table~\ref{tab:rows}. With the values of Figure~\ref{fig:leak} and an interval of one unit of time, $\gamma^{4}I_{\gamma\gamma}/T$ is $1.4$ at $\gamma=10$ and tends to $2.6$ as $\gamma$ grows; with two units, $0.65$ and $1.1$. The efficient part is $67\%$ of the entry at $\gamma=10$ with one unit and $40\%$ with two. A simulation of the full system sampled the same way agrees for $\gamma$ from $10$ to $40$: within $15\%$ for the entry and $35\%$ for its efficient part (\path{notes/exampleA_coarse/})."""),
    # 2. same cell: the comparison with the old display
    (r"""At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is about 26 times the display, and the law""",
     r"""At $\gamma=40$ the continuous entry is about 16 times the entry sampled at an interval of one unit. At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the law"""),
    # 3. fig:leak caption, panel (b): say what is drawn, drop the coarse-record label
    (r"""(b) For a record sampled coarser than $1/\gamma$: the stationary density $\pi(x)$ of the effective equation \eqref{eq:leakynoise} with process noise $\sigma=0.45$ at $\gamma=10$, the density $\propto(\partial_\gamma f)^{2}\pi/D$ of the $\gamma\gamma$ entry of the drift's kernel block from \S\ref{sub:ex5} (dashed), and the density $\propto r^{2}\pi/D$ of its efficient part in \eqref{eq:efficient}, where""",
     r"""(b) The stationary density $\pi(x)$ of the effective equation \eqref{eq:leakynoise} with process noise $\sigma=0.45$ at $\gamma=10$, the density $\propto(\partial_\gamma f)^{2}\pi/D$ from the $\gamma$-derivative of its drift $f$ alone (dashed), and the density $\propto r^{2}\pi/D$, where"""),
    # 4. Section 4.2: the pointer to the figure as a coarse-record picture
    (r"""a property of the reduction and of the record's sampling (Figure~\ref{fig:leak}, for a coarse record).""",
     r"""a property of the reduction and of the record's sampling."""),
    # 5. Section 4.2: what is checked
    (r"""and the second row for Example~A by Monte Carlo (\path{notes/blocks_reversal/}).""",
     r"""and for Example~A the second row by Monte Carlo (\path{notes/blocks_reversal/}) and the first by two routes (\path{notes/exampleA_coarse/})."""),
    # 6. Limits
    (r"""and its worked rate for a coarse record on a conjectured generator (Conjecture~\ref{conj:leaky}).""",
     r"""and its worked rate for a coarse record on a conjectured generator (Conjecture~\ref{conj:leaky}), checked against a simulation of the full system for $\gamma$ from $10$ to $40$."""),
]
if __name__ == '__main__':
    s = open(CORE).read()
    for i, (old, new) in enumerate(R, 1):
        print(i, 'count == 1:', s.count(old) == 1, '(count %d)' % s.count(old), '| new already present:', s.count(new))
