# E_s5 (§5 "A leak"): cuts record

## 1. Word counts (running prose)

Counted outside `equation`, `gather*`, `\[...\]`, `proposition` and `proof`. Inline math counts as one word. Citations count as one word. `\CHECK{}` text is not counted.

- Before: 865
- After: 685 (a 21% cut)

The cut is well short of half, and that is the honest result. Of the 685 words, 182 are the two credit paragraphs ("None of this is new…" and "In the vocabulary of identifiability analysis…"). They are citations, scope distinctions against the cited work, and the setup sentence for the labelled (eq:fic). Most of the rest are conditions: leading order, the factor T, singular L⊥, ε√T large, scalar g, units. Other sections also use several terms defined here: stiff/leak/cross block, the regression reading of L⊥, "efficient", the two kinds of singular direction, "approximate grade", and the weak/semi-strong/strong regimes. Limits, Example A and the fig:leak caption all lean on them, so those stay.

The Proposition and its proof are byte-identical to the input (checked with `cmp`). The proof's "The bound" step was not turned into displays: that would need a mean-value step the text does not write (see Flagged). The Conjecture is not in this section. It sits in Appendix A (core.tex line 628), and §5 only points to it with `Conjecture~\ref{conj:leaky}`. It was not touched.

## 2. Paragraph table

| Paragraph (first words) | What happened | Sentences removed: category |
|---|---|---|
| "Grade a direction $v$…" (§5.1) | Shortened; the grade cases became one unnumbered display, with the grade names (exact, approximate) in it | "Along $\ker D\rho$ the grade is exact at $\epsilon=0$. For $\epsilon>0$ it is approximate with … $O(\epsilon)$ … and still exact where it does not": argument moved to display (cases display). "The leak is the forward error of the reduction itself": duplicate of the leak's definition after (eq:factor) (core.tex line 224, which C_s3.out.tex keeps: "the error of the reduced model as an approximation to the full one"). "In this sense the identified algebra of §3.5 is leaky": gloss/summary. |
| "Once $\epsilon>0$ the leak can identify…" (§5.2) | Shortened | "Once $\epsilon>0$ the leak can identify directions the reduction forgets": duplicates §5.1 (signpost). "The questions are which ones and at what record length": signpost. The two score sentences were merged into one; both conditions kept. |
| "a stiff block, a leak block…" (after eq:blocks) | Shortened | "The stiff block resolves a functional in $\mathcal{A}_\rho$ at the parametric rate": gloss of the factor $T$ on $I_{\mathcal{C}}$. A grep of core.tex for "parametric" finds no use of it outside §5. The two "factor $T$" sentences were merged; the condition was kept. The block names were kept because Appendix A and the fig:leak caption use them. |
| "where $L_\perp$ is the covariance…" (after eq:efficient) | Kept, lightly tightened | None. The regression reading and "efficient" were kept because the fig:leak caption uses them. |
| "to leading order in $\epsilon$, with $D_{\ker}g$…" (after eq:leakrate) | Kept | None. |
| "The regimes in $\epsilon\sqrt{T}$…" | Kept; "as the parameter that sets" shortened to "setting" | None. |
| "This is the rate at which the identified algebra…" | Shortened; two sentences merged with a colon | "This is the rate at which the identified algebra of §3.5 grows with the record": signpost/summary (§5.1 already says the algebra grows with the record). "All three are the data metric scaled by $T$" was folded into the "Using this needs…" sentence as an appositive. |
| "In \eqref{eq:condg} take for the observable…" | Converted to displays (`gather*`, unnumbered) | The identities $J^\top J=I_1=I_T/T$, $\tol=T^{-1/2}$, $\cond_g^2=Dg\,I_1^{-1}Dg^\top$ and "right side of (eq:leakrate) is $(\cond_g\tol)^2$ to leading order": argument moved to display. "not a reduced one": dropped as redundant with "the whole record". "With and without a leak, for the whole record or for reduced observables, the cases of $\cond_g$ make one statement": signpost to the Proposition. |
| Proposition 4 and proof | Untouched (byte-identical) | None. |
| "For the whole record in the units above…" | The two identifications of $A$ (whole record; reduced observables at $\epsilon=0$) moved into one unnumbered display, with "positive definite when $D\varphi'$ is injective" kept as the tail; the last two sentences were joined with a semicolon | Argument moved to display (no sentence content lost). |
| "None of this is new…" | Kept | None. |
| "In the vocabulary of identifiability analysis…" | Kept | None. |

## 3. Conditions kept

| Condition / hypothesis / scope in input | Where it lives now |
|---|---|
| Definitions of the grades exact / approximate / none against $\tol$ | Sentence after (eq:betav), unchanged |
| Along $\ker D\rho$: exact at $\epsilon=0$; $O(\epsilon)$ for $\epsilon>0$ where the leak reaches $v$; exact where it does not | Cases display after the grades, with "(exact)" and "(approximate)" in it |
| "The tolerance decides whether a leak of that size counts" | Kept, right after the cases display |
| A long record resolves an approximate-grade functional "unless the leak only shifts the reduced coefficients" | Kept verbatim |
| "A tolerance has to be reported before the leak can be read…" (argument for a choice) | Kept verbatim |
| The score is $\epsilon\ell_v$ along the kernel and $s$ along $\mathcal{C}$, to leading order (the assumed expansion) | Merged sentence opening §5.2 |
| Coordinates split into reduced coefficients and kernel; record length $T$; block by block to leading order | Kept before (eq:blocks) |
| The factor $T$ holds only for parameters the dynamics does not forget; information about a forgotten start stops growing | Kept, merged into one sentence |
| $L_\perp$ is singular where the leak does not reach or only shifts the reduced coefficients; the inverse is taken on its range | Kept |
| $g\notin\mathcal{A}_\rho$; to leading order in $\epsilon$; $D_{\ker}g$ is the kernel differential | Kept around (eq:leakrate) |
| Resolved once $\epsilon\sqrt{T}$ is large where the leak reaches $g$; nothing at this order otherwise; maybe at a higher order or never | Kept verbatim |
| Andrews et al.'s result is a theorem for extremum estimators under their assumptions; (eq:leakrate) is only an information bound for an assumed expansion, valid when $\epsilon\sqrt{T}$ is large | Kept |
| "Where the information comes from matters more than the constant" (argument for a choice) | Kept, merged with the $L_\perp$ sentence |
| The first-order slow equation is a conjecture | Kept, with Conjecture~\ref{conj:leaky} and §\ref{app:exA} |
| The blocks are needed with their constants and are not reported in the cases known | Kept |
| Observable = whole record, in the units of (eq:beta) | Sentence before the `gather*` |
| Scalar $g$; "to leading order in $\epsilon$" | Sentence before the `gather*`, and inside the display |
| One side bounds a variance from below, the other a diameter from above | Kept |
| Everything in Proposition 4 and its proof | Untouched |
| Whole record: $A=I_{\mathcal{C}}$ etc.; reduced observables at $\epsilon=0$: $A=D\varphi'^\top D\varphi'$, positive definite when $D\varphi'$ is injective | Unnumbered display after the proof, with the injectivity condition as the tail |
| The two terms of (eq:split) depend on the coordinates $k$; their sum does not | Kept |
| The mapping to the FIC: narrow model, wide model, focus | Kept before (eq:fic) |
| The FIC is a limiting MSE of an estimator; (eq:forwardrho) bounds a set diameter | Kept |
| The structural vs practical mapping | Kept |

## 4. Credit kept

All of these are in the output, with the same keys, locators and `\CHECK{}` text (checked by sorted diff; there are 4 `\CHECK{}` marks before and after).

- `\parencite{chis2014}`
- `\parencite{jirsa2020}`
- `\parencite[Table~I, Thm~3.2]{andrews2012}` with `\CHECK{numbering from the discussion-paper version}`
- `\parencite{hashemi2024}`
- `\parencite[Thm 4.12]{lee2012}` (in the proof)
- `\parencite{higham2002,corless2016}`
- `\textcite[\S2]{arioli2004}` with `\CHECK{2007 journal version unread}`
- `\textcite[Thm~25]{maclaren2019}`
- `\textcite{claeskens2003}` and `\parencite[eqs.~(3)--(5) and \S3.1]{claeskens2026}` with `\CHECK{the 2003 paper and the 2008 book unread}`
- `\textcite[\S II]{transtrum2014}`
- `\textcite{raue2009}` with `\CHECK{unread}`
- `\textcite{kreutz2012}`

The labels are unchanged: 12 in the input, the same 12 in the output. Every `\ref`/`\eqref` in the output resolves to a label in core.tex. Braces and environments are balanced: 16 begins and 16 ends.

## 5. Flagged (reported, not fixed)

1. **"the reduced score $s$ of \eqref{eq:fisher}".** Eq. (fisher) defines $I_{\mathcal{C}}$ and the split of $I(\theta)$. It does not define a score $s$. A grep of core.tex for "score" finds it only in §5 (lines 473 and 483) and in Limits (line 569). None of these defines $s$, and (eq:blocks) uses it in $C=\mathbb{E}[\ell s^\top]$.
2. **$\ell$ against $\ell_v$.** The text defines $\ell_v$ for one direction $v$. (eq:blocks) uses an unindexed vector $\ell$ (in $C$ and $L$), and the text around it speaks of "the leak score" and "the reduced scores" without saying that $\ell=(\ell_v)$ over a basis of the kernel.
3. **The grade statement against its definition.** The input said that for $\epsilon>0$ the grade "is approximate with $O(\epsilon)$". By the definition, approximate needs $\|\Delta\varphi\|_v\le\tol$, so an $O(\epsilon)$ forward error can also grade "none". The next sentence ("The tolerance decides…") covers this.
4. **Proposition 4(ii), Woodbury step** ⟦HAND, unverified⟧. The proof writes $(A-C^\top L^{-1}C)^{-1}$ but never says that $L$ is invertible. It follows from the hypotheses: $L=L_\perp+CA^{-1}C^\top\succeq L_\perp\succ0$. The step is implicit, not wrong.
5. **Proof, "The bound" step** ⟦HAND, unverified⟧. The proof goes from "values within $2\tol$ of each other" to $\|\Delta g\|\le2\cond_g\tol$. That needs a mean-value step along the image submanifold, with intrinsic distance equal to ambient distance to first order. The text leaves it unwritten. It is covered by "to first order in $\tol$", but it is not stated.
6. **The "data metric" for $\epsilon>0$.** "The data metric" was defined at $\epsilon=0$ as $I_0=D\rho^\top I_{\mathcal{C}}D\rho$ (eq:datametric). Calling all three blocks of (eq:blocks) "the data metric scaled by $T$" stretches that term to $\epsilon>0$ without saying so. The wording was kept, in shortened form.
