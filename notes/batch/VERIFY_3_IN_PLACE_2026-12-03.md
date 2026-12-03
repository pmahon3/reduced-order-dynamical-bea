reviewed: false

# Verify 3: the 26 "fixed" texts read in place (2026-12-03)

This note reads the checkers' corrected texts where they now sit in `paper/core.tex` (856 lines, repairs applied). Each was read with the paragraph before and after. Nothing in `core.tex` was edited.

**Method.**
- Each applied `new` (the FIX or F text, with the later F winning) occurs exactly once in core.tex. The two rejected `old` strings are still present, once each.
- Every `old` below was checked with Python `count == 1` against the current core.tex.
- Sources were read with `pdftotext -layout`.
  - Page numbers fixed by counting form feeds: Fillion–Corless pp. 1462–1465; Fillion–Moir pp. 747 and 755; Arioli et al. p. 421; Claeskens–Hjort pp. 901, 907–908 and 914; Raue et al. pp. 1925, 1926 and 1928.
  - Page numbers taken from page headers: Rothenberg pp. 578–579 and 584–586.
  - Sections taken from the contents list and headings: Molinari §1.1, §4.3.3 and §5.
- `refs.bib` has no `note` field left on claeskens2003, raue2009, arioli2004, andrews2012, molinari2020, rothenberg1971, fillion2014 or fillion2018. So the stale-note problem VERIFY_2 raised is gone.
- Hand algebra is marked ⟦HAND⟧.

**Counts (26 fixed):** OK 10, NIT 15, WRONG 1.

| id | line | verdict | observation |
|---|---|---|---|
| G02 | 57 | OK | κ is one number. It is infinite at ε=0 when some v∈ker Dρ has a π-component. ⟦HAND⟧ With a leak, (I−P)J₁Δπ=O(ε) along such a v, so κ is at least of order 1/ε (given G47). "That number" still points to "the condition number of the fit". Same condition as G19 (l.332). |
| G07 | 59 | NIT | True. Chernoff information is a divergence, which agrees with G54. "Three of them" leaves the class test. The word order "reads instead a divergence" is awkward. |
| G34 | 153 | OK | Grammatical. "Girsanov" now appears once. The hypotheses are honest. |
| G47 | 253 | NIT | True; it is needed for eq:kernel and eq:fisher. "Of order ε with its first derivatives" can read as "taken with its derivatives". "An exact marginalisation has none" still points to the leak. |
| G48 | 337 | NIT | True at ε=0 under the L² hypothesis; Prop. 1's counterexample is excluded. Two problems. (a) The next sentence (G38, as proposed) repeats the same hypothesis word for word. (b) "At ε=0" at the head of a comma chain can be read as governing "its small eigenvalues … nearly forgets", which is the ε>0 statement. |
| G54 | 423 | NIT | Chernoff's theorem gives the Bayes-error exponent for simple hypotheses. That statement is recalled here, not read in a source ⟦unverified⟧; the endnote says the same ("recalled, unread"). Two problems. (a) "The best exponent of its average error": "best" ranges over tests, so "its" (this test) does not fit. (b) "For T independent blocks" makes the exponent per block, but Λ(c) is the law of the whole record (§3.1). This was already in the old text. Chernoff 1952 and Cover–Thomas are not in refs.bib, which is acceptable for an endnote. |
| G56 | 396 | NIT | Read as a standing proviso, the display is right by the proof of Prop. 2: that proof uses only the constant rank of Dρ. Read literally, "otherwise" also catches points where the rank of Dρ is not constant. Example ⟦HAND⟧: ρ=g=θ₁² at 0. Dg kills ker Dρ near 0, but the rank drops at 0, so the display would call a functional in 𝒜_ρ a "full-model claim". θ is also free in the display. Moving the proviso into the lead-in fixes both. |
| G67 | 459 | OK | ⟦HAND⟧ At ε=0 with each Λ_k injective, joint equivalence on Θ_adm is equality of all ρ_k, so it means lying in one F(θ). "Every F(θ)" is right, including θ∉Θ_adm. The name "identified algebra of the family" supports l.766 ("adds μ to the identified algebra") and the Conclusion ("enlarge it"). It matches the Lean row for Prop. 3. |
| G70 | 451 | NIT | True; there is no coinage left. But the run-on colon now puts "a sweep of a coupling or a change of temperature or a driving input" right after "the Fisher information I_{𝒞,k} of Λ_k", so it reads as describing that. Its antecedent is "a finite set of experimental conditions". |
| G107 | 629 | NIT | True as an order-of-magnitude comparison. The norm gap (L_⊥ against the norm on Θ) remains, as VERIFY_2 said. Two parentheticals sit between "the diameter" and "of the fibre's slice", which makes the sentence hard to parse. "One neighbourhood of constant rank" appears three times in the item. |
| G108 | 634 | NIT | ⟦HAND⟧ E·diag(A,ε²L_⊥)·Eᵀ multiplies out to the eq:blocksJ matrix. Dg E^{−ᵀ}=(D_𝒞g, D_ker g−εD_𝒞gA⁻¹Cᵀ)=(D_𝒞g,w). With u=Eᵀv, vᵀJᵀJv=u₁ᵀAu₁+ε²u₂ᵀL_⊥u₂. The unboundedness claim and the Cauchy–Schwarz claim both hold. Reading problem: "unbounded unless w vanishes there; otherwise the Cauchy–Schwarz inequality …". After "unless", "otherwise" can point to either branch. |
| G112.1 | 641 | NIT | True. L.609 already maps "the kernel coordinates" to "the further parameters of the wide model", and k is those coordinates. So "with k in the place of the criterion's further parameters" repeats l.609. |
| G112.2 | 643 | OK | ⟦HAND⟧ For g∈𝒜_ρ with Dρ onto, D_ker g=0, so ωᵀ=−w=εD_𝒞gA⁻¹Cᵀ, and the display holds. k₀ is defined in the next sentence. |
| G116 | 625 | NIT | True: Prop. 1 and Prop. 2's global form have no constant-rank hypothesis; Prop. 3 and Prop. 2's local form do. The gapped clause "and Proposition 3 and the local form of Proposition 2 under constant-rank hypotheses" has no verb and reads as part of the list stated at ε=0. |
| G133 | 768 | OK | The parenthetical now attaches to the band. It matches "at its sampling" in §5.2 (l.542). "Its null space" still points to the Whittle information. |
| G134 | 691 | **WRONG** | The sentence is true and matches §2.1 ("the starting state included"). But it now contradicts eq:smallrho two lines below. For a non-stationary record (the deterministic record of the first bullet at l.794), x(0) enters the law of x at order one, not through the leak. So Ψ=Λ∘ρ+O(ε) fails with ρ=(ε₀,ab), and F(θ) leaves x(0) free although the record fixes it ⟦HAND⟧. z(0) is fine: away from ax(0)² it drives a transient of length 1/γ, which is the leak. The gap was latent before; G134 makes it explicit. Separately, "…when the record is not stationary, ab>0 and γ>0" can be parsed as three conditions of "when". |
| RA2 | 241 | NIT | Locators verified. F–C §4 (from p. 1459): p. 1462 "smaller than the modeling error … completely satisfactory"; p. 1463 "as satisfactory as the modeling context can demand"; p. 1464 (3) δy≤κ_rel δx; p. 1465 "just as good as the exact solution". F–M p. 747 (6) "a small backward error on a well-conditioned problem ensures a small forward error"; p. 755 "in the light of omnipresent physical/modeling error, the modified model is just as good". The note now chains two colons ("…establishes: after …: a backward error …"). |
| RA4 | 506 | NIT | Verified, pp. 584–586. Assumptions VI–VIII; (5.2) W=[H;Ψ]; Thm 8 "regular point of both W and W₁ … locally identifiable iff … same rank"; W₁ is W with the unit row added. Three small problems. (a) `\CHECK{estimability criterion: no source cited}` names no source. The preamble defines `\CHECK` as "a source not yet read", which is the objection VERIFY_1 made to G54. (b) "near the point": no point has been introduced in the note. (c) Wald's local identifiability of a component is pointwise at α⁰ (footnote 7, p. 586), weaker than Def. local. RA5 says this for Thm 1, but RA4 does not say it for Thm 8. |
| RA5 | 506 | OK | Thm 1, p. 579, and Assumptions I–V verified: I is an open set; V is an information matrix continuous everywhere in A. Def. 3 (p. 578) is pointwise, and the note says so. Dropping "at a regular point" is harmless for the direction cited, since a nonsingular R with R continuous is nonsingular nearby. "Argued above" points to l.493 (C¹ into L², injective differential). L.493's counterexample f(c)=c+c²sin(1/c) is identifiable at 0 pointwise but not injective near 0, which is exactly the distinction RA5 draws. |
| RA7 | 621 | OK | §2 begins p. 416; p. 421: "if we allow only perturbations on b … κ_{g,F}=‖LᵀA†‖₂/β". "Data vector" occurs only in this sentence (twice), and its sense is clear there. |
| RB3 | 645 | NIT | Verified: (2.1) on p. 901; "full rank" in the §2.1 prose on p. 901; §8, p. 914: "modeling bias will then dominate, for all large n"; §5.5, pp. 907–908: "an exact match of the general large-sample result (3.1)". There is no n left, so the clash with l.632–638 is gone. Two pronouns lack antecedents in the running text: every citation here is a `\parencite`, so no author is named. These are "their formula (3.1)" and "Whether they cover", whose referent is three sentences back. |
| RB4 | 621 | OK | §2.3 / §2.3.2 Def. 1, p. 1925; (10) in §4, p. 1926. RB5 cites the finer "§2.3.2", which is consistent. |
| RB5 | 616 | NIT | True. Case (ii) has L_⊥ positive definite, so by §5.2 the record resolves g once ε√T is large. Raue, p. 1925: a practically non-identifiable parameter has a likelihood-based region "infinitely extended", and "it is not possible to infer practical non-identifiability using asymptotic confidence intervals". This agrees with l.520 ("sloppy does not mean structurally unidentifiable"). "A long enough record resolves it": the "it" is "case (ii)", but what is resolved is g. |
| RB6 | 446 | OK | §1.4 (p. 363): ℋ_P[·] is "the sharp identification region of the functional in square brackets". §4.3.3 displays the component region as an image. §1.1 (p. 358): "values … that can generate the same distribution … for some DGP consistent with the maintained assumptions". The general-g image is presented as an inference, and the note says it is not stated in the source. |
| RB7 | 506 | NIT | Verified: §1.1 "modifies and possibly shrinks"; §5 "refutable: … may result in ℋ_P[θ]=∅". "Can only shrink" is now credited to the definition, which is right. "F(θ) contains θ when θ∈Θ_adm" is true by eq:jointfibre. The phrase "as the set the records admit together can be empty above" is clumsy. |
| RB8 | 506 | OK | Raue §4, p. 1926 ("Experimental planning … suggest additional measurements that efficiently resolve non-identifiability") and §5, p. 1928 (a second "Experimental planning" paragraph). "It is done" points to "experimental design for identifiability". |

## Repairs

### WRONG

**G134 / eq:smallrho.** Qualify the display after it, on the sentence that follows.
```
old: with $\gamma$ free on each fibre and $\epsilon=0$ the limit $\gamma\to\infty$.
new: with $\gamma$ free on each fibre and $\epsilon=0$ the limit $\gamma\to\infty$. This is for a stationary record. When the record is not stationary, $\rho$ also carries $x(0)$ and each fibre fixes it; $z(0)$ stays free.
```
(count == 1.) With this repair the Table row at l.758 ("the functions of $(\varepsilon_0,ab)$") reads as the stationary case. Its last clause already says "in a stationary record".

### NIT (old → new; each old has count == 1)

- **G07**
  `The power of a class test reads instead a divergence` → `The power of a class test instead reads a divergence`
- **G47**
  `of order $\epsilon$ with its first derivatives in $\theta$, here and in` → `of order $\epsilon$, as are its first derivatives in $\theta$, here and in`
- **G48 + G38** (removes the repeated hypothesis and splits the scope)
  `its null space contains $\ker D\rho$, and its small eigenvalues` → `its null space contains $\ker D\rho$. Its small eigenvalues`
  `In exact form, with the root density of $\Lambda(c)$ differentiable in $L^{2}$ in $c$, \eqref{eq:fisher} is the chain rule` → `In exact form, under that hypothesis, \eqref{eq:fisher} is the chain rule`
- **G54**
  `For $T$ independent blocks and simple hypotheses $c=c_0$ against $c=c_1$, the best exponent of its average error is the Chernoff information between $\Lambda(c_0)$ and $\Lambda(c_1)$` → `For $T$ independent blocks and simple hypotheses $c=c_0$ against $c=c_1$, the best exponent in $T$ of the average error over all tests is the Chernoff information between $\Lambda(c_0)$ and $\Lambda(c_1)$ for one block`
- **G56** (two pairs, applied together)
  `It adds a computation: a claim with functional $g$ is` → `It adds a computation: at a point $\theta$ near which $D\rho$ has constant rank, a claim with functional $g$ is`
  `Dg\,(\ker D\rho)=0\ \text{near }\theta\ (\operatorname{rank}D\rho\ \text{constant}),` → `Dg\,(\ker D\rho)=0\ \text{near }\theta,`
- **G70**
  `is a finite set of experimental conditions $k=1,\dots,K$ each with its own reduction $\rho_k$, reduced model $\Lambda_k$ and the Fisher information $I_{\mathcal{C},k}$ of $\Lambda_k$: a sweep of a coupling or a change of temperature or a driving input.` → `is a finite set of experimental conditions $k=1,\dots,K$, such as a sweep of a coupling, a change of temperature or a driving input. Each has its own reduction $\rho_k$, reduced model $\Lambda_k$ and the Fisher information $I_{\mathcal{C},k}$ of $\Lambda_k$.`
- **G107**
  `is not small against the diameter \eqref{eq:diam}, with $g$ the identity, of the fibre's slice in one neighbourhood of constant rank,` → `is not small against the diameter of the fibre's slice in that neighbourhood (\eqref{eq:diam} with $g$ the identity),`
  The "that" picks up the item's first sentence ("inside one neighbourhood of constant rank").
- **G108**
  `Along $u_2\in\ker L_\perp$ it is unbounded unless $w$ vanishes there; otherwise the Cauchy--Schwarz inequality` → `Along $u_2\in\ker L_\perp$ it is unbounded unless $w$ vanishes there. If $w$ does vanish there, the Cauchy--Schwarz inequality`
- **G112.1**
  `In the focused information criterion \eqref{eq:fic}, with $k$ in the place of the criterion's further parameters, that displacement` → `In the focused information criterion \eqref{eq:fic}, that displacement`
- **G116**
  `are stated at $\epsilon=0$, and Proposition~\ref{prop:rank} and the local form of Proposition~\ref{prop:target} under constant-rank hypotheses.` → `are stated at $\epsilon=0$. Proposition~\ref{prop:rank} and the local form of Proposition~\ref{prop:target} also assume constant rank.`
- **G134** (reading only; separate from the WRONG above)
  `with $\theta=(\varepsilon_0,a,b,\gamma)$, together with the start $(x(0),z(0))$ when the record is not stationary, $ab>0$ and $\gamma>0$.` → `with $ab>0$, $\gamma>0$ and $\theta=(\varepsilon_0,a,b,\gamma)$, together with the start $(x(0),z(0))$ when the record is not stationary.`
- **RA2**
  `as what a fit establishes: after the acceptance test of` → `as what a fit establishes follows the acceptance test of`
- **RA4**
  - `have constant rank near the point, the component is locally identifiable if and only if the two ranks are equal.` → `have constant rank near a point, the component is locally identifiable there if and only if the two ranks are equal. Local identifiability is meant in Wald's sense, which compares other points only with that one.`
  - `\CHECK{estimability criterion: no source cited}` → `\CHECK{estimability criterion for a linear functional: Bose 1944 and Scheff\'e 1959, recalled, unread}`
    The two candidate sources are my recollection ⟦unverified⟧. The author should name the source actually meant.
- **RB3**
  - `where their formula (3.1) gives` → `where the criterion's formula (3.1) gives`
  - `Whether they cover $\epsilon\to0$` → `Whether the criterion's asymptotics cover $\epsilon\to0$`
- **RB5**
  `a long enough record resolves it (\S\ref{sub:ex5})` → `a long enough record resolves $g$ (\S\ref{sub:ex5})`
- **RB7**
  `as the set the records admit together can be empty above;` → `as the set above that the records admit together can be empty;`

## Consistency across the paper

- **"identified algebra".** Defined for ρ (l.370) and for the family (l.459, G67). Used at l.322, 367, 444, 758 and 766, and in the Conclusion ("enlarge it"). All uses resolve. L.367 (G52) uses the term three lines before it is defined. That is a forward use, already present before this batch.
- **κ / `\cond`.** G02 ("changes which full model one has") and G19 ("some v∈ker Dρ moves π") state one condition. The display and the proofs consistently write κ_g as `\cond_g`.
- **L_⊥.** G107 and G108 match eq:efficient, eq:split and the reach. Limits item 2 now proves its own claim, which agrees with the Table row "the singular case on random blocks".
- **"practical".** After RB5 the word appears only at l.616 (in Raue's sense, attributed) and in the l.621 note heading. It does not conflict with l.520.
- **Raue's terms.** "Structural" (l.616, 768) and "practical" are used in Raue's sense, and both citations point to §2.3/§2.3.2.
- **FIC Q/K.** Q is in eq:fic; l.621 says "where Q is written K". RB3 brings in no new symbol, and n is gone. G112 uses k, the paper's own kernel coordinate.
- **"data vector".** Used only in RA7's sentence.
- **Class test.** G07 ("a divergence") and G54 (Chernoff information for the average error) agree.
- **Hypotheses near eq:fisher.** G38, G48, G49 and Prop. 1 now all carry the L² or nonsingularity hypothesis. Only G38 and G48 repeat each other (NIT above).
- No fixed text contradicts any of the 27 "as proposed" texts, except the G48/G38 repetition. The one real inconsistency is G134 against eq:smallrho.

## The 27 "as proposed" items: reading flow only

All read in place without a break in sense. Four could read better:

- **G03** (l.57): "For an exact reduction the fibres of the reduction are the orbits." repeats "reduction".
  `For an exact reduction the fibres of the reduction are the orbits.` → `For an exact reduction its fibres are the orbits.`
- **G09** (l.70): one sentence with four commas and two embedded clauses.
  `For a linear system the backward error of an approximate solution, the smallest size of a pair of changes to the matrix and the right-hand side after which that solution is exact, equals the residual divided by a size of the data weighted by that solution, when each change is measured against the matrix or the right-hand side itself \parencite` → `For a linear system the backward error of an approximate solution is the smallest size of a pair of changes to the matrix and the right-hand side after which that solution is exact. When each change is measured against the matrix or the right-hand side itself, it equals the residual divided by a size of the data weighted by that solution \parencite`
- **RA6** (l.619): "Theirs is a theorem" now follows two named theorems.
  `Theirs is a theorem for extremum estimators` → `Theirs are theorems for extremum estimators`
- **G42.1 / G42.2** (l.378, 469): "near which g is differentiable and Dρ and [Dρ;Dg] have constant rank" stacks two "and"s. It parses, so no change is proposed.
