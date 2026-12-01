# B_s2 (§2 "The definition"): cuts record

## 1. Word counts (running prose)
Counted outside displays, figures, Definitions, Lemma 1 and its proof. Math in `$...$` counts as one token, each `\ref`/cite
as one token, `\CHECK{}` text excluded.

- Before: 1229
- After: 925 (a cut of about 25%)

The cut is well short of half. After the first pass, most of what is left in this section is definitions (§2.1), conditions,
credit, or the three arguments of §2.4 that the brief says to keep. To cut more I would have had to remove one of those.

## 2. Paragraph by paragraph

| Input paragraph (first words) | What happened | Sentences removed, with category |
|---|---|---|
| "The *record* is the time series…" (§2.1) | shortened | none removed. "It takes the parameters…" merged into the model sentence. "the state it starts in included" became "the starting state included". |
| "An error is written as a change, as Corless and Fillion write it…" | shortened | "as Corless and Fillion write it" dropped; the `\parencite[\S2]{corless2016}` stays. "which is" ×2 dropped. |
| "Numerical analysis states these errors on the state…" (§2.2, to eq:residualshift) | shortened | "Numerical analysis states these errors on the state": signpost (the heading says it). The scope clause (record = output of a scheme for θ₀) kept. |
| "A model θ′ that starts at x̂(0) reproduces the curve exactly iff…" | converted to displays + shortened | The worded iff-chain ("reproduces iff r=0 … unique because Lipschitz … By (residualshift) this is (structured)") became one display `θ′ reproduces x̂ ⇔ r_{θ′}=0 ⇔ (structured)`, with its two justifications in one line: argument moved to display. "So a backward error Δθ is that backward error confined…" and "It is a structured backward error [higham1992]" merged. "Both cases occur for Euler's scheme: … (Appendix)": duplicate of appendix, now a pointer on the previous sentence. |
| "The integration ties the residual to the forward error…" | shortened | "The integration ties the residual…": signpost. "The dynamics carries each residual forward to the present, and the forward error on the state is their sum.": gloss of (carried). "The second term is for the parameters that set the start.": gloss of (sensitivity). |
| Figure 1 | untouched | — |
| "With noise the model is dX=…" | shortened | "and its solution is a distribution of trajectories": gloss (the next two sentences carry the point). The path-by-path vs. distribution argument kept, shortened. "It is the mean square of the structured residual …, in units of the noise, times the length of the record.": gloss of (pathdistance). The Girsanov credit moved before the display (it dangled after it). |
| Definition 1 | verbatim | — |
| "Where the record has noise the unit of the norm…" | shortened | none removed; sentences compressed and two merged. |
| Definition 2, Lemma 1 | verbatim | — |
| Proof of Lemma 1 | tightened | Every step kept. "‖Dg Δθ‖ ≤ κ_g‖JΔθ‖ and ‖JΔθ‖ ≤ 2tol by the same chain" became one display chain. The final step became a display. |
| "The bound near θ needs the condition on a neighbourhood…" | kept verbatim | — |
| "The standard bound runs from the backward error to the forward error…" | shortened | "the condition number of the fit" (a second time) dropped: gloss (Def. 2 names it). "At zero tolerance it bounds the backward error by κ times the forward error (Appendix).": gloss of (settled) at tol=0. Credit sentence (Fillion) kept. |
| "With the whole record for the statistic these are the errors of §2.2…" | shortened | "these are the errors of §2.2": gloss (the display shows it). "For the record of a scheme, Δφ(θ₀) is its forward error and Δθ=θ′−θ₀ its backward error…": duplicate of appendix (App. S ¶2 says the same). |
| "*A statistic.* Take one statistic…" | shortened | "It sorts the regularities of records into classes by its value, and φ(y) names one class.": gloss. "So a backward error is no longer one change. To first order every Δθ∈ker J is one." merged into one sentence. Argument kept. |
| "*A tolerance.* A record of a system with noise…" | shortened | "This is the statement of §2.2 that a model fits when its residual is its own noise.": folded into the previous sentence as a clause with a pointer. Argument kept. |
| "*Every backward error, not the smallest.*…" | shortened | "for a model θ̂ that fits" moved into the math as θ̂∈Θ_tol(y). "the second step being (forwardg)" moved before the display as "by (forwardg)". "What matters is the whole set, since a claim can differ across it.": gloss of the display's sup. Argument (standard question vs. question about the system) kept. |
| "A reduction is the case where every statistic in use…" | cut | signpost / forward pointer to §3, which defines the reduction. |

## 3. Conditions kept
- The parameters include everything the model is given, including the starting state: §2.1, kept.
- The binding function is a fixed functional (such as the mean), and the Jacobian J: §2.1, kept.
- A model is selected by φ(y) of a single record: §2.1, kept.
- The record is the output of a scheme for an intended model θ₀: §2.2, first sentence.
- An ODE from a given start, F_θ Lipschitz, x̂ a differentiable curve: §2.2, kept verbatim.
- θ′ started at x̂(0); uniqueness from Lipschitz: the lead-in to the new display and the line after it.
- F_θ and the curve C¹, x̂(0)=x_θ(0), the definition of U_θ(t,s) along the curve: kept before (carried).
- For a curve with corners (carried) is checked numerically, not derived: kept.
- (sensitivity) holds to first order for the structured residual, with U_θ along x_θ: kept.
- Noise: σ known and invertible; drift parameters; record the whole state on [0,T]; the record stationary: all kept.
- The unit of the norm with noise and without, and which results hold for any norm: the paragraph after Def. 1.
- The neighbourhood of constant rank, not a point: the sentence after Lemma 1, verbatim.
- Tangent space ker J where J has constant rank: §2.4, "A statistic".
- The tolerance holds at a stated level of confidence: §2.4, "A tolerance".
- θ̂ fits: now θ̂∈Θ_tol(y) in §2.4, "Every backward error".

## 4. Credit kept
All present in the output (checked by script: the same set of cite commands and the same two `\CHECK` marks).
- `\parencite[\S2]{corless2016}` (§2.1). The words "as Corless and Fillion write it" were dropped; the citation stays.
- `\textcite{arioli2004}` (§2.1).
- `\parencite[(2.1)]{higham1992}` (§2.2).
- Alekseev and Gröbner (named), `\textcite[(2)]{hudde2024}` with its `\CHECK{…}` kept verbatim, and `\textcite[(4)]{corless2025}`.
- `\parencite[(A.8)--(A.9)]{dupuis2015}` (Girsanov).
- `\parencite{fillion2014,fillion2018}` with `\CHECK{bodies unread}` kept verbatim.
- Figure 1 caption, untouched: `corless2016`, `higham2002`.

All `\label`s are present and attached to the same objects (diffed). The Definitions, the Lemma and the figure are
byte-identical to the input. Test compile: the output spliced into a copy of core.tex in /tmp builds with XeLaTeX. The only
errors come from fig_leak.pdf, which was not copied into the test directory.

## 5. Flagged (reported, not fixed)
1. **σ means two things.** σ is the noise matrix in §2.2. It is also the least nonzero singular value of J in the proof
   of Lemma 1, next to σ_min.
2. **The "Every backward error" display is unqualified.** It gives `≤ 2κ_g tol` with no "to first order", and without the
   constant-rank neighbourhood that the remark after Lemma 1 (and Prop. `prop:forward`) requires. Also, θ*∈Θ_tol(y) holds
   only at the stated confidence level. So the bound holds only at that level, and the display does not say so.
3. **"A claim g is the same across them exactly when Dg vanishes on ker J"** (§2.4, A statistic) is a pointwise,
   first-order statement. The remark after Lemma 1 says the pointwise condition is not enough. The wording "the same
   across them" may overstate.
4. **(carried) path by path for the SDE** ("driven by the same noise … holds path by path") is neither derived nor cited.
   As cited, the formula needs a differentiable curve. It plausibly works because additive noise cancels in the
   difference ⟦HAND, unverified⟧, but the text does not say so.
5. **(pathdistance) leaves out the initial law.** For a stationary record, the relative entropy over [0,T] also has a
   term for the relative entropy of the two initial (stationary) laws. That term is O(1) against the O(T) term shown, and
   the display omits it. It may be meant as leading order in T.
6. **J is defined twice for the whole record.** One definition is J = Dφ ∂_θ x_θ, without noise. The other is
   ‖JΔθ‖² = Δθᵀ I₁ Δθ, with noise. The text does not say how the two relate.
