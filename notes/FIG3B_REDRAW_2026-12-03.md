reviewed: false

# Figure 3(b) redrawn for an actual record (2026-12-03)

Why: `notes/EXAMPLE_A_COARSE_REVERSAL_CHECK.md` §7–8 confirmed that the old panel (b) showed the drift-only,
continuous-record information of eq:leakynoise, the information of no actual record. The author chose to redraw (b)
for a coarse record.

## What is drawn

Panel (a) unchanged. Panel (b), from eq:leakynoise with ε₀ = a = b = 1, σ = 0.45 known, γ = 10, (ε₀, ab, γ) free,
a stationary record of x sampled at Δ = 1 unit of time:

- black: stationary density π(x);
- red dashed: π(x) E[U_γ² | x(t) = x], normalised to unit area. U is the score of the one-interval transition
  density p_Δ(x(t+1) | x(t)); U_γ its γ component. Its integral before normalisation is I_γγ per unit time.
- blue: π(x) E[r² | x(t) = x], normalised to unit area. r = U_γ − β₁U_ε₀ − β₂U_ab, with one β from the regression
  over the whole stationary record (β = J_nn⁻¹J_nγ), not one per x. Its integral is the efficient information.

Computed by `paper/fig_instantiated.py`, which imports the checked solver
`notes/exampleA_coarse/check/fp_fisher.py` (birth–death chain, N = 401, L = 2.4, P = expm(QΔ), ∂P by `expm_frechet`).
The decomposition by start point is the row sum Σ_j ∂P_ij² / P_ij, weighted by π_i, with the solver's floor 1e−13.
Chain masses are divided by the grid step to give densities.

## Checks

- **Start point, not end point.** OU anchor (θ = 2, s = 0.45, Δ = 1, N = 301, scratch
  `~/.claude/jobs/898b1db8/tmp/fig/ou_anchor.py`): row sums against the closed form
  E[U_θ² | x] = (∂φ·x)²/v + (∂v)²/(2v²): max relative error 2.9e−4 on |x| < 0.5, π-weighted 2.7e−4. Column sums
  (conditioning on the end point) miss by 113% π-weighted. So the rows are the start-point decomposition.
- **Same matrix as the solver.** The script's J equals `sampled_fisher`'s J to rtol 1e−10 (asserted; in the
  prototype the gap was 1e−15).
- **Totals (asserted in the script).** γ⁴I_γγ/T = 1.4319 (assert |· − 1.43| < 0.01; grid cell "1.4"); efficient
  share 0.6706 (assert |· − 0.671| < 0.005, and equal to `eff_share(J)` within 1e−10; grid cell "67%"). N = 801
  gives 1.4313 and 0.6707.
- The old assert (drift-only continuous share 7.5%) is removed from the figure script. The grid cell still quotes
  that 7.5% for the drift-only continuous formula; its backing is now `notes/exampleA_coarse/check/run_check.py main`
  (0.0753) and the reversal check §3, not the figure script.
- `fig_instantiated.pdf` (Figure 2) re-rendered by the same run: pixel-identical at 100 dpi to the previous file.
- Run: from `paper/`, `perl -e 'alarm shift; exec @ARGV' 600 python3 -I -c "import site,sys,runpy;
  sys.path.append(site.getusersitepackages()); runpy.run_path('fig_instantiated.py', run_name='__main__')"`.
  Plain `python3 -I fig_instantiated.py` fails on this laptop: matplotlib needs `dateutil` from the user site, which
  `-I` drops. 19 s, 269 MB peak.
- A first run failed: the regression coefficient was named `beta`, overwriting row B's inverse temperature (the
  final print of row B raised). Renamed `bcoef`; the second run is the one recorded.

## Where the information sits (by starting point; eq:leakynoise, γ = 10, Δ = 1)

| | mass at \|x\| < 0.7 | mass at 0.7 ≤ \|x\| < 1.3 | mass at \|x\| ≥ 1.3 | peak at \|x\| |
|---|---|---|---|---|
| π | 0.25 | 0.69 | 0.06 | 0.98 |
| entry, E[U_γ²] | 0.16 | 0.74 | 0.10 | 1.08 |
| efficient part, E[r²] | 0.40 | 0.48 | 0.12 | 1.18 |

(N = 401; N = 801 moves each by ≤ 0.003.) The entry follows π, a little outward of the wells. The efficient part
peaks just outside the wells (±1.18), dips near ±0.85, has secondary lobes near ±0.5 and 13% of its mass at
|x| < 0.3 against π's 6%. Observed shape only; the mechanism is not examined.

## Caption, old → new (core.tex, fig:leak, panel (b) only)

Old: "(b) For a record sampled coarser than $1/\gamma$: the stationary density $\pi(x)$ of the effective equation
\eqref{eq:leakynoise} with process noise $\sigma=0.45$ at $\gamma=10$, the density $\propto(\partial_\gamma
f)^{2}\pi/D$ of the $\gamma\gamma$ entry of the drift's kernel block from \S\ref{sub:ex5} (dashed), and the density
$\propto r^{2}\pi/D$ of its efficient part in \eqref{eq:efficient}, where $r$ is $\partial_\gamma f$ minus its
regression on $\partial_{\varepsilon_0}f$ and $\partial_{ab}f$ with weight $\pi/D$. Each is normalised to unit area."

New: "(b) For a record of $x$ sampled at an interval of one unit of time, from the effective equation
\eqref{eq:leakynoise} at $\gamma=10$, with process noise $\sigma=0.45$ known and $(\varepsilon_0,ab,\gamma)$ free: the
stationary density $\pi(x)$; the density $\propto\pi(x)\,\mathbb{E}[U_\gamma^{2}\mid x(t)=x]$ of the $\gamma\gamma$
entry of the information by the starting point $x(t)$ of each transition (dashed), where $U$ is the score of the
density of $x(t+1)$ given $x(t)$; and the density $\propto\pi(x)\,\mathbb{E}[r^{2}\mid x(t)=x]$ of its efficient
part in \eqref{eq:efficient}, where $r$ is $U_\gamma$ minus its regression on $U_{\varepsilon_0}$ and $U_{ab}$ over
the stationary record. Each is normalised to unit area."

## Other text changes

- §4.2 (line 539): "(Figure~\ref{fig:leak}, for a coarse record)" → "(Figure~\ref{fig:leak}(b), for a record
  sampled at one unit of time)". The pointer was present; only reworded.
- Location wording: none in the grid cell or §4.2 says where the information sits (grep for wells, saddle, barrier,
  sits, accumulat, minim, flank, tail, centre). Nothing to fix. (Grid cell C's "that is where any information about
  the discarded coordinate sits" is Example C, unrelated.)

## Build

Clean dir `~/.claude/jobs/898b1db8/tmp/fig/build2/` (rebuilt after the caption reword): xelatex, biber, xelatex, xelatex, all exit 0; no `!` errors, no
undefined references. Biber warns of a duplicate key `machta2013` in `refs.bib` (pre-existing, not touched).
Figure 3 is on page 21; rendered and read: both panels legible, legend clear of the peaks. Copied to
`paper/core.pdf`. Snapshot of core.tex before: `~/.claude/jobs/898b1db8/tmp/fig/core_before_fig.tex`.

## Found, not fixed

- `notes/CHECKS.md` line 29 (row "A, information about the fibre") still says "for a coarse record, from the
  effective equation eq. (leakynoise), the $7.5\%$, which rises to $14\%$ at $\gamma=80$", backed by
  `notes/check_efficient_information.py`. The reversal check shows 7.5% is the drift-only continuous number, not a
  coarse-record one. Stale; left for the user. No live pointer names the figure script as backing for 7.5%.
- `doc/LOG.md` not updated by this pass.
