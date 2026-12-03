reviewed: false

# Hostile check of the two passes of 2026-12-03 on `paper/core.tex`

Before: `/Users/pmahon/.claude/jobs/898b1db8/tmp/pass/core_before_pass.tex`. After: `paper/core.tex`. Ledgers:
`notes/STRUCTURE_PASS_2026-12-03.md` (Pass 1, the correction, Proposition 4, Pass 2). Removed text:
`notes/CUT_DETAIL_2026-12-03.md`, `notes/CHECKS.md`. Correction source: `notes/BLOCKS_REVERSAL_CHECK.md` §4.
Line numbers are those of `paper/core.tex` on 2026-12-03. Read only; `core.tex` was not edited.

Every repair's old string was tested with Python `text.count(old) == 1` on `paper/core.tex`: all pass.

**Counts: 9 WRONG, 21 NIT.**

## 0. Mechanical checks (all pass)

- Citations, with every locator, and the seven `\CHECK` notes: before and after are the same multiset.
- Every `\ref`/`\eqref` resolves to a label. Unreferenced labels exist but are harmless.
- Every `\path{}` in the paper exists: the 13 scripts and notes files, the `notes/blocks_reversal/` directory and
  `notes/blocks_reversal/exampleA_continuous.py`.
- Numerals lost from the paper: 0.7, 40, 6 (the 40 % against 6 %) are in CUT_DETAIL. 14, 0.76, 0.987, 1.125, 1.18, 400,
  0.52, 5.4×10⁻³, 2.0×10⁻⁴, 100, 21, 200, 0.1049, 0.0997, γ = 30 and γ = 80 are in CHECKS.md. None is gone from all
  three files.
- Qualifier counts, before → after:

  | qualifier | count | where the lost ones went |
  |---|---|---|
  | injective | 18 → 17 | a CHECKS row |
  | constant rank | 20 → 15 | diameter paragraph ×2 and Conclusion, now Proposition 4; CHECKS ×2 |
  | to first order | 14 → 11 | diameter paragraph, Conclusion; Example S's modified equation, now in CUT_DETAIL |
  | stationary | 15 → 12 | the ledger accounts for each |
  | ε=0, ergodic, Lipschitz, Novikov, positive definite, Dφ′, "not decided", "assumed" | unchanged | — |
  | level of confidence | 3 → 4 | added in Proposition 4 |

  The ledger's accounts check out.

## 1. Lost content

### 1a. Gone from the paper and from both notes files (Pass 1 drops; they live only in the ledger)

The Pass 1 ledger records each item below as an approved or redundant drop. None is in CUT_DETAIL or CHECKS. None
carried a hypothesis that some theorem now lacks. Listed so the author can decide.

- **Opening.**
  - "Applying it needs four things one rarely has: …". Homes in the body exist, as the ledger says.
  - "Three of them read the Fisher metric of the data. The power of a class test instead reads a divergence…".
- **§2.5.**
  - "reparametrise the class and the same regularity has a different θ".
  - "A coordinate of θ given a meaning outside the chart, as that coupling is, is a functional like any other."
  - "``Identify θ'' demands that every such functional be identified at once. No claim needs that and the demand does
    not say which functionals fail."
  - With these gone, "A posterior on θ does not dispose of this" has a weak antecedent (N7).
- **Old §2.7.**
  - "Read this way the many-to-one is the theory's empirical content and not an embarrassment to it."
  - "Whether any theory of this kind has tested its robustness claim this way I have not checked." This is a statement
    of an unchecked prior-art question. Dropping it makes no false claim, but the paper no longer says the question is
    open.
  - "For the reduced observables the first half of eq:kernelprediction is eq:kernel."
  - "It is a statement about a claim whose meaning is fixed outside the model's own chart (§sub:ex3)."
- **Old §2.3.** "A claim about the full model needs a bound on the backward error in the coordinates π." Also "A
  backward error is no longer one change", folded into the rewritten paragraph.
- **§4.1.** "The data uncertainty has to be reported before the leak can be read against anything."
- **§4.2.** "Where the information comes from matters more than the constant".
- **Example S.**
  - "The intended model does not reproduce it".
  - "Δφ(θ₀) is the scheme's forward error and Δθ=θ̂−θ₀ its backward error" (in the notation of §sub:bea).

### 1b. Pass 2 cuts

Each is in CUT_DETAIL or CHECKS, verbatim, as the ledger says. I checked the two Example A paragraphs, §2.6/§2.7, Limits
item 3, the Example S logistic paragraph and all 16 old Checks rows (plus the 3 Pass 1 rows) against those files.

### 1c. Scope changes

| where | change | verdict |
|---|---|---|
| §4.1 | "no record resolves it" became "at that order" | Weakened, with a reason in the ledger. OK. |
| Limits | "its worked rate for a coarse record" | Weakened, with a reason in the ledger. OK. |
| eq:reach | The old "closes to a length of order U/ε" held for any observable with the blocks fixed. It is now stated only "for the whole record". | The U/ε order for a statistic computed from a continuous record is no longer stated anywhere. See N5. |
| Opening grid | The orders now depend on sampling for any observable. | Strengthened beyond the evidence. See W2. |
| Table tab:rows | Its rows now compare Δ with ε for any reduction. | Strengthened beyond the evidence. See W3. |
| Proposition 4 | Gained "at the stated level of confidence", moved from the old diameter paragraph. | Harmless: the inequality is deterministic on Θ_U, and the phrase was there before. |
| Remark, §3 | "by itself" dropped | The Remark's first sentence carries it. OK. |

## 2. The correction (BLOCKS_REVERSAL_CHECK §4 list)

| check item | now | verdict |
|---|---|---|
| eq:blocks (l.525–528) | generic K, "order depends on the sampling (Table tab:rows)" | right |
| eq:efficient (l.530) | (1/T)S⁻¹, S=K−ε²CI_C⁻¹Cᵀ | right; ⟦HAND⟧ Schur complement of I_C in [[I_C, εCᵀ],[εC, K]] |
| eq:leakrate (l.535–538) | (1/T)D_ker g S⁻¹D_ker gᵀ; regimes in the table | right; but see W5 and N3 |
| l.542, I_1 | "with the kernel block of the record's row" | right; the whole-state sentence is still unscoped (N12) |
| l.545 | (κ_g U)² = (1/T)D_ker g S⁻¹ D_ker gᵀ | right |
| l.562 | "c_g of the first row" | right |
| l.597 | ε²L=K | right |
| eq:reach (l.602–605) | U/ε coarse, U/√ε continuous, "for the whole record" | right; N5, N6 |
| eq:fic (l.610) | Q=ε⁻¹L_f⊥⁻¹ "for the whole of a continuous record" | right |
| Limits (l.648) | both regimes | right |
| Conclusion grid (l.656, now the Opening) | two orders by sampling | **scope wrong: W2** |
| §5.1 pointer (l.520) | "set by the leak and by how finely the record is sampled" | right |
| Example A bullet (l.795–799) | split into coarse (σ known, unchecked, 7.5 % drift only) and continuous (γ⁻³, 84–99 %, 26×, 0.3 %) | right in content; the 0.3 % lost its γ (W4) |
| fig:leak caption (l.805) | "For a record sampled coarser than 1/γ" | right; N4 |
| Partly scoped (l.538, l.648, l.520) | kept | "assumed expansion" now points forward to a coarse-only expansion (N3) |

**Table tab:rows.**
- Row 1, coarse: S=ε²L_⊥, so (I_T⁻¹)_ker = L_⊥⁻¹/(ε²T), the bound is c_g²/(ε²T), and the standard deviation is small once
  ε√T is large.
- Row 2, continuous: S = εL_f − ε²CI_C⁻¹Cᵀ = εL_f⊥, so (I_T⁻¹)_ker = L_f⊥⁻¹/(εT), the bound is c_g²/(εT), and the regime
  is εT large.
- The caption's L_f⊥ = L_f − εCI_C⁻¹Cᵀ = L_f + O(ε) is right.
- These agree with check §4's table. The check's qualifier on row 1, "where L_⊥ is nonsingular at this order", sits in
  the paragraph after the table ("Where D_ker g lies in the range of the row's L_⊥ …"). OK.
- Missing: any statement that ε is a fast time scale (W3).

**Continuous-row display after Proposition 4, derived by hand ⟦HAND⟧.**
- In the continuous row, K = εL_f, so L := K/ε² = L_f/ε.
- Then L_⊥ = L − CA⁻¹Cᵀ = L_f/ε − CA⁻¹Cᵀ, and ε²L_⊥ = ε(L_f − εCA⁻¹Cᵀ) = εL_f⊥.
- eq:split's second term: ε⁻²wL_⊥⁻¹wᵀ = ε⁻²w(εL_f⊥/ε²)⁻¹wᵀ = ε⁻¹wL_f⊥⁻¹wᵀ. This is the display.
- εκ_g² = εD_C g A⁻¹D_C gᵀ + wL_f⊥⁻¹wᵀ → D_ker g L_f⁻¹ D_ker gᵀ, since w → D_ker g and L_f⊥ → L_f with A, C and L_f
  fixed. So κ_g is of order ε^{−1/2}.
- With D_ker g = 0, Proposition 4 gives D_C g(A − CᵀL⁻¹C)⁻¹D_C gᵀ. Here L⁻¹ = εL_f⁻¹, so the value is
  D_C g(A − εCᵀL_f⁻¹C)⁻¹D_C gᵀ, and ε does not cancel. It is still at least the reduced value: the identity holds at
  fixed ε.
- Reach. From J^TJ = E diag(A, ε²L_⊥) Eᵀ, two compatible models differ along the kernel by Δk with
  ‖S^{1/2}Δk‖ ≤ 2U. Here S^{1/2} = εL_⊥^{1/2} = √ε L_f⊥^{1/2}, so the length is of order U/√ε.
- FIC: Q = (M⁻¹)_kk = S⁻¹ = ε⁻¹L_f⊥⁻¹.
- All of these agree with the paper.

**Script.**
- The rerun (`perl -e 'alarm shift; exec @ARGV' 120 python3 -I notes/check_prop4_generic.py`) gives output identical
  to the record, digit for digit.
- The file in `notes/` is the script printed in the record.
- The script reimplements the algebra, so it is a check of the algebra, as the record says. The hand derivation above
  is the independent route.
- The 4.77 at ε = 0.1 in the limits block is not evidence either way: that block has no positive-definiteness guard on
  S.

**ε² or ε√T stated without a row.** Every match of a regex over the whole file was read: ε^{2}, ε^{4}, ε√T, √ε, 1/ε,
≫ and "leak block".
- l.552, l.813 and l.682 are scoped to the coarse row.
- l.608, l.620 and l.668 are Proposition 4's algebra, exact for any L.
- **One unscoped sentence remains: l.567, "The regimes in ε√T have the form of weak, semi-strong and strong
  identification" (W5).**
- l.822 still says "leak block" (N4).

## 3. Findings

### WRONG

**W1. l.560, the kernel-coordinate sentence, is false for three of the table's four ε-bearing columns.**
- In ε coordinates the kernel block's power drops by 2 (ε²→ε⁰), as check §4 says. Check §4 says it of the kernel
  block only.
- (I_T⁻¹)_ker moves the other way: Var ε̂ = ε² Var(log γ̂), so ε⁻² becomes ε⁰.
- A variance bound on ĝ and a regime in T do not depend on the coordinate. Their ε-order assumes D_ker g is O(1) in
  that coordinate.

old: `The orders in Table~\ref{tab:rows} are per unit of the fibre coordinate in which the leak enters at $O(\epsilon)$, such as $\log\gamma$ in Example~A; per unit of $\epsilon$ itself each power drops by 2.`
new: `The orders in Table~\ref{tab:rows} are per unit of the fibre coordinate in which the leak enters at $O(\epsilon)$, such as $\log\gamma$ in Example~A, with $D_{\ker}g$ taken in that coordinate. Per unit of $\epsilon$ itself the power of the kernel block drops by 2 and that of $(I_T^{-1})_{\ker}$ rises by 2; the bound and the regime do not depend on the coordinate.`

**W2. Opening grid (l.65): the order by sampling is stated for every observable. It holds only for the whole record.**
- Proposition 4 is for "the observables in use".
- A statistic that satisfies eq:flowobs (O(ε) leak with O(ε) derivatives) has kernel columns of J of order ε. Its
  kernel block is then ε²L, so κ_g is of order 1/ε even when the statistic is computed from a continuous record.
  Example: the long-run distribution of x, from the grid's row for §2.2.
- The grid says 1/√ε there, which is false. §4.3 scopes both the reach and Q to "the whole record". The grid does not.
- It also compares Δ with ε, which needs ε to be a time (W3).

old: `where the leak reaches $g$: of order $1/\epsilon$ for a record sampled at an interval $\Delta\gg\epsilon$, $1/\sqrt{\epsilon}$ for a continuous record`
new: `where the leak reaches $g$: of order $1/\epsilon$, except $1/\sqrt{\epsilon}$ when the observable is the whole of a continuous record and $\epsilon$ a fast time scale (Table~\ref{tab:rows})`

**W3. Table tab:rows: its rows compare the sampling interval Δ with ε, but ε is defined (eq:factor) as the leak size of
any reduction.**
- eq:factor includes truncations and marginalisations, where ε is not a time and "Δ/ε ≫ 1" has no meaning.
- The evidence (a linear pair and Example A) is slow–fast, with ε the fast time.
- No sentence scopes the table so. The status sentence names the systems checked but not the class the rows are for.

old: `\caption{The kernel block of \eqref{eq:blocks} and what follows from it, by sampling, to leading order in $\epsilon$.`
new: `\caption{For a slow--fast reduction, with $\epsilon$ the fast time scale: the kernel block of \eqref{eq:blocks} and what follows from it, by sampling, to leading order in $\epsilon$.`

**W4. Grid cell A, §4.2 (l.813): the 0.3 % fit no longer binds to γ = 160.**
- The comma splice reads "84 % to 99 % … for γ from 10 to 160, at γ = 160, …, and the law … fits … to 0.3 %".
- One reading is that the law fits across 10–160. The Pass 1 ledger records it about 20 % off at γ = 10 (1.01e−3
  against 8.37e−4), so that reading is false.

old: `Its efficient part is $84\%$ to $99\%$ of it for $\gamma$ from $10$ to $160$, at $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is about 26 times the display, and the law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$ fits the simulation to $0.3\%$ (Monte Carlo`
new: `Its efficient part is $84\%$ to $99\%$ of it for $\gamma$ from $10$ to $160$. At $\gamma=160$, with the values of Figure~\ref{fig:leak}, the entry is about 26 times the display, and the law $a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$ fits the simulation to $0.3\%$ there (Monte Carlo`

**W5. l.567: the last unscoped ε√T.**
- It follows a sentence that covers both rows.
- On a continuous record the information is ε, so the strength is √ε and the Andrews–Cheng variable is √(εT)
  ⟦HAND⟧.

old: `The regimes in $\epsilon\sqrt{T}$ have the form of weak, semi-strong and strong identification, with the leak setting the strength.`
new: `The regimes in $\epsilon\sqrt{T}$ for a coarse record, and in $\sqrt{\epsilon T}$ for a continuous one, have the form of weak, semi-strong and strong identification, with the leak setting the strength.`

**W6. Limits item 1 (l.663): "without a jump" has no argument in the paper. With the Checks table gone it has no
status either.**
- Its only support was the Checks row for Proposition 4 ("the first and third limits in a two-parameter case",
  `check_forward_error_through_reduction.py`).
- Pass 2 filed that row as proof-backed. The third limit (the bias) is algebra from ω=−wᵀ. The first is not.

old: `at fixed $\unc$ the backward error passes from (ii) to (i) without a jump.`
new: `at fixed $\unc$ the backward error passes from (ii) to (i) without a jump (checked numerically in a two-parameter case, \path{notes/check_forward_error_through_reduction.py}).`

**W7. §4.2 Coarse-record bullet (l.562): new general claim, no status.**
- The claim: "The constant L is not uniform in Δ. With the slow noise level known it grows as Δ shrinks and meets the
  second row at Δ∼ε."
- The evidence is the linear pair only. The parenthetical status before it covers the ε⁴ clause.
- In the check, L itself grows like 1/Δ whatever is free. The "noise level known" condition belongs to L_⊥ meeting
  the second row.

old: `The constant $L$ is not uniform in $\Delta$. With the slow noise level known it grows as $\Delta$ shrinks and meets the second row at $\Delta\sim\epsilon$.`
new: `In that pair the constant $L$ is not uniform in $\Delta$: it grows as $\Delta$ shrinks, roughly as $1/\Delta$, and with the slow noise level known $L_\perp$ grows with it and meets the second row at $\Delta\sim\epsilon$ (same check).`

**W8. §4.2 Continuous-record bullet (l.563): new general claim, no status.**
- The claim, "The information comes from frequencies of order 1/ε, where the effective noise level of the reduced
  model meets the bare one", rests on the linear pair: 69 % of L_⊥ at γ/10<ω<γ (`freqsplit.py`), plus a hand argument.
- For Example A the check names a different mechanism (a fast filter on a rough path) and did not split by frequency.

old: `\item \emph{Continuous record.} The information comes from frequencies of order $1/\epsilon$, where the effective noise level of the reduced model meets the bare one.`
new: `\item \emph{Continuous record.} In the linear pair the information comes from frequencies of order $1/\epsilon$, where the effective noise level of the reduced model meets the bare one ($69\%$ of it at $\gamma/10<\omega<\gamma$, \path{notes/blocks_reversal/freqsplit.py}).`

**W9. Conjecture 1 (l.749): "three numerical checks" is a new misstatement of status.**
- Per `notes/conjecture1_leaky_correction.md` §Checks:
  - check 1 is exact symbolic algebra (sympy);
  - check 2, the deterministic fast sector, is hand algebra, in neither cited script ("determin" occurs in neither);
  - only check 3 is numerical (Monte Carlo).
- The old text said "three checks".

old: `It passes three numerical checks (\path{notes/check_averaging_correction.py}, \path{notes/check_exampleA_density.py}):`
new: `It passes three checks, the first symbolic (\path{notes/check_averaging_correction.py}), the second by hand and the third by Monte Carlo (\path{notes/check_exampleA_density.py}):`

### NIT

- **N1. Opening, l.59–65.**
  - "leak" is used in the grid ("where the leak reaches g") before any definition. The Opening glosses "an error of
    size ε" but never names it the leak.
  - The gloss of L_⊥ positive definite ("let that error not imitate a change of them") gives one way L_⊥ can be
    singular. It omits the other: a direction the leak does not reach.
  - The other pre-definition terms are glossed: A, ε, D_ker g, Dρ, A_ρ and Δ.
  - old: `let that error not imitate a change of them ($L_\perp$ positive definite)`
  - new: `let that error, the leak, reach every direction the reduction forgets and not imitate a change of them ($L_\perp$ positive definite)`
- **N2. C, l.532–562.** C appears in eq:blocks, eq:efficient and the caption, but is defined only inside the
  Coarse-record bullet, as E[ℓsᵀ]. In row 2 there is no εℓ_v expansion, so C there means only the cross block over ε.
  - old: `a cross block of order $\epsilon$ and a kernel block $K$ whose order depends on the sampling`
  - new: `a cross block $\epsilon C$ of order $\epsilon$ and a kernel block $K$ whose order depends on the sampling`
- **N3. eq:leakrate, l.545.** "for the assumed expansion of the score" points forward to the coarse bullet, the only
  expansion written. Row 2 rests on checks, not on an expansion. The Pass 1 ledger says the phrase "covers both rows";
  as written it covers row 1.
  - old: `to leading order in $\epsilon$ and for the assumed expansion of the score, with`
  - new: `to leading order in $\epsilon$, for the assumed expansion of the score in the first row of Table~\ref{tab:rows} and as checked numerically in the second, with`
- **N4. Figure 3 caption, l.822.**
  - "leak block" no longer exists; §4.2 calls it the kernel block.
  - f and D are not defined anywhere in the paper. The only nearby use, "−γ²∂_γ f", was cut to CUT_DETAIL.
  - "For a record sampled coarser than 1/γ:" also scopes π(x), which does not depend on the record.
  - old: `the $\gamma\gamma$ entry of the drift's leak block from`
  - new: `the $\gamma\gamma$ entry of the drift's kernel block from`
  - Also define f and D as the drift and diffusion of eq:leakynoise.
- **N5. eq:reach, l.643.**
  - "where εL_⊥^{1/2}=√εL_f⊥^{1/2}" reads as general. It holds in the continuous row only.
  - The U/ε order for any statistic with the blocks fixed (the old scope) is no longer stated.
  - old: `where $\epsilon L_\perp^{1/2}=\sqrt{\epsilon}\,L_{\mathrm{f}\perp}^{1/2}$. \eqref{eq:reach} is checked numerically (\path{notes/check_reach_along_fibre.py}).`
  - new: `where in the second row $\epsilon L_\perp^{1/2}=\sqrt{\epsilon}\,L_{\mathrm{f}\perp}^{1/2}$; for a statistic with the blocks fixed it is $\unc/\epsilon$. \eqref{eq:reach} follows from the factorisation in Limits, item 2, and is checked numerically (\path{notes/check_reach_along_fibre.py}; the second row, \path{notes/check_prop4_generic.py}).`
- **N6. eq:reach status (the editors' doubt).** The new wording in N5 covers it: eq:reach is a consequence of the E
  factorisation, so "checked numerically" alone understates it. `check_reach_along_fibre.py` tests the ε²L form only.
- **N7. §2.5, l.383.** "does not dispose of this" lost its antecedent with the cut sentences (§1a).
  - old: `A posterior on $\theta$ does not dispose of this:`
  - new: `A posterior on $\theta$ does not remove the gap between $\theta$ and a claim:`
- **N8. Grid rows §sub:ex6 and §sub:ex7 both print "§2.6" (the editors' doubt).** Harmless: both rows are in §2.6. No
  change needed. Optionally merge the two rows' headings.
- **N9. Symbol clashes.**
  - K (kernel block) against K conditions in §3, and against "Q is written K" in the §4.3 notes.
  - S (Schur complement) against the set S of eq:diam, and against "S the full model" in the Claeskens note.
  - Δ (sampling interval) against Δθ and Δφ, "errors written as changes".
  - Consider renaming the kernel block and the interval.
- **N10. Limits, l.682, the estimator sentence (the editors' doubt).** "attains it" now follows two regimes.
  `notes/estimator_plan.md` says Δ-sampled data and "the bound in the paper is stated for Δ ≫ 1/γ only". The shorter
  interval is still about 24 fast times. Both runs are in row 1.
  - old: `One estimator on one simulated system attains it at one sampling interval`
  - new: `One estimator on one simulated system attains the first row's bound at one sampling interval`
- **N11. l.826, the Lean repository is unnamed.** The verdict on "no Lean names in the paper" is acceptable: every
  statement Lean checked is also proved in the text. But the reader cannot find "a separate repository".
  - old: `the Lean 4 statements are in a separate repository.`
  - new: `the Lean 4 statements, and where they live, are listed there too.`
- **N12. l.627, the whole-state sentence (open in the Pass 1 record).** It now sits next to "with the kernel block of
  the record's row", but a whole-state slow–fast record is in neither row. Check §3 calls this ⟦HAND, unverified⟧.
  - old: `With the whole state recorded, drift parameters and a stationary record, \eqref{eq:pathdistance} gives $I_1$ in closed form.`
  - new: `With the whole state recorded, drift parameters and a stationary record, \eqref{eq:pathdistance} gives $I_1$ in closed form; for a slow--fast system that record is in neither row of Table~\ref{tab:rows}, and its kernel block is not worked out here.`
- **N13. ⟦HAND⟧ eq:factor (l.269) against the continuous row.**
  - eq:factor assumes the leak's first derivatives are O(ε), without naming a metric.
  - In Fisher (Hellinger) units a continuous record's kernel block is εL_f, so the leak's derivative along the fibre is
    O(√ε) per unit time.
  - The whole continuous record therefore meets eq:factor only in a weaker metric, and §4.1's display "O(ε)" fails for
    it.
  - eq:fisher's "+O(ε)" still covers both rows.
  - Suggest one clause in the Continuous-record bullet: "For such a record the leak's derivative along the fibre is of
    order √ε in the units of eq:beta, not ε."
- **N14. l.636: the limit holds more than L_f fixed.**
  - old: `as $\epsilon\to0$ with $L_{\mathrm{f}}$ held fixed.`
  - new: `as $\epsilon\to0$ with $I_{\mathcal{C}}$, $C$ and $L_{\mathrm{f}}$ held fixed.`
- **N15. l.569: where L_⊥ accumulates now depends on the sampling too.** Check §3: frequencies near 1/ε on a
  continuous record.
  - old: `a property of the reduction (Figure~\ref{fig:leak}, for a coarse record).`
  - new: `a property of the reduction and of the record's sampling (Figure~\ref{fig:leak}, for a coarse record).`
- **N16. l.569, "Using this" has no clear antecedent.** Pre-existing.
  - old: `Using this needs the three blocks`
  - new: `Using the bound needs the three blocks`
- **N17. Continuous row: the slow noise level is fixed by the quadratic variation, so it cannot be a coordinate.**
  Otherwise I_C has an infinite entry. "where the limit is finite" (l.627) covers it only implicitly. Suggest one
  clause in the Continuous-record bullet: "the slow noise level is then fixed by the quadratic variation and is not a
  coordinate".
- **N18. §4.1, l.523, "at that order" has no order in sight.** The nearest is the display's O(ε). Suggest "at first
  order in the leak".
- **N19. l.702, Example S: "the residual is not structured" now stands without its reason.** The reason was the
  modified equation and "No change of θ makes the added term", both cut to CUT_DETAIL. The 62 % supports it
  numerically.
  - old: `For Euler's scheme on $\dot x=\theta x(1-x)$ the residual is not structured,`
  - new: `For Euler's scheme on $\dot x=\theta x(1-x)$ the residual is not structured (its first-order modified equation adds a term no change of $\theta$ makes),`
- **N20. l.565 and l.562, `notes/blocks_reversal/` is a directory pointer (the editors' doubt).** Acceptable. Example
  A's continuous figures name their script. For the ε⁴ clause, name `toeplitz.py`.
- **N21. l.592, "at the stated level of confidence" inside Proposition 4.** The inequality holds for every pair in
  Θ_U(y). The level of confidence concerns whether the system's model lies in Θ_U, which the next sentence says. This
  wording was inherited from the old diameter paragraph. Optional: drop it from the proposition.

## 4. Status honesty, with the Checks table gone

Claims that rest on a check and say so where they are made:
- eq:carried for a polygon;
- the factor T;
- ε⁴;
- both rows;
- the continuous display;
- eq:reach;
- singular L_⊥;
- Example S 0.100/0.105, 0.0499/0.0518, 62 %;
- Conjecture 1 (but see W9);
- Example A 7.5 %, γ⁻³, 84–99 %, 26×, 0.3 %;
- Example C, rank four.

Claims that rest on a check and do not say so: **W6** (no jump), **W7** (L not uniform in Δ), **W8** (frequencies of
order 1/ε).

Rows the editors judged proof-backed, re-judged:
- Propositions 2–4 and eq:leakrate as κ_g=c_g/ε are proved in the text. Agreed.
- S's residual on the state is algebra. Agreed.
- B, the Gaussian integral, is algebra. Agreed.
- C's four combinations and the trade follow from eq:sxx by algebra; "rank four" carries its status. Agreed.
- The residual with noise is exact: R_θ′ = σW. Agreed.
- eq:leakynoise takes its status from the Conjecture sentence. Agreed, with W9.
- The exception is W6.

## 5. The editors' doubts, verdicts

| doubt | verdict |
|---|---|
| Conjecture 1 sentence restored | Right to restore: it is the only status of eq:leakynoise, which Figure 3 and the 7.5 % use. Fix "numerical" (W9). |
| §2.6 and §2.7 merged; both grid rows print "§2.6" | Acceptable (N8). The three labels resolve correctly in sense: the Opening's "diameter there (§sub:ex7)" lands on the diameter. |
| Statuses added on eq:reach (and the forgotten start, ε⁴, C's rank four) | Keep. On eq:reach say it follows from the factorisation (N5/N6). Each of the others rests on a check and needs its status. |
| No Lean names in the paper | Acceptable: every Lean-checked statement is also proved in the text, so no citation relies on Lean. Say where the statements are (N11). |
| Examples grid split into two floats | Fine. |
| `blocks_reversal` directory pointers | Acceptable (N20). |
| CHECKS.md rows mention text the paper no longer shows | Fine. CUT_DETAIL holds it; a one-line pointer in CHECKS.md would help. |
| Estimator sentence (Pass 1 doubt) | It is row 1 (N10). |
| Whole-state sentence (Pass 1 open item) | Still open; scope it (N12). |

## 6. Bearing on the why

The correction makes "what a record says about a hidden direction" depend on resolution as well as length. The two
WRONG items of substance are both about scope:
- W2: the √ε order is a property of the whole fine-grained record, not of any statistic computed from it.
- W3: "fine" and "coarse" are measured against the fast time, which only some reductions have.

Read without those limits, the grid and the table claim more than the evidence (two slow–fast systems) carries.
