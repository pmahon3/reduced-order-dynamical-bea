reviewed: false

# Hostile check of the spine edit, 2026-12-06

Object: `git diff HEAD -- paper/core.tex paper/refs.bib` (HEAD = the last commit; working tree uncommitted).
Checker: an independent agent, not the author of the edit. Written as it went; a later entry may correct an earlier one
(corrections are marked). Hand mathematics by the checker is flagged ⟦HAND⟧; numerical checks are separate and say so.
Session notes (`READS_*.md`, `doc/LOG.md`, `notes/check_*.py`) were used to locate things only, never as evidence.

Vocabulary: TRUE (as worded) / TRUE-WITH-CHANGE / FALSE / NOT-VERIFIABLE. Each entry has one line beginning `Verdict`;
where an entry was corrected later, the earlier line is marked "Earlier verdict" and does not count.

Build state: `paper/core.log` (20:55) is as new as `paper/core.tex` (20:55); no undefined reference or citation in it.

## A. Cited sentences against their sources

Shelf versions confirmed from the PDFs' own first pages: Nolen–Pavliotis–Stuart arXiv:1009.2943v1 (32 pp.);
Pavliotis–Stuart arXiv:math/0603668v1 (35 pp.); Papavasiliou et al. arXiv:0806.3248v1 (36 pp.); Massonis
arXiv:2012.09826v2 (36 pp.); Wieland (16 pp. preprint); Raju–Machta–Sethna (6 pp. preprint); Spantini (31 pp.
preprint); Tuo–Wu ("Submitted to the Annals of Statistics", 24 pp.); Claeskens–Hjort 2003 (JASA, 18 pp.).

### A1. Opening: "put it in three parts: whether to fit the full parameter or a low-dimensional one, how to account for the mismatch between the two, and whether the low-dimensional one is enough for further predictions" [nolen2012 §1]
Locator read: §1, first paragraph (arXiv v1 p. 2). The three questions are there in this order ("Should we try to fit
the data with a high-dimensional parameter…"; "how should we account for the mismatch…"; "whether a low-dimensional
representation … is sufficient to make additional predictions").
Verdict: TRUE (the paraphrase of the three questions).

### A1b. Opening: "The theory of inverse problems asks it from the side of the reduced model."
The sentence the restructure hangs on. Locator read: §1, first paragraph and footnote 1 (p. 2); abstract.
(i) One set of lecture notes is not "the theory of inverse problems"; its own abstract says "These notes discuss".
(ii) "it" is the Opening's question
"What do such data determine about the full model?", and the source's three questions are about what to fit and
predict, said to "complicate the inverse problem"; the source never asks what the data determine about the full model.
What the source and the note share is the situation (a full parameter, a reduced one, data, a prediction), not the
question. The sentence says the question is theirs.
Verdict: TRUE-WITH-CHANGE. Replacement: "Inverse problems meet the same situation from the side of the reduced model.
\textcite[\S1]{nolen2012} ask three things of it: whether to fit …".

### A2. Opening: "The first they treat as a choice of regularisation."
Locator read: §1 idea (a) (p. 3, "This is a choice of regularization"), abstract, §3 (devoted to idea (a)), §4 first
paragraph.
Verdict: TRUE.

### A3. Opening: "The other two they answer in elliptic homogenisation, for a reduced model fitted to data from the full one (§2.5, §4.4)"
Locators read: §2 Theorem 3 and the summary after it (pp. 7–8); §4 opening, §4.1, §4.3 with Theorem 12 (pp. 14–18);
§5 to §5.3 (pp. 18–23).
- The prediction part is answered by Theorem 3 alone. It is a forward limit theorem (x^ε → x^0 in mean, uniformly on
  [0,T]) for one prediction, the contaminant path, in the periodic box, under their Assumption 2 and with the diffusivity
  scaled as η = εη₀. No model is fitted in it. The qualifier "for a reduced model fitted to data from the full one"
  does not describe it.
- The mismatch part is §4.3 (one scalar parameter of the homogenised model; periodic fine scale; a consistency theorem
  in the double limit N → ∞ then ε → 0) and §5 (one dimension; random fine scale; fluctuation limit (38) and a
  numerical comparison). There the qualifier is exact (§4.1 end: the data come from "a multiscale model whose
  homogenized limit" is the model fitted).
- "answer" overstates lecture-note worked examples (their own words: "illustrate three ideas"; §4 is "tied
  specifically to the running example").
Verdict: TRUE-WITH-CHANGE. Replacement: "The other two they work out in an example from elliptic homogenisation: the
prediction by a limit theorem for one prediction (\S\ref{sub:ex3}), the mismatch for a reduced model fitted to data
from the full one (\S\ref{sub:reducedfit})".

### A4. Opening: "In these the full model serves to generate the data."
Locators: Nolen §4.3 Assumption 11, §5.2 ("the data actually come from observations of p^ε"); Pavliotis–Stuart and
Papavasiliou et al. entries below (A5, A12, A13).
True of Nolen §§4–5 and of the two diffusion papers. Not true of Nolen as a whole: in §3 the full multiscale
parameter can be the one sought (Example 3, Tikhonov over H^s; §3.5, priors that "charge functions with a multiscale
character"; §4 opening, a "larger, even infinite dimensional set, in which oscillations are captured"). "In these" must therefore mean the answers to parts two and three only. As the paragraph
stands it can be read as "in these works".
Verdict: TRUE-WITH-CHANGE. Replacement: "In those answers the full model serves only to generate the data."

### A5. Opening: "\textcite{pavliotis2007,papavasiliou2009} treat the mismatch likewise for diffusions with two time scales"
Locators read: Pavliotis–Stuart arXiv v1, abstract, §1 (pp. 1–5), §4 Theorems 4.1–4.5 (pp. 16–19); Papavasiliou et al.
arXiv v1, abstract, §1 (pp. 1–4), §3 Assumptions 3.1–3.8 and Theorems 3.10–3.13 (pp. 10–17).
Both fit an averaged or homogenised equation to a path of the two-scale system. Pavliotis–Stuart §1: multiscale
diffusions are introduced "primarily as a device to generate multiscale data"; Papavasiliou et al. §1: the multiscale
system is "our 'data generating process'". That also supports A4 for these two.
Verdict: TRUE.

### A6. §2.1 dictionary: "u ↔ θ, 𝒢 ↔ φ∘Ψ, ℱ ↔ g, the homogenised parameter ↔ ρ(θ)" [nolen2012 §1]
Locator read: §1 second paragraph (p. 2): u ∈ X "the unknown parameters"; 𝒢 : X → R^N "observation operator"; ℱ : X → Z
"prediction operator", or ℱ : X × Ω → Z "in the random case"; §2 (10)–(13) for u₀ = log K₀.
- 𝒢 ↔ φ∘Ψ: fair (𝒢 is the noise-free map from parameter to data; the note's binding function is a fixed functional of
  the law of the statistic).
- ℱ ↔ g: fair with one gap. Their running prediction ℱ_η(u) = x(T) is a random variable (§1.2, p. 5); g is a
  deterministic functional. Only its limit x⁰(T) is deterministic.
- u ↔ θ: true of §1, where u is whichever parameter is sought. In their §§4–5, which are the sections this note leans
  on, the symbol for the fitted parameter is the reduced one: "a single scalar parameter u ∈ R" of the homogenised
  model (§4.1), and k₀ in §5. A reader who follows the dictionary into §4 will take their u for θ and be wrong.
- homogenised parameter ↔ ρ(θ): fair (K ↦ K₀ by the cell problem (10)–(12)).
Verdict: TRUE-WITH-CHANGE. Add after the display: "In their \S\S4--5 the fitted parameter, written $u$ and $k_0$ there,
is the homogenised one."

### A7. §2.1: "Their mismatch is θ against ρ(θ). The leak is what it does to the record: a model error with a law that depends on the parameter \parencite[\S5]{nolen2012}."
Locators read: §1 last paragraph (p. 3); §5 opening (p. 18); §5.1 (36)–(38) and the covariance after (38) (pp. 19–20);
§5.2 (40) (p. 21).
- "Their mismatch is θ against ρ(θ)": their words are "mismatch between the true parameters and the low-dimensional
  representation" (§1). Fair.
- In §5 the law of the error depends on k₀, the homogenised coefficient being fitted ("This covariance depends on
  k₀"; (40): C(k₀, ε)), and on σ² and ε, which are "given". Under the note's own dictionary that is ρ(θ), not θ. "The
  parameter", coming one line after u ↔ θ, reads as the full parameter. That is the wrong one.
- The error has a law in §5 only because the fine scale is random there (a stationary, ergodic, mixing field, in one
  dimension). In §4.3 (periodic fine scale) the term ℓ_j(p^ε − p⁰) is deterministic and has no law.
- The note's leak is of order ε in C¹ (Definition of the classes); the §5 error is of order ε^{1/2} in distribution.
  The identification is an analogy, and the sentence states it as an identity.
Verdict: TRUE-WITH-CHANGE. Replacement: "Their mismatch is $\theta$ against $\rho(\theta)$. What it does to the record
is the leak; for a random fine scale they treat it as a model error whose law depends on the homogenised
coefficient being fitted \parencite[\S5]{nolen2012}."

### A8. Footnote at Proposition 1: "In elliptic homogenisation its form for small ε is the remark that data from a fine-scale coefficient and from its homogenised one are hard to tell apart without regularisation \parencite[\S2, after Thm~3]{nolen2012}."
Locator read: §2, the paragraph after Theorem 3 (p. 8): data from K^ε and K₀ "may appear very similar"; "difficult to distinguish" without
"some form of regularization or prior assumptions".
K^ε and K₀ have the same homogenised coefficient, so they lie in one fibre; the locator is right.
Verdict: TRUE.

### A9. §2.5: "A prediction is a claim, ℱ(u) there and g(θ) here. The reduced coefficients are enough for it exactly when it lies in 𝒜_ρ, and by Proposition 2 the record fixes no other. In elliptic homogenisation the path of a contaminant is one in the limit \parencite[Thm~3]{nolen2012}."
Locator read: §1.2 (6), §2 (8), (17), Theorem 3 and the sentence after it (pp. 5, 7–8).
- Theorem 3: E sup_{0≤t≤T} ‖x^ε(t) − x⁰(t)‖ → 0, with x⁰ fixed by K₀ alone. So the path is a function of the
  homogenised coefficient in the limit. Conditions in the source that the sentence drops: periodic box D = (LT)^d,
  their Assumption 2 (proved by them only in one dimension), smooth f and K, and molecular diffusivity scaled as
  η = εη₀. "In the limit" covers ε → 0 but not the scaling of η: with η fixed the path stays random and Theorem 3
  does not apply.
- "by Proposition 2 the record fixes no other" holds at ε = 0 only (Proposition 2 is stated there; with a leak §4 says
  the record can fix others). The sentence does not say so and the next sentence is about small ε > 0.
- "there" has no antecedent in §2.5; see D4.
Verdict: TRUE-WITH-CHANGE. Replacement: "A prediction is a claim, $\mathcal{F}(u)$ in \textcite{nolen2012} and
$g(\theta)$ here. The reduced coefficients are enough for it exactly when it lies in $\mathcal{A}_\rho$, and at
$\epsilon=0$, by Proposition~\ref{prop:target}, the record fixes no other. In elliptic homogenisation the path of a
contaminant, with its diffusivity of order $\epsilon$, is one in the limit \parencite[Thm~3]{nolen2012}."

### A10. §4.4 lead: "\textcite[\S\S4.3, 5]{nolen2012} and \textcite{pavliotis2007,papavasiliou2009} fit the reduced one to a record of the full."
Locators as in A3, A5.
Verdict: TRUE.

### A11. §4.4: "In elliptic homogenisation that is the condition (34) of \textcite[Thm~12]{nolen2012}, the limit form of \eqref{eq:flowobs} with no rate and no derivative: observations bounded on L² meet it, and observations bounded only on H¹ need not."
Locators read: Theorem 12 with (34), its proof, and the paragraph after the proof (pp. 17–18); Corollary 1 and
Theorem 1 (pp. 6–7).
- (34) is lim_{ε→0} limsup_{N→∞} (1/N) Σ_j |ℓ_j(p^ε − p⁰)|² = 0: the observations of the full and of the homogenised
  solution agree in the limit, with no rate and no derivative in the parameter. "Limit form of (flowobs)" is a fair
  gloss. (34) is a hypothesis of Theorem 12, sufficient together with liminf (1/N)Σ ℓ_j(p⋆)² ≥ L > 0; the theorem is
  for one scalar parameter and the double limit N → ∞ then ε → 0. The heading "When the fit recovers…" reads as
  necessary and sufficient; the source gives sufficient, and for the failure only "may not".
- "observations bounded on L² meet it": the source asks for functionals "uniformly bounded in j". The word
  "uniformly" is needed (a family with norms growing in j can fail (34)).
- "bounded only on H¹ need not": matches ("bounded as functionals on H¹(D) yet unbounded on L²(D) … (34) may not
  hold").
Verdict: TRUE-WITH-CHANGE. Replacement for the last clause: "observations uniformly bounded on $L^{2}$ meet it, and
observations bounded on $H^{1}$ but not on $L^{2}$ need not." Optional: "In elliptic homogenisation a sufficient
condition is (34) of …".

### A12. §4.4: "For a diffusion with two time scales it is a record subsampled at a suitable rate \parencite{pavliotis2007}"
Locator read: Pavliotis–Stuart Theorems 4.1–4.3, Remark 4.4 (pp. 16–17).
Proved there for the first-order Langevin equation in a two-scale potential (a homogenisation problem), in one
dimension for the subsampling theorems, with δ = ε^α, α ∈ (0,1); without subsampling the estimators converge to the
unhomogenised α, σ (Theorem 4.1). The sentence states it for "a diffusion with two time scales" at large. The wider
class (fast/slow systems that homogenise) is Papavasiliou et al. Theorems 4.1 and 4.5 (pp. 19–22; read for this
check: drift parameters, δ = ε^α with α ∈ (0,1), N = [ε^{−γ}] with γ > α), which the sentence does not cite for this.
Verdict: TRUE-WITH-CHANGE. Replacement: "For a diffusion that homogenises it is a record subsampled at a rate
between the two time scales \parencite{pavliotis2007,papavasiliou2009}".

### A13. §4.4: "for the drift of an averaged equation no subsampling is needed \parencite{papavasiliou2009}"
Locator read: abstract; Theorem 1.1 (informal); §3.1 Theorems 3.10–3.12 with Assumptions 2.1, 3.1, 3.5, 3.7, 3.8
(pp. 10–16). (The bibliography note says only the abstract and introduction were read; the theorems were read for
this check.)
Theorem 3.10: for the averaging problem the limit of the log-likelihood per unit time under multiscale data equals
that under data from the averaged equation; Theorem 3.12: the MLE converges to θ₀ for every ε > 0, continuous-time
data. The diffusion coefficient K of the averaged equation is taken as known in the likelihood.
Verdict: TRUE. (Condition worth a word: the averaged diffusion coefficient is given, not fitted.)

### A14. §4.4: "\textcite[(38), \S5.2]{nolen2012} keep the reduced model and give the leak its law, of order √ε with a covariance that depends on the reduced coefficient, which sharpens the fit."
Locators read: §5 opening, §5.1 (35)–(38) and the covariance after (38), §5.2 (40), §5.3 (pp. 18–23).
- (38): (p^ε − p⁰)/ε^{1/2} converges in distribution to a centred Gaussian whose covariance "depends on k₀". Correct
  locator, correct order, correct dependence.
- Scope the sentence omits: one dimension, d = 1; the coefficient a stationary, ergodic, mixing random field with
  integrable correlation; σ² and ε given, not estimated. The preceding sentences are about the periodic case of §4.3,
  where the error is of order ε, so "of order √ε" unscoped reads as a property of elliptic homogenisation. It is a
  property of the random one-dimensional case.
- "which sharpens the fit": the source's support is one numerical experiment (§5.3: pointwise variance of the
  estimate smaller, "consistent with the expectation"), and an argument from linear models. No theorem.
Verdict: TRUE-WITH-CHANGE. Replacement: "For a random fine scale in one dimension \textcite[(38), \S5.2]{nolen2012}
keep the reduced model and give the leak its law, of order $\sqrt{\epsilon}$ with a covariance that depends on the
reduced coefficient; in their numerical example this lowers the variance of the fit (\S5.3)."

### A15. Limits: "the question of \textcite{nolen2012} is posed for functions"
Locator read: §1 (p. 2): "The unknown parameters may be functions, in general"; u "typically … a function". Their §4 is
"devoted entirely to … a single scalar parameter".
Verdict: TRUE. (Their worked answers to the mismatch are for a scalar and for three Fourier coefficients.)

### A16. Limits: "the choice of the space in which the parameter is sought is itself a regularisation \parencite[\S3]{nolen2012}"
Locators read: §1 idea (a) (p. 3); §3.2 Example 2 (p. 10); §3.5 (p. 13, restricting to a finite-dimensional set "is
hence a regularization"); §4.1 ("no further regularization is needed because u is already finite dimensional").
Verdict: TRUE. Note the consequence for the sentence before it: by this source's lights the note's finite-dimensional
Θ is itself a regularisation, so "No prior or penalty is placed on Θ" is true and "no regularisation" would not be.

### A17. Footnote at (fisher): "\textcite[(9)]{raju2018} give the rate at which the information along a discarded direction is lost under coarse-graining, exactly for diffusion near its Gaussian fixed point."
Locator read: arXiv v2, pp. 2–3, (5)–(9) and the two paragraphs after (9).
(9) is g̃^{(n)}_{μν} = n^{1−μ} g^{(0)}_{μν}, for a hopping model of diffusion with the kernel expanded in Hermite
polynomials, the metric (6) evaluated "near θ_μ = 0 for μ > 2". The equation number is right. Three points:
- "near its Gaussian fixed point" is the source's own phrase and stands. "Exactly": their word for this example is
  "analytically calculated", and (9) comes from the linearised form (their (4)). "In closed form" is the safer word;
  not a fault.
- (9) covers every μ: the mean (μ = 1) is kept, the variance (μ = 2, marginal) loses as 1/n, the irrelevant μ ≥ 3 as
  n^{1−μ}. "A discarded direction" should be "an irrelevant direction".
- The factor n^{1−μ} includes the loss of data points on coarse-graining (their term −L∂_L); it is the loss of total
  information, not of information per observation.
Verdict: TRUE-WITH-CHANGE (one word). Replacement: "\textcite[(9)]{raju2018} give the rate at which the information
along an irrelevant direction is lost under coarse-graining, in closed form for diffusion near its Gaussian fixed
point."

### A18. Opening: "for a reduction it is worked out along directions of parameter space, for renormalisable models \parencite{machta2013,raju2018} and for limiting approximations \parencite{transtrum2016}"
Locators read: Raju et al. abstract and pp. 1–2 ("distances along irrelevant directions contracting"); Machta et al.
and Transtrum et al. are carried over from the committed footnote at (fisher) and were not re-read for this check.
Earlier verdict, superseded by "A18, completed" below: TRUE for raju2018; the other two not yet read.

### A19. Footnote after Proposition 2: "A constant-rank theorem of the same kind gives the identifiable chart itself for the output of a differential equation: \textcite[Thm~1, p.~24]{massonis2020}, who take it from Gunn, Chappell and Cunningham (1997)."
Locator read: arXiv v2 p. 24, "Theorem 1 (Existence of reparameterization (48))"; reference 48 on p. 35: R. N. Gunn,
M. J. Chappell and V. J. Cunningham, IFAC Proceedings Volumes 30(2), 247–252, 1997.
The theorem: where the Jacobian of the Taylor coefficients of the output has constant rank q < p near θ₀, the output
may be locally reparameterised by q of the coefficients, and the result "is locally identifiable". Page, number,
attribution and year all check. "Chart" should carry "local". Gunn et al. is named in prose with no entry in
refs.bib and was not read (cited as quoted, like Pham-Dinh-Tuan in §4.2); say so.
Earlier verdict, superseded by "A19, corrected" below: TRUE, with "locally identifiable chart" and "(1997, as cited there)" suggested.

### A20. Same footnote: "A reparametrisation can cost the parameters their mechanistic meaning \parencite[p.~3]{massonis2020}, and one that keeps it is called a challenging task by \textcite[p.~7]{wieland2021}"
Locators read: Massonis arXiv v2 p. 3 item 2 ("the transformed variables may lose their mechanistic meaning");
Wieland arXiv v2 p. 7, first paragraph ("biologically meaningful re-parameterisation … remains a challenging task",
citing Massonis et al.).
Both pages are the preprints' own, as the bibliography notes say. Wieland's phrase is "biologically meaningful",
which the note renders as keeping the mechanistic meaning; close enough, and they cite Massonis for it.
Verdict: TRUE.

### A21. §2.5 first bullet: "for the noise-free output of a rational differential equation, with no reduction given, the Lie symmetries that leave the output unchanged give the fibres and an identifiable chart \parencite{massonis2020}"
Locators read: arXiv v2 pp. 6–7 (method), 21 (Discussion: "nonlinear ODE models with rational expressions"), 22–29
(Methods: deterministic ODEs; Theorem 2; a symmetry is admitted when "the observed data is unchanged").
- "noise-free", "rational", "leave the output unchanged": all in the source.
- "give the fibres": the symmetries are found within polynomial ansätze for the infinitesimals, one family at a time,
  and act on states and unknown inputs as well as parameters (e.g. w* = w + x₁x₂(θ₂ − 1)). What is obtained is a set
  of one-parameter groups whose orbits lie in the fibres of the output map on the augmented space; the procedure
  repeats until a rank test passes. So: orbits inside the fibres, enough of them to reach a locally identifiable and
  observable reparameterisation. "The fibres" of the parameter space alone is more than the source gives.
- Placement: the bullet sits under "The computation needs Dρ:" and says "with no reduction given". There is then no
  ρ. See D5.
Verdict: TRUE-WITH-CHANGE. Replacement: "for the noise-free output of a rational differential equation, where no
reduction is given and the fibres are those of the output map, the Lie symmetries that leave the output unchanged
give directions along the fibres and a locally identifiable reparametrisation \parencite{massonis2020};"

### A22. §4.4: "So for g ∈ 𝒜_ρ the two fits stand as the criterion's narrow and wide models: the reduced fit with τ₀² and that bias, the full fit with τ₀² + ωᵀQω and none \parencite[(3.1)]{claeskens2003}."
Locators read: Claeskens–Hjort 2003 §2.1 (2.1)–(2.4), p. 901–902; §3 (3.1), p. 902; §8 p. 914.
(3.1): r(S) = τ₀² + ωᵗ(I − K^{1/2}H_S K^{−1/2}) δδᵗ (I − K^{−1/2}H_S K^{1/2}) ω + ωᵗK^{1/2}H_S K^{1/2}ω, the mean squared
error of the limit of √n(μ̂_S − μ_true), with H_∅ = 0 and H_full = I. So
  narrow: r(∅) = τ₀² + (ωᵗδ)²;   wide: r(full) = τ₀² + ωᵗKω.
⟦HAND⟧ Matching to the note's blocks: J₀₀ = A, J₁₀ = εC, J₁₁ = ε²L give K = (J₁₁ − J₁₀J₀₀⁻¹J₀₁)⁻¹ = ε⁻²L_⊥⁻¹ = Q;
ω = J₁₀J₀₀⁻¹ ∂μ/∂θ − ∂μ/∂γ = εCA⁻¹D_𝒞gᵀ − D_ker gᵀ = −wᵀ; τ₀² = D_𝒞g A⁻¹ D_𝒞gᵀ. All three agree with (fic). Sign of the
bias, by a direct least-squares computation of my own: the narrow fit returns ĝ − g_true = ωᵀ(k − k₀) to first
order, with k the true kernel coordinate and k₀ the slice. Agrees with the display.
Numerical check of my own (linear least squares, p = q = 2, nine observations per unit of record, ε = 0.2, 200 000
simulated fits of each kind at T = 50; reduced model = the slice k = k₀; g ∈ 𝒜_ρ): reduced fit, bias 0.0459 against
ωᵀ(k − k₀) = 0.0458 and T × variance 0.1677 against τ₀² = 0.1671; full fit, bias 0.0001 and T × variance 0.2063 against
τ₀² + ωᵀQω = 0.2060. So the blocks, the sign and the two risks match in the linear case, where the criterion's formula
is exact.
What the sentence leaves out:
- Condition. The match holds when the reduced model is the slice k = k₀ of the full one. The sentence before says the
  reduced model "need not be" that slice, and this sentence then begins "So". The inference runs the wrong way.
- Scaling, a small point. In (3.1) the bias term is ωᵗδ with δ = √n(γ_true − γ₀) from (2.1). "τ₀² and that bias"
  sets a variance per unit of 1/T beside the unscaled displacement ωᵀ(k − k₀). Each number is right; a reader
  checking against (3.1) has to rescale.
Verdict: TRUE-WITH-CHANGE. Replacement: "Where the reduced model is that slice, for $g\in\mathcal{A}_\rho$ the two
fits are the criterion's narrow and wide models: the reduced fit has limiting risk $\tau_0^{2}+(\omega^{\top}\delta)^{2}$
with $\delta=\sqrt{T}\,(k-k_0)$, the full fit $\tau_0^{2}+\omega^{\top}Q\,\omega$ \parencite[(3.1)]{claeskens2003}."

### A22b. §4.4: "For g ∉ 𝒜_ρ the reduced fit returns no value." (and the Conclusion: "For g ∉ 𝒜_ρ only the full model returns a value")
No source is cited, but the sentence follows one that identifies the reduced fit with the criterion's narrow model.
In Claeskens–Hjort §2.1 the narrow model's estimator of any focus is μ̂_∅ = μ(θ̂_∅, γ₀): it returns a value, with bias
ωᵗδ. With D_ker g ≠ 0 that bias is −w(k − k₀), of order one in k − k₀ and not of order ε. So under the identification
made one sentence earlier the reduced fit would return a value for g ∉ 𝒜_ρ, a badly biased one. But the note makes
that identification "for g ∈ 𝒜_ρ" only, and defines the reduced model on 𝒞 (§2.1), where a g that depends on k has
no value. On that reading the sentence is true as worded. Checked numerically in the slice reading (see A22,
numerical check): bias −1.418 against the predicted ωᵀ(k − k₀) = −1.418, not small in ε.
Verdict: TRUE. Optional, to close the gap for a reader who knows the criterion: "For $g\notin\mathcal{A}_\rho$ the
reduced model has no value to return; fixing $k=k_0$ to give it one costs a bias $-w\,(k-k_0)$, not small in
$\epsilon$."

### A23. Footnote at the condition number of a claim: "Inference aimed at a quantity of interest, with the full parameter fitted, is goal-oriented inference: for a linear Gaussian inverse problem, \textcite[\S1, Thm~2.3]{spantini2017}."
Locators read: arXiv v2 abstract; §1 (pp. 1–3), (1.1)–(1.4); §2.2 Lemma 2.2, Theorem 2.3 and the paragraph after it
(pp. 7–8).
- "Inference aimed at a quantity of interest … is goal-oriented inference": §1, "we wish to characterize only Z and not
  the parameters X". True.
- "with the full parameter fitted": the model is posed on the full parameter X (Y = GX + E), and the posterior of the
  quantity is the image of the full posterior (1.4). So the clause is true of the model. It is not true of the
  computation, which is what the cited theorem is about: the approximations "avoid the explicit computation of the
  full posterior distribution of the parameters" (abstract); the optimal update "never requires the full posterior
  covariance of the parameters" (after Theorem 2.3). "Fitted" can be read either way; a reader who takes it as
  "computed" gets the paper backwards.
- Missing condition: a Gaussian prior with Γ_pr ≻ 0 on the full parameter. The directions kept are those "informed by
  the data relative to the prior". This note places no prior (Limits).
- Theorem 2.3 is the optimal low-rank approximation of the posterior covariance of the quantity; it is not a
  conditioning result. The footnote does not claim it is, but its place at the definition of κ_g invites that reading.
Verdict: TRUE-WITH-CHANGE. Replacement: "Inference aimed at a quantity of interest in a model posed on the full
parameter is goal-oriented inference: for a linear Gaussian inverse problem with a Gaussian prior,
\textcite[\S1, Thm~2.3]{spantini2017}, who approximate the posterior of the quantity without computing that of the
parameter."

### A24. §4.4: "or the target becomes the parameter of the model nearest the system in L² \parencite[(2.2)]{tuo2015}"
Locator read: arXiv:1507.07280v1 §2, (2.1)–(2.2) (pp. 3–4): θ* := argmin_θ ‖ζ(·) − y^s(·, θ)‖_{L²(Ω)}, ζ the true
process.
Verdict: TRUE. (The definition is credited there to Tuo and Wu (2014); (2.2) extends it to noisy physical data. For
the journal version's numbering see E.)

### A25. Footnote in §4.2: "For that pair the record of the slow coordinate is a Gaussian CARMA(2,1) process, and both cases are computations inside closed forms: the information of the sampled process \parencite[(2.4), (4.23)--(4.25)]{brockwell2019} and, for a continuous record, its limit \parencite[(4.33), (4.37)]{brockwell2019}, which is the information of Pham-Dinh-Tuan (1977) as quoted there"
The source was not on the shelf. Read for this check from the second author's page (author copy, 24 pp., created
6 November 2018): `https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.050/people/lindner/Brockwell-Lindner-CARMA-embedding.pdf`.
Not shelved (outside what this check was allowed to write).
- (2.4): the innovation variance σ² of the sampled ARMA sequence. (4.23): the information matrix I(ψ) for the zeros of
  the sampled sequence. (4.24): the Jacobian to the CARMA zeros. (4.25): √n(θ̂ − θ₀) ⇒ N(0, J I(ψ₀)⁻¹ Jᵀ). (4.33):
  ΔI(ψ) → M as Δ → 0. (4.37): Pham-Dinh-Tuan's √T(θ̂ − θ) ⇒ N(0, R⁻¹) for a continuous Gaussian record, with R = M_{p+q}
  for distinct poles. All six numbers are as cited, in this preprint. Journal numbering not checked (the bibliography
  note says so).
- ⟦HAND⟧ "Gaussian CARMA(2,1)": for dx = (−ax + bz)dt + √(2D_x)dW₁, dz = −γ(z − cx)dt + √(2γD_z)dW₂ the spectrum of x is
  [2D_x(ω² + γ²) + 2b²γD_z] / |(iω + a)(iω + γ) − bγc|²: numerator of degree one in iω, denominator of degree two. So
  CARMA(2,1) whenever D_x > 0. Checked by hand only.
- (4.23) is the information for the autoregressive and moving-average zeros; the driving variance enters through
  (2.4) and is not a coordinate of I(ψ). "The information of the sampled process" is slightly more than (4.23) gives;
  the note's own L and L_⊥ with the slow noise level free or known need that distinction.
- "both cases are computations inside closed forms" is a claim about the note's own derivation, not about the source.
  Not checked here.
Verdict: TRUE (the six locators and the CARMA(2,1) statement).

### A25b. Same footnote: "both cases are computations inside closed forms"
A claim about the note's own derivation from those formulas. The formulas exist as cited; that the two orders of
§4.2 were obtained from them was not re-derived here.
Verdict: NOT-VERIFIABLE.

### A19, corrected after the bibliography check (E4)
A comment has been published on the theorem this footnote cites: A. Rahimabadi and H. Benali, "Comment on 'AutoRepar…':
Existence of an Identifiable Reparameterization", Int. J. Robust Nonlinear Control 35(17), 7463–7465, 2025,
doi:10.1002/rnc.8074. Its abstract (Crossref record; the body was not read): the theorem, "also presented in Gunn et
al. (1997) as Theorem 1", has conditions that "are indeed incomplete", shown by "a counter-example", and a modified
version is proposed. The comment calls it Theorem 2 of the journal version; that this is the arXiv version's Theorem 1
is my inference from the title of the theorem and the attribution to Gunn et al., not something read. So the
attribution in the footnote stands and is independently confirmed, but the footnote presents as a theorem a statement
whose published conditions are reported insufficient. Proposition 2 of the note is not touched: its local form
rests on the constant rank theorem as stated by Lee, cited in its proof.
Verdict (replaces the one above): TRUE-WITH-CHANGE. Replacement: "A constant-rank statement of the same kind is used
to give a locally identifiable chart for the output of a differential equation: \textcite[Thm~1, p.~24]{massonis2020},
who take it from Gunn, Chappell and Cunningham (1997). A published comment reports its conditions incomplete
\CHECKin{Rahimabadi and Benali (2025), Int. J. Robust Nonlinear Control 35, 7463--7465: abstract only}."

## B. The calibration sentence with the mark

Sentence: "Calibration of a computer model fits the imperfect model likewise: the mismatch is a discrepancy term with a
prior \parencite{kennedy2001}, or the target becomes the parameter of the model nearest the system in $L^{2}$
\parencite[(2.2)]{tuo2015}. A parameter defined on the system and not on the model is then learned only through the
prior on the discrepancy \parencite{brynjarsdottir2014}.\CHECK{…}"

What could be obtained (default client, no logins):
- Kennedy and O'Hagan 2001, main text: NOT obtained. Publisher page (academic.oup.com/jrsssb/article/63/3/425/7083367)
  is paywalled; abstract and metadata read there. The second author's site lists the paper with an abstract only.
  A third-party copy sits on an Ohio State journal-club page (`asc.ohio-state.edu/statistics/comp_exp/jour.club/kennedy01.pdf`);
  it is neither open access nor an author copy, so it was not opened.
- Kennedy and O'Hagan, "Supplementary details on Bayesian calibration of computer models" (13 pp.): obtained from the
  second author's site (`tonyohagan.co.uk/academic/ps/calsup.ps`, an author copy), converted with Ghostscript, shelved
  as `notes/literature/kennedy2001/kennedy2001_supplement.pdf`. It is the supplement, not the paper; hence the file
  name. It assumes the paper's notation and does not restate the model equation.
- Brynjarsdóttir and O'Hagan 2014: NOT obtained. IOP page paywalled; abstract read there. No preprint on either
  author's site (the first author's page links only to IOP). Nothing shelved.

### B1. First half: "the mismatch is a discrepancy term with a prior \parencite{kennedy2001}"
Evidence read: (i) the paper's abstract on the publisher's page (the method corrects for "any inadequacy of the
model", revealed by a discrepancy between data and predictions even at the best-fitting parameter values; the last
clause is paraphrased, the page was read through a fetch tool); (ii) the
authors' supplement, §2 (prior p(θ, β, φ) ∝ p(θ)p(φ); the variance V₂ of the second process) and §7 ("both the code
and the model inadequacy are modelled as Gaussian processes"); (iii) the second author's slides on the shelf, slide 15
(Kennedy and O'Hagan "introduced discrepancy δ(.)", modelled "as a zero-mean Gaussian process"); (iv) Tuo–Wu p. 2
(their method "models the discrepancy … as a Gaussian process").
Their own term is "model inadequacy function"; "discrepancy" is the later name, used by the second author himself.
Verdict: TRUE. The paper's main text, with the model equation (commonly quoted as z = ρη(x, θ) + δ(x) + e; not seen
by this check), is still unread; the sentence cites no locator and needs none. The mark can come off for this half if it is reworded to what was read, or stay in
the shorter form "Kennedy and O'Hagan (2001): abstract and the authors' supplement; main text not read". By the
project's own rule (a mark flags "a source not yet read at the level cited") I would keep that shorter mark.

### B2. Second half: "A parameter defined on the system and not on the model is then learned only through the prior on the discrepancy \parencite{brynjarsdottir2014}."
Evidence read: the abstract on the publisher's page (the discrepancy is "confounded with calibration parameters";
true values are uncovered "only with realistic priors on the model discrepancy"); the second author's slides on the
shelf, slides 21–24.
- "then": the sentence before ends with the Tuo–Wu clause, so "then" reads as "under the L² target". The result
  belongs to the Kennedy–O'Hagan formulation. Under Tuo–Wu's definition the target is identifiable by construction
  and the question does not arise.
- "only through the prior on the discrepancy": the abstract says the true values are recovered only with a
  realistic prior on the discrepancy. That is a necessary condition on the prior, not a statement that the data
  teach nothing. The slides add the prior on the parameter itself ("Prior information about θ and/or δ(x)";
  "the prior distributions for θ and δ(x) count"). "Only through" is stronger than both.
- "A parameter defined on the system and not on the model": their term is a physical parameter, with a meaning in
  the real system (slides 6, 9). Fair.
Verdict: TRUE-WITH-CHANGE. Replacement: "In the first formulation a parameter defined on the system and not on the
model is confounded with the discrepancy, and is recovered only with a realistic prior on it
\parencite{brynjarsdottir2014}." The mark stays for this half: the body of the paper was not read by anyone.

### A18, completed
Machta et al. 2013 (shelf, arXiv:1303.6738v1) abstract: a "hierarchy of parameter importance quantified by the
eigenvalues of the Fisher Information Matrix", for a hopping model of diffusion and an Ising model. Transtrum and Qiu
2016 (shelf, arXiv:1509.06278v2) abstract: reduced models from limits of the mechanistic one, kept "expressed in terms
of the microscopic parameters". Both read at abstract depth only for this sentence.
Verdict (replaces the one above): TRUE.

## C. The mathematics that changed

### C1. Proposition 4, Case (ii): the factorisation
⟦HAND⟧ With E = [[I, 0], [εCA⁻¹, I]] and A symmetric:
  E·diag(A, ε²L_⊥) = [[A, 0], [εC, ε²L_⊥]];  times Eᵀ = [[I, εA⁻¹Cᵀ], [0, I]] gives [[A, εCᵀ], [εC, ε²(CA⁻¹Cᵀ + L_⊥)]]
  = [[A, εCᵀ], [εC, ε²L]] = JᵀJ of (blocksJ), since L_⊥ = L − CA⁻¹Cᵀ.
  E⁻ᵀ = [[I, −εA⁻¹Cᵀ], [0, I]], so Dg·E⁻ᵀ = (D_𝒞g, D_ker g − εD_𝒞g A⁻¹Cᵀ) = (D_𝒞g, w).
  With u = Eᵀv: Dg·v = (D_𝒞g, w)·u and ‖Jv‖² = u₁ᵀAu₁ + ε²u₂ᵀL_⊥u₂; E is invertible, so the two suprema agree.
  The Cauchy–Schwarz step with M = diag(A, ε²L_⊥) and the row (D_𝒞g, w) gives D_𝒞g A⁻¹D_𝒞gᵀ + ε⁻²w L_⊥⁻¹wᵀ, which is
  (split). With D_ker g = 0, w = −εD_𝒞g A⁻¹Cᵀ and the sum is D_𝒞g (A⁻¹ + A⁻¹CᵀL_⊥⁻¹CA⁻¹) D_𝒞gᵀ = D_𝒞g (A − CᵀL⁻¹C)⁻¹ D_𝒞gᵀ
  by the Woodbury identity. Equality with (i) iff D_𝒞g A⁻¹Cᵀ = 0, as L_⊥⁻¹ is positive definite.
Numerical check of my own (numpy; 200 random Gram matrices JᵀJ with p, q ∈ {1,…,4}, ε ∈ [10⁻³, 1]; the supremum computed
by a separate route, Cholesky whitening, not by the formula): worst relative residual 4.5 × 10⁻¹⁵ over the
factorisation, Dg E⁻ᵀ = (D_𝒞g, w), (split) against Dg (JᵀJ)⁻¹Dgᵀ, (split) against the whitened supremum, and the
D_ker g = 0 form. Limits with blocks fixed: ε κ_g → (D_ker g L_⊥⁻¹ D_ker gᵀ)^{1/2} (1.19694, 1.19922, 1.19955, 1.19959
against 1.19959 at ε = 10⁻¹ … 10⁻⁴); with L = L_f/ε, √ε κ_g → (D_ker g L_f⁻¹ D_ker gᵀ)^{1/2} (1.19329 … 1.18334 against
1.18333). Script kept outside the project (scratch), not added to `notes/`.
Verdict: TRUE.
One wording gap: the first step is stated "Where M = JᵀJ is invertible … with equality at v ∝ M⁻¹Dgᵀ". The new text
applies it "with diag(A, ε²L_⊥) for M"; the row vector changes too. Say "with diag(A, ε²L_⊥) for M and (D_𝒞g, w)
for Dg".

### C2. Limits item 2 (singular L_⊥), as shortened
⟦HAND⟧ The factorisation needs only A invertible, and L_⊥ is positive semidefinite as a Schur complement of the
Gram matrix. So the supremum |D_𝒞g u₁ + w u₂| over u₁ᵀAu₁ + ε²u₂ᵀL_⊥u₂ ≤ 1 stands for singular L_⊥. Along u₂ = tn,
n ∈ ker L_⊥, the constraint does not bind and the value is t|wn|: unbounded unless wn = 0. If w vanishes on ker L_⊥
it lies in the range of L_⊥ and Cauchy–Schwarz there gives (split) with the pseudo-inverse. The two-row case table
follows from wn = D_ker g n − εD_𝒞g A⁻¹Cᵀn.
Numerical check of my own (p = 2, q = 3, L_⊥ of rank 2, ε = 0.05): generic g has |wn| = 0.958 and Dg ≠ 0 on ker JᵀJ
(κ_g infinite); after projecting w off ker L_⊥, (split) with the pseudo-inverse = 1938.17528863, Dg (JᵀJ)⁺Dgᵀ =
1938.17528863, supremum on the complement of the kernel = 1938.17528863.
Verdict: TRUE.
One wording gap: the item now leans on "the supremum in the proof of Proposition 4(ii)", and 4(ii) is stated under
"L_⊥ positive definite". A reader can object that the proof's display was derived under that hypothesis. It was not
(only the last step uses it). Add: "(the factorisation there needs only A positive definite)".

### C3. (reach) "follows from the factorisation in the proof of Proposition 4"
⟦HAND⟧ Two models of Θ_U(y) have ‖JΔθ‖ ≤ 2U to first order; with u = EᵀΔθ, u₂ = Δk, and
ΔθᵀJᵀJΔθ = u₁ᵀAu₁ + ε²ΔkᵀL_⊥Δk ≥ ε²ΔkᵀL_⊥Δk. So ε‖L_⊥^{1/2}Δk‖ ≤ 2U. Checked in the same script (inequality holds in all
200 cases).
Verdict: TRUE. The cross-reference now points to the right place.

### C4. §1.3 as it stands
- Self-contained: yes. It defines the model, the curve, the residual, says the residual is a change of the equation,
  names shadowing, and points to Appendix A.1 for the structured case and the carried residual.
- The noisy residual shift: R_{θ'}(t) = X(t) − X(0) − ∫₀ᵗF_{θ'}(X_s)ds = R_θ(t) − ∫₀ᵗ(F_{θ'}(X_s) − F_θ(X_s))ds, straight from
  the definition two lines above. It no longer needs (residualshift). ⟦HAND⟧
- Reading of the last sentence: "Where a change Δθ of the parameters makes that change of the equation it is a
  structured backward error, and the residual is carried forward to the forward error" makes the carrying
  conditional on the structured case. (carried) holds for any continuously differentiable curve.
Verdict: TRUE-WITH-CHANGE (wording only). Replacement: "Where a change $\Delta\theta$ of the parameters makes that
change of the equation it is a structured backward error. In either case the residual is carried forward to the
forward error (Appendix~\ref{app:exS})."

### C5. Used before defined: x_θ and (sensitivity) in §2.3
§2.3 (the paragraph before (fisher)) still reads "without noise it moves it by ∂_θx_θ v of \eqref{eq:sensitivity}".
After the move x_θ, the model's solution, is defined only in Appendix A.1, and the reference prints as "(32)" between
equations (11) and (12), on p. 6 for an equation on p. 18. No other symbol of the moved block (Φ_θ, structured,
(carried), (residualshift)) is used in the body before the appendix; `core.log` has no undefined reference; no
reference to the removed labels eq:datametric, eq:jointmetric survives; no "I_0", "Limits, item", or "the theorem"
is left.
Verdict: FALSE (the claim checked: "after the move nothing is used before it is defined"; x_θ is). Replacement: "without noise it moves
it by $\partial_\theta x_\theta\,v$, with $x_\theta$ the model's solution (Appendix~\ref{app:exS}, \eqref{eq:sensitivity}),
which by \eqref{eq:kernel} the reduced observables do not see, up to the leak."

### C6. The appendix move: same mathematics?
Mechanical word-diff of the old text (HEAD lines 87–115, 227–231, 144, 694–707) against the new A.1 (lines 671–718).
Every display is identical. The differences, all of them:
1. "It is structured" → "The residual r_θ of §1.3 is structured" (bridge).
2. "So x̂ solves … shadowing." stays in §1.3 and is not repeated.
3. "(Appendix A.1)" → "(Example S below)".
4. The sentence on the polygon ("checked numerically …, not derived") is gone from after (carried) and its content is
   folded into Example S's last sentence ("and, checked numerically and not derived, for the polygon").
5. "by (carried) and (sensitivity)," → "in the notation of §1.4," before the display Δφ(θ) = −∫Φ r ds, J = Dφ ∂_θx_θ.
   The justification is now by position only. Sign checked: Δφ(θ) = x_θ − x̂ = −∫Φ r ds, consistent with (carried).
6. The same-noise sentence gains "With noise, dX = F_θ(X)dt + σdW as in §1.3:".
7. Example S loses its first sentence "Take for the record the output of a numerical scheme." and its own subsection
   heading; it now starts "Example S. The oscillator …". The brief says one repeat was removed; this is a second
   removal. §1.3's first sentence carries the same content, so nothing is lost.
Hypotheses the moved text needs from §1.3 (F_θ Lipschitz; x̂ differentiable) are reached through "of §1.3".
Verdict: TRUE (same mathematics; cross-references to app:exS at §1.3, at the two places in §1.4 and inside A.1 all
land on A.1).

### C7. §3: the one-sentence joint information
New: "With the records of the K conditions independent and each I_{𝒞,k} nonsingular at ρ_k(θ), the information of the
joint experiment at ε = 0, Σ_k Dρ_kᵀ I_{𝒞,k} Dρ_k, has the null space ⋂_k ker Dρ_k."
⟦HAND⟧ vᵀ(Σ_k Dρ_kᵀ I_{𝒞,k} Dρ_k)v = Σ_k (Dρ_k v)ᵀ I_{𝒞,k} (Dρ_k v); each term ≥ 0, and zero iff Dρ_k v = 0 when I_{𝒞,k} is
positive definite (nonsingular and positive semidefinite). So the null space is ⋂_k ker Dρ_k. Same content as the
removed paragraph, less two things: (i) "and the row span of the stacked Dρ_k", which follows by symmetry; (ii) the
pointer "by (fisher)". That pointer carried a hypothesis: the sum is the joint information only where each condition's
chain rule holds, i.e. each root density differentiable in L² (stated at (fisher) and in Proposition 1(iii)). The new
sentence asserts the form with no pointer.
Verdict: TRUE-WITH-CHANGE. Replacement: "With the records of the $K$ conditions independent and each
$I_{\mathcal{C},k}$ nonsingular at $\rho_k(\theta)$, the information of the joint experiment at $\epsilon=0$ is
$\sum_k D\rho_k^{\top}I_{\mathcal{C},k}D\rho_k$ by \eqref{eq:fisher}, with null space $\bigcap_k\ker D\rho_k$."

### C8. Conclusion, bullet 1: "For g ∈ 𝒜_ρ and for no other claim: at ε = 0 with Λ injective the record identifies exactly these (Proposition 2). Independent measurements and families of conditions enlarge the set, locally and under constant rank, by (rank)."
Matches Proposition 2 (ε = 0, Λ injective) and Proposition 3 (ε = 0, each Λ_k injective near ρ_k(θ), constant rank).
The second sentence drops "at ε = 0 with each Λ_k injective"; the first sentence's conditions can be read as carrying
over.
Verdict: TRUE.

### C9. Conclusion, bullet 2: "Where the leak reaches a claim outside 𝒜_ρ, with L_⊥ positive definite, the claim has the finite condition number (split): of order 1/ε for a statistic with the blocks fixed and for the whole of a coarse record, and 1/√ε for the whole of a continuous one (§4.3), in the regimes of §4.2. Where the leak does not reach the claim, the record leaves it unfixed at this order."
- Blocks fixed: Proposition 4(ii), ε κ_g → (D_ker g L_⊥⁻¹ D_ker gᵀ)^{1/2}. Proved; checked numerically above. Needs
  D_ker g ≠ 0, which "outside 𝒜_ρ" does not give at a point (the note's own example θ₁ + θ₂² at θ₂ = 0); "where the
  leak reaches" has to carry it.
- Whole of a coarse record, whole of a continuous record: these need the blocks of the record's information to have
  the orders ε²L and εL_f. §4.2 gives the first "for the assumed expansion of the score" and the second "as checked
  numerically" (a linear pair, and Example A by Monte Carlo). So the two whole-record orders are conditional and
  checked on examples; the bullet states them flatly. "In the regimes of §4.2" does not say this: the regimes
  (ε√T large, εT large) are when the information bound is valid, not when the block orders hold. The caveat is in the
  closing list ("the expansion of the score … behind the rates"), one paragraph later.
- The last sentence leaves out the second way a record fails: the leak reaches the claim but "only shifts the
  reduced coefficients along it" (§4.2; Limits item 2, the row C ᵀn ≠ 0).
Verdict: TRUE-WITH-CHANGE. Replacement: "Where the leak reaches a claim outside $\mathcal{A}_\rho$ ($D_{\ker}g\neq0$,
$L_\perp$ positive definite), the claim has the finite condition number \eqref{eq:split}: of order $1/\epsilon$ for
a statistic with the blocks fixed (Proposition~\ref{prop:forward}); for a slow--fast reduction, of order
$1/\epsilon$ for the whole of a coarse record, under the assumed expansion of the score, and $1/\sqrt{\epsilon}$
for the whole of a continuous one, as checked numerically (\S\S\ref{sub:ex5}, \ref{sub:cond}). Where the leak does not reach the claim, or only shifts the
reduced coefficients along it, the record leaves it unfixed at this order."

### C10. Conclusion, bullet 3: "For g ∈ 𝒜_ρ the reduced fit has the condition number of the reduced model, no larger than the full fit's (Proposition 4), and a bias of order ε; the full fit has no such bias (§4.4)."
- Proposition 4 is, by §4.4's own first sentence, about a fit of the full model. What it gives is 4(i), the number
  D_𝒞g A⁻¹D_𝒞gᵀ at ε = 0, and 4(ii), that the full fit's number is at least that, with equality iff D_𝒞g A⁻¹Cᵀ = 0. That
  the reduced fit at ε > 0 has the number D_𝒞g A⁻¹D_𝒞gᵀ is §4.4's identification (the narrow model), and it is exact
  only when the reduced model is the slice k = k₀ (its Jacobian is then the 𝒞 columns of J, and their Gram matrix is
  A). For Λ∘ρ itself the block is A at ε = 0, so the comparison holds up to O(ε).
- "a bias of order ε": §4.4 says "exact when the reduced model is the slice … which it need not be", and it is first
  order in k − k₀. The bullet drops both. It is also zero where D_𝒞g A⁻¹Cᵀ(k − k₀) = 0.
Verdict: TRUE-WITH-CHANGE. Replacement: "For $g\in\mathcal{A}_\rho$, where the reduced model is a slice of the full
one, the reduced fit has the condition number of Proposition~\ref{prop:forward}(i), no larger than the full fit's
(Proposition~\ref{prop:forward}(ii)), and to first order a bias of order $\epsilon$; the full fit has no such bias
(\S\ref{sub:reducedfit})."

### C11. Conclusion, bullet 3: "Once the record is long the bias dominates."
⟦HAND⟧ In the criterion's terms the reduced fit has risk τ₀² + T(ωᵀ(k − k₀))² and the full fit τ₀² + ωᵀQω. For
g ∈ 𝒜_ρ, with a = D_𝒞g A⁻¹Cᵀ: coarse record, Tε²(a(k − k₀))² against a L_⊥⁻¹aᵀ; continuous record, Tε²(a(k − k₀))² against
ε a L_{f⊥}⁻¹aᵀ. So the reduced fit loses once ε√T (coarse) or εT (continuous) is large against a ratio of constants:
the same regimes in which §4.2 says the record resolves the kernel. That is a tidy statement and the note could
make it. As worded the sentence has no scale for "long" and no condition (a(k − k₀) ≠ 0). Its only cited support is
the footnote in §4.4 (Claeskens–Hjort §8, p. 914: with a fixed misspecification "modeling bias will then dominate,
for all large n"; read, correct), which is outside the criterion's asymptotics, as that footnote says.
Numerical check of my own (the least-squares case of A22, where the formula is exact; crossover predicted at
T* = ωᵀQω / (ωᵀ(k − k₀))² = 18.5): T × mean squared error of the reduced fit against the full fit is 0.177 against 0.207
at T*/4, 0.206 against 0.206 at T*, 0.325 against 0.208 at 4T*. So in the linear case the reduced fit is the better one
on a short record and the worse on a long one, with the crossover where the hand argument puts it. One linear case;
the orders in ε for the two kinds of record are the hand argument's and were not simulated.
Verdict: TRUE-WITH-CHANGE. Replacement (conservative): "Where that bias is not zero it dominates once the record is
long (\S\ref{sub:reducedfit}, footnote)." Available if wanted, ⟦HAND⟧ beyond the linear case: "…it dominates once
$\epsilon\sqrt{T}$ is large for a coarse record, $\epsilon T$ for a continuous one, the regimes in which the record
resolves the kernel (\S\ref{sub:ex5})."

### C12. Conclusion, bullet 3: "For g ∉ 𝒜_ρ only the full model returns a value, and only the leak, a further condition or an independent measurement fixes it."
Second half: matches §3 (after Proposition 3) and §4. First half: true for the reduced model as defined on 𝒞; see
A22b for the one reading (the reduced model as a slice of the full one) under which a value comes back, badly biased.
Verdict: TRUE.

### C13. §4 lead: "Where a leak reaches a claim the reduction forgets, the claim has a finite condition number, of an order set by the leak and by the sampling of the record (Proposition 4, §4.2)."
True under Proposition 4(ii)'s hypothesis (L_⊥ positive definite, or w orthogonal to ker L_⊥). A lead sentence; the
condition follows in the section.
Verdict: TRUE.

### C14. §3 lead: "At ε = 0 a claim outside 𝒜_ρ is fixed only by more than the one reduction: a part measured independently of the dynamics, or records under several conditions, each with its own reduction."
Follows from Proposition 2 (only if: needs no injectivity) and matches the section.
Verdict: TRUE.

## D. Consistency

### D1. Opening, fourth paragraph: "Stated about the full parameter this proves too much."
The subject used to be "the theorem" (Lehmann's), cut with the two sentences before it. "This" now points at the
last sentence of the paragraph above, a statement about a condition number. A statement does not prove.
Verdict: TRUE-WITH-CHANGE. Replacement: "Stated about the full parameter this says too much."

### D2. The set-aside sentence (Opening) against "A prediction is a claim" (§2.5) and the Conclusion
Opening: set aside is "how to compute what the record fixes about the response to an intervention, itself a claim
(§2.5)". §2.5: a prediction is a claim; the reduced coefficients are enough for it exactly when it lies in 𝒜_ρ.
No contradiction: the test is stated, its computation for an intervention is set aside. But the third part of the
question is "further predictions", and the response to an intervention is the leading case of one. So Conclusion
bullet 1 answers that part only up to a membership test the note sets aside for the case that matters most, and
neither bullet 1 nor the "Not decided here" list says so.
Verdict: TRUE-WITH-CHANGE. Add to the closing list: "whether the response to a given intervention lies in
$\mathcal{A}_\rho$ (set aside, Opening);".

### D3. "The full model is the one fitted": Opening, §2.1, §4.4
Said three times, consistently. §2.1 adds "through reduced observables (§2.2)". In §4 the fit is through statistics
whose dependence on the kernel is the leak; §2.2 says "Whatever depends on the leak is not a reduced observable"
while (flowobs) allows an O(ε) term and §4.1 calls such statistics reduced observables. That ambiguity is in the
committed text; the new sentence inherits it and does not make it worse.
Verdict: TRUE. Optional: drop "through reduced observables (§2.2)" from the new sentence.

### D4. §2.5: "ℱ(u) there and g(θ) here"
"There" has no antecedent in the subsection. The nearest names are Massonis and Wieland, in the footnote just
before; the dictionary that introduces ℱ is five pages back.
Verdict: TRUE-WITH-CHANGE. Replacement in A9.

### D5. §2.5 first bullet under "The computation needs Dρ:"
The bullet says "with no reduction given". Then there is no ρ and no Dρ to compute; what the symmetries give is the
kernel of the output map. The other three bullets are sources of Dρ. Either reword (A21) or move the sentence into
the footnote on Massonis after Proposition 2, where the same source is already discussed.
Verdict: TRUE-WITH-CHANGE. Replacement in A21.

### D6. Limits, new paragraph: "With one, what is said along a fibre is the prior's (§2.5)"
§2.5 says this "at ε = 0". With a leak the record speaks along the fibre (§4). The Limits sentence drops the
condition, in the section that states conditions.
Verdict: TRUE-WITH-CHANGE. Replacement: "With one, at $\epsilon=0$ what is said along a fibre is the prior's
(\S\ref{sub:ex3})".

### D7. Limits "No prior or penalty is placed on Θ" against the new credits that rest on priors
Spantini et al. (a Gaussian prior on the full parameter), Kennedy–O'Hagan and Brynjarsdóttir–O'Hagan (priors on the
discrepancy), Nolen et al. §5.2 (a Gaussian prior on log k₀ in the estimator). The credits are compatible with the
Limits sentence only if each says it is Bayesian. The Spantini footnote does not (A23).
Verdict: TRUE-WITH-CHANGE (through A23).

### D8. Said twice
(a) Who fits the reduced model: Opening and the lead of §4.4. (b) "A choice of regularisation": Opening and Limits.
(c) Inside §4.4: "this form is the limiting mean squared error of the wide model's estimator" and, eight lines on,
"the full fit with τ₀² + ωᵀQω". (d) Conclusion bullet 3's last clause repeats bullets 1 and 2. (e) "The mismatch …
the leak": §2.1 and Conclusion bullet 2. None contradicts another. (c) is the one worth merging (A22's replacement
does it).
Verdict: TRUE (no contradiction).

### D9. Dangling after the cuts
Searched `core.tex` for: "the theorem", "Lehmann's theorem", "item 3", "Limits, item", "I_0", "data metric",
`eq:datametric`, `eq:jointmetric`: none left. The two Lehmann footnotes that remain (classes, Proposition 1) are
self-standing. Found: x_θ and (sensitivity) in §2.3 (C5); "this proves" (D1); "there" (D4); "So" in §4.4 (A22).
"Proposition 4 has two limits; a fit of the reduced model is §4.4" matches the two items left. "that reach" in
item 2 still has (reach) in item 1 as referent.
Verdict: TRUE apart from the four items named.

### D10. Opening against Conclusion on the reduced fit
Opening: where the claim does not change along forgotten directions "the record fixes it no better than the reduced
model does, and as well for an exact reduction". Conclusion bullet 3: the reduced fit's condition number is "no
larger than the full fit's". Proposition 4(ii): equality iff D_𝒞g A⁻¹Cᵀ = 0. These agree.
The Conclusion takes the three parts in the order 3, 2, 1 of the Opening. Not an error.
Verdict: TRUE.

### D11. Bibliography reading-notes against what the text now cites
nolen2012 note: "§1, Theorem 3, §4.3 and §5 to (38) read". The text cites §3, "§2, after Thm 3" and §5.2 as well;
§5.2 is past (38). papavasiliou2009 note: "abstract and introduction read"; the text's claim about averaging rests on
Theorems 3.10–3.12. Both were read for this check and the claims hold (A13, A14, A16), so the notes understate what
has now been read, but by someone other than the author of the sentences.
Verdict: TRUE-WITH-CHANGE (update the two notes, or leave them and rely on this file).

### D12. The set-aside sentence against its footnote (Kreutz et al. 2012)
The edit changed "what the record fixes about the response to an intervention" to "how to compute what the record
fixes about the response to an intervention, itself a claim". The footnote is unchanged: "Identifiability of
predictions: under a new stimulation, Kreutz et al. 2012". Read on the shelf (arXiv:1107.0013v1): the abstract; the
paragraph defining a prediction (p. 7: a prediction z = F(D_pred, θ), the model's response under "the externally
controlled stimulation u_pred"); the summary (p. 6: the method "directly calculates the set of model predictions
which are consistent" with the data). So the source treats a prediction as a function of the parameter, as §2.5
now does, and computes, for differential-equation models, the very thing the sentence now sets aside. Setting it
aside is still consistent (it is out of this note's scope), but with "how to compute" in the sentence the footnote
should say that the computation exists and whose it is. As it stands a reader can take "set aside" for "open".
Verdict: TRUE-WITH-CHANGE (footnote wording). Replacement for the footnote: "Computed for differential-equation
models, under a new stimulation, by the prediction profile likelihood: \textcite{kreutz2012}."

### D13. Limits, last sentence of the paragraph on the approximate grade: "Nothing here bears on the reduced-model claims themselves."
Unchanged by the edit, but its surroundings changed. "Here" is the assumed expansion of the score and the
conjectured generator. The new Conclusion bullet 3 and §4.4 now say of a reduced-model claim (g ∈ 𝒜_ρ) that the
reduced fit carries a bias εD_𝒞g A⁻¹Cᵀ(k − k₀) and the full fit a condition number D_𝒞g (A − CᵀL⁻¹C)⁻¹D_𝒞gᵀ. Both run
through C and L, the blocks that for a whole record come from that assumed expansion. So the assumptions do bear on
how well a reduced-model claim is fixed, and on its bias; what they do not bear on is whether it is identified at
ε = 0 (Propositions 1 to 3). The sentence was already loose against Proposition 4(ii); the restructure puts the two
statements two paragraphs apart.
Verdict: TRUE-WITH-CHANGE. Replacement: "Nothing here bears on the identification of the reduced-model claims at
$\epsilon=0$; their condition number in a full fit and their bias in a reduced fit run through the same blocks."

## E. Bibliography: the ten new entries

Checked against Crossref records (api.crossref.org, by title and authors), the publishers' landing pages where they
opened, and the first pages of the shelf PDFs for arXiv identifiers.

### E1. nolen2012
Authors, title, book title, editors (Graham, Hou, Lakkis, Scheichl), series, pages 1–34, year 2012 (print; online 24
August 2011), publisher: all match Crossref (doi:10.1007/978-3-642-22061-6_1). Volume 83: not in Crossref; confirmed
from a bookseller's listing of the volume ("#83") only; Springer's page would not open without its cookie redirect.
arXiv:1009.2943v1 matches the shelf PDF.
Verdict: TRUE (volume number on a secondary source).

### E2. papavasiliou2009
Stochastic Processes and their Applications 119(10), 3173–3210, October 2009; doi:10.1016/j.spa.2009.05.003. All
fields match. arXiv:0806.3248v1 matches the shelf PDF.
Verdict: TRUE.

### E3. raju2018
Physical Review E 98, 052112 (issue 5, 13 November 2018); doi:10.1103/PhysRevE.98.052112. Title as in the entry
("coarse graining" unhyphenated in the journal; the arXiv title has the hyphen and a lower-case "a"). The entry has
the article number in `pages` and no `number`; that is the usual form. arXiv:1710.05787v2 matches the shelf PDF.
Verdict: TRUE.

### E4. massonis2020
Entered as `@misc`, arXiv:2012.09826v2. Authors, title and year match the arXiv record and the shelf PDF. Missing: the
paper is published, under a changed title: G. Massonis, J. R. Banga, A. F. Villaverde, "AutoRepar: A method to obtain
identifiable and observable reparameterizations of dynamic models with mechanistic insights", International Journal
of Robust and Nonlinear Control 33(9), 5039–5057, 2023 (online 18 November 2021), doi:10.1002/rnc.5887. The published
comment on the paper calls the existence theorem "Theorem 2" of the journal version (inferred to be the arXiv
version's Theorem 1; see A19 corrected), so the locators "Thm 1, p. 24" and "p. 3" are good only for arXiv v2, which the entry's note says.
Verdict: TRUE-WITH-CHANGE. Add to the note: "published as AutoRepar…, Int. J. Robust Nonlinear Control 33 (2023)
5039–5057, theorem numbering differs; comment: Rahimabadi and Benali, ibid. 35 (2025) 7463–7465."

### E5. wieland2021
Current Opinion in Systems Biology 25, 60–69, March 2021; doi:10.1016/j.coisb.2021.03.005. All fields match.
arXiv:2102.05100v2 matches the shelf PDF.
Verdict: TRUE.

### E6. brockwell2019
Journal of Time Series Analysis 40(2), 163–181, March 2019 (online 19 November 2018); doi:10.1111/jtsa.12433. All
fields match. The preprint has no arXiv number; it is on the second author's page (URL in A25). The entry's note does
not say where the preprint is; add the URL.
Verdict: TRUE.

### E7. spantini2017
SIAM Journal on Scientific Computing 39(5), S167–S196, 2017; doi:10.1137/16M1082123. All fields match.
arXiv:1607.01881v2 matches the shelf PDF.
Verdict: TRUE.

### E8. tuo2015
Entered as `@misc`, arXiv:1507.07280. Authors, title, year match the shelf PDF (v1, 27 July 2015). Missing: the paper
is published: The Annals of Statistics 43(6), 2331–2352, December 2015, doi:10.1214/15-AOS1314. The locator (2.2) was
checked in arXiv v1 only; the journal page on Project Euclid returned no text to this client, so whether the journal
numbers it (2.2) is not verified.
Verdict: TRUE-WITH-CHANGE. Make it `@article` with journal, volume 43, number 6, pages 2331–2352, year 2015, and keep
"arXiv:1507.07280v1; §§1–2 read; equation number is the arXiv version's" in the note.

### E9. kennedy2001
Journal of the Royal Statistical Society: Series B (Statistical Methodology) 63(3), 425–464, 2001 (issue dated
September 2001; online 6 January 2002); doi:10.1111/1467-9868.00294. All fields match Crossref and the publisher's
page.
Verdict: TRUE.

### E10. brynjarsdottir2014
Inverse Problems 30(11), 114007, November 2014 (online 28–29 October 2014); doi:10.1088/0266-5611/30/11/114007.
Authors Jenný Brynjarsdóttir and Anthony O'Hagan. All fields match Crossref and the publisher's page.
Verdict: TRUE.

## Counts

67 entries: TRUE 34; TRUE-WITH-CHANGE 31; FALSE 1 (C5); NOT-VERIFIABLE 1 (A25b). Three of the TRUE-WITH-CHANGE entries
in D (D4, D5, D7) repeat a change already counted in A (A9, A21, A23), so 28 distinct changes are proposed. No cited
locator was found wrong: every section, theorem, equation and page number checked lands where the text says. What is
off is scope, condition or strength of wording, one published challenge to a cited theorem, and one symbol left
without its definition by the move.

## Must change before commit

In order of weight. Each has its replacement wording in the entry named.

1. **Massonis footnote (A19 corrected, E4).** The theorem cited (their Theorem 1, from Gunn et al. 1997) is the subject
   of a published comment reporting its conditions incomplete, with a counter-example (Rahimabadi and Benali 2025;
   abstract only read). Say so in the footnote. Proposition 2 does not depend on it. Add the journal version to the
   entry.
2. **§2.1, the leak as a model error (A7).** "A law that depends on the parameter": in their §5 it is the homogenised
   coefficient being fitted, not the full parameter the dictionary has just called u; and only for a random fine scale.
3. **§4.4, the (38) sentence (A14).** "Of order √ε" holds for a random coefficient in one dimension; unscoped it reads as
   a property of elliptic homogenisation. "Which sharpens the fit" rests on one numerical example.
4. **Opening (A1b, A3, A4).** "The theory of inverse problems asks it": one set of lecture notes, and their questions
   are what to fit and predict, not what the data determine about the full model. "The other two they answer … for a
   reduced model fitted to data from the full one": the prediction part is a forward limit theorem with no fit in it,
   and both are worked examples. "In these" must not take in their §3.
5. **§4.4, narrow and wide (A22).** The "So" sentence asserts the match right after saying the reduced model need not
   be the slice on which the match holds. (The match itself is right: checked by hand and by a least-squares
   simulation.)
6. **The calibration sentence (B2, B1).** "Then … only through the prior on the discrepancy": "then" attaches the result
   to the Tuo–Wu target, where it does not arise; "only through" is stronger than the abstract ("only with realistic
   priors") and than the slides (prior on θ and/or δ). The mark stays for Brynjarsdóttir–O'Hagan. For Kennedy–O'Hagan
   reword the mark to what was read.
7. **Conclusion, bullet 3 (C10, C11).** Proposition 4 is cited for the reduced fit, which §4.4 says it does not
   concern; "a bias of order ε" has lost "where the reduced model is the slice" and "to first order"; "once the
   record is long" has no condition (the bias can be zero) and no pointer to its support.
8. **Conclusion, bullet 2 (C9).** The two whole-record orders are stated flatly; in §4.2 one rests on an assumed
   expansion and the other on numerical checks. The second way of failing (the leak only shifts the reduced
   coefficients) is missing.
9. **Limits against the Conclusion (D13).** "Nothing here bears on the reduced-model claims themselves" now stands two
   paragraphs from a Conclusion that gives those claims a bias and a condition number running through the assumed
   blocks.
10. **§2.3 (C5).** x_θ and equation (32) are used on p. 6; after the move both live only in Appendix A.1.
11. **§2.5 (A9, D4).** "there" has no antecedent; "the record fixes no other" needs "at ε = 0"; Theorem 3 needs the
    diffusivity of order ε.
12. **Spantini footnote (A23, D7).** "With the full parameter fitted" is true of their model and false of their
    computation, which is what the cited theorem is about; and the Gaussian prior is not mentioned, in a note that
    places none.
13. **tuo2015 entry (E8).** The paper is in The Annals of Statistics 43(6), 2331–2352 (2015); the entry gives arXiv
    only.

Smaller, wording only, could go in the same pass: A6 (a line on their u in §§4–5), A11 ("uniformly bounded"), A12
(scope of the subsampling result), A17 ("irrelevant" for "discarded"), A21 and D5 (the Lie-symmetry bullet), C4 (§1.3
last sentence), C7 ("by (fisher)"), D1 ("this proves"), D2 (closing list), D6 ("at ε = 0" in Limits), D11 (two
reading-notes in the bibliography), D12 (the Kreutz footnote), the two gaps noted under C1 and C2, and the optional
sentence in A22b.

## Could not verify

1. Kennedy and O'Hagan 2001, main text: paywalled; no open or author copy found. Read: abstract (publisher's page) and
   the authors' supplement (shelved). An Ohio State journal-club copy exists and was not opened.
2. Brynjarsdóttir and O'Hagan 2014, body: paywalled; no preprint found. Read: abstract (publisher's page) and the second
   author's slides on the shelf.
3. Rahimabadi and Benali 2025, body: abstract only (Crossref). What the counter-example is, whether their "Theorem 2"
   is the arXiv version's Theorem 1 (inferred), and whether it touches the use made of the theorem here, are not
   known. Gunn, Chappell and Cunningham 1997: not read by anyone; cited as quoted.
4. "Both cases are computations inside closed forms" (A25b): the formulas are there; the derivation of the two orders
   from them was not redone.
5. Journal numbering against the preprints cited: Brockwell–Lindner (2.4), (4.23)–(4.25), (4.33), (4.37); Tuo–Wu (2.2);
   Massonis (theorem and page numbers). Pham-Dinh-Tuan 1977: as quoted by Brockwell–Lindner only.
6. Volume 83 for the Nolen et al. book: confirmed on a bookseller's listing only; Springer's page did not open.
7. Publisher pages (OUP, IOP) and the two author pages were read through a fetch tool that returns a model's
   summary, so quoted phrases from them are second-hand. Crossref records were read directly as JSON.
8. Machta et al. 2013 and Transtrum–Qiu 2016 for the Opening sentence: abstract depth only (A18).
9. Hand mathematics by this check, flagged ⟦HAND⟧ and not machine-checked: the CARMA(2,1) spectrum (A25); the orders
   in ε of the crossover between the reduced and the full fit for a coarse and a continuous record (C11; the
   crossover itself was simulated in one linear case). C1–C3 and the block match of A22 are by hand and by an
   independent numerical check.
10. The typeset PDF was not rebuilt or looked at; `core.log` and `core.aux` were read for references and numbering.

## Files written by this check

This file. `notes/literature/kennedy2001/kennedy2001_supplement.pdf` (the authors' supplement, a Ghostscript
conversion of the .ps on the second author's site; not the paper). Nothing else in the project was touched. The
Brockwell–Lindner preprint was read from the second author's page and not shelved (URL in A25).
