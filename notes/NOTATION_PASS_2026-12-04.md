reviewed: false

# Notation and presignalling pass on `paper/core.tex`, 2026-12-04

The author asked for this pass. Dense prose statements of fact are recast as notation, and presignalling is cut. No
mathematics, number, citation or claim changed. Snapshot before the pass:
`~/.claude/jobs/898b1db8/tmp/core_before_notation.tex` (outside the project). Clean build:
`~/.claude/jobs/898b1db8/tmp/notation/build/final/`.

Result: 5 recasts (changes 1, 2, 3, 4, 8) and 3 presignalling cuts (changes 5, 6, 7). One pointer is folded into
recast 1. A presignalling sentence with no later statement would have been recast, but none was found. Pages 23 → 23.

## Changes (old → new)

1. **§2.1, the leak by kind of reduction (the worked target).** Kind: recast, with the pointer folded in.
   - Old: "An exact marginalisation has none, an asymptotic elimination leaks at the order of its small parameter and
     a truncation leaks what it truncated." Then a separate paragraph: "Appendix~\ref{app:examples} works a slow--fast
     system with a leak (A), an equilibrium marginalisation with none (B) and a truncation (C)."
   - New: "By kind, with the examples of Appendix~\ref{app:examples}," then
     `Ψ−Λ∘ρ = { 0 | exact marginalisation (B, at equilibrium) ; O(ε), ε its small parameter | asymptotic elimination
     (A, slow–fast, ε=1/γ) ; what it truncated | truncation (C, Markov reduction: the second pole of (sxx)) }`.
   - Reason: three cases with their sizes, packed into one sentence.
   - How it departs from the proposal, and why:
     - The leak is written $\Psi-\Lambda\circ\rho$, not $L$. The paper already uses $L$ for the kernel block of
       `eq:blocksJ`/`eq:coarse`, and §4.1 reads "the leak …, $L$ of (blocksJ)".
     - Line B has no $\int p_\theta(y,z)\,dz$. The paper does not define $p_\theta$ (only $p_c$, the density of
       $\Lambda(c)$), and the symbol would be used once.
     - Line A is $O(\epsilon)$ with $\epsilon=1/\gamma$, not $\epsilon\Psi_1+O(\epsilon^2)$. The paper never defines
       $\Psi_1$. §4.2 gives order $\sqrt\epsilon$ for the whole of a continuous record. Limits calls the expansion
       of the score "assumed and not derived". Example A states only $O(\epsilon)$ with $\epsilon=1/\gamma$
       (`eq:smallrho`, and "a persistent $O(\epsilon)$ correction").
     - Line C names the Markov reduction. Example C has two reductions: the four-coefficient one is exact, and the
       second pole of (sxx) is the leak of the Markov reduction (§A.4 text before "Reduced observables").
   - Checked against the appendix:
     - B: "integrating out $z$ gives a factor independent of $m$ … the reduction is exact".
     - A: `eq:smallrho` $\epsilon=1/\gamma$; the leak is the transient plus the persistent $O(\epsilon)$ correction.
     - C: "its leak is the second pole of \eqref{eq:sxx}". Body §2.5 already calls C "a truncation".
   - Kept: "of order $\epsilon$, as are its first derivatives in $\theta$, here and in (flowobs)", and the only
     `\ref{app:examples}`.
2. **Proposition 1, four conclusions.** Kind: recast.
   - Old: "Then θ′ is observationally equivalent …; θ is not identified …; $v^\top I v=0$ …; and if θ∈Θ_U(y) then the
     whole fibre …" (one sentence). "For the third claim let …".
   - New: an `enumerate` (i)–(iv), in the proof's order. "For (iii) let …". The footnote stays on (iv). Roman labels
     follow the paper's (i)/(ii), and (c) would sit beside the symbol $c$.
   - Reason: four claims stacked in one sentence.
   - Follow-on: "Its last clause is (tube) at one point" → "Its clause (iv) is (tube) at one point."
3. **Remark after (jointmetric), injectivity against nonsingular information.** Kind: recast.
   - Old: three sentences, each an implication or non-implication with its witness.
   - New: the claim sentence, then a three-line `alignedat`:
     - injective ⇏ nonsingular (with the $c^3$ witness);
     - nonsingular at $\rho_k(\theta)$ ⇏ injective near it (with the $f(c)=c+c^2\sin(1/c)$ witness);
     - nonsingular at $\rho_k(\theta)$ ⇒ injective near it, when $c\mapsto\sqrt{p_c}$ is continuously differentiable
       into $L^2$.

     Then "In the second … In the third …", which carry the two reasons. The footnote is unchanged.
   - Reason: crossed implications.
   - Wording: "injective near the point" → "locally injective" (same meaning, one line shorter). Putting the old
     phrase back moves §4 to p.12 and the paper to 24 pages, so the change stays. Footnote 24 still says "injectivity
     near the point".
4. **§4.3 "The reach", the size of Θ_U(y) along the fibres.** Kind: recast.
   - Old: "… to a length of order U/ε for a coarse record and U/√ε for a continuous one, where for a continuous record
     εL⊥^{1/2}=√ε L_f⊥^{1/2}; for a statistic with the blocks fixed it is U/ε."
   - New: a two-line `cases` display:
     - U/ε, for the whole of a coarse record and for a statistic with the blocks fixed;
     - U/√ε, for the whole of a continuous record, where εL⊥^{1/2}=√ε L_f⊥^{1/2}.
   - Reason: three cases in one sentence, the last as an afterthought.
5. **§4.1, grade paragraph.** Kind: presignalling cut (one clause).
   - Old: "A record long enough to bring U below that part along v resolves a functional in the approximate grade, at
     a rate set by the leak and by how finely the record is sampled (§ex5)."
   - New: "A record long enough to bring U below that part along v resolves a functional in the approximate grade
     (§ex5)."
   - Reason: the cut clause announces §4.2, which states it: the two regimes, ε√T and εT, and "the leak setting the
     strength". The pointer (§ex5) is kept, and the rest of the paragraph is the author's, unchanged.
   - A first try merged the paragraph's three sentences into one. It was denser than the original and was reverted.
6. **§4.2, lead to the two sampling cases.** Kind: presignalling cut.
   - Old: "The kernel block of (blocks), the kernel block of its inverse and the bound (leakrate) then take two forms by
     the sampling, to leading order in ε, with".
   - New: "To leading order in ε the sampling gives two cases of (blocks) and (leakrate), with".
   - Reason: the list of the three objects repeats what each case's display (coarse)/(continuous) and the "bound is …"
     sentence give. Both eqrefs are kept.
7. **§4.2, last paragraph.** Kind: presignalling cut.
   - Old: "The slow equation corrected to first order in the leak is a conjecture (Conjecture~\ref{conj:leaky},
     \S\ref{app:exA})." Cut.
   - Reason: it announces Appendix A's "One order further is a conjecture" and Conjecture 1. Limits states that the
     coarse rate rests "on a conjectured generator (Conjecture~\ref{conj:leaky})".
   - **Author's veto:**
     - The sentence was already a one-line pointer.
     - It flagged, at the point of use, that Figure 3(b) rests on a conjecture.
     - It is also the cut that keeps the paper at 23 pages. Before it the body spilled one block to p.17, making 24
       pages.
8. **Appendix A, "Information about the fibre", the γ × interval values.** Kind: recast (numeric results, so a small
   array is allowed).
   - Old: "γ⁴I_γγ/T is 1.4 at γ=10 and about 2.6 for large γ at an interval of one unit of time, 0.65 and about 1.1 at
     two (exact for (leakynoise), two independent solvers). At γ=10 the efficient part is 67% of the entry at one
     unit, 40% at two."
   - New: a 3×2 array with columns τ_s=1 and τ_s=2 and these rows:
     - γ⁴I_γγ/T at γ=10;
     - γ⁴I_γγ/T at large γ;
     - the efficient part at γ=10.

     Then "The first two rows are exact for (leakynoise), by two independent solvers."
   - Reason: a 2×2×2 crossed numeric grid in two sentences. The "exact … two solvers" qualifier keeps its original
     scope (the γ⁴I values only). $\tau_{\mathrm s}$ is the sampling interval defined in §4.2.

## Considered, left as prose (reason)

- **Pointers kept, since each is followed by its full statement:**
  - Opening ¶3 (the κ_g cases): an overview of Propositions 2 and 4, which the author accepts. Its last two sentences
    are one-line pointers.
  - "Proposition 4 has three limits" (Limits).
  - "One order further is a conjecture" (§A.2).
  - "It passes three checks" (§A.2).
  - "(coarse) and (continuous) below" (§4.2).
  - "\eqref{eq:reach} follows from the factorisation in Limits, item 2", the only statement of where (reach) comes from.
- **Already one sentence per case:**
  - §4.2 "Where $D_{\ker}g$ lies in the range … Where it does not …";
  - the numerical-check sentences in §4.2 and §A.2;
  - Example A/B/C identified-algebra lines;
  - Example S logistic paragraph.
- **Recast, then reverted to keep 23 pages** (each display cost 1–3 lines, and the body spilled to p.17):
  - Proposition 4(ii), the sub-cases $D_{\ker}g=0$ / $\neq0$;
  - §4.2 "$L_\perp$ need not be nonsingular", the two cases by the slow noise level;
  - the §2.5 bullet "an exact marginalisation (B) …, a truncation (C) …", split one kind per bullet.

  They are worth doing if the page count is allowed to move.

## OPEN

- **§1.1, the backward error of a linear system** ("…equals the residual divided by a size of the data weighted by
  that solution"). A formula needs Higham's norms and weights, which the paper does not state. Left as prose.
- **§2.6, Chernoff exponent** ("the best exponent in T of the average error … is the Chernoff information"). A display
  would need a symbol for the least average error, used once; the formula lives in the footnote. Left as prose.

## Mechanical check (Python, `~/.claude/jobs/898b1db8/tmp/notation/mech.py`; snapshot against new, counts not sets)

- **Footnotes:** 33 → 33, bodies byte-identical. None sits inside a display. Proposition 1's footnote sits in item (d)
  and renders as 15.
- **Citations (command + locator + key):** none lost.
- **Labels and paths:** none lost.
- **`\ref`/`\eqref`:**
  - `\ref{conj:leaky}` 2 → 1 and `\ref{app:exA}` 1 → 0 (change 7). The label `app:exA` still exists, and Example A is
    still reached through `app:grid` and by name.
  - `\eqref{eq:sxx}` 3 → 4 (change 1).
- **Numbers:** none lost. Gained 1, 2 (τ_s=1, τ_s=2) and 0 (the first case of change 1).
- **Hypothesis keywords:**
  - ε=0 27 → 27; constant rank, stationary, ergodic, independent and coarse unchanged.
  - injective 17 → 19 (change 3).
  - first order 16 → 15: the sentence cut in change 7 ("corrected to first order in the leak"). Conjecture 1 ("To
    $O(\epsilon)$") carries it.
  - continuous 24 → 23: change 4 merges "a continuous one … for a continuous record" into one row, "the whole of a
    continuous record". No hypothesis is lost.
- **Ordinal back-references, re-read by hand:**
  - "For (iii)" and "Its clause (iv)" (change 2).
  - The proofs' "first step", "Limits, item 2" and "first case below / second" are unchanged and still true.

- **Full diff against the snapshot, read once:** nine hunks. Change 2 is two hunks (the statement and "Its clause
  (iv)"); each of the other changes is one. Proposition 4, the §4.2 $L_\perp$ sentence and the §2.5 bullets are
  byte-identical to the snapshot.

## Counts

| | before | after |
|---|---|---|
| `wc2.py` prose words (excludes displays and inline math) | 8310 | 8179 |
| words including displays (letters only, commands stripped) | 10196 | 10140 |
| pages (XeLaTeX, clean build) | 23 | 23 |
| `wc -w core.tex` | 11520 | 11496 |

Per section (wc2): A reduction 1642 → 1615, Several conditions 750 → 727, A leak 1807 → 1744, Examples 1684 → 1666;
the others are unchanged. `wc2.py` drops text moved into displays, so the pages and the words-including-displays count
are the fair length measure.

## Build

- **Steps:** a fresh directory; xelatex, biber, xelatex, xelatex, each under a 180 s alarm.
- **Errors and references:** no errors, no undefined references.
- **Overfull boxes:** the two in the bibliography (2.2 pt, 12.3 pt) are the baseline. One new box of 0.11 pt is the
  Remark's display, under the 5 pt limit.
- **Pages rendered and looked at:** 6, 7, 8, 11, 12, 13, 15, 16 and 19, all from the final build except 6, 11,
  15 and 19, whose content is the same in the final build.
- **Widow:** p.16 opens with "rank.", the last word of Limits ¶1, because the reach display of change 4 adds a line on
  p.15. No content is affected.
- **PDF:** copied to `paper/core.pdf`.
