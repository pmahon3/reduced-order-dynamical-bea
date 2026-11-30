# Literature search: parameters, states and maps in renormalisation-group theory (2026-11-29)

One search agent (sonnet), 23 tool calls. Registered beforehand in `doc/LOG.md`, entry of 2026-11-29.
Part 1 is the agent's report, verbatim. Part 2 is what was then read at the page in the main session.
A source listed in Part 1 only is "reported by a search", not read.

## Part 1. The agent's report (verbatim)

Caveat on provenance: the fetch tool runs a small model over each page. Quotes marked [PAGE] I read myself as page images (Chen–Goldenfeld–Oono, DeVille et al., Kardar-course lec13). All others are the fetch model's extraction from ar5iv/arXiv HTML and are second-hand. Check them against the page before printing.

### 1. Table (sources opened)

| Source | URL | Read | As printed | Q |
|---|---|---|---|---|
| Machta et al. 1303.6738 | ar5iv.labs.arxiv.org/html/1303.6738 | HTML, extraction | "'relevant' directions in the RG are exactly those whose FIM eigenvalues do not contract on coarsening." Ising: "restrict[s] our measurements to observations of spins that remain after an iterative checkerboard decimation procedure." Z̃(xⁿ) = Σ_x exp(−H(x)) δ(Cⁿ(x) = xⁿ); P(xⁿ) = Z̃/Z. Diffusion: coarsening is in time, ρ_t(j) observed after t steps, (θ̃ᵏ)ᵗ. Stiff and sloppy are FIM eigenvectors by eigenvalue size. P_θ(x) is "the probability that a (stochastic) model with parameters" θ produces observables x. | Q1a, Q1b, Q1d |
| Raju–Machta–Sethna 1710.05787 | ar5iv.labs.arxiv.org/html/1710.05787 | HTML, extraction | "Let x̃[n] = C[n](x) be the coarse-grained state observed when the bare micro state is x." "the renormalized Hamiltonian has the same form as the old one with renormalized parameters." Eq. 11: H̃(θ̃) − G(θ) = H(θ). Z̃(x̃[n]) = Σ_x δ(C[n](x), x̃[n]) e^(−H(x)). Diffusion: θ̃^μ(n) = n^(1−μ/2) θ^μ. Intro: "Relevant variables are distinguished as those for which there is no loss of information under coarse-graining." | Q1a–d |
| Kardar-style lecture 13 (mit.edu/~8.334/lectures/lec13.pdf) | mit.edu/~8.334/lectures/lec13.pdf | [PAGE] pp. 75–77 only | The file is the lattice-models lecture, not the RG definition. "While such models are formulated in terms of explicit 'microscopic' degrees of freedom…" Ising Z = Σ_{σᵢ} exp[K Σσᵢσⱼ + h Σσᵢ + g]. | Q1a only (terms) |
| Pedagogical intro, arXiv:1402.6837 | ar5iv.labs.arxiv.org/html/1402.6837 | HTML §5.2, extraction | Momentum-shell: e^{H′[σ′]} = e^{H_F[σ₀]} ∫_{σ₁} e^{H_F[σ₁]+H_I[σ₀+σ₁]}; σ′ = σ₀/ζ with rescaled momenta; recursion r′, u′; linearised map Mⁿ; ν = ln 2 / ln λ₁. | Q1b, Q1c |
| Monte Carlo blocking, arXiv:2401.04811 | arxiv.org/html/2401.04811 | HTML §III, extraction | σᵢ⁽ᵇ⁾ = ℳ(Σ_{j∈ℬᵢ} σⱼ) (majority rule). "we have to rescale the coarse grained system by a factor of b." "How the Hamiltonian changes under coarse-graining is called the renormalization group flow." No kernel equation and no eigenvalue statement. | Q1a, Q1c (negative) |
| Chen–Goldenfeld–Oono hep-th/9506161 | arxiv.org/pdf/hep-th/9506161 | [PAGE] pp. 1–9 | See Q2 below. | Q2 |
| DeVille–Harkin–Holzer–Josić–Kaper | math.gmu.edu/~mholzer/RGpaper.pdf | [PAGE] pp. 1–4 (preprint, March 2011, retitled "…for Solving Perturbed ODEs") | See Q2. | Q2 |
| Zheng, short-time critical dynamics, cond-mat/9705233 | ar5iv.labs.arxiv.org/html/cond-mat/9705233 | HTML, extraction | Eq. 1: M⁽ᵏ⁾(t,τ,m₀) = b^(−kβ/ν) M⁽ᵏ⁾(b^(−z)t, b^(1/ν)τ, b^(x₀)m₀). "a new independent exponent x₀ which is the anomalous dimension of the initial magnetization m₀ is introduced…" M(t) ∼ m₀ t^θ, θ = (x₀ − β/ν)/z. "The time scale for this incease is t₀∼m₀^{-z/x₀}." "The initial magnetization can be considered as a coupling of the systems." | Q3a, Q3b |
| Bény–Osborne 1402.4949 | ar5iv.labs.arxiv.org/html/1402.4949 | HTML, extraction | Abstract: "a regulator, a scale, or a measure of precision, which specify representatives in a given equivalence class"; "microscopic theories may be effectively indistinguishable experimentally." §I: "the ill-posed inverse problem of inverting a quantum channel to find the input from the output." §I: states ρ+X and ρ+Y are equivalent if X−Y lies in the span of the largest principal directions of an ellipsoid (the extraction elides the rest). §VI: "a change of cutoff from Λ to Λ′ can also be absorbed into a rescaling of space." | Q4a–c |
| Bény–Osborne 1206.7004 | ar5iv.labs.arxiv.org/html/1206.7004 | HTML, extraction | "The fixed point itself is represented only as the resulting equivalence class of states." Two states "converge 'to the same fixed point'" if lim D_ℓ(ρ_ℓ‖σ_ℓ) = 0. Scale is a length ℓ. | Q4a, Q4b |
| Berman–Klinger–Stapleton 2305.10491 | ar5iv.labs.arxiv.org/html/2305.10491 | HTML first 100k of 124k characters | Abstract: "Fisher metric defines a correlation length that plays the role of an emergent RG scale." Universality class is "the set of all models/theories which yield equivalent predictions below a threshold." "two models that differ only along sloppy directions will be very hard to distinguish" (§3.1). | Q4a–c |

### 2. Findings per question

**Q1.**
- Summed over: microstates or configurations x, for example Z̃(x̃) = Σ_x δ(C(x), x̃) e^(−H(x)) (Raju et al.). Held fixed: the coarse variable x̃, which is the observed data. Parameters (θ, couplings) are differentiated.
- Induction of the map on couplings is in Raju et al., as "same form with renormalized parameters" (Eq. 11). They give no kernel T(s′,s). The explicit equation I found is the momentum-shell one in 1402.6837 §5.2.
- Rescaling is a separate step: 2401.04811 says it is included; 1402.6837 defines σ′ = σ₀/ζ.
- I did not open a source that states "exponents are eigenvalues of the linearised map" in its own words. 1402.6837 does it by example (ν = ln 2 / ln λ₁). 2401.04811 only defers to Cardy and Kardar.
- Machta et al. tie relevance to FIM eigenvalues not contracting under coarsening. Both of their coarsenings are on observations (time, or decimated spins), not on the dynamics.
- Surprise: Machta/Raju treat the model as P_θ(x), with parameters θ and observed states x. That is the parameter/state split in statistical form.

**Q2.** Settled; I read the pages.
- (a) Constants of integration are renormalised, p. 5: "absorb the terms containing τ − t₀ into the renormalized counterparts R and Θ of R₀ and Θ₀… This is allowed because R₀ and Θ₀ are no longer constants of motion in the presence of the nonlinear perturbation." Eq. 2.14 (Mathieu): "renormalizing the bare amplitude A₀ and bare phase Θ₀: R₀(t₀) = Z₁(t₀,μ)R(μ)".
- (b) p. 6: "Since τ does not appear in the original problem, the solution should not depend on τ. Therefore, (∂y/∂τ)_t = 0 for any t. This is the RG equation", then dR/dτ = ε(R/2)(1 − R²/4). Abstract: "the renormalization group equation may be interpreted as an amplitude equation."
- (c) CGO §2 title and intro: "multiple-scale analysis is equivalent to the RG." Abstract: it derives "both amplitude equations and the center manifold." DeVille et al. Abstract: "the crucial step is a near identity change of coordinates equivalent to that of normal form theory… equivalent to the classical Poincaré-Birkhoff normal form up to and including terms of O(ε²)." p. 3 says RG₂ is applied "to the initial conditions" and is the analog of the NF coordinate change; they prove the equivalence with the autonomous ε-system. DeVille et al. p. 4 names Ziane (first-order connection to normal forms), Woodruff, and Kunihiro (envelopes). I did not open those three.
- Surprise: DeVille et al. define the method as a 3-step composite of maps, RG₁: V→S, RG₂: S→S, RG₃: S→V, in the commuting square (1.3).

**Q3.** From extraction only.
- m₀ enters as an extra argument b^(x₀)m₀, with its own independent exponent x₀. θ = (x₀ − β/ν)/z.
- The m₀-dependent time is t₀ ∼ m₀^(−z/x₀). The paper does not use the word "relevant". It says m₀ "can be considered as a coupling".
- Zheng is a review of Janssen et al.'s form. I did not open Janssen et al. itself.

**Q4.**
- (a) Scale is a precision or cutoff (Bény–Osborne abstract), a length ℓ (1206.7004), or a Fisher-metric correlation length set by data quantity (Berman et al.).
- (b) Equivalence is "indistinguishable" by observables or channel images up to a threshold.
- (c) Direct treatment of recovering microscopic parameters from coarse data: Bény–Osborne frame it as an ill-posed inverse problem. Berman et al. give the sloppy-direction statement only. The extraction reports no explicit conditioning discussion in 1206.7004.
- I did not search the "testing hypotheses about critical exponents" literature (no calls spent on it).

### 3. Not opened / could not verify
- Janssen–Schaub–Schmittmann 1989 (paywalled).
- Kardar *Statistical Physics of Fields* itself, and Cardy's book. No open copy.
- MIT 8.334 Lec1 OCW (404). Lec13 mirror (connection refused). The mit.edu lec13 I read is the lattice-models lecture and has no RG definition.
- Ziane (2000), Kunihiro, Woodruff.
- Berman et al., last ~24k characters.
- Machta et al.: whether the paper says rescaling maps couplings into themselves. The extraction did not report it.
- Raju et al.: the extraction says the paper does not write exp(−H′) = Σ T exp(−H) explicitly. It gives only the restricted-sum Z̃ and the "same form, renormalized parameters" statement.
- Page images for the 1402.6837 PDF were fetched but not read; its quotes come from the ar5iv extraction.
- The published Physica D version of DeVille et al. (the preprint has a different title).
- CGO PRE 54, 376: I read the arXiv v1 (June 1995) only.

### 4. Claims from memory, not from a page I opened
- None are used in the table. One recalled item: the "ν = ln b / ln λ" and "y = ln λ / ln b" forms. The fetch model flagged these as general knowledge in its refusal text, and 1402.6837's ν = ln 2 / ln λ₁ is the only printed instance I saw.

## Part 2. Read at the page in the main session (2026-11-29)

PDFs from arXiv, kept in `notes/literature/` (local only). Text extracted from the PDFs; quotations checked there.

- **Machta, Chachra, Transtrum and Sethna 2013** (arXiv:1303.6738v1). "P_θ(x) is the probability that a (stochastic)
  model with parameters θ^μ would produce observables x." "To coarsen the Ising model, the observables are restricted
  to a subset of lattice sites chosen via checkerboard decimation procedure … Importantly, the distribution is still
  drawn from the ensemble defined by the original Hamiltonian defined on the full lattice." "The irrelevant and
  marginal eigenvalues of the metric continue to behave much as the eigenvalues of the metric in the diffusion
  equation, becoming progressively less important under coarsening … 'relevant' directions in the RG are exactly
  those whose FIM eigenvalues do not contract on coarsening." Their supplementary text, which explains the scaling of
  those eigenvalues with the level of coarsening, was not read.
- **Raju, Machta and Sethna 2018** (arXiv:1710.05787). "Relevant variables are distinguished as those for which there
  is no loss of information under coarse-graining." "Let x̃ = C(x) be the coarse-grained state observed when the bare
  micro state is x … it is only important that the coarse-graining acts as a map from bare micro-states to
  coarse-grained ones. We can define the restricted partition function Z̃(x̃) = Σ_x δ(C(x), x̃) e^{−H(x)} in terms of
  which the probability of being in coarse-grained state x̃ is p(x̃) = Z̃(x̃)/Z. We choose our convention so that the
  renormalized Hamiltonian has the same form as the old one with renormalized parameters".
- **Chen, Goldenfeld and Oono** (arXiv:hep-th/9506161v1). "we introduce an arbitrary time τ, split t − t₀ as
  t − τ + τ − t₀, and absorb the terms containing τ − t₀ into the renormalized counterparts R and Θ of R₀ and Θ₀,
  respectively. This is allowed because R₀ and Θ₀ are no longer constants of motion in the presence of the nonlinear
  perturbation." "R, Θ are now functions of τ. Since τ does not appear in the original problem, the solution should
  not depend on τ. Therefore, (∂y/∂τ)_t = 0 for any t. This is the RG equation". Abstract: the renormalisation group
  equation "may be interpreted as an amplitude equation", "deriving both amplitude equations and the center
  manifold".
- **Zheng** (arXiv:cond-mat/9705233). "Besides the well known static critical exponents β, ν and the dynamic exponent
  z, a new independent exponent x₀ which is the anomalous dimension of the initial magnetization m₀ is introduced to
  describe the dependence of the scaling behaviour on the initial magnetizations." "The time scale for this
  [increase] is t₀ ∼ m₀^{−z/x₀}." "The initial magnetization can be considered as a coupling of the systems."
- **Batterman and Rice 2014** and **Transtrum et al. 2015** (both held): as quoted in the log entry of 2026-11-29.
- **Worked case**, `notes/check_decimation_one_step.py`: one step of decimation on a ring of ten spins with two
  alternating couplings; outcome in the log.

**Reported by the search only, not read here:** Bény and Osborne (both papers); Berman, Klinger and Stapleton;
DeVille et al.; the pedagogical introduction arXiv:1402.6837 (the only printed instance found of an exponent as an
eigenvalue of the linearised map); the Monte Carlo blocking paper.
**Not searched by anyone:** hypothesis tests on critical exponents or universality classes.
