reviewed: false

# Symbol rename, 2026-12-03

Three symbol clashes in `paper/core.tex` were reported by an independent check. The paper's own uses were renamed. The K of conditions, the set S, the Δ of changes and the quoted Claeskens–Hjort notation were kept. No mathematics, number or other word was changed.

## Choices

| object | old | new | where the new letter already appears |
|---|---|---|---|
| kernel block of the Fisher information (§4.2, eq. blocks, Table tab:rows, §4.3 "The whole record") | `K` | `I_{\ker}` | nowhere. It sits beside the stiff block `I_{\mathcal{C}}`, and `(I_T^{-1})_{\ker}` keeps its meaning: `(I_T)_{\ker}=T\,I_{\ker}` |
| Schur complement, the efficient information for the kernel coordinates (eq. efficient, eq. leakrate, §4.3) | `S` | `\tilde I_{\ker}` | nowhere; `\tilde` was unused. The tilde follows the usual notation for efficient information (e.g. van der Vaart, *Asymptotic Statistics*, §25.4) |
| sampling interval (Table tab:rows, §4.2 "Coarse record" bullet) | `\Delta` | `\tau_{\mathrm{s}}` | the exact string appears nowhere. **Residual overlap:** the base letter τ is also Euler's step in Example S (lines 654–658) and the quoted `\tau_0` in eq. fic. The Euler step is the interval between that example's recorded states, so it is the same kind of object |

Rejected for the sampling interval:
- `h`: the constraints h(θ)=0.
- `\tau` bare: Euler's step.
- `\delta t`: δ is a rate in Example C (lines 726–777), so `\delta t` reads as δ·t.
- `\Delta t`: lines 223 and 225 already use it for a change of the tuning coordinates t.
- `T` or `T_s`: T is the record length, and also the temperature in Example B.

Decorated L was not used. `L_\perp`, `L_{\mathrm f}`, `L_{\mathrm f\perp}`, `L_0` and `L_{\mathrm{eff}}` are already taken. In row 1 the kernel block is ε²L itself, so another L would add a third letter for one object.

## Replacements

| file | `K`→`I_{\ker}` | `S`→`\tilde I_{\ker}` | `\Delta`→`\tau_{\mathrm{s}}` | lines changed |
|---|---|---|---|---|
| `paper/core.tex` | 5 (lines 502, 505, 507, 520, 594) | 6 (505, 507 ×2, 510, 512, 597) | 7 (522 ×2, 523, 532 ×4) | 502, 505, 507, 510, 512, 520, 522, 523, 532, 594, 597 |
| `notes/CHECKS.md` | 0 | 0 | 4 (line 25, the row "Table 1, a linear slow–fast pair") | 25 |

The task named Example A and Limits among the places where Δ was the sampling interval. Neither has a Δ symbol for it: Example A says "Sampled coarser than 1/γ", and Limits says "one sampling interval … a shorter one". Nothing was changed there. CHECKS.md has no K or S for the kernel block or the Schur complement.

## Mechanical check

The script is `/Users/pmahon/.claude/jobs/898b1db8/tmp/rename/check.py`. It compares each file with its snapshot, `core_before_rename.tex` and `CHECKS_before_rename.md`, in the same directory. All of these passed:
- The line counts are unchanged.
- The changed lines are exactly the lists above.
- The new symbols were absent from the snapshots.
- Reverse check: substituting new→old over the whole file (`\tilde I_{\ker}`→S first, then `I_{\ker}`→K, then `\tau_{\mathrm{s}}`→`\Delta`) reproduces each snapshot byte for byte. So every changed line differs only in the renamed symbols.
- No old symbol is left on a renamed object. Every remaining bare K, S or Δ in core.tex was listed and is a keeper:
  - **K:** the number of conditions (lines 435–482); `K_d`, the dissociation constant of Transtrum's example (484); the quoted "Q is written K" (612).
  - **S:** the set in eq. diam (186–191); the quoted "S the full model" (612); the heading "Example S" (653); `S_{xx}` (731).
  - **Δ:** every remaining `\Delta` is a change (Δθ, Δφ, Δπ, Δg, Δk, Δt). The one exception is `\Delta_x` in Conjecture 1 (line 707), a Laplacian. It is outside this task and was left alone. Its overlap with the Δ of changes is a possible further clash.

## Build

- Built in a fresh directory, `/Users/pmahon/.claude/jobs/898b1db8/tmp/rename/build_132213/`, from copies of core.tex, refs.bib and fig_leak.pdf.
- Ran xelatex, biber, xelatex, xelatex, each under a 180 s alarm. All four exited 0.
- The log has no `!` errors, no undefined references or citations, and no rerun warnings.
- Two overfull boxes, both the known bibliography lines (Chis et al. 2014, 2.2 pt; Corless and Fillion 2016, 12.3 pt). No new overfull box from the wider Table 1 column.
- Biber gave one warning, the known duplicate key `machta2013`.
- Before the PDF was copied to `paper/core.pdf`, core.tex was confirmed identical to the built copy.
