reviewed: false

# §2.1 recast into mathematical presentation (2026-12-05)

This pass recasts §2.1 "The reduction as a factorisation" of `paper/core.tex` from prose into a definition with one
aligned display, followed by one display of results. It folds in the corrections of
`notes/LEAK_CLASSES_CHECK_2026-12-05.md`: 4 WRONG and 15 NIT (NIT 0–14). It also fixes Appendix C, gives the √ε
statement one home, and adds two bibliography entries.

- Snapshot before the pass: `/Users/pmahon/.claude/jobs/898b1db8/tmp/core_before_recast.tex` (not overwritten).
- Edited: `paper/core.tex`, `paper/refs.bib`, `paper/core.pdf` (build output), and this record.
- Diff against the snapshot: hunks only at line 53 (Opening), lines 242–252 → 242–268 (§2.1), line 545 → 561 (§4.2),
  line 801 → 817 and line 815 → 831 (Appendix C).
- The new definition is Definition 3, so later definition numbers shift by one. The paper uses `\ref` throughout; notes
  that cite definition numbers by hand may be off by one.
- Mechanical check: `/Users/pmahon/.claude/jobs/898b1db8/tmp/recast/mech_check.py`.

## §2.1: old → new

**Unchanged.**
- The opening paragraph: full model, reduced model, reduction.
- eq:factor and its label.
- The leak sentence. It now names the leak $\Psi-\Lambda\circ\rho$ inline.
- The fibres sentence.
- "Only eq:factor is used …", with its Pillai–Jirsa footnote.

**Old (snapshot lines 244–252).** Five prose paragraphs, *Exact*, *Asymptotic*, *Truncation*, *Uncontrolled* and
*Examples*, 763 words by the check's count.

**New (lines 243–268).**
1. `\begin{definition}[classes of reduction, by control of the leak]\label{def:classes}`. Its body is one `array`, one
   line per class (some broken over two rows): name, defining condition, form of $\Psi-\Lambda\circ\rho$.
   ```
   (E) exact:         ρ(θ)=ρ(θ′) ⇒ Ψ(θ)=Ψ(θ′)                                   Ψ−Λ∘ρ = 0
   (A) asymptotic:    in a stated norm on signed measures, uniformly in C¹
                      on compact sets of the other coordinates                 Ψ−Λ∘ρ = εΨ⁽¹⁾ + o(ε)
   (T) truncation:    Ψ = Σ_k Ψ_k,  Λ∘ρ = Σ_{k≤m} Ψ_k,
                      ‖Σ_{k>m} Ψ_k‖_{C¹} ≤ ε given before the leak is computed  Ψ−Λ∘ρ = Σ_{k>m} Ψ_k
   (U) uncontrolled:  Λ∘ρ, or only φ′∘ρ of (13), an ansatz                       the leak bounded at most a posteriori
   ```
2. One paragraph of the conditions that do not fit the display:
   - (E): Λ is induced on ρ(Θ). Fibres of ρ inside the orbits of an invariance give one (Lehmann).
   - (A): ε ≥ 0 is a constant or a function on Θ. Derivatives along the fibres are taken in a coordinate in which the
     leak enters at order ε. A pointer for √ε. The sources go to a footnote (Haken; Pavliotis–Stuart).
   - (T): what the sum is in; Λ∘ρ is the law the kept part fixes, where it fixes one; ε is in the units of eq:beta. A
     convergent sequence is an expansion; a finite expansion kept whole is (E).
   - (U): it holds moment closures and finite-network mean field. The footnote cites Kuehn (v2, §3.4) and Schnoerr et
     al. (§4.3.2), and says a closure proved to be a limit, or a term of a sequence with a tail bound given in
     advance, is not (U). That is the snapshot's negative form, kept negative.
   - The (U) row's last column and results line say "the leak", not Ψ−Λ∘ρ: with only φ′∘ρ (NIT 6) Λ∘ρ need not exist.
3. One display of results, one line per class:
   ```
   (E): Propositions 1–3, with Λ extended to 𝒞 where asked, and 4(i); ‖Δφ‖_v = 0 on the fibre (§4.1);
   (A): Propositions 1–3 for Λ∘ρ; for Ψ, (15), and (16) where root densities expand
        likewise in L², the Hellinger distance; Proposition 4(ii); ‖Δφ‖_v > 0 where the leak reaches v;
        the limits of Proposition 4(ii) as ε→0 and the regimes of §4.2;
   (T): (A) without the limits and the regimes: for a fixed φ, raising m changes ρ, ker Dρ
        and the blocks of (30), not Ψ, κ_g or ‖Δφ‖_v;
   (U): (T), once the leak is measured in C¹ on the neighbourhood in use (simulation, residual bound).
   ```
4. One paragraph of examples, followed by the cases in no class:
   - Examples: B is (E) for the equilibrium record. A is (A) in ε = 1/γ, with noise only under Conjecture 1 and the
     assumed expansion of the score. C with four coefficients is (E). Its Markov reduction is (T) on the pole terms of
     eq:sxx, with the kept pole to leading order in the fast time scale, so (A) too for a sampled record. A reduction can
     combine classes.
   - In none: a limit with no rate, or without convergence of first derivatives in θ; an exact reduction with
     infinitely many coefficients, such as Mori–Zwanzig with its memory in general.

**Departures from the brief's sample lines, and why.**
- **No symbol L for the leak.** L is the kernel block of eq:blocksJ, and §4.1 cites it as "$L$ of eq:blocksJ". The last
  column writes $\Psi-\Lambda\circ\rho$ instead, so no new symbol is introduced.
- **No `π_*`.** π is the coordinate map Θ → Π (§1.2). The marginal-on-Y×Z setting is gone: with the invariance source cut
  to one clause (cut 3), nothing uses P_θ or Z.
- **No `R_m`.** R is Proposition 3's stacked matrix and the residual process of §1.3. The tail is written
  $\sum_{k>m}\Psi_k$.
- **No `ρ_m` either.** ρ_k and Λ_k are the per-condition reductions of §3. The text says "raising m changes ρ".
- **No `dim 𝒞 < dim Θ` in (E).** NIT 1 cuts it as the wrong test. No rank condition was put in its place, since that
  would be a new claim.
- **Hellinger is not part of the (A) definition.** (A) is defined in a stated norm on signed measures (NIT 3). The
  results line adds, as the condition for eq:fisher, that root densities expand likewise in L² (the Hellinger distance);
  eq:kernel holds in any norm. That is the check's repair (WRONG 1) and its gloss ("root densities in L² with
  derivatives"). Hellinger is not a norm on signed measures, so it is stated as an added condition, not a choice of the
  defining norm.
- **`C^1` stands for "with first derivatives".** It is used three times, in (A), (T) and (U). It is distinct from the
  cross block C of eq:blocks.

## Disposition of each item in the check

| Item | Disposition |
|---|---|
| WRONG 1 (eq:fisher needs Hellinger) | Applied. (A) results line: "for Ψ, eq:kernel, and eq:fisher where root densities expand likewise in L², the Hellinger distance". The old "eq:kernel and eq:fisher hold up to the leak" is gone (asserted). |
| WRONG 2 (App. C l. 801) | Applied, expanded per the brief. See "Appendix C" below. |
| WRONG 3 (truncation admits every reduction) | Applied. The (T) condition includes $\|\sum_{k>m}\Psi_k\|_{C^1}\le\epsilon$ "given before the leak is computed", and "ε is in the units of eq:beta, which the norm of the expansion need not give". The (U) condition, "bounded at most a posteriori", makes (T) and (U) disjoint. |
| WRONG 4 (limits and grade do not transfer to m→∞) | Applied. (T) results line: "(A) without the limits and the regimes: for a fixed φ, raising m changes ρ, ker Dρ and the blocks of eq:blocksJ, not Ψ, κ_g or ‖Δφ‖_v". "the grade of a direction can change with m" is gone (asserted). |
| NIT 0 ("Reductions differ in what controls the leak") | Cut. The basis now lives in the definition's title, "by control of the leak". |
| NIT 1 (dim sentence) | Cut (asserted absent). |
| NIT 2 (Λ only on ρ(Θ); fibres within orbits) | Applied. (E) results: "with Λ extended to 𝒞 where asked". Source clause: "fibres of ρ inside the orbits of an invariance". |
| NIT 3 (norm, not metric) | Applied: "in a stated norm on signed measures". |
| NIT 4 ("Sources include") | Applied, in the footnote: "Sources of (A) include the elimination of fast variables". |
| NIT 5 (units of eq:beta) | Covered by WRONG 3: "ε is in the units of eq:beta". |
| NIT 6 (a closure gives moments, not a law) | Applied. (U) reads "Λ∘ρ, or only φ′∘ρ of eq:flowobs, an ansatz". The footnote adds "moments rather than a law" (Schnoerr et al. §4.3.2). |
| NIT 7 (a posteriori bounds called uncontrolled) | Applied by definition. (U) is "bounded at most a posteriori", so the class is explicitly "not controlled a priori". The check's term "certified" was not used: it is from memory and unopened. |
| NIT 8 (A needs the assumed expansion of the score) | Applied: "with noise only under Conjecture 1 and the assumed expansion of the score". |
| NIT 9 (C: asymptotic only for a sampled record) | Applied: "so (A) too for a sampled record". |
| NIT 10 ("a rate" → "a leading term") | Applied to the reason: "the limits of Proposition 4(ii) a leading term". Its second bullet has no repair string and was not applied. That bullet says a rate-free limit with converging derivatives could be measured as in (U), so its exclusion is by fiat. Noted here only. |
| NIT 11 (Mori–Zwanzig "in general") | Applied. |
| NIT 12 (Kuehn v2) | Applied, as `\textcite[v2, \S3.4]{kuehn2015}`, and in the bib note. |
| NIT 13 (√ε needs a reduced model that keeps the slow noise) | Applied where the statement lives, §4.2 (l. 561): "For such a record, with a reduced model that keeps that slow noise level, the leak's derivative …". |
| NIT 14 (App. C l. 815) | Applied, with "gap" in place of the check's "shift" so the term matches l. 817. See below. |

**The check's cut list** (§5 of the check) is applied in full:
1. NIT 0 removed.
2. The dim sentence removed.
3. The invariance source cut to one clause.
4. "The grade … no record carries information along it" removed: Proposition 1(iii) and the §4.1 display already hold it.
5. "The leak is εΨ⁽¹⁾ to leading order" removed. The display's last column is the expansion itself.
6. "The order depends on the metric …" and the √ε sentence replaced by a pointer.
7. "What the leak resolves …" replaced by the results display.
8. The sources list moved to a footnote.

## Homes of the √ε statement

- **§4.2, Continuous record (l. 561).** The home. It keeps the full statement, now with NIT 13's condition.
- **Opening (l. 53).** Cut to a pointer. Old: "…, or $1/\sqrt{\epsilon}$ when the observable is the whole of a
  continuous record and $\epsilon$ a fast time scale." New: "…; on the whole of a continuous record the order differs
  (\S\S\ref{sub:ex5}, \ref{sub:cond})." The sentence is about κ_g, whose continuous-record order is in §4.3, so both are
  named.
- **§2.1.** Cut to a pointer: "in the units of eq:beta the order depends on the record (\S\ref{sub:ex5})".
- **Left alone.** These are consequences in §4.3, not the statement: the √ε κ_g limit (l. 630), the reach display
  (l. 641) and the FIC remark.
- Asserted: the string "the leak's derivative along the fibre is of order $\sqrt{\epsilon}$" occurs exactly once.

## Appendix C

Both old strings were checked to occur exactly once before the edit. Line 803 stands.

**l. 801 → 817.**
- Old: "the reduction a practitioner would fit; its leak is the second pole of \eqref{eq:sxx}."
- New: "the reduction a practitioner would fit. Its rate and noise are the slow pole's rate and weight only to leading
  order in $1/\delta$, with the other parameters fixed. Its leak is the second pole of \eqref{eq:sxx} together with the
  gap between these coefficients and the slow pole's. Relative to $S_{xx}$, at $\omega$ of order one the gap is
  $O(\delta^{-2})$ and leads, against $O(\delta^{-4})$ for the dropped pole; at $\omega=0$ the two cancel."
- The scaling (δ large, others fixed) is the check's "δ alone" scaling. Under its fast scaling the orders are ε against
  ε³. The text states only the δ-alone orders.

**l. 815 → 831 (NIT 14).**
- Old: "The Markov reduction has a leak, the second pole, and that is where any information about the discarded
  coordinate sits."
- New: "The Markov reduction has a leak, the second pole and the gap. On a continuous record with $z$ fast the
  information about the discarded coordinates sits mostly at the second pole; on a record sampled at intervals of order
  one, in the gap."

## Bibliography

| Key | Entry | Verified from | Unverified |
|---|---|---|---|
| `kuehn2015` | @misc. Kuehn, "Moment closure---a brief review", 2015, arXiv:1505.02190; the note gives version 2 (29 Sep 2015), with no separate `version` field, so it prints once. Note gives the published version: Schöll, Klapp, Hövel (eds), *Control of Self-Organizing Complex Systems*, Springer 2016, pp. 253–271. | arXiv abstract page (title, sole author, v1 7 May 2015, v2 29 Sep 2015, journal-ref field). | The chapter DOI: the Springer page redirected to a login. The note says "chapter DOI unchecked". |
| `schnoerr2017` | @article. Schnoerr, Sanguinetti, Grima, "Approximation and inference methods for stochastic biochemical kinetics---a tutorial review", *J. Phys. A: Math. Theor.* 50(9), 093001, 2017, DOI 10.1088/1751-8121/aa54d9. Note: arXiv:1608.06582v2. | arXiv page (DOI, v2 12 Jan 2017) and the IOP landing page (title, authors, journal, volume 50, issue 9, article 093001, published 25 Jan 2017, DOI). | The journal's section numbering against arXiv v2. The text therefore cites "§4.3.2 of the arXiv version", and the note says so. |

- Fetched with the default client; page content was treated as data.
- Neither text was opened in this pass. The §3.4 and §4.3.2 quotations are the check's.

## Mechanical check (`mech_check.py`, run on the final file)

- **Citation keys of the snapshot's §2.1.** haken1980, lehmann2005, pavliotis2008 and pillai2017 all survive in §2.1.
  kuehn2015 and schnoerr2017 were added. Every cite key in the paper is in refs.bib.
- **`\ref`/`\eqref` targets of the snapshot's §2.1.** All survive in §2.1: eq:factor, eq:flowobs, prop:kernel,
  prop:rank, prop:forward, sub:grades, sub:ex5, eq:beta, eq:kernel, eq:fisher, eq:blocksJ, app:examples, conj:leaky
  and eq:sxx. No `\ref` in the paper is unresolved. No label was lost; `def:classes` is new.
- **Hypothesis keywords.**
  - Survive: uniformly, compact sets, function on Θ, signed measures, where it fixes one, negative, norm of the
    expansion, units of eq:beta, neighbourhood in use, residual, combine classes, Galerkin, cumulants, pole terms,
    convergent, kept whole, mean-field, closure, Mori–Zwanzig, infinitely many coefficients, no rate, Conjecture 1,
    equilibrium, ε = 1/γ, symmetry breaking, renormalisation, orbits, induced, ε ≥ 0, stated, singular perturbation,
    slow manifolds, averaging, homogenisation, ansatz, simulat-, Ψ⁽¹⁾ and o(ε).
  - Moved:
    - "metric" became "norm" (NIT 3).
    - "√ε" became a pointer to §4.2.
    - "dim" was cut (NIT 1).
    - "first derivatives" went from 5 to 2: three uses became $C^1$.
    - "grade" became $\|\Delta\varphi\|_v$ of §4.1, with `\S\ref{sub:grades}` kept.
    - "information" was cut, with Proposition 1(iii) (cut 4).
    - "exact" and "asymptotic" became the labels (E) and (A).
- **Content of each WRONG item: all asserted present.**
  - W1: the L²-root-density (Hellinger) condition on eq:fisher.
  - Footnote 15 in the negative form ("is not (U)").
  - W2: "only to leading order in $1/\delta$"; "$O(\delta^{-2})$ and leads, against $O(\delta^{-4})$"; "at $\omega=0$
    the two cancel".
  - W3: "given before the leak is computed"; "ε is in the units of eq:beta".
  - W4: "raising m changes ρ, ker Dρ and the blocks …, not Ψ, κ_g or ‖Δφ‖_v"; "(A) without the limits and the regimes".
  - Old strings asserted absent: W1, W2, W4 and NIT 1.

## Build

- Clean build in `/Users/pmahon/.claude/jobs/898b1db8/tmp/recast/build/final6/`: xelatex, biber, xelatex, xelatex, each
  under `perl -e 'alarm shift; exec @ARGV' 180`. All four exited 0, and the PDF timestamp is fresh.
- No errors. No undefined references or citations. biber reports no warnings.
- Overfull boxes are only the pre-existing ones: 0.11 pt at the Remark display, and 2.2 pt and 12.3 pt in the
  bibliography. None is in §2.1.
- Copied to `paper/core.pdf`.
- Rendered with pdftoppm and inspected:
  - p. 6 (§2.1): both displays legible, nothing past the margin.
  - p. 21 (Appendix C, l. 817) and p. 22 (l. 831).
  - The bibliography entries checked via pdftotext; each prints once and completely.
  - Earlier drafts overflowed by up to 65 pt. The fix was breaking rows, not shrinking.

## Words and pages

**§2.1** (from `\subsection{The reduction…}` to `\subsection{Reduced observables}`):

| Measure | Before | After |
|---|---|---|
| Source tokens | 834 | 667 |
| texcount | 828 | 473 |

texcount skips the `\text{}` inside the displays, so the source-token count is the fairer comparison.

**Pages.**
- §2.1 before: all of p. 6 and 2 lines of p. 7.
- §2.1 after: p. 6 exactly, footnotes included.
- The paper is 24 pages before and after. The whole-paper texcount went from 10772 to 10500.
- **The half-page target is not met.** §2.1 is still about one page. The two displays take more vertical space than the
  prose they replace. The opening paragraph and its equation alone take about 0.25 page. Getting nearer half a page would
  mean dropping conditions (the paragraph after the definition) or the results display.
