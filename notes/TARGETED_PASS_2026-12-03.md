reviewed: false

# Targeted independent read, 2026-12-03

Scope: what changed in `paper/core.tex` since the last full check. Baseline `~/.claude/jobs/898b1db8/tmp/targeted/core_at_passes_check.tex`. Snapshot before this pass `~/.claude/jobs/898b1db8/tmp/targeted/core_before_targeted.tex` (left untouched). Scripts are in `~/.claude/jobs/898b1db8/tmp/targeted/scripts/`: `guard.py` (word counts, numerals, citations, refs) and `replace_cell.py`. Hand reasoning by the LLM is flagged ⟦HAND⟧.

Sources checked against the primary text this pass:
- Hudde et al., arXiv 1812.09857v2, shelf PDF: p. 1 and the reference list.
- Lee 2012, shelf PDF: p. 81.
- Christensen 2020, shelf PDF: pp. 23–24.
- Chernoff 1952, shelf scan: pp. 500 and 504, read as page images.
- Transtrum–Qiu 2016, shelf PDF: p. 7.
- Khasminskii–Yin 2004, shelf PDF: Thm 4.3, p. 1553.
- Clason, arXiv 2001.00617v3. It is not on the shelf; I downloaded it to `~/.claude/jobs/898b1db8/tmp/targeted/dl_clason/`. Read: (4.4) and the preface.
- Route (b) outputs, `notes/exampleA_coarse/route_b_g*.txt`, every run.

Routes, as `EXAMPLE_A_COARSE` names them:
- route (a) is the exact sampled information of the effective equation (eq:leakynoise), computed on a grid;
- route (b) is a simulation of the full two-variable system, sampled the same way. It gives a lower bound J^b on the information.

## Verdicts

| passage | verdict | one line |
|---|---|---|
| Opening ¶1, "Many full models share the same coefficients, and so the same reduced model" | OK | True: Λ is fixed, so equal ρ gives an equal reduced model. |
| Opening ¶3, prose | FIXED | "fixes it as well as the reduced model does" overstated the leak case. The grid and Prop. 4(ii) say "at least that" (equality iff D_C g A⁻¹Cᵀ = 0). Also "What decides it" had two possible antecedents. |
| Opening ¶3, grid | OK | Rows match Prop. 4(i)–(ii) and the whole-record limit in §4.3 (1/ε, 1/√ε). Its conditions are deferred to Prop. 4 by the next sentence. |
| Opening ¶3, pointer sentences | OK | Prop. 2 sorts by (eq:sort). Prop. 4 gives κ_g. |
| Remark after Prop. 4's proof, "Where Dρ is onto…" | OK | ⟦HAND⟧ If Dρ is onto, the fibres are submanifolds with tangent ker Dρ. g ∈ A_ρ is constant on them, so Dg vanishes on ker Dρ. The example: g = θ₁+θ₂², ρ = θ₁, Dg(θ₁,0) = (1,0), ker Dρ = span e₂, so D_ker g = 0 but g varies on the fibre. D_ker g is defined just above, in Prop. 4. §\ref{sub:ex7} holds the diameter. |
| Conjecture 1, hypothesis | FIXED | Its content matches `CONJ1_SOURCES` (D independent of z and a scalar; the noises independent). But "D …, independent of the fast noise" read as a property of D, not of the noise. |
| Paragraph after Conjecture 1 | TRIMMED (+ sense fix) | KY Thm 4.3, p. 1553 reads "sup … \|e_{ε,n}\| = O(ε^{n+1})" on compact connected manifolds, as the paper says. "by my reading", "checked …" and "pre-registered" are kept. The paragraph's first "the linear pair" pointed back to §4.2's pair, `CHECKS.md` row 25. That pair is scaled differently from the pair in `check_averaging_correction.py` and `notes/conj1/`, so it now reads "a linear slow–fast pair". The trim names which check goes with which case. Confirmed against the script header (sympy, linear slow–fast system) and `CHECKS.md` row 28. |
| Example A, §4.2 cell | TRIMMED + FIXED | The drift-only ratio "about three times" is 3.46 at γ = 10 ⟦HAND⟧ 4.960e−4/1.432e−4, and 2.9 / 2.6 at γ = 20 / 40. The 7.5% holds at γ = 10 only (10.5% at γ = 20). The "at γ = 10" the old text had is restored, with "about 3.5". "7% for its efficient part at one unit" holds only for the 4000-run set (1.07, 1.03, 0.99) and the finer step (1.05). The 2000-run and 1000-run seeds give 1.12 and 1.26, so it is now scoped "in the largest runs". |
| Figure 3 caption | TRIMMED; one item OPEN | Matches `FIG3B_REDRAW` and the figure: the legend, dashed red for the entry, γ = 5 and 20 in (a). OPEN: the score is named U, which is also `\unc`, the data uncertainty; the legend prints U as well. |
| §4.2 status sentence ("Both rows are checked … the first by two routes") | OK | Scoped to the kernel block and its efficient part, as the reversal check (item 5) asked. |
| §4.2 pointer (Figure 3(b), a record sampled at one unit) | OK | (b) is now that record. "Where L_⊥ accumulates" is the efficient part shown. |
| Limits, "checked against a simulation … (within 15% for the entry)" | OK | All route (b) runs give J^b/I^a from 0.887 to 1.153. |
| Chernoff footnote | OK | Thm 2, p. 500: for tests rejecting when S_n > na, inf_a(β+λα)^{1/n} → ρ for every λ ∈ (0,∞). Lemma 8, p. 504: for X the log-likelihood ratio, ρ = inf_{0<t<1} M₀(t) = inf E₀[(f₁/f₀)^t]. Lemma 8's side condition (X ≢ 0, finite with probability one) is not in the footnote. That is acceptable for a credit note. |
| Hudde citation | OK | (2) is on p. 1. Hudde et al. attribute the formula to Alekseev [1] and Gröbner [19] and cite Hairer, Nørsett and Wanner [21], Thm I.14.5. The sign of (eq:carried) agrees with their (2). |
| Clason citation | OK | v3: (4.4) is "the Morozov discrepancy principle", ‖T R_α y^δ − y^δ‖ ≤ τδ. The preface says "Here I mainly followed the seminal work [Engl, Hanke & Neubauer…]". |
| Lee citation (both places) | OK | Thm 4.12 (Rank Theorem) is on p. 81. ρ and the binding function are smooth, as the theorem needs. |
| Christensen citation | OK | Def. 2.1.3, p. 24: Λ′β = P′Xβ. The surrounding text, end of p. 23 and p. 24, says "Estimable functions are linear functions of β that are identifiable". |
| Transtrum–Qiu clause | FIXED | Only k_f and k_r collapse to K_d = k_r/k_f (TQ p. 7: "Only the identifiable combination Kd = kr/kf can affect the dynamics"). k_c stays identifiable, so "leaves only K_d identifiable" was loose. The hedge "the nearest I have found" is kept. |
| Symbol rename, I_ker and Ĩ_ker | OK | ⟦HAND⟧ Ĩ_ker = I_ker − ε²C I_C⁻¹ Cᵀ. That is ε²L_⊥ in row 1 and εL_f⊥ in row 2, matching the table's (I_T⁻¹)_ker. §4.3: ε²L = I_ker, and (κ_g U)² carries Ĩ_ker. No old K or S is left on these objects. |
| Symbol rename, τ_s | FIXED | τ_s was never named as the sampling interval. Table 1's caption now says "by the sampling interval τ_s". |

Counts by verdict, 20 rows: OK 13, FIXED 4, TRIMMED 1, TRIMMED + FIXED 1, TRIMMED with one item OPEN 1. Separately, 1 footnote mark moved. Open items are listed below.

## Edits, old → new

1. Opening ¶3:
   - old: `What decides it is whether the claim changes along the directions the reduction forgets. If it does not, the record fixes it as well as the reduced model does.`
   - new: `What decides $\cond_g$ is whether the claim changes along the directions the reduction forgets. If it does not, the record fixes it no better than the reduced model does, and as well for an exact reduction.`
2. Footnote on experimental design (Transtrum–Qiu):
   - old: `where the equilibrium approximation leaves only $K_d=k_r/k_f$ identifiable.`
   - new: `where the equilibrium approximation leaves the rates $k_f$ and $k_r$ identifiable only through $K_d=k_r/k_f$.`
3. Conjecture 1:
   - old: `Let the slow equation carry noise $D$, a scalar function of $x$ alone, independent of the fast noise, and let`
   - new: `Let the slow equation carry noise independent of the fast noise, with level $D$ a scalar function of $x$ alone, and let`
4. Table 1 caption:
   - old: `and what follows from it, by sampling, to leading order`
   - new: `and what follows from it, by the sampling interval $\tau_{\mathrm{s}}$, to leading order`
5. Footnote mark moved (molinari2020, identification region): `of the claim\footnote{…}, and` → `of the claim,\footnote{…} and`.
6. Paragraph after Conjecture 1:
   - old: `The formula is the averaging expansion carried one order further; the slow-noise terms arise because $\langle\nabla_x\Phi\rangle\neq\nabla_x\langle\Phi\rangle$. The method is that of \textcite[Ch.~10--11]{pavliotis2008}: Result~10.1 and the cell problem (11.3.1), one order up. On compact state spaces \textcite[Thm~4.3]{khasminskii2004} expand the backward equation of the full system to $O(\epsilon^{2})$ on a finite horizon. For an observable of $x$ alone, with $z(0)$ in the fast invariant law, their first-order term reduces, by my reading, to the part of \eqref{eq:leff} of order $\epsilon$ (checked symbolically and on the linear pair, \path{notes/conj1/}). Example~A lies outside their hypotheses: $x$ on the line, a deterministic fast sector, a check on the stationary density. That is why this stays a conjecture. It passes three checks, the first symbolic (\path{notes/check_averaging_correction.py}), the second by hand and the third by Monte Carlo (\path{notes/check_exampleA_density.py}): on a linear slow--fast pair it is exact through relative $O(\epsilon)$ and wrong in sign without the cross term $2D\langle\nabla_x\Phi\rangle$; with a deterministic fast sector it is \eqref{eq:correction}; with slow noise it is \eqref{eq:leakynoise}, whose stationary density matches a pre-registered Monte Carlo of the full system to the next order. Nothing in it depends on detailed balance.`
   - new: `The formula carries the averaging expansion of \textcite[Ch.~10--11]{pavliotis2008}, Result~10.1 and the cell problem (11.3.1), one order further; the slow-noise terms arise because $\langle\nabla_x\Phi\rangle\neq\nabla_x\langle\Phi\rangle$. On compact state spaces \textcite[Thm~4.3]{khasminskii2004} expand the backward equation of the full system on a finite horizon, with error $O(\epsilon^{2})$. For an observable of $x$ alone and $z(0)$ in the fast invariant law, their first-order term is, by my reading, the order-$\epsilon$ part of \eqref{eq:leff} (checked symbolically and on a linear slow--fast pair, \path{notes/conj1/}). Example~A lies outside their hypotheses ($x$ on the line, a deterministic fast sector, a check on the stationary density), so this stays a conjecture. It passes three checks. On the linear pair it is exact through relative $O(\epsilon)$ and wrong in sign without the cross term $2D\langle\nabla_x\Phi\rangle$ (symbolic, \path{notes/check_averaging_correction.py}). With a deterministic fast sector it is \eqref{eq:correction} (by hand). With slow noise it is \eqref{eq:leakynoise}, whose stationary density matches a pre-registered Monte Carlo of the full system to the next order (\path{notes/check_exampleA_density.py}). Nothing in it depends on detailed balance.`
7. Example A, §4.2 cell. The first sentence, on the rescaling, is unchanged.
   - old: `Sampled at a fixed interval coarser than $1/\gamma$, with $\sigma$ known, the effective equation \eqref{eq:leakynoise} depends on $\gamma$ only through $1/\gamma$, in its drift and in its noise amplitude. So, to leading order, $I_{\gamma\gamma}(T)$ is $T/\gamma^{4}$ times a factor set by the interval: of order $\epsilon^{2}$ per unit of $\log\gamma$, the first row of Table~\ref{tab:rows}. With the values of Figure~\ref{fig:leak} and an interval of one unit of time, $\gamma^{4}I_{\gamma\gamma}/T$ is $1.4$ at $\gamma=10$ and about $2.6$ for large $\gamma$; with two units, $0.65$ and about $1.1$ (the exact sampled information of \eqref{eq:leakynoise}, by two independent solvers). The efficient part is $67\%$ of the entry at $\gamma=10$ with one unit and $40\%$ with two. A simulation of the full system sampled the same way agrees for $\gamma$ from $10$ to $40$, within $15\%$ for the entry and $7\%$ for its efficient part at one unit; a check of its time step is not settled (\path{notes/exampleA_coarse/}). The drift-only formula for a continuous record of \eqref{eq:leakynoise} \parencite{kutoyants2004} gives about three times the entry at one unit and an efficient part of $7.5\%$. It counts the drift only, and for a continuous record of the full system the second row of Table~\ref{tab:rows} applies. Recorded continuously, the entry falls as $\gamma^{-3}$, of order $\epsilon$ per unit of $\log\gamma$, the second row. Its efficient part is $84\%$ to $99\%$ of it for $\gamma$ from $10$ to $160$. At $\gamma=40$ the continuous entry is about 16 times the entry sampled at an interval of one unit. At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$ fits the simulation to $0.3\%$ there (Monte Carlo, \path{notes/blocks_reversal/exampleA_continuous.py}).`
   - new: `At a fixed sampling interval coarser than $1/\gamma$, with $\sigma$ known, the effective equation \eqref{eq:leakynoise} depends on $\gamma$ only through $1/\gamma$, in drift and noise amplitude. So $I_{\gamma\gamma}(T)$ is to leading order $T/\gamma^{4}$ times a factor set by the interval: order $\epsilon^{2}$ per unit of $\log\gamma$, the first row of Table~\ref{tab:rows}. With the values of Figure~\ref{fig:leak}, $\gamma^{4}I_{\gamma\gamma}/T$ is $1.4$ at $\gamma=10$ and about $2.6$ for large $\gamma$ at an interval of one unit of time, $0.65$ and about $1.1$ at two (exact for \eqref{eq:leakynoise}, two independent solvers). At $\gamma=10$ the efficient part is $67\%$ of the entry at one unit, $40\%$ at two. A simulation of the full system sampled the same way agrees for $\gamma$ from $10$ to $40$: within $15\%$ for the entry and, in the largest runs at one unit, $7\%$ for the efficient part; its time-step check is not settled (\path{notes/exampleA_coarse/}). At $\gamma=10$ the drift-only continuous-record formula for \eqref{eq:leakynoise} \parencite{kutoyants2004} gives about $3.5$ times the entry at one unit, with an efficient part of $7.5\%$. A continuous record of the full system is in the second row: the entry falls as $\gamma^{-3}$, order $\epsilon$ per unit of $\log\gamma$, with an efficient part of $84\%$ to $99\%$ for $\gamma$ from $10$ to $160$. At $\gamma=40$ the continuous entry is about 16 times the entry at one unit. At $\gamma=160$, with the same values, the law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$ fits the simulation to $0.3\%$ (Monte Carlo, \path{notes/blocks_reversal/exampleA_continuous.py}).`
   - Dropped as duplicates:
     - "It counts the drift only", which repeats "drift-only";
     - the second "Table~\ref{tab:rows}" and the second "Figure~\ref{fig:leak}", now "the same values";
     - "there".
8. Figure 3 caption, panel (b):
   - old: `(b) For a record of $x$ sampled at an interval of one unit of time, from the effective equation \eqref{eq:leakynoise} at $\gamma=10$, with process noise $\sigma=0.45$ known and $(\varepsilon_0,ab,\gamma)$ free: the stationary density $\pi(x)$; the density $\propto\pi(x)\,\mathbb{E}[U_\gamma^{2}\mid x(t)=x]$ of the $\gamma\gamma$ entry of the information by the starting point $x(t)$ of each transition (dashed), where $U$ is the score of the density of $x(t+1)$ given $x(t)$; and the density $\propto\pi(x)\,\mathbb{E}[r^{2}\mid x(t)=x]$ of its efficient part in \eqref{eq:efficient}, where $r$ is $U_\gamma$ minus its regression on $U_{\varepsilon_0}$ and $U_{ab}$ over the stationary record. Each is normalised to unit area.`
   - new: `(b) A record of $x$ sampled at intervals of one unit of time, from the effective equation \eqref{eq:leakynoise} at $\gamma=10$, with $\sigma=0.45$ known and $(\varepsilon_0,ab,\gamma)$ free. The stationary density $\pi(x)$; the $\gamma\gamma$ entry of the information by starting point $x(t)$ (dashed), $\propto\pi(x)\,\mathbb{E}[U_\gamma^{2}\mid x(t)=x]$ with $U$ the score of the transition density; and its efficient part \eqref{eq:efficient}, $\propto\pi(x)\,\mathbb{E}[r^{2}\mid x(t)=x]$ with $r$ the residual of $U_\gamma$ after regression on $U_{\varepsilon_0}$ and $U_{ab}$ over the stationary record. Each is normalised to unit area.`
   - Panel (a) is unchanged.

## Trims

Counted by `guard.py`. It uses the same method on the snapshot and the result: math, refs and citations each count as one token, and commands are stripped.

| passage | words before | after | fewer |
|---|---|---|---|
| Example A §4.2 cell (column A, with its row heading) | 308 | 275 | 11% (33 words) |
| Paragraph after Conjecture 1 | 190 | 169 | 11% (21 words) |
| Figure 3 caption | 128 | 110 | 14% (18 words) |

All three fall short of the 20–30% aim. The cell and the paragraph are mostly numbers, hypotheses, status markers and locators. Three cuts were restored after a second look because each carried content: "order ε per unit of log γ" for the continuous record, "the continuous entry", and "the effective equation" in the caption. The cell's fixes also added about 12 words: "at γ = 10", "in the largest runs at one unit" and "with the same values".

Guard results, snapshot against result:
- No numeral was lost in the cell or the paragraph. The cell gained "10" and "3.5". The caption lost the "1" of x(t+1), now "the transition density".
- Markers kept:
  - cell: "about" ×5, "not settled";
  - paragraph: "by my reading", "checked", "pre-registered".
- "Monte Carlo" in the paragraph went from 2 to 1. The dropped one was the label "the third by Monte Carlo". The check is still described as "a pre-registered Monte Carlo".
- No (citation key, locator) pair was lost or gained anywhere in the file.
- No `\eqref`, `\path` or `\label` target was lost.
- Two occurrences fewer of `\ref{tab:rows}` and `\ref{fig:leak}`; both still have other occurrences.

## Footnotes

- **Count: 33, not 34.** grep finds 39 `\footnote` strings. Six are not footnotes: the `\CHECK` macro definition and five `\footnotesize`. The footnotes pass counted 34, two of them `\CHECK` marks in the body (Lee, Chernoff). Since then the Lee mark became an inline locator, and the Chernoff mark became the credit footnote. So 32 + 1 = 33.
- **Moved (1).** The molinari2020 mark, "identification region of the claim\footnote{…}, and", sat before the comma. It now sits after it.
- **Considered, left as is.**
  - The rank-condition footnote (Rothenberg, Christensen) ends the hypothesis sentence of Prop. 3, not the "if and only if" sentence. That sentence ends in a display, so there is nowhere to put a mark after it. The footnote also discusses the constant-rank hypotheses, and Prop. 1's footnote likewise ends the statement.
  - The jcgm2008 footnote sits on "$\unc$ belongs to the record". It credits terms defined in the Objects table above, and a table cannot carry one.
  - The hashemi2024 mark ends a sentence whose first clause it credits. It is in the same sentence.
- **Form.** Many footnotes take the form "Topic: source." This is the paper's convention and not a full sentence. Left unchanged, since the only licensed fix is moving a mark.
- **Overlap with the body, minor, left.**
  - The Hudde Thm 1.1 footnote repeats "twice continuously differentiable in its start" and the moment bounds from its sentence. It adds the Itô-process, predictable-drift and p > 4 conditions.
  - The FIC footnote's "matched to (split) in (fic)" restates the pointer in the body.
- None sits in math, a caption, a table or a title: inspected in place.

## Leftovers sweep

| searched | found |
|---|---|
| "notes and references", "see the notes", "endnote", "Sources not yet read" | none |
| `tab:checks` | none |
| `Table~` | only `tab:rows`, which exists |
| Δ as a sampling interval | none. Every `\Delta` is a change, except `\Delta_x` in Conjecture 1, a Laplacian. That overlap was noted in `SYMBOL_RENAME`; left. |
| K or S for the kernel block or Schur complement | none. What remains: K the number of conditions, S the set in (eq:diam), the quoted K and S in the FIC footnote, Example S, S_xx, K_d. |
| "7.5" | once, in the drift-only continuous sense |
| "unchecked" | none |

Also found:
- `\CHECK` and `\CHECKin` are defined but no mark remains in the text. That is consistent with LOG ("No \CHECK marks remain").
- `notes/CHECKS.md` l. 29 now calls the 7.5% drift-only and continuous. Not stale.

## Open items

1. **Figure 3, the symbol U.** The caption and the legend of `fig_leak.pdf` call the transition score U. U is `\unc`, the data uncertainty, in §1 and §3. A rename, to s or ℓ for example, needs `paper/fig_instantiated.py` re-run, which is outside core.tex. One caution: `s` is already the reduced score in §4.2's "Coarse record" bullet, and ℓ the leak score.
2. **Trims short of 20%** (11%, 11%, 14%). Cutting further would drop numbers or hypotheses.
3. **"two independent solvers" (Example A cell).**
   - The two codes are the claim's route (a) and the checker's chain. Both use a birth–death chain with `expm_frechet`.
   - They agree at every shared point up to γ = 80.
   - The method-independent Crank–Nicolson route ran at γ = 10 and 20 only.
   - "about 2.6" and "about 1.1" come from route (a) at γ ≤ 320, extrapolated.
   - "about" marks this; left. The user may want "(γ ≤ 80)".
4. **Route (b) seeds.** Efficient ratios at one unit, γ = 10: 1.07 (4000 runs), 1.12 (2000), 1.26 (1000), 1.05 (2000, finer step). The 1000-run value is about 2.4 combined standard errors from the 4000-run value. Now scoped "in the largest runs"; the spread between seeds is not explained.
5. **Table 3 overflows the page** by 32.6pt; it was 89.6pt before this pass. Its caption collides with the page number on p. 20. The fix is a layout change outside the passages in scope.
6. **Edits to wording the user approved today.** The Conjecture 1 hypothesis sentence and the "7% … at one unit" clause both reword repairs the LOG records as approved by the user. The meaning is kept and the scope made explicit. The user may veto either.

## Counts

- Lines of core.tex changed: 8.
- Words, `wc2.py`, prose + tables and figures: 7265 + 1430 before, 7256 + 1385 after.
- Pages: 23 before, 23 after.
- Footnotes: 33 before, 33 after.

## Build

- Final directory: `~/.claude/jobs/898b1db8/tmp/targeted/build/run_161002/`, from copies of core.tex, refs.bib, fig_leak.pdf and fig_instantiated.pdf. An earlier build, `run_160435/`, was superseded.
- Ran xelatex, biber, xelatex, xelatex (TeX Live 2025, `/Library/TeX/texbin`), each under `perl -e 'alarm shift; exec @ARGV' 180`. All four exited 0. The log, bbl and pdf have fresh timestamps (16:10).
- No `!` errors, no undefined or multiply defined references, no "??" in the PDF text, and biber gave no warnings.
- Two overfull hboxes, at the bibliography line: 2.2 pt and 12.3 pt, both known.
- "Float too large for page by 32.6pt" for Table 3 (`tab:examples2`). The snapshot, built the same way in `snap_161024/`, gives 89.6pt, so the problem predates this pass and the trim reduced it. On p. 20 the table caption still runs into the page number. Listed as open.
- Checked as rendered images:
  - p. 1, from the first build; the Opening is unchanged since then;
  - pp. 18, 20 and 21, from the final build.
- core.tex was `cmp`-identical to the built copy before the PDF was copied to `paper/core.pdf`.
