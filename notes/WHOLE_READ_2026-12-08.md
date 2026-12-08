reviewed: false

# Whole read of `paper/core.tex`, 2026-12-08

One hostile read of the paper from first line to last, as it stands after the concision pass (source of
2026-12-08 09:50, 887 lines, 27 pp.). The paper is not edited. Line numbers are those of `paper/core.tex`; section,
equation and proposition numbers are those of the built PDF (`core.aux`).

Numbering used below. Opening (unnumbered). §1 Backward error: 1.1 concept, 1.2 Objects, 1.3 errors on the state, 1.4
models a record admits. §2 A reduction: 2.1 factorisation, 2.2 reduced observables, 2.3 kernel, 2.4 non-identification,
2.5 target functionals, 2.6 class-level claims. §3 Several conditions. §4 A leak: 4.1 grades, 4.2 Information, 4.3
condition number of a claim, 4.4 fitting the reduced model. §5 Limits. §6 Conclusion. Appendix A: A.1 S, A.2 A, A.3 B,
A.4 C. Definitions 1 (errors), 2 (condition numbers), 3 (classes), 4 (identification on a set), 5 (target functional),
6 (admissible set). Lemma 1. Propositions 1 to 4. Conjecture 1. Equations (1) to (42).

Severity: WRONG (a false or unsupported statement), BROKEN (a dangling reference, undefined symbol or contradiction),
UNCLEAR, STYLE. Hand mathematics of the reader is marked ⟦HAND⟧; none of it was checked by a second reader. Where a
script was run it is named; scripts are in `~/.claude/jobs/898b1db8/tmp/wholeread/` (copied to `notes/whole_read_2026-12-08/` on 2026-12-08, with the cross-reference list `reflist.txt`).

Findings are numbered within a section tag (O = Opening, 1.x, 2.x, 3, 4.x, L = Limits, C = Conclusion, A.x, X = across
sections, R = receipts, T = typesetting).

## The six places the last pass asked to be looked at first

**P1. Proof of Proposition 4, step "Finite or infinite" (l. 584). Holds. One STYLE point, optional.**
- Lemma 1's sentence ("At a point, κ_g is finite exactly when Dg vanishes on ker J") is stated for g with values in
  ℝ^q; the proposition's g is the case q = 1. The lemma's proof of that sentence uses nothing of θ′, Δθ or U. ⟦HAND⟧
- "The first step" now names two things, and each later use takes the half that is still there:
  - Case (i), "then κ_g = ∞ by the first step" (l. 590): the Lemma 1 half. Correct, since ker J is u = 0 there.
  - Case (i), "the same inequality with A for M" (l. 590): the Cauchy–Schwarz half. Correct.
  - Case (ii), "the first step, with diag(A, ε²L_⊥) for M and (D_𝒞g, w) for Dg" (l. 596): the Cauchy–Schwarz half.
    Correct.
  - Limits, item 2 (l. 672) names the supremum of Case (ii) and "the Cauchy–Schwarz inequality", not "the first
    step". Unaffected.
- STYLE, optional. In Case (i) write "then $\cond_g=\infty$ by Lemma~\ref{lem:bound}" for "by the first step", so
  that "the first step" means one thing.

**P2. Definition 2, "To first order" (ll. 158–160). Holds.** "To first order" governs "J_π Δπ is the part of the
change in the statistic that no retuning Δt can undo"; "the least such change" takes it through "such". The identity
now in the display is exact linear algebra. ⟦HAND⟧: min over Δt of ‖J_1Δπ + J_2Δt‖ is ‖(I − P)J_1Δπ‖, so the gloss is
right, and J_π does not depend on the choice of the coordinates t (t ↦ t + f(π) adds J_2Df to J_1).

**P3. Proof of Proposition 1, "which is (ii)" (l. 357). Holds.** With Definition 4's last sentence, "the identity map
is identified neither on the fibre" is "not identified within its fibre, globally", and "nor on its meet with any V"
is "not locally identified". The proof uses every statistic at once, so (ii) holds under either reading of "by any of
them" (see 2.4-1).

**P4. §2.3, the chain rule no longer stated (ll. 330–335). UNCLEAR.** The display (12) now stands with no reason
where it is first shown; the reason is ten lines on, in the proof of Proposition 1(iii). The hypothesis survives in
the sentence after the display, attached to "so". Replacement: put back, after the footnote at l. 335, the
sentence the pass cut, word for word: "In exact form, under that hypothesis, \eqref{eq:fisher} is the chain rule for
Fisher information." Or author's call: leave, since the proof has it. (I_𝒞 is undefined at (12) either way: 2.3-2.)

**P5. Example B, first mention of conditions (l. 840). Reads; abrupt. UNCLEAR, small. Author's call.** "Across temperatures
a = a_0(T − T_c)." now ends the set-up with no role until the item "Two conditions", and it changes the
parametrisation just given (θ = (a, b, c, k)) without saying so. Options: (a) leave; (b) move the sentence into the
item: "Temperatures are conditions: with $a=a_0(T-T_c)$, $\theta=(a_0,T_c,b,c,k)$ and
$\rho_T(\theta)=(a_0(T-T_c),\,b)$." T is also the record length (X-S3).

**P6. Example C, "Proposition 2 applies off that set. It contains the scaling …" (l. 867). UNCLEAR.** "It" reads as
"that set" or as Proposition 2; it is the fibre, two sentences back. Noted and left by the concision pass
(2026-12-08). Replacement: "Proposition~\ref{prop:target} applies off that set. The fibre contains the scaling …".
The mathematics of the passage holds ⟦HAND⟧: at μ = 0 the numerator and denominator of (42) share the factor
ω² + δ²; the scaling and the trade both keep the four combinations.

## Front matter

**F-1 (l. 44). STYLE.** `\date{28 November 2026}`. The text is that of 2026-12-08 (restructured 6 to 8 December).
Replacement: `\date{8 December 2026}`, or author's call (first date with "revised").

**F-2 (l. 43; l. 57; l. 702; 19 distinct `\path{notes/…}` receipts). BROKEN for an outside reader.** The paper cites
`archive/`, `notes/CHECKS.md` and scripts under `notes/` as its receipts and never says which repository they are
in. The author line names only the application's repository. Every path exists on disk (section R). Replacement, in
the author block or as the first sentence of Appendix A: "Checks and scripts: \texttt{<this note's repository>}."
(the git remote is `github.com/pmahon3/reduced-order-dynamical-bea`; whether to print it is the author's call).

## Opening (ll. 48–57)

**O-1 (l. 49). UNCLEAR.** "…is a computation with a forward error and a condition number. Those two decide what the
fit establishes." ¶3 and (5) need three quantities: the forward error, the data uncertainty and the condition
number. Replacement: "Those two, with the uncertainty of the data, decide what the fit establishes."

**O-2 (l. 49). UNCLEAR.** "What do such data determine about the full model?" No data have been named; the antecedent
is "statistics of the reduced one". Replacement: "What do such statistics determine about the full model?"

**O-3 (l. 53). UNCLEAR.** "Its backward error is the distance to another model the record admits." Definition 1
makes a backward error a change Δθ, one of many, and §1.4 insists on "every backward error, not the smallest".
Replacement: "A backward error of it is a change to another model the record admits."

**O-4 (l. 57 against l. 698). UNCLEAR.** Two questions are set aside. The Conclusion's "Not decided here" lists only
the second, reworded ("how to compute what the record fixes about the response to an intervention" becomes "whether
the response to a given intervention lies in 𝒜_ρ"), and Example C decides that question for one intervention
(l. 877). Replacement in the Conclusion: "which forgotten directions are facts about the system and how to compute
what the record fixes about the response to an intervention (Opening, set aside)".

The credits in ¶2 and ¶4 were checked against the shelved texts (section K): they say what the sources say.

## §1 Backward error

### §1.1 (ll. 60–63)
No finding. The second paragraph (the linear system) is used nowhere later; it is the only place that shows "an
allowance of its own" at work, so it is left.

### §1.2 Objects (ll. 65–81)

**1.2-1 (l. 80 against Definition 1, l. 142, and (18), l. 490). BROKEN: one name, three objects.**
- l. 80: "the forward error Δφ the change Δθ makes in a statistic", that is φ(Ψ(θ′)) − φ(Ψ(θ)).
- Definition 1: Δφ(θ) = φ(Ψ(θ)) − φ(y), a model against the record.
- (18): ‖Δφ‖_v, the largest change of the binding function along a line; no record in it.
- Smallest case ⟦HAND⟧: U > 0 and θ′ ∈ Θ_U(y) with Δφ(θ′) ≠ 0. Then the change Δθ makes is Δφ(θ′) − Δφ(θ) (the
  identity used in the proof of Lemma 1), which is not −Δφ(θ); the two agree only when θ′ reproduces the record's
  value, and then with opposite sign.
- Replacement for l. 80: "The backward error $\Delta\theta$ is a change of the parameters; the forward error
  $\Delta\varphi$ is a difference in a statistic, between a model and the record (Definition~\ref{def:errors}) or
  between two models." In §4.1 call ‖Δφ‖_v "the change of the statistic along it" rather than "the forward error
  along it".

**1.2-2 (l. 78). STYLE.** "A model is *selected* when it is chosen by the value φ(y) of a single record y." The term
is not used again anywhere in the paper. Replacement: delete the item.

**1.2-3 (ll. 70–71).** ℝ^k and the coverage factor k on consecutive lines: see X-S1.

### §1.3 The errors on the state (ll. 83–131)

**1.3-1 (l. 89). UNCLEAR.** "In either case the residual is carried forward to the forward error." Three cases have
just been named (a change of the equation, shadowing, a structured change). Replacement: "Structured or not, the
residual is carried forward to the forward error (Appendix~\ref{app:exS})."

**1.3-2 (l. 118). UNCLEAR.** "…with σ known and invertible. A record of a system has no intended model and unknown
noise". Known σ and unknown noise in adjacent sentences. Replacement: "A record of a system has no intended model,
and the path of its noise is not known, so what is compared is two distributions."

**1.3-3 (ll. 120, 124). STYLE.** X(t) and X_s in one display. Replacement: X(s) under the integrals.

The display (1) and the sentence after it hold ⟦HAND⟧ (Girsanov; the mean under the stationary law of θ; Δθ = θ′ − θ).

### §1.4 The models a record admits (ll. 133–203)

**1.4-1 (l. 148; l. 161; l. 371; l. 374; l. 398; l. 556). UNCLEAR: "claim" before its definition, and four names.**
The body first uses "a claim g" at l. 148 with no definition (the Opening has one; Definition 5 comes at l. 374 and
calls it a *target functional*). After that: "a claim g" (ll. 148, 443, 556), "a claim with functional g" (l. 398),
"a claim concerns a functional g(θ)" (l. 371), "target" (l. 854). Replacement at l. 148: "For a set
$S\subseteq\Theta$ and a claim, a functional $g$ of the parameters with values in $\mathbb{R}^{q}$ (\S\ref{sub:ex3}),
write"; at l. 398 "a claim $g$ is". Then one name.

**1.4-2 (l. 140, l. 364 against the rest). STYLE.** Definition 1 names the set "compatible"; the title of the
subsection, Figure 2 and six other places say "admits" or "admitted" (eight in all); §3 says "adequate" once (l. 451).
Replacement in Definition 1: "the set of models the record \emph{admits} within $\unc$"; l. 364 "The admitted set."

**1.4-3 (Definition 2 and Lemma 1, ll. 155–198). STYLE: said twice without saying so.** κ is κ_g for g = π ⟦HAND⟧:
sup{‖Δπ‖ : ‖J_1Δπ + J_2Δt‖ ≤ 1} = 1/σ_min(J_π), by minimising over Δt. So (6) is (7) with g = π, and the proof of
Lemma 1 runs the same chain twice. The paper never says it. Replacement, after (4): "With $g=\pi$ it is $\cond$."

**1.4-4 (l. 156; (24), l. 558; l. 584). UNCLEAR.** The norms "come from inner products", and then J^⊤J, "the least
nonzero singular value of J", "orthogonal to ker J" and M = J^⊤J are used as if the inner products were the
Euclidean ones. Replacement, one clause in Definition 2: "…chosen and stated; $J^{\top}$ is the adjoint of $J$ in
them."

**1.4-5 (l. 199). UNCLEAR.** "The bound near θ needs the condition on a neighbourhood…". Which bound: (7).
Replacement: "The bound \eqref{eq:forwardg} near $\theta$ needs…". The example holds ⟦HAND⟧.

**1.4-6 (l. 203 against l. 608). UNCLEAR: the whole record with noise is not an instance of Definition 1.**
- l. 203 states "‖JΔθ‖² = Δθ^⊤ I_1 Δθ by (1)"; l. 608 states the same as a stipulation ("Let ‖JΔθ‖² = …").
- A statistic is a map to ℝ^k (l. 70) and Δφ(θ) = φ(Ψ(θ)) − φ(y). For the whole record with noise Ψ(θ) is a
  distribution and y a path; Δφ, U and Θ_U(y) are not defined, yet §4.3 applies (26) to it with U = T^{−1/2}.
- Author's call; no replacement is offered as certain. (a) One sentence at l. 203 that says what the statistic
  is: "With noise, 'the whole record' means a statistic of it whose binding function has $J^{\top}J=I_1$ in the
  units of Definition~\ref{def:cond}." Θ_U(y) is then, to first order, a sublevel set of the information form,
  unbounded along the null space of I_1 (so not an ellipsoid at ε = 0); whether such a statistic exists where I_1 is
  singular is not argued here. (b) State it as a convention in both places ("Let"), and drop "by (1)".

Lemma 1 and its proof hold as stated ⟦HAND⟧, including the three cases for finiteness.

## §2 A reduction

### §2.1 The reduction as a factorisation (ll. 208–251)

**2.1-1 (ll. 209–211). STYLE.** "a map Λ:𝒞→𝒫(Y)" in the sentence and again in the display (8). Replacement: drop
", \qquad \Lambda:\mathcal{C}\to\mathcal{P}(Y)" from the display.

**2.1-2 (l. 216 against l. 227). UNCLEAR.** Definition 3 measures the leak "in a stated norm on signed measures";
for (T) the text then says "ε is in the units of (2)", which are units on the values of a statistic. Author's call:
(a) "and for a fixed φ the bound is taken on $\varphi\circ\sum_{k>m}\Psi_k$, in the units of \eqref{eq:beta}";
(b) drop the clause.

**2.1-3 (ll. 218–244). STYLE (the author's rules): a table of words, and presignalling.**
- The array in Definition 3 has a header row and a column of words.
- The array "The results are" is four rows of prose. It names Propositions 1 to 4, (11), (12), (24), ‖Δφ‖_v, the
  root densities, "the limits" and "the regimes" before any of them has been stated (they come in §2.3 to §4.3).
- The list of examples names Conjecture 1, (42) and "the assumed expansion of the score" the same way.
- Author's call. (a) Leave. (b) Keep Definition 3 here; move "The results are …" and the list of examples to the
  head of Limits, where every item has been stated; leave here one sentence: "Which results hold in which class is
  in Limits."

**2.1-4 (l. 243 against A.4, l. 867). UNCLEAR.** "its Markov reduction is (T) …, so (A) too for a sampled record".
Neither the small parameter nor the scaling is named. With the other parameters fixed, which is A.4's scaling, the
leak is O(δ^{−2}) relative to S_xx, confirmed (`scripts/exC_gap.py`: at ω = 1 the gap falls by 4 and the dropped
pole by 16 per doubling of δ; at ω = 0 their difference is zero to rounding). So there the ε of class (A) is
δ^{−2}, not the fast time scale 1/δ. With μ′ and σ_z² of order δ, the scaling of §4.2's linear pair, the notes give
order 1/δ (`notes/LEAK_CLASSES_RECAST_2026-12-05.md`, l. 143; not rechecked). The script checks the size of the
spectrum's gap only, not its derivatives in θ and not a sampled record, so no replacement is offered as certain.
Author's call: name the scaling and the small parameter at l. 243, for instance "…so (A) too for a sampled record,
in $\epsilon=\delta^{-2}$ with the other parameters fixed (Appendix~\ref{app:exC})", after checking the
derivatives.

**2.1-5 (ll. 247–251).** 𝓕 and k_0 enter here from Nolen, Pavliotis and Stuart and collide later: X-S2, X-S1.

### §2.2 Reduced observables (ll. 253–322)

**2.2-1 (l. 254; used at (11) l. 327, l. 330, l. 414, (15) l. 423). WRONG: a missing hypothesis.**
- Text: "there is φ′:𝒞→ℝ^k with φ∘Ψ = φ′∘ρ + O(ε)"; then (11) uses Dφ′(ρ(θ)).
- φ′ is not assumed differentiable (the standing assumption covers ρ only), and without it (11) and
  "ker Dρ ⊆ ker J" fail.
- Smallest case, the paper's own from the proof of Proposition 1(iii) (l. 359) ⟦HAND⟧: ρ = θ³, Λ(c) = N(c^{1/3}, 1),
  φ the mean. Then ε = 0, φ′(c) = c^{1/3}, the binding function is θ, J(0) = 1, and ker Dρ(0) = ℝ is not in
  ker J(0) = {0}.
- The paper guards the Fisher form of the same statement (Proposition 1, "For (iii) let the root density … be
  differentiable") and not this one.
- Replacement at l. 254: "there is a differentiable $\varphi':\mathcal{C}\to\mathbb{R}^k$ with".

**2.2-2 (l. 259 against (9) and against A.2, l. 801). BROKEN: the definition and its gloss disagree.**
- Text: "Whatever depends on the leak is not a reduced observable."
- (9) admits a dependence on the leak of order ε, and by (8) every statistic continuous in the stated norm then
  satisfies (9). §4.1 (l. 488) speaks of "the O(ε) of (9) for φ" for statistics that do read the leak.
- A.2 (l. 801) calls "the long-run distribution of x" a reduced observable and "the speed along orbits" not one. By
  (36) the speed is ẋ_0(1 + 2abx²/γ): a function of ρ(θ) up to O(1/γ), exactly as the long-run distribution is
  ((38); the paper reads γ from that distribution in Figure 3(b)). The fixed points alone do not depend on γ. ⟦HAND⟧
- Seen and left on 2026-12-06 (`CHECK_SPINE`, D3: "That ambiguity is in the committed text").
- Replacement at l. 259: "A statistic whose dependence on the position along a fibre is not of order $\epsilon$,
  such as the rate of the fast relaxation, is not a reduced observable; one that depends on it at order $\epsilon$
  is a reduced observable that reads the leak (\S\ref{sub:grades})." At l. 801: "The relaxation onto the manifold is
  not. The speed along orbits and the long-run distribution are, and both read the leak at order $1/\gamma$,
  \eqref{eq:correction} and \eqref{eq:leakynoise}; the fixed points do not."

**2.2-3 (caption of Figure 2, l. 320; label in the figure, l. 285). WRONG.**
- Text: "The fibres (solid) are the level sets of every functional in the identified algebra 𝒜_ρ."
- A functional in 𝒜_ρ is constant on fibres; its level sets are unions of fibres. Smallest case: a constant g is
  in 𝒜_ρ and has the one level set Θ.
- Replacement: "Every functional in the identified algebra $\mathcal{A}_\rho$ (\S\ref{sub:ex3}) is constant on the
  fibres (solid)." Label in the figure: "fibres of $\rho$; $g\in\mathcal{A}_\rho$ is constant on each" (about
the length of the present label; whether it fits the panel needs a build).

**2.2-4 (Figure 2 and caption). UNCLEAR.** 𝒜_ρ is used two pages before (13) defines it (the replacement above adds
the pointer). θ̂ is not defined anywhere in the body (Example S uses it for another thing). Replacement, one clause
in the caption: "$\hat\theta$ and $\theta'$ are two admitted models."

**2.2-5 (l. 264, the figure's label, the caption). STYLE.** "small where φ′ is well conditioned" three times within
one page; the diagram of l. 265 and Figure 2 show the same three sets. Author's call: keep the figure, cut the
clause from l. 264.

### §2.3 The kernel of the reduction … (ll. 324–335)

**2.3-1 (title, l. 324). WRONG as a title.** "The kernel of the reduction is the kernel of every reduced
observable." The text proves an inclusion, up to the leak; l. 414 says equality needs Dφ′ injective. Replacement:
"The kernel of the reduction lies in the kernel of every reduced observable".

**2.3-2 (l. 330–332). UNCLEAR.** I_𝒞 is used in (12) and defined only at l. 435 (per condition) and l. 505. "For the
whole regularity the Fisher information of the record splits": "regularity" is the distribution; what is meant is
the whole record. Replacement: "For the whole record the Fisher information splits, with $I_{\mathcal{C}}(c)$ the
Fisher information of $\Lambda(c)$ in $c$, as".

(11), "κ = ∞ at ε = 0 when some v ∈ ker Dρ moves π" and the sentence on the state hold ⟦HAND⟧ once φ′ is
differentiable (2.2-1).

### §2.4 Non-identification along the fibre (ll. 337–366)

**2.4-1 (Proposition 1(ii), l. 345). UNCLEAR.** "θ is not identified within its fibre by any of them". "By any of
them" can mean by any single one; the proof gives the stronger statement, by all of them together. Replacement: "by
all of them together".

**2.4-2 (Definition 4, l. 339, against Definition 5, l. 374). STYLE: said twice.** "Identified by reduced
observables" in Definition 5 is Definition 4 with A = Θ and the family of all reduced observables. Replacement in
Definition 5: "It is \emph{identified by reduced observables} if it is identified (Definition~\ref{def:local}) by
the family of all of them."

Proposition 1 and its proof hold ⟦HAND⟧ ((i) and (iv) need only ε = 0; the counterexample for (iii) is right).

### §2.5 Target functionals and the identified algebra (ll. 370–416)

**2.5-1 (Proposition 2, l. 382, against its proof, l. 396). UNCLEAR: a hypothesis the statement does not use.**
- The statement assumes "Dρ and [Dρ; Dg] have constant rank" and concludes an equivalence with the condition "on
  a neighbourhood".
- The proof gets that equivalence from the constant rank of Dρ alone, and uses [Dρ; Dg] only for a stronger
  conclusion that is in the proof and not in the statement ("the condition at the point suffices").
- (In Proposition 3 the same hypothesis is used, to pass from Θ_adm to a neighbourhood. That is correct.)
- Replacement: "Locally: at a point near which $g$ is differentiable and $D\rho$ has constant rank, $g$ is locally
  identified by reduced observables if and only if $Dg\,v=0$ for every $v\in\ker D\rho$ on a neighbourhood; where
  $[D\rho;\,Dg]$ has constant rank too, if and only if $Dg\,v=0$ for every $v\in\ker D\rho$ at the point."

**2.5-2 (ll. 408–409). UNCLEAR.** "an exact marginalisation (B)", "a truncation (C)", "near an instability (A)".
(B) and (C) can only be the examples; (A) is also a class of Definition 3, and "near an instability (A)" reads as
the class. Replacement: "(Example~B)", "(Example~C)", "(Example~A)".

**2.5-3 (l. 403). UNCLEAR, small.** "Proposition 1 is the case g = id." Only its clause (ii) is, and without the
injectivity of Λ. Replacement: "Proposition~\ref{prop:kernel}(ii) is the case $g=\mathrm{id}$."

**2.5-4 (l. 398).** "It adds a computation": see K-5.

**2.5-5 (l. 371; l. 379). STYLE.** "the identified algebra" is used three lines before it is defined; display (13)
ends with no comma before "the functionals that factor through the reduction".

Proposition 2 and its proof hold ⟦HAND⟧, the local part as recast in 2.5-1.

### §2.6 Class-level claims as tests; the fibre as a prediction (ll. 418–430)

**2.6-1 (title; l. 419). UNCLEAR.** "Class-level claim" and "the class" are never defined: "a hypothesis test whose
null is the reduced model with the class removed". Replacement: "…is a hypothesis test whose null is the set of
reduced coefficients on which $g'$ takes another value." Title, author's call: "Discrete claims as tests; the fibre
as a prediction".

**2.6-2 (l. 427). UNCLEAR, small.** "…the fibre is the set of parameters observationally equivalent to θ
(Proposition 2)". The statement of Proposition 2 does not say this; Proposition 1(i) and the step "If" do.
Replacement: "(Proposition~\ref{prop:kernel}(i) and the step \emph{If} of Proposition~\ref{prop:target})".

**2.6-3 (l. 427). UNCLEAR.** "and that the details make no difference to g reads, against an allowance m". "The
details" has not occurred before. Replacement: "and the statement that position on the fibre makes no difference to
$g$ reads, against an allowance $m$,". m is also the truncation order of Definition 3 and Example B's order
parameter (X-S5).

**2.6-4 (ll. 427–430).** The allowance has an owner not credited: see K-4.

## §3 Several conditions (ll. 432–483)

**3-1 (Definition 6, l. 435, against l. 447). UNCLEAR, small.** l. 447 speaks of "the model of condition k", which
Definition 6 does not name (it lists ρ_k, Λ_k and I_{𝒞,k}). Replacement in Definition 6: "Each has its own model
$\Psi_k$, reduction $\rho_k$, reduced model $\Lambda_k$ and the Fisher information $I_{\mathcal{C},k}$ of
$\Lambda_k$."

**3-2 (footnote at l. 451). UNCLEAR, small.** "A refutable assumption can empty it". In the footnote "it" has no
antecedent; in the sentence it would be the paper's set. Replacement: "A refutable assumption can empty an
identification region".

**3-3 (l. 467). UNCLEAR, small.** "…the information of the joint experiment at ε = 0 is Σ_k Dρ_k^⊤ I_{𝒞,k} Dρ_k by
(12)". (12) at ε = 0 is the chain rule and needs each root density differentiable in L² (Proposition 1(iii)); the
sentence assumes only independence and nonsingular I_{𝒞,k}. Replacement: "With the records of the $K$ conditions
independent, each root density differentiable in $L^{2}$ as in Proposition~\ref{prop:kernel}(iii), and each …".

Proposition 3 and its proof hold ⟦HAND⟧: the constant rank of [R; Dg] is used (to pass from Θ_adm to a
neighbourhood); injectivity of Λ_k is used only for "if". The three rows of the Remark hold ⟦HAND⟧ (f′ vanishes at
1/c = 2πn and is negative just beside, so f is monotone on no neighbourhood of 0). Its first row is the
counterexample of l. 359 in other words.

## §4 A leak

### Lead and §4.1 Exact, approximate, none (ll. 485–497)

**4.1-1 (l. 486; l. 495; l. 497; l. 510; l. 550; l. 687; and l. 619, l. 667). UNCLEAR: "reach" is never defined and
means two things.**
- As a verb: "a leak reaches a claim", "the leak reaches v", "does not reach g". No definition.
- As a noun: "The reach" (27), the extent of Θ_U(y) along the fibres.
- Replacement for a direction, after the cases display of l. 495: "The leak \emph{reaches} $v$ where this is not
  zero: to first order, where $Lv\neq0$ in \eqref{eq:blocksJ}."
- For a claim, author's call. The paper's use at l. 550 goes by a range ("does not reach g" where D_ker g is
  outside it), and that is not "g varies along some v the leak reaches": with L = diag(1, 0), C = 0 and
  D_ker g = (1, 1) the leak reaches e_1, g varies along e_1, and D_ker g is outside the range ⟦HAND⟧. A wording
  that agrees with l. 550 and with Limits: "the leak reaches $g$ where $D_{\ker}g\neq0$ and $D_{\ker}g\,n=0$ for
  every $n$ with $Ln=0$".
- For the noun, author's call: keep "the reach", or "the extent along the fibre".

**4.1-2 (l. 488). STYLE.** "The grade depends on V as well as on U." stands before the sentence that defines the
grade. Replacement: move it to follow "…or *none* (‖Δφ‖_v > U)."

**4.1-3 (l. 488–493). UNCLEAR.** What is graded "exact, approximate, none" is not said; the footnote's "strong and
weak invariance" is the only hint. Replacement: "Grade a direction $v$, as a backward error, by the change of the
statistic along it within $V$" (this also removes the third sense of "forward error", 1.2-1).

**4.1-4 (l. 497). UNCLEAR.** "So the algebra a record identifies grows with the record". Identification
(Definition 4) is a property of the model and does not depend on the length of the record; the sentence means
resolution. Replacement: "So the set of claims a record resolves grows with the record, and sloppy does not mean
structurally unidentifiable."

### §4.2 Information (ll. 499–552)

**4.2-1 (ll. 517–520). UNCLEAR: a display before its symbols.** L_⊥ and L_{f⊥} are displayed in terms of L and L_f,
which are introduced only in (22) and (23) below (§4.1 had pointed forward to "L of (24)"). Replacement for the
lead-in: "…two cases of \eqref{eq:blocks} and \eqref{eq:leakrate}. With $L$ and $L_{\mathrm f}$ the kernel blocks of
the two cases, \eqref{eq:coarse} and \eqref{eq:continuous}, write".

**4.2-2 (l. 532; l. 540; l. 546; l. 548; Limits l. 667; A.2 l. 799). UNCLEAR: "a linear slow–fast pair" is never
written down.**
- Seven sentences report numbers for it ("the slow noise level", "one kernel coordinate", "γ/10 < ω < γ"). The
  system is given only in `notes/CHECKS.md`.
- It is Example C's process (41) in another scaling ⟦HAND⟧: α = a, μ = −b, μ′ = −γc, δ = γ, σ_x² = 2D_x,
  σ_z² = 2γD_z. Example C's own "z fast" holds μ′ and σ_z fixed, where the leak is O(δ^{−2}) (2.1-4). The paper does
  not relate the two.
- Replacement at l. 532: "In the linear slow–fast pair $dx=(-ax+bz)\,dt+\sqrt{2D_x}\,dW_1$,
  $dz=-\gamma(z-cx)\,dt+\sqrt{2\gamma D_z}\,dW_2$, with record $x$, $\epsilon=1/\gamma$ and the one kernel
  coordinate $\log\gamma$ (Example C with $\mu'$ and $\sigma_z^{2}$ of order $\gamma$; checked numerically,
  \path{notes/blocks_reversal/}),". The letters a, b, c are Example A's and B's; the author may prefer others.

**4.2-3 (l. 550 against Limits, l. 670). WRONG as worded; the two places disagree.**
- Text: "Where D_ker g lies in the range of the case's L_⊥ or L_{f⊥}, the record resolves g in the regime that
  case gives."
- Limits has the exact condition, on w = D_ker g − ε D_𝒞g A^{−1}C^⊤, not on D_ker g.
- Smallest case ⟦HAND⟧: one reduced coefficient, two kernel coordinates; A = 1, C = (0, c)^⊤ with c ≠ 0,
  L = diag(1, c²), so L_⊥ = diag(1, 0); D_𝒞g = 1, D_ker g = (1, 0), which lies in the range of L_⊥. Then
  J^⊤J has the null vector (−εc, 0, 1), on which Dg is −εc ≠ 0: κ_g = ∞ (Lemma 1). The record resolves nothing of g
  at this order, although D_ker g is in the range. Second route, `scripts/case550.py` (ε = 0.1, c = 0.7): the
  eigenvalues of J^⊤J are 0, 0.01, 1.0049; along the null vector |Dg v| grows as 0.0698 t with v^⊤J^⊤Jv at
  rounding.
- The same holds for a reduced-model claim: with D_ker g = 0 (in every range) and D_𝒞g A^{−1}C^⊤n ≠ 0, κ_g = ∞.
- Replacement: "Where $D_{\ker}g$ lies in the range of the case's $L_\perp$ or $L_{\mathrm{f}\perp}$, and the leak
  imitates no change of a reduced coefficient on which $g$ depends, the record resolves $g$ in the regime that case
  gives (the exact condition, on $w$ of \eqref{eq:split}, is in Limits)."

**4.2-4 (l. 505–510). UNCLEAR, small.** "With I_𝒞 and Ĩ_ker positive definite … (20) … It is singular along any
direction the leak does not reach". Positive definite, then singular. Replacement: "Where it is singular, along a
direction the leak does not reach or along which the leak only shifts the reduced coefficients, the inverse is
taken on its range, and \eqref{eq:efficient} holds as a quadratic form on that range."

**4.2-5 (l. 510). UNCLEAR, small.** "an unbiased estimator ĝ of a functional g ∉ 𝒜_ρ". l. 604 notes that a
g ∉ 𝒜_ρ can have D_ker g = 0 at a point, where (21) gives zero. Replacement: "of a functional $g$ with
$D_{\ker}g\neq0$".

**4.2-6 (l. 528; l. 546). UNCLEAR.** "It is valid, and g resolved, once ε√T is large." An information bound for
unbiased estimators is valid at every T; what begins to hold is the first-order account. Replacement: "The
first-order account holds, and $g$ is resolved, once $\epsilon\sqrt{T}$ is large." Likewise for εT.

**4.2-7 (l. 552). UNCLEAR, small.** "depends on where L_⊥ accumulates". Replacement: "depends on where in the record
the efficient information is collected (in Figure~\ref{fig:leak}(b), by starting point, for a record sampled at one
unit of time)".

(19) to (23), the change of units at l. 521 and the meeting of the two cases at τ_s ∼ ε are consistent with each
other ⟦HAND⟧.

### §4.3 The condition number of a claim (ll. 554–633)

**4.3-1 (title of Proposition 4, l. 555; Limits l. 667). UNCLEAR.** "backward error of a claim" is not defined
(Definition 1 defines a backward error of θ); the proposition gives a condition number and a bound on ‖Δg‖. Limits
then says "the backward error passes from (ii) to (i) without a jump". Replacement: title "(condition number of a
claim through a reduction)"; Limits: "the diameter of $g$ over $\Theta_{\unc}(y)$ passes from (ii) to (i) without a
jump".

**4.3-2 (l. 556–561). UNCLEAR: a hypothesis written as notation.** "J the Jacobian of the binding function of the
observables in use … write J^⊤J = …". For ε > 0 the display defines C and L. At ε = 0 it says the cross and kernel
blocks vanish, which is (11): the observables are reduced observables with a differentiable φ′. Replacement: "and
$J$ the Jacobian of the binding function of the reduced observables in use".

**4.3-3 (ll. 576–581). UNCLEAR.**
- "at the stated level of confidence": nothing in (26) is random. The level of confidence belongs to the sentence
  at l. 606 (a model that reproduces the system's regularity lies in Θ_U(y)), which has it.
- θ is the base point and, in "for θ, θ′ ∈ Θ_U(y)", a variable.
- Replacement: "Where $\Theta_{\unc}(y)$ lies in a neighbourhood of $\theta$ of the kind the constant rank theorem
  gives, to first order in $\unc$, $\|g(\theta')-g(\theta'')\|\le2\,\cond_g\,\unc$ for
  $\theta',\theta''\in\Theta_{\unc}(y)$,".

**4.3-4 ((7), l. 180, against (26), l. 578). STYLE: one inequality in two places.** (7) and (26) are the same
bound: (7) to first order in Δθ at a point, (26) under constant rank with Θ_U(y) in one chart. (26) has no ρ and no
ε in its hypotheses; it is the careful form of (7), not a statement about a reduction. Author's call: (a) leave;
(b) state (26) with its hypotheses as the second half of Lemma 1 and cite it from Proposition 4.

**4.3-5 (proof, "The bound", l. 602). UNCLEAR, small.** "a path in it joins the two values with length at most 2U
to first order in U" needs the two values close along the piece, not only in ℝ^k: take the cube with its closure
inside the chart ⟦HAND⟧. Replacement: "the piece is the image of a cube whose closure lies in the chart, so".

**4.3-6 (proof, ll. 590–596). STYLE.** u is the 𝒞-part of v in Case (i) ("v = (u, k)", with k a coordinate used as
a tangent component) and E^⊤v in Case (ii). Replacement in Case (i): "for $v=(v_{\mathcal{C}},v_{\ker})$".

**4.3-7 (l. 608).** "let U be one standard deviation, k = 1" in the paragraph whose k is the fibre coordinate:
X-S1.

Proposition 4 holds ⟦HAND⟧: the factorisation, Dg E^{−⊤} = (D_𝒞g, w), (25), the other Schur complement for
D_ker g = 0, the limit; "The whole record" ((κ_g U)² equal to (21) to leading order; L = L_f/ε for a continuous
record); (27) from the factorisation.

### §4.4 Fitting the reduced model (ll. 635–658)

**4.4-1 (l. 658). UNCLEAR: the source's numbers beside the paper's.** "(34) of Nolen et al. (2012, Thm 12), the limit
form of (9)", "(38), §5.2", and a bare "(§5.3)". The paper has its own (34), (38) and §5; the bare "(§5.3)" names
a section the paper does not have. Replacement: "their condition (34) (Thm~12)"; "(their \S5.3)".

**4.4-2 (l. 658). STYLE.** "When the observables do not read the leak." is a fragment answering its run-in heading.
Replacement: heading "\emph{Recovering the reduced coefficients.}", sentence "A fit of the reduced model recovers
its coefficients when the observables do not read the leak."

**4.4-3 (l. 649). UNCLEAR, small.** "…, exact when the reduced model is the slice k = k_0 of the full one on which
the leak vanishes". What is exact is not said (the criterion's bias is itself a limit statement). Replacement: "The
match with the criterion's bias holds when the reduced model is the slice …". k_0 is also the homogenised
coefficient of l. 251 (X-S1).

(28) and the two risks match Claeskens and Hjort's forms as the paper writes them ⟦HAND⟧ (Q = ε^{−2}L_⊥^{−1},
ω = −w^⊤). The credits to Nolen, Pavliotis and Stuart in this subsection were checked against the shelved text
(section K).

## §5 Limits (ll. 660–681)

**L-1 (l. 665). UNCLEAR.** "The bound (26) is to first order, and Proposition 4 has two limits; a fit of the reduced
model is §4.4." "Limits" also means ε → 0 here (next item: "the limits U → 0 and ε → 0 do not commute"). The last
clause is left over from the item moved to §4.4 on 2026-12-06 and follows from nothing. Replacement: "The bound
\eqref{eq:forwardrho} is to first order, and Proposition~\ref{prop:forward} stops short in two places."

**L-2 (l. 661). UNCLEAR, small.** "whichever order parameters are used". First use of the term in the body.
Replacement: "whichever reduced coefficients are used".

**L-3 (l. 681). UNCLEAR.** "The approximate grade rests on an expansion of the score … (within 15% for the
entry)". The grade (18) needs no expansion; its rates do (the Conclusion says "behind the rates for the approximate
grade"). "The entry" has no antecedent in the body. Replacement: "The rates for the approximate grade rest on …
(within 15\% for the $\gamma\gamma$ entry of the information, Appendix~\ref{app:exA})."

**L-4 (first paragraph). UNCLEAR, small: a limit not listed.** Proposition 4 and (19) assume Dρ onto and A positive
definite (the observables in use fix the reduced coefficients locally). Limits lists ε = 0 and constant rank only.
Replacement, one sentence: "Proposition~\ref{prop:forward} and \S\ref{sub:ex5} also assume $D\rho$ onto and $A$
positive definite."

Item 2 (a singular L_⊥) holds ⟦HAND⟧ and is the exact form of what l. 550 says loosely (4.2-3).

## §6 Conclusion (ll. 683–698)

**C-1 (ll. 686–696 against l. 51). STYLE.** The Opening asks: which to fit, the mismatch, whether the reduced one
is enough. The Conclusion answers: enough, the mismatch, which to fit. Author's call: reorder one of them.

**C-2 (l. 696). UNCLEAR, small.** "the reduced fit has the condition number of Proposition 4(i)". §4.4 gives the
reduced fit a risk τ_0² + (ω^⊤δ)² and does not say that τ_0 is the κ_g of (i); (28) does. Replacement: "the reduced
fit has the variance term $\tau_0^{2}$ of \eqref{eq:fic}, the square of the condition number of
Proposition~\ref{prop:forward}(i),".

The orders (1/ε, 1/ε, 1/√ε) and their supports agree with §4.2, §4.3 and Limits. "Is the reduced model enough?"
agrees with Proposition 2 and (17). O-4 covers the last paragraph.

## Appendix A

### A.1 Example S (ll. 704–752)

**A.1-1 (l. 750). UNCLEAR, small.** "the two sides of (5) are 0.0499 and 0.0518". (5) is in the coordinates π;
the example does not say that π is the whole of θ and U = 0. Replacement: "With $\pi=\theta$, $\unc=0$, the twenty
recorded states stacked into one vector and Euclidean norms, …".

**A.1-2 (l. 733–736). STYLE.** "With the whole record for the statistic … J = Dφ ∂_θ x_θ". With φ the whole record
Dφ is the identity. Replacement: "$J=\partial_\theta x_\theta$ at those times; for a statistic $\varphi$ of the
states, $D\varphi\,\partial_\theta x_\theta$."

Checked ⟦HAND⟧: θ̂ (I + τA_{θ_0} is √(1+τ²) times a rotation by arctan τ); 0.050 and 0.33%; 0.0997 at t = 2 for the
first-order size and 0.1048 for the forward error; (29) to (32); the sign of Δφ(θ).

### A.2 Example A (ll. 754–832)

**A.2-1 (Conjecture 1, ll. 789–797). UNCLEAR: the statement is not self-contained.**
- (33) is deterministic; the conjecture speaks of "the fast noise", "the fast generator" L_0 and a "level D"
  without a stochastic system written down.
- The sense of "To O(ε)" is in the paragraph after it (an observable of x alone, z(0) in the fast invariant law,
  a finite horizon), not in the statement.
- D against Example A's σ is not given. Matching (39) to (38) needs D = σ²/2 ⟦HAND⟧: with Φ = −bx(z − ax²),
  ⟨∇_xΦ⟩ = 2abx², ⟨Δ_xΦ⟩ = 6abx, ⟨F⊗Φ⟩ = 0, (39) gives the drift and the noise amplitude of (38) exactly.
- ν_x is "a quasi-stationary distribution" at l. 789 and "the fast invariant law" at l. 799. (That the first term
  has another standing meaning in probability is my recollection, not checked against a source.)
- Replacement: "For $dx=F(x,z)\,dt+\sqrt{2D(x)}\,dW_1$, with $z$ at frozen $x$ a diffusion of generator
  $L_0/\epsilon$ and invariant law $\nu_x$, and $W_1$ independent of the fast noise, let $\Phi=…$. For an
  observable of $x$ alone and $z(0)$ drawn from $\nu_x$, on a finite horizon, to $O(\epsilon)$ the generator of the
  slow variable is …". At l. 789: "has an invariant law $\nu_x$". At l. 782: "With process noise $\sigma$ on $x$
  ($D=\sigma^{2}/2$)".

**A.2-2 (l. 765–772). UNCLEAR, small.** "This is for a stationary record" is said of the deterministic system (34);
noise arrives at l. 782. Replacement: "This is for a stationary record of the system with noise on $x$, below;".

**A.2-3 (l. 799). STYLE.** "It passes three checks." announces the next three sentences. "a pre-registered Monte
Carlo" is a word of the project's process. Replacement: cut the first; for the second, author's call ("a Monte
Carlo of the full system specified beforehand", or leave).

**A.2-4 (l. 801).** The reduced observables of Example A: 2.2-2.

**A.2-5 (l. 826). UNCLEAR, small.** "the law a²b²E[x⁴]/γ³ fits the simulation". No word of where the formula comes
from (the notes call it a hand estimate: `notes/BLOCKS_REVERSAL_CHECK.md`, l. 238). Replacement: "the hand estimate
$I_{\gamma\gamma}/T\approx a^{2}b^{2}\mathbb{E}[x^{4}]/\gamma^{3}$ fits the simulation".

Checked ⟦HAND⟧: (36), (37); Dρ v = 0 for v = (0, a, −b, 0); ρ_2, R, its rank and kernel; the rescaling
(a, b, z) ↦ (λa, b/λ, λz); "order ε² per unit of log γ". The figure matches its caption (γ = 5 and 20 in (a)).

### A.3 Example B (ll. 834–854)

**A.3-1 (l. 846). UNCLEAR, small.** "not the strain z at equilibrium". z was "a secondary variable"; "strain"
appears once. Replacement: "not the mean of $z$ at equilibrium".

**A.3-2 (l. 840; l. 852; l. 854).** The fibre coordinates here are (c, k); in Proposition 4 (c, k) are the reduced
coefficients and the fibre coordinates. X-S1.

P5 covers the first paragraph. The example agrees with §2.2 to §4.2 as they stand ⟦HAND⟧.

### A.4 Example C (ll. 856–881)

**A.4-1 (l. 867 and l. 881). STYLE: said twice.** "Its leak is the second pole of (42) together with the gap…" and
"The Markov reduction has a leak, the second pole and the gap." Replacement: cut the second.

**A.4-2 (l. 881, last sentence). UNCLEAR: no receipt.** "On a continuous record with z fast the information about
the discarded coordinates sits mostly at the second pole; on a record sampled at intervals of order one, in the
gap." No check is cited and `notes/CHECKS.md` has no row. A check exists
(`notes/LEAK_CLASSES_CHECK_2026-12-05.md`, ll. 212–252, read at those lines only). "The discarded coordinates" is
not defined. Replacement: add the receipt and a row; "about the two coefficients the Markov reduction drops".

**A.4-3 (l. 873). UNCLEAR, small.** "not the coupling direction". Replacement: "not which way the coupling runs
($\mu$ against $\mu'$)".

Checked ⟦HAND⟧ and by `scripts/exC_gap.py`: (42); the four combinations; the two fibre directions; the Markov rate
and noise against the slow pole (they differ at O(δ^{−2})); "the gap is O(δ^{−2}) and leads, against O(δ^{−4})";
"at ω = 0 the two cancel" (exactly: S_M(0) = S_xx(0)); both responses to a steady push.

Each example's keyed items ("(§2.2)", "(§2.4)", "(§2.5)", "(§2.6)" twice, "(§3)", "(§4.2)") point at the
subsection that now holds the matter. No example has an item for §4.1, §4.3 or §4.4.

## Across sections

### Symbols with two meanings, and symbols of a source (one entry per symbol)

**X-S1. k. UNCLEAR.**
- The dimension of a statistic, ℝ^k (ll. 70, 254, 267).
- The coverage factor, U = k u_φ (l. 71, one line below ℝ^k) and "let U be one standard deviation, k = 1" (l. 608).
- The index of conditions, k = 1, …, K (§3) and of terms, Ψ_k (Definition 3).
- The fibre coordinates (Proposition 4, l. 556; ll. 606, 619, 647–652), in the same paragraph as "k = 1" at l. 608.
- Example B's stiffness, with fibre "(c, k)", where the body's (c, k) are reduced coefficients and fibre
  coordinates (l. 556).
- k_0: the homogenised coefficient of Nolen, Pavliotis and Stuart (l. 251) and the slice k = k_0 (l. 649).
- Replacement: ℝ^d for the values of a statistic; the coverage factor in words ("U a stated multiple of u_φ, the
  coverage factor", and l. 608 "let U be one standard deviation"); l. 251 "the fitted parameter is the homogenised
  one" with no symbol. That leaves k as an index and as the fibre coordinates. Example B's (c, k): author's call
  (other letters, or one clause "c and k here are Example B's parameters").

**X-S2. 𝓕, with u and 𝒢. UNCLEAR.** 𝓕 is the prediction operator of Nolen, Pavliotis and Stuart (ll. 247–249,
403) and the paper's joint fibre 𝓕(θ) ((16), ll. 440–451, 479; (35)). Replacement: give the dictionary in words
and keep 𝓕 for the fibre: "their parameter ↔ θ, their observation operator ↔ φ∘Ψ, their prediction operator ↔ g,
their homogenised parameter ↔ ρ(θ)"; l. 403 "A prediction is a claim: the value of their prediction operator,
$g(\theta)$ here."

**X-S3. T. UNCLEAR.** The length of the record (from l. 122 on), the number of blocks (l. 419), the temperature in
Example B (ll. 840–854, beside "record length" at l. 854), and the class (T). Replacement in Example B:
$T_{\mathrm{th}}$ for the temperature, as β_th is written; author's call.

**X-S4. t. UNCLEAR.** The tuning coordinates (ll. 79, 156–160, 186), time, and the parameter of a line in (15),
(18) and l. 803. The proof of Lemma 1 already uses s for a line (l. 194). Replacement: s in (15), (18) and l. 803.

**X-S5. m. UNCLEAR, small.** The allowance (ll. 427–429), the truncation order (Definition 3), Example B's order
parameter. Author's call: the allowance in words ("at most the allowance") or another letter.

**X-S6. π. UNCLEAR.** The coordinates π:Θ→Π and, in Figure 3's caption and legend (l. 830), the stationary density
π(x). Author's call: one clause in the caption ("π(x) here is the stationary density"), or another letter in the
caption and the figure (`paper/fig_instantiated.py` draws it).

**X-S7. ω, δ, τ. UNCLEAR, small.** ω is a frequency (l. 546; (42)) and the criterion's vector (ll. 640–653); δ is
Example C's rate and √T(k − k_0) (l. 652); τ is Euler's step, τ_s and τ_0². They come with the criterion's
notation. Replacement at (28): "in the criterion's symbols $\tau_0$, $\omega$, $Q$ and, below, $\delta$".

**X-S8. ε and ε_0. UNCLEAR, small.** `\epsilon` is the small parameter; Example A's linear rate is
`\varepsilon_0`. "at ε = 0" and "sgn ε_0" stand in one item (l. 805). Author's call: another letter for the rate
(it is in Figure 3's caption too), or leave.

**X-S9. Local reuse, listed once. STYLE.** Φ (the derivative of the flow, A.1; the solution of the Poisson
equation, Conjecture 1, with L_0, both from Pavliotis and Stuart); D (a derivative; the noise level in
Conjecture 1) and Δ_x (a Laplacian there, noted on 2026-12-03); h (constraints, §3; the slow manifold, l. 760);
R (the residual process, l. 120; the stacked matrix, §3; the quarter turn, l. 744); r (residual; radius in a
footnote; regression residual in Figure 3); c (reduced coefficients; Example B's parameter); G (the target space
of Definition 5; the fast field of (33)); c_g (two definitions, (22) and (23), by case); I_1 (l. 128 and l. 608);
L_⊥ (with I_𝒞 at l. 519 and with A at l. 564); Y (the space, and the random record in "φ(Y)", ll. 76–77). No
action asked except where an entry above names one.

**X-S10. Symbols of a source left unexplained. UNCLEAR, small.** Footnote at l. 550: "by the limits of √n β_n and
of β_n" (Andrews and Cheng's n and β_n). Replacement: "by the limits of the identification strength and of √n times
it". Definition 5 has g:Θ→G for any set G while Definition 2, Lemma 1 and the local statements need ℝ^q;
replacement in Definition 5: "g:Θ→G (G = ℝ^q wherever g is differentiated)".

### Said twice (both places)

- "Λ:𝒞→𝒫(Y)": l. 209 and (8) (2.1-1).
- Identified by reduced observables: Definition 4 and Definition 5 (2.4-2).
- (7) and (26) (4.3-4); (6) as a case of (7) (1.4-3).
- "At ε = 0 every statistic is a reduced observable": Proposition 2's statement (l. 382), its proof (l. 385),
  Example B (l. 842).
- The counterexample ρ = θ³: proof of Proposition 1 (l. 359) and the Remark's first row (l. 472).
- The counterexample g = θ_2²: l. 199, l. 396, and as θ_1 + θ_2² at l. 604. Each witnesses another statement; left.
- "A prediction is a claim, 𝓕(u) … g(θ)": the dictionary (l. 249) and l. 403.
- The leak as a model error whose law depends on the homogenised coefficient: l. 251 and l. 658.
- "Unless said otherwise it is the full model" (l. 247) and "Proposition 4 concerns a fit of the full model"
  (l. 636).
- "Errors are written as changes" (l. 80) and the footnote at l. 146.
- The regimes: l. 528 and l. 546, l. 550, l. 667, l. 681. The last is the condition of (21) and was restored on
  2026-12-08.
- "not structural": l. 497 and l. 633.
- That nothing is new: the author line, the footnote to Proposition 1, l. 398, the footnote to Proposition 4,
  the Conclusion's last sentence.
- The leak of Example C's Markov reduction: l. 867 and l. 881 (A.4-1).
- "small where φ′ is well conditioned": l. 264, Figure 2, its caption (2.2-5).

### Said and contradicted (both places)

- The forward error: l. 80 against Definition 1 against (18) (1.2-1).
- What a reduced observable is: l. 259 against (9), and A.2 l. 801 against (36) and (38) (2.2-2).
- Which claims a record resolves: l. 550 against Limits l. 670 (4.2-3).
- The kernel of the reduction "is" the kernel of every reduced observable (title, l. 324) against "⊆" (l. 330) and
  "with equality when Dφ′ is injective" (l. 414) (2.3-1).
- The fibres "are the level sets" (Figure 2) against "factor through" ((13)) (2.2-3).
- A backward error as "the distance" (l. 53) against "a change", "every backward error" (ll. 146–148) (O-3).
- The leak's first derivatives "of order ε" (l. 214) against "of order √ε in the units of (2), not ε" (l. 546). The
  paper says so itself at both ends ("depends on the record", l. 227; "only in a weaker sense", l. 546). Left.
- Example C's Markov reduction "to leading order in the fast time scale, so (A)" (l. 243) against a leak of
  relative order δ^{−2} (l. 867) (2.1-4).

### Consistency asked for in the brief

- **The Opening against the body and the Conclusion.** They agree in substance. Differences: O-1, O-3, O-4, C-1.
- **Definition 3's display of results against the propositions.** Each row agrees with the propositions as they
  stand ⟦HAND⟧: (E) with Propositions 1 to 3 and 4(i); (A) with (11), with (12) under the Hellinger expansion, and
  with 4(ii); (T) and (U) as stated. (26) has no class and is not in the display. The display's place is 2.1-3.
- **§4.2 against §4.3 and the Conclusion, on orders and regimes.** They agree ⟦HAND⟧. Coarse: I_ker = ε²L, bound
  c_g²/(ε²T), κ_g ∼ c_g/ε, reach U/ε, regime ε√T. Continuous: I_ker = εL_f, bound c_g²/(εT), κ_g ∼ 1/√ε, reach
  U/√ε, regime εT. With U = T^{−1/2} each reach is small exactly when its regime's quantity is large.
- **Limits against what it limits.** It covers ε = 0, constant rank, the first order of (26), the singular L_⊥, the
  assumed expansion and the conjecture. It omits Dρ onto and A positive definite (L-4), and its item 2 contradicts
  l. 550 (4.2-3).
- **The examples against the body.** The keyed items point where they say. Conflicts: 2.2-2 (Example A's reduced
  observables), 2.1-4 (Example C's class).

### Cross-references

All 236 `\ref` and `\eqref` resolve (no "??" in the PDF; every target has its label). Each was printed with its
resolved number and its sentence (`~/.claude/jobs/898b1db8/tmp/wholeread/reflist.txt`) and the list read through:
each points at what its sentence says. None points at something cut or moved. Sections without a label are named
in words ("Limits" at l. 817, "Opening" at l. 698), correctly. The loose ones:
- l. 552, "(Conjecture 1, §A.2)", where every other pointer to the appendix reads "Appendix A.x". STYLE.
  Replacement: "Appendix~\ref{app:exA}".
- l. 427, "(Proposition 2)" for a fact that is Proposition 1(i) (2.6-2).
- l. 403, "Proposition 1 is the case g = id" (2.5-3).
- "the units of (2)" (ll. 227, 546, 608): the units are set in Definition 2 ("The norm on the values of φ sets the
  units"); (2) only uses them. STYLE. Replacement: "the units of Definition~\ref{def:cond}".
- l. 696, "(§4.4, footnote)": the subsection has three footnotes. STYLE. Replacement: "(§4.4, the footnote on a
  misspecification of fixed size)".
- Hard-coded section numbers: every one is a source's. All are inside a citation except three in prose: l. 161
  ("in the journal version, §2 and … §2.1, p. 421"), l. 251 ("In their §§4–5"), both marked as the source's, and
  the bare "(§5.3)" at l. 658, which is not (4.4-1).

## K. Credits

**K-1. Forchini and Hillier (2005), checked against the shelved PDF's text.** The paper's page numbers are the
printed ones (PDF page minus one). Every use agrees with the source: p. 3 (the name); Def. 2 and Thm 3, pp. 7–8;
Cor. 1(ii), (7)–(8), p. 8; Remark 4, p. 8; Thm 2, p. 7; Thm 4(iii), p. 9; Thm 5, p. 10; (17)–(18) and Cor. 3,
pp. 14–15; Thm 11, p. 16; p. 17 (fixed and T^{−1/2} strength); p. 18 (the singular case, conditional and without
proof, as the footnote says); §5.4, pp. 19–20. Their G is the Fisher information "for purposes of exposition" and
their ball is θ^⊤Gθ < ε², so "with J^⊤J for I, κ_g is that number" is right.

**K-2. Pötscher (2002), long version, checked on the page images. One STYLE point.** Remark A.2, pp. 29–30, and Corollary 2.2, p. 9,
say what the footnotes say. One shade: the source has "This lower bound will typically be positive except if θ is
constant on the observational equivalence classes"; the footnote at l. 398 has "positive unless". STYLE.
Replacement: "typically positive unless".

**K-3. Nolen, Pavliotis and Stuart (2012), checked against the shelved text.** Every use agrees: the three
questions (§1); the first as a choice of regularisation (idea (a); §3); Theorem 3 and the summary after it; the
diffusivity εη_0 in their (8); u in §4 and k_0 in §5; Theorem 12, its (34) and the remark on L² and H¹; (38), of
order ε^{1/2}, in one dimension, with a covariance that depends on k_0; §5.3; parameters that are functions.

**K-4 (ll. 427–430). UNCLEAR: an owner not credited. Author's call.** The allowance, diam g(fibre) ≤ m. Pötscher,
long version, Remark C.1(b), p. 40 (seen on the page image): a confidence set of coverage 1 − α has, with
probability at least 1 − 2α under h_0, a diameter no less than that of the set of parameters observationally
equivalent to h_0 (as printed; it is meant of the functional's values on that set). Proposed by the read of
2026-12-07 (K10 there); not applied. Replacement, a footnote at "against an allowance m": "A confidence set for a
functional is, with high probability, at least as wide as the functional's spread over the observationally
equivalent parameters: \textcite[Remark~C.1(b), p.~40 of the working-paper version]{potscher2002}."

**K-5 (l. 398). UNCLEAR. Author's call.** "It adds a computation" reads as the note's addition. The footnote to
Proposition 3 gives the owner of the local criterion (Rothenberg's rank condition, with Dg for the unit row).
Replacement: "Its local form is a computation, Rothenberg's rank condition with $Dg$ for the unit row (footnote to
Proposition~\ref{prop:rank}):".

**K-6 (ll. 148–152). STYLE. Author's call.** The spread of a claim over the admitted models is credited to
Pötscher's oscillation only in the footnote at l. 613, 460 lines on. Replacement: move that clause to a footnote
at "its spread over Θ_U(y)".

**K-7 (l. 53). STYLE. Author's call.** "that number is infinite for an exact reduction and at best large for an
approximate one" carries no credit; the read of 2026-12-07 names Forchini and Hillier (Cor. 1, Remark 4). The
credit comes one paragraph later, for κ_g.

**K-8 (l. 76). UNCLEAR (unvalidated). Author's call.** "Binding function" is, by my recollection, the term of indirect
inference (Gouriéroux, Monfort and Renault). `refs.bib` has no such entry and the source is not on the shelf. If
the recollection is right the term wants its owner.

**K-9 (author line, l. 43; l. 698; Conjecture 1). UNCLEAR. Author's call.** "nothing is claimed" and "All of this
is assembled from known pieces" stand beside a numbered conjecture whose formula (39) is, outside Khasminskii and
Yin's hypotheses, the note's own, with three checks reported in its favour. Options: (a) author line "nothing is
claimed; one conjecture is stated (Conjecture 1)"; (b) leave.

**K-10 (l. 633). UNCLEAR (unvalidated), small. Author's call.** Raue and co-authors' Definition 1 is located at "§2.3" in the footnote and
"§2.3.2" in the sentence after it. The source is not on the shelf; one of the two is loose.

**K-11 (footnote at l. 613). STYLE.** "a quarter of its largest eigenvalue bounds …, and its square root is the
radius": the second "its" is the eigenvalue's. Replacement: "and the square root of that eigenvalue is the radius".

Not checked against a source: every other credit (see "Not checked").

## R. Receipts

**R-1. Paths in the paper.** All 19 distinct `\path` targets exist: `archive/`, `notes/CHECKS.md`,
`notes/estimator_plan.md`, `notes/conj1/`, `notes/blocks_reversal/` (with `freqsplit.py`,
`exampleA_continuous.py`), `notes/exampleA_coarse/`, and the eleven `notes/check_*.py` scripts named. The paper
does not say where `notes/` is (F-2).

**R-2. `notes/CHECKS.md`, rows that name a place no longer there. BROKEN (in the receipts file, not the paper).**
- "Proposition 4, second row of Table 1"; "eq. (leakrate) as κ_g = c_g/ε, first row of Table 1"; "Table 1, a
  linear slow–fast pair", with "Second row:" and "First row," inside it. The paper has no table since 2026-12-03.
  Replacements: "§4.3, 'The whole record', a continuous record"; "Proposition 4(ii), the limit, with (coarse)";
  "§4.2, the two cases (coarse) and (continuous), a linear slow–fast pair", with "Continuous record:" and "Coarse
  record,".
- "Proposition 4 … the first and third limits in a two-parameter case". Limits has two items; the third went to
  §4.4 on 2026-12-06. Replacement: "Limits, item 1, and the reduced fit of §4.4, in a two-parameter case".
- "A, a continuous record … 26 times the display of the effective equation at γ = 160". That display was removed on
  2026-12-03; the paper now says "At γ = 40 the continuous entry is about 16 times the entry at one unit", which
  rests on `notes/EXAMPLE_A_COARSE_REVERSAL_CHECK.md`, l. 197 (16.0 by one route, 16.7 by the other). Replacement
  in the row: "at γ = 40 the continuous entry is 16 times the entry sampled at one unit".
- Header: "moved out of its appendix 'Checks' (§A.6); mirrors the paper of 2026-12-03". The file has rows of
  2026-12-06 and 2026-12-07. And "`qref{eq:split}`" has lost "\e". Replacement: "mirrors the paper of 2026-12-08";
  "`\eqref{eq:split}`".

**R-3. Rows that name a place that exists.** Propositions 1 (footnote), 2 (global, local), 3, 4; eqs. (split),
(leakrate), (reach), (carried), (settled), (pathdistance), (leakynoise), (correction), (blocks), (forwardrho);
§1.3 (the residual with noise); §3 (the joint information); §4.2; §A.1; Figure 3(b); Conjecture 1; Examples A, B,
C. All 28 Lean names cited are found as theorems in the files named (by search of the Lean sources; not compiled
here).

**R-4. A statement of the paper with a check in the notes and no receipt.** Example C, l. 881, last sentence
(A.4-2).

## T. Typesetting (PDF of 2026-12-08 09:50, 27 pp.)

**T-1. STYLE.** Page 19 holds the last two lines of the Conclusion and nothing else. The concision pass found that
one line gained on pp. 17–18 brings the paper to 26 pages. Cutting "; a fit of the reduced model is §4.4" (L-1) or
the fragment of 4.4-2 may do it; not built here.

**T-2. STYLE.** Overfull lines: 0.11 pt (the Remark's display, l. 476); 2.2 pt (bibliography, Chis, Banga and
Balsa-Canto 2014); 12.3 pt (bibliography, Corless and Fillion 2016, the arXiv number). The last is visible.
Replacement: `\sloppy` for the bibliography, or a break before the arXiv number in that entry.

**T-4. STYLE.** Figure 2, right panel (page 7, seen at 220 dpi): the curve φ′(𝒞) runs through the labels
"φ(Ψ(θ̂))" and "φ(Ψ(θ′))". In the left panel a dotted line ends in the label "level sets of g ∉ 𝒜_ρ". Replacement:
move the two labels off the curve (for instance `below right` to `right` with a shift, and `left` to
`above left`); not built here. Figure 1 (page 3) is clean.

**T-3.** Pages 3, 6, 7, 12, 13, 15, 17, 18 and 23 were looked at as images: no display breaks badly; the arrays of
Definition 3, §4.2, Proposition 4(ii), §4.4, Limits and the Conclusion sit within the measure. Display (12) ends
page 7 and its sentence continues on page 8; (38) ends page 21 likewise. The biber log has no warning.

## Reading and structure

**X-U1 (Definition 2, ll. 155–160, against Proposition 4, l. 556). UNCLEAR.** The paper splits Θ twice: into (π, t),
"which full model" and tuning, and into (c, k), reduced coefficients and fibre. It never relates them. After §1.4
the first split, with κ, J_π and P, is used at l. 330 and in Example S only; everything else runs on κ_g and
(c, k). Replacement, one sentence after Proposition 4 (with 1.4-3): "With $g=\pi$, $\cond_g$ is the $\cond$ of
Definition~\ref{def:cond}; the tuning coordinates $t$ need not be the fibre coordinates $k$."

**X-U2 (§4.2 before §4.3). STYLE, structural. Author's call.** Proposition 4 is linear algebra on the blocks of
J^⊤J and needs nothing of §4.2. §4.2 rests on an assumed expansion, a system not written down and, for one figure,
a conjecture, and it comes first. The Conclusion cites them in the other order. Proposal in one line: put
Proposition 4 and its proof before "Information", and let §4.2 with "The whole record" follow as the case
J^⊤J = I_1 (then L_⊥ is defined once and (21) is read as (κ_g U)²).

**X-U3. STYLE: announcing sentences.** l. 227 "The results are" (2.1-3); l. 264 "In one diagram,"; l. 799 "It
passes three checks." (A.2-3). Replacement at l. 264: begin "With each set in the bottom row the inverse image of
the next,". No "in this section" sentence was found anywhere.

**X-U4. Tables of words.** One table has numbers and is in order (Example A, l. 819). Seven arrays set words in
rows: Definition 3 and "The results are" (2.1-3); §4.2, l. 534; Proposition 4(ii), l. 568; §4.4, l. 651; Limits,
l. 674; the Remark of §3, l. 471. The last five are cases with their conditions, made by the notation pass of
2026-12-07 as displays of crossed cases; left.

## Must fix before the paper is shown to anyone

Each is WRONG or BROKEN and has a replacement above.

1. **2.2-1.** (11) and "ker Dρ ⊆ ker J" use Dφ′ with φ′ not assumed differentiable; the paper's own example
   (ρ = θ³) defeats them. Add "differentiable" at l. 254.
2. **4.2-3.** l. 550 states the range condition on D_ker g; Limits has it, correctly, on w. A three-by-three case
   has D_ker g in the range and κ_g = ∞ (by hand and by a script).
3. **2.2-2.** "Whatever depends on the leak is not a reduced observable" against (9), and Example A's list (the
   speed along orbits is not one, the long-run distribution is) against (36) and (38). Flagged 2026-12-06 and left.
4. **1.2-1.** "Forward error" is three objects: l. 80, Definition 1, (18).
5. **2.2-3.** Figure 2: the fibres are not "the level sets of every functional" in 𝒜_ρ.
6. **2.3-1.** The title of §2.3 states an equality; the text proves an inclusion.
7. **F-2.** The paper never says where `notes/` and `archive/` are.
8. **R-2.** `notes/CHECKS.md`, to which the paper sends its reader: three rows name a "Table 1" that is gone, one
   names a third item of Limits that moved, one reports a number for a display that was removed; the header is of
   2026-12-03.

Not WRONG or BROKEN, but each a one-line change that a first reader will otherwise trip on: P6 (Example C's "It");
4.2-2 (the linear pair is never written down); X-S1 ("k = 1" beside the fibre coordinates k) and X-S2 (𝓕); 4.3-1
("backward error of a claim"); L-1 ("has two limits; a fit of the reduced model is §4.4"); 4.4-1 (a bare "(§5.3)");
2.5-1 (Proposition 2's unused hypothesis); 2.5-2 ("(A)", "(B)", "(C)"); 4.1-1 ("reach").

## Author's call

1. **P4.** Restore the chain rule at (12), or leave it to the proof of Proposition 1.
2. **P5.** Example B: leave "Across temperatures …" or move it into "Two conditions".
3. **1.4-6.** The whole record with noise: define it as a statistic with J^⊤J = I_1, or state it as a convention in
   both places.
4. **2.1-2, 2.1-4.** The norm of class (T): on signed measures or in the units of the statistic. Example C's
   Markov reduction: the scaling and the small parameter of its class.
5. **2.1-3.** Keep the display of results and the list of examples in §2.1, or move them to Limits.
6. **2.2-5.** Three statements of "small where φ′ is well conditioned"; the diagram beside Figure 2.
7. **2.6-1, 2.6-3.** "Class-level claim"; "the details make no difference".
8. **4.1-1.** What "the leak reaches g" means for a claim; a name for the noun "the reach".
9. **4.3-4.** State (26) once, with Lemma 1, or in both places.
10. **X-U2.** Proposition 4 before "Information".
11. **C-1.** The order of the three questions in the Opening or in the Conclusion.
12. **X-S1, X-S3, X-S5, X-S6, X-S8.** Letters: Example B's (c, k) and T; the allowance m; π(x) in Figure 3; ε_0.
13. **A.2-3.** "pre-registered" in the paper.
14. **K-4.** A credit to Pötscher, Remark C.1(b), at the allowance of §2.6.
15. **K-5.** "It adds a computation" against the credit to Rothenberg.
16. **K-6, K-7.** Where the credits for the spread and for "infinite … at best large" sit.
17. **K-8.** "Binding function": an owner, if my recollection is right (unvalidated).
18. **K-9.** "Nothing is claimed" beside Conjecture 1.
19. **K-10.** Raue's Definition 1: §2.3 or §2.3.2 (unvalidated).
20. **F-1, F-2.** The date; whether to print this note's repository.
21. **T-1.** The two lines alone on page 19.

## Judgment

The paper does read as one argument at the level of its sections: a fit has errors and a condition number (§1), a
reduction makes fibres along which an exact fit says nothing about the parameter (§2.1 to §2.4), so the question
moves to claims, which are sorted by whether they factor through the reduction (§2.5), more conditions cut the
fibre (§3), a leak makes the condition number of a forgotten claim finite and of an order it sets (§4), and Limits
and the Conclusion close on what was shown and under what. The mathematics I could check by hand holds, apart from
one missing hypothesis (2.2-1) and one loosely stated condition (4.2-3); the three sets of credits I checked say
what their sources say. Where it does not read as one argument: (i) §1 builds a split (π, t) and a condition
number κ that the rest of the paper does not use, and the split it does use, (c, k), arrives in §4 with no word on
how the two relate (X-U1); (ii) §2.1 lists at page 6 which results hold in which class, before any result has been
stated, in symbols of §4 (2.1-3); (iii) the central term "reduced observable" is defined one way, glossed another
and exemplified a third (2.2-2), and "forward error" likewise (1.2-1), so the reader cannot hold the two words the
whole argument turns on; (iv) §4 puts its conditional, numerical material on an unwritten system (§4.2) before the
clean proposition that needs none of it (§4.3), and §4.1's grades are used afterwards only as a word; (v) §2.6 is
an aside whose last sentence ("the details make no difference") belongs to a discussion the paper does not have;
(vi) the three questions of the Opening are not seen again until the Conclusion, which answers them in another
order; (vii) the examples stop at §4.2, so Proposition 4 and the reduced fit, the paper's answer to two of its
three questions, have no worked case. None of these is a reversal. The six passes left the text locally clean: no
dangling reference, no moved-item pointer in the paper, no overclaim against a source in the three checked. What
they left is what only a whole read sees: words that changed meaning between sections, and a receipts file that
describes an earlier paper.

## Not checked

- Credits other than Forchini and Hillier, Pötscher, and Nolen, Pavliotis and Stuart: not opened. That includes the
  shelved Maclaren and Nicholson, Claeskens and Hjort, Andrews and Cheng, Arioli and co-authors, Higham and
  Higham, Corless and Fillion, Hudde and co-authors, Transtrum and co-authors, Machta, Raju, Spantini, Cai and
  Low, Tuo and Wu, Massonis, Wieland; and everything not on the shelf (Rothenberg, Raue, Molinari, Chernoff,
  Lehmann and Romano, Lee, Khasminskii and Yin, Pavliotis and Stuart's book, Brockwell and Lindner, Kutoyants,
  Dupuis, the JCGM guide). The match of (28) to the criterion was checked against the paper's own account of it,
  not against Claeskens and Hjort.
- Scripts: checked for existence only. None was rerun. One script of mine was run
  (`~/.claude/jobs/898b1db8/tmp/wholeread/scripts/exC_gap.py`). The numbers of Example S were redone by hand; the
  numbers of Example A's table, of §4.2 and of Limits were not.
- Lean: names searched in the sources; nothing compiled; no header read against the citing sentence.
- The pass records: `CONCISION_PASS_2026-12-08.md` and the log from 2026-12-06 were read; `CHECK_SPINE`,
  `NOTATION_PASS`, `RECALL_PASS`, `RECALL_CHECK` and `READS_CONDITION_NUMBER` were searched and read in part
  (the last in its §§3–6).
- `refs.bib`: not read; the bibliography pages were not proofread.
- Figures 1, 2 and 3 were looked at as images; no change to a figure proposed here was built.
- The paper was not rebuilt.

## Counts

By severity, one per entry (an entry that only points to another is not counted): WRONG 4 (2.2-1, 2.2-3, 2.3-1,
4.2-3); BROKEN 4 (F-2, 1.2-1, 2.2-2, R-2, the last in the receipts file); UNCLEAR 69; STYLE 32 (27 entries of
their own, single points inside P1 and K-2, and three inside the list of cross-references). 109 in all. Of the six places the last pass named: three hold (P1, P2, P3), three are UNCLEAR (P4,
P5, P6).

## Applied 2026-12-08 (by the session that ordered the read; reviewed: false)

Each line: finding, old → new, what was checked. Build after: 27 pp., no undefined reference, the three overfull lines
of the baseline and no other. The mechanical check against the pre-pass snapshot was rerun
(`notes/whole_read_2026-12-08/mech2.py`): no citation, locator, label, path or footnote lost; the full diff against
`a84ce71` holds these changes and the concision pass's five, nothing else.

Applied as the read proposed:
- **2.2-3**, Figure 2, caption and label: "The fibres (solid) are the level sets of every functional in 𝒜_ρ" →
  "Every functional in the identified algebra 𝒜_ρ is constant on the fibres (solid)"; label "fibres of ρ; g ∈ 𝒜_ρ is
  constant on each". The page was rendered; the label fits the panel.
- **2.3-1**, title of §2.3: "is the kernel" → "lies in the kernel".
- **L-1**, Limits: "has two limits; a fit of the reduced model is §4.4" → "stops short in two places".
- **4.4-1**: "condition (34) of Nolen et al."; "(their §5.3)".
- **P6**, Example C: "It contains the scaling" → "The fibre contains the scaling".
- **P4**, §2.3: the sentence the concision pass cut is back, word for word and in its old place ("In exact form,
  under that hypothesis, (12) is the chain rule for Fisher information").
- **1.2-1**: §1.2, "The forward error Δφ is a difference in a statistic, between a model and the record
  (Definition 1) or between two models"; §4.1, "Grade a direction v by the change of the statistic along it".
- **2.5-2**: "(B)", "(C)", "(A)" → "(Example B)", "(Example C)", "(Example A)".
- **2.3-2**, the gloss only: "… splits, with I_𝒞(c) the Fisher information of Λ(c) in c, as". "Regularity" is the
  paper's defined word for the record's distribution (§1.2) and was kept.
- **R-2**, `notes/CHECKS.md`: the three "Table 1" rows renamed to the places the paper now has; "the first and third
  limits" → "Limits, item 1, and the reduced fit of §4.4"; the γ = 160 clause → "at γ = 40 … about 16 times" with its
  source; the header's date; `\eqref` restored in the header.

Applied in another form than the read proposed:
- **2.2-1**. The read put "differentiable" into the definition of a reduced observable. That would contradict
  Proposition 2's "at ε = 0 every statistic is a reduced observable" (the paper's own case ρ = θ³, φ′ = c^{1/3}).
  The hypothesis was put where Dφ′ is used: before (11) ("where φ′ is differentiable"), after it ("for every such
  reduced observable"), and at the display J = Dφ′Dρ of §2.5 ("with φ′ differentiable"). The definition is unchanged.
- **4.2-3**. The read added a clause on the leak imitating a reduced coefficient. The sentence now states Limits'
  own condition: "Where w of (split) lies in the range of the case's L_⊥ or L_{f⊥}, the record resolves g in the
  regime that case gives (Limits)". For a symmetric L_⊥ this is "w n = 0 for every n ∈ ker L_⊥", the display in
  Limits. Checked on the read's case (`case550.py`, rerun): w = (1, −0.07), ker L_⊥ = span e₂, w e₂ ≠ 0, κ_g = ∞.

**The one change of meaning: 2.2-2, "reduced observable" against the leak.** ⟦HAND⟧
- §2.2: "Whatever depends on the leak is not a reduced observable." → "A statistic that depends on the position
  along a fibre at order ε is still a reduced observable; it reads the leak (§4.1). One that depends on it at order
  one, such as the rate of a fast relaxation, is not."
- Example A: the speed along orbits moved from "not a reduced observable" to "a reduced observable that reads the
  leak at order 1/γ", with the long-run distribution (with noise); the fixed points do not read it; the relaxation
  onto the manifold stays outside.
- Checked by hand against the paper's own displays. (36): ẋ = ẋ₀(1 + 2abx²/γ) + O(γ⁻²) with ẋ₀ = ε₀x − abx³ a
  function of ρ(θ) = (ε₀, ab), so the speed satisfies (9) with ε = 1/γ. (38): the stationary density of
  dx = [ẋ₀ s + 3abσ²x/γ]dt + σ s dW, s = 1 + 2abx²/γ, has log-density
  (2/σ²)∫ẋ₀ dx − abx²/γ − (4ab/γσ²)(ε₀x⁴/4 − abx⁶/6) + O(γ⁻²): it depends on γ at order 1/γ. Not checked by a
  second reader or a script.

Left for the author (not applied):
- **F-2**: whether the paper names its own repository. Printing an address is a sharing decision.
- **2.5-1** and the title in **4.3-1**: they reword a proposition.
- **X-S1**, **X-S2**: the letter k and the letter 𝓕, across the paper.
- **4.1-1**: a definition of "the leak reaches".
- **4.2-2**: writing down the linear slow–fast pair in §4.2.
- The twenty-one items under "Author's call" and the seven places where the paper does not read as one argument.

## Applied 2026-12-08, second round (user: "complete what's left"; reviewed: false)

Done in two separate steps, so that the second can be dropped alone: first the findings, on the text as it stood
(`paper/core.tex` at commit `7b5e41e`); then the centre, saved as `notes/CENTRE_2026-12-08.patch` (reverse it with
`patch -R paper/core.tex < notes/CENTRE_2026-12-08.patch` from the project root; tested: it reproduces the text
before the centre). An independent check of the changed mathematics is `notes/CENTRE_CHECK_2026-12-08.md`. Builds, 27 pp.
(body 1–19, appendix 20–24, references 25–27); no undefined reference; the three overfull lines of the baseline.

### Findings applied as proposed
O-1, O-2, O-3, O-4; 1.2-2 ("selected" removed; the word occurs nowhere else); 1.3-1, 1.3-2, 1.3-3; 1.4-1, 1.4-2;
2.1-1; 2.2-4; 2.2-5 with X-U3 (the clause cut from the text, the figure kept); 2.4-1, 2.4-2; 2.5-3; 2.5-5 (the
comma); 2.6-2; 3-2, 3-3; 4.1-2, 4.1-3, 4.1-4; 4.2-1, 4.2-4, 4.2-5, 4.2-6 (and the matching sentence in Limits),
4.2-7; 4.3-1 (the title of Proposition 4, and Limits), 4.3-2, 4.3-6 with P1; 4.4-2, 4.4-3; L-2, L-3, L-4; C-2; A.1-1
(the check script was read: it takes the least singular value of the whole J and the misfit of the intended model,
so π = θ and U = 0); A.2-2; A.2-3 (the announcing sentence only); A.2-5 (the notes call it a hand estimate:
`notes/BLOCKS_REVERSAL_CHECK.md`); A.4-1; X-S4 (the line parameter is s in (kernelprediction), (betav) and Example A);
X-S7; K-2, K-5, K-11; the cross-references "units of Definition 2" (four places), "Appendix A.2", and the footnote
named in the Conclusion.

### Findings applied in another form
- **1.4-6.** The last paragraph of §1.4 is now a convention ("With noise and the whole record in place of a
  statistic, let ‖JΔθ‖² = Δθ^⊤I_1Δθ …; for drift parameters and a stationary record of the whole state … this is
  the form of (1)"). Neither of the read's two options was taken whole: no statistic with J^⊤J = I_1 is asserted to
  exist.
- **2.5-1.** Proposition 2's local statement recast as proposed. **A statement changed.** Checked by hand: with
  ρ = θ_1 and g = θ_2², [Dρ; Dg] has rank 1 at θ_2 = 0 and 2 beside it, Dg vanishes on ker Dρ at the point and g is
  not constant on fibres near it, so the second clause needs its hypothesis; under it the two ranks agree at the
  point, hence nearby, which is the proof's own last step.
- **2.6-1.** "Class-level claim" is defined at its first use, since the examples use the term; the null of the test
  reads as proposed. The title is unchanged.
- **3-1.** "its own model" in words; Ψ_k would collide with the terms of Definition 3.
- **4.1-1.** "The leak reaches v" is defined for a direction (to first order, Lv ≠ 0 in (blocksJ): the kernel block
  of J^⊤J is ε²L, so ‖Jv‖² = ε²v^⊤Lv). The sense for a claim was left as the Conclusion glosses it
  (D_ker g ≠ 0, L_⊥ positive definite); the noun "the reach" was left.
- **4.2-2.** The linear pair is written out in §4.2 with the letters of `notes/CHECKS.md`, and related to Example C
  by matching coefficients (α = a, μ = −b, μ′ = −γc, δ = γ, σ_x² = 2D_x, σ_z² = 2γD_z; ⟦HAND⟧, the read's and mine).
- **A.1-2.** One display: J = ∂_θ x_θ, with Dφ ∂_θ x_θ for a statistic of the states, in the same line.
- **A.2-1.** Two words only: "an invariant law ν_x" for "a quasi-stationary distribution", and "so D = σ²/2" where
  the noise enters (the generator of σ dW is (σ²/2)∂²). The statement of Conjecture 1 was not rewritten.
- **A.3-1.** "the equilibrium mean of z".
- **A.4-2.** The sentence keeps its content, names "the two coefficients the Markov reduction drops", and has a
  receipt (`notes/leak_classes/`); a row was added to `notes/CHECKS.md`.
- **A.4-3.** "not which way the coupling runs", without the parenthesis (it cost a page).
- **P5.** The sentence on temperatures moved into the item "Two conditions".
- **X-S1.** ℝ^d for the values of a statistic (three places); the coverage factor in words (two places). Example
  B's (c, k) and the source's k_0 were left.
- **X-S2.** The dictionary of §2.1 is one sentence in words; 𝓕 is now only the joint fibre.
- **X-S10.** Andrews and Cheng's symbols replaced by words; Definition 5 says G = ℝ^q wherever g is differentiated.
- **K-6.** The credit to Pötscher's oscillation (Cor. 2.2, p. 9) moved from the footnote of §4.3 to "its spread over
  Θ_U(y)" in §1.4.

### Credits added (the sixteen of `notes/READS_CONDITION_NUMBER_2026-12-07.md` §4, ticked)
K1, K2 (Opening, ¶4); K3, K4 (Definition 2); K5 (after it); K6 (§1.4, moved today); K7 (Lemma 1(b)); K8 (§2.5,
first paragraph: added today, Forchini and Hillier p. 2, read in the PDF by me); K9 (§2.5, "which is standard");
K10 (§2.6, the allowance: added today, Pötscher Remark C.1(b), p. 40, seen on the page by two readers); K11
(Proposition 4's footnote); K12 (§4.2); K13 (§4.2, regimes); K14 (§4.3); K15 (covered by Proposition 4's footnote:
"its invariance to the coordinates"); K16 (§4.3, the vocabulary paragraph: added today, Forchini and Hillier p. 9,
read in the PDF by me). Not used: the parts of K6, K8, K12, K13 that rest on sources read only through another
(Donoho and Liu, Phillips, Staiger and Stock); van der Vaart stays marked "not read at the level cited".

Sentences of §5 of that file, by what now covers them: the Opening's ¶3–¶4 and §2.5's first paragraph, by the
Opening's credit and K8; ll. 148–167 and Definition 2, by K3–K6; Lemma 1(b), the caption of Figure 2, the display
of §2.5 on ker J and the criterion in Limits, by the footnote of Lemma 1(b); §2.5's algebra, "which is standard"
and the Conclusion's first item, by the footnote at "which is standard"; §2.6, by K10; §4.2's efficient
information and regimes, by their footnotes; Proposition 4 and its proof, "their sum does not" and the Conclusion's
second item, by Proposition 4's footnote; §4.3 "The whole record" and the reach, by its footnote; the vocabulary
paragraph, by K16. No pointer was added where a credit already stands within the same subsection.

### Left, with the reason
- **F-1, F-2**: the date; the note's own repository address (a sharing decision).
- **K-9**: "nothing is claimed" beside Conjecture 1. **A.2-3**: the word "pre-registered".
- **K-8, K-10**: need a source opened ("binding function" and indirect inference; Raue's Definition 1 at §2.3 or
  §2.3.2).
- **K-7**: the Opening's ¶3 has no credit of its own; ¶4 has it one paragraph on.
- **2.1-2**: the units of ε in class (T); no replacement was certain.
- **2.1-3**: the results array of §2.1 (the author's arrangement of 2026-12-05). **X-U2**: Proposition 4 before
  §4.2. Neither was agreed.
- **2.1-4**: Example C's Markov reduction as class (A) "in the fast time scale" against a leak of relative order
  δ⁻²: needs the derivatives checked, not only the size of the gap. Open.
- **2.5-5** (the algebra named three lines before its definition); **2.6-1** (the title); **2.6-3** (the sentence
  "the details make no difference to g" is the author's and was not touched; the footnote K10 hangs on it).
- **X-S3, X-S5, X-S6, X-S8, X-S9**: letters (T, m, π(x), ε_0, local reuse). **X-S1** in part.
- **C-1**: moot since the Conclusion's labels changed. **T-1**: the Conclusion no longer ends a page with two
  lines. **T-2, T-4**: the bibliography's overfull lines and the labels in Figure 2.

### The centre (one step, removable)
- **Definition 2** defines κ_g first and the condition number of the fit as the case g = π. **New statement,
  ⟦HAND⟧:** "The least of ‖J_1Δπ + J_2Δt‖ over Δt is ‖J_πΔπ‖". Worked cases are in `notes/CHECKS.md`. It also says
  J^⊤ is the adjoint in the stated inner products (1.4-4).
- **Lemma 1** has three parts. (a) Sorting, for a smooth map f of constant rank: arbitrarily small neighbourhoods
  in which each level set is one connected slice with tangent space ker Df, and on each slice g is constant exactly
  when Dg vanishes on ker Df (new display (slices)). (b) At a point: finite exactly when Dg vanishes on ker J; the
  supremum formula for a positive definite form. (c) The three first-order bounds as before, and the neighbourhood
  bound (forwardrho), moved from Proposition 4 with 4.3-3 and 4.3-5 applied ("at the stated level of confidence"
  removed; θ′, θ″; a cube whose closure lies in the chart).
- **Its proof** is built from sentences that were in three proofs: (a) from Proposition 2's "Locally"; (b) from
  Lemma 1 and from Proposition 4's "Finite or infinite"; (c) from Lemma 1 and from Proposition 4's "The bound". The
  projection chain for (settled) was removed: with κ = κ_π it is the chain for κ_g at g = π.
- **Proposition 2's** "Locally" and **Proposition 3's** proof cite Lemma 1(a) and (slices). **Proposition 4's**
  statement keeps a one-line pointer to (forwardrho); its proof keeps Case (i) and Case (ii), citing Lemma 1(b).
- One sentence after Proposition 4 relates the two splits (X-U1).
- Equation numbers from (7) to (26) changed: (slices) is new and (forwardrho) moved. Lemma 1, Propositions 1 to 4
  and every label keep their names. The application's log and code cite "Definition 2", "Lemma 1" and "Proposition
  4(i), (ii)", which still name the same things; the header of `DualStructure.lean` says "Lemma 1, last sentence"
  for what is now Lemma 1(b).
- Cost: the body is about ten lines longer than before this step; the page count is unchanged.
- Not put in: the hub's H3, H4, H8 and "ker I ⊆ ker J".

### Amended after the independent check (`notes/CENTRE_CHECK_2026-12-08.md`)
Of what is listed above as applied, the check undid or changed: 4.3-2 (reverted), 4.1-3 (reverted), X-S4 (reverted),
1.4-4 (another wording), 4.2-2 (the pair named through Example C's process, no new letters), 4.2-6 ("only once",
"needs"), 4.1-1 (now defined for a claim too), L-3 (the two records' rates kept apart). It found the neighbourhood
bound (forwardrho) false as printed, here and in the paper before today; the repair is in Lemma 1(a) and (c).
Limits now says the bound needs the admitted set "inside one neighbourhood of the kind in Lemma 1(a)", not "of
constant rank". Rewordings in the appendix made only to keep the page count, content unchanged: "started at time s
from the computed trajectory" (Example S's set-up); "not c, k or the equilibrium mean of z" (Example B); the
receipt of Example C's last sentence points to the folder `notes/leak_classes/`; J for the whole record and for a
statistic of the states in one display. The mechanical check against `7b5e41e` was read in full after the last
edit: the only citation, locator or number lost is the second citation of the constant rank theorem; "constant
rank" 15 → 12, "at the stated level of confidence" 3 → 2 and "stationary" 15 → 14 are the merged arguments, 4.3-3
and "invariant law".
Not edited, in another repository: the application's paper (`tvb-error-analysis`,
`notes/rebuild_pdf/tvb_reduction.tex`, l. 253) states "Over Θ_U(y), ‖Δg‖ ≤ 2κ_gU (eq. 11)" with no hypothesis on
the neighbourhood and no "to first order".

### Three items closed later the same day (user: "check the markov reduction and the credits and the header")
- **2.1-4.** Checked with derivatives, for a sampled record (`notes/check_exampleC_class.py`, registered first):
  order δ⁻² with the other parameters fixed, 1/δ in the scaling of §4.2. §2.1 names both. Results and limits:
  `doc/LOG.md`, last entry of 2026-12-08.
- **K-8.** "Binding function" credited at its definition, through a secondary source read twice; the 1993 paper is
  marked as not read.
- **K-10.** Raue's Definition 1 is under §2.3.2 by two reads of the publisher's page (not verbatim); the footnote
  now agrees with the sentence.

**Superseded, 2026-12-08 (late).** The user kept the centre. Section 4 was then reordered, so `notes/CENTRE_2026-12-08.patch` no longer reverses against `paper/core.tex`, and the text without the centre is no longer maintained; it is in git at commit `7b5e41e`.
