reviewed: false

# Step 2: the two assumed items (score expansion; Conjecture 1), 2026-12-03

The paper is not edited. Scripts: `/Users/pmahon/.claude/jobs/898b1db8/tmp/step2/` (`fisher_gamma_scaling.py`,
`fisher_efficient.py`, `check_conj_linear_scaled.py`). Downloaded texts are in the sub-folders `dl_*` there.
Tags: [READ] = statement read in the source; [READ-summary] = abstract or introduction only; [SNIPPET] = search result only.
Hand mathematics by the LLM is flagged ⟦HAND⟧ or ⟦HAND, unverified⟧.

## Outcomes

| Item | Outcome |
|---|---|
| 1. Score expansion, eq:blocks / eq:leakrate | **NOT FOUND** for the ε and ε² blocks. The reduced-score block is owned (Papavasiliou–Pavliotis–Stuart 2009, Thm 3.10). eq:blocks carries no sampling condition. In the smallest case (the linear pair, deterministic or noisy fast sector), a continuous record gives a kernel block of order ε per unit log γ, not ε². The order was confirmed by two independent routes. For a record sampled at Δ ≫ ε the order ε² holds in the same case, but there L_⊥ is zero up to terms that fall about tenfold per unit of γΔ. So the smallest open case for eq:leakrate is nonlinear (Example A's x⁵ part), sampled. **Reversal candidate**: the project rules require a fresh hostile check before this propagates. |
| 2. Conjecture 1, the O(ε) generator | **OWNED UNDER OTHER HYPOTHESES** (formal only). ⟦HAND⟧ The O(ε) operator can be written as the second-order projection term ε⟨L₁(−L₀)⁻¹(L₁−L̄₁)⟩; no source I read states it in this form. Its centred, no-slow-noise case is in three sources: Pavliotis–Stuart Result 11.1, Bo–Celani eq. (98), and Majda–Timofeyev–Vanden-Eijnden (4.31). I did not find, in what I read, the averaging-scaling version with F̄ ≠ 0 and slow noise, nor an error bound at this order. Three of its terms differ from a direct transcription of Result 11.1. Exact linear checks support the conjecture's form. A hypothesis is missing: the slow noise must not depend on z. |

## Item 1. The score expansion

### What the paper assumes
§5.2 (core.tex l.524–545). Per unit length the score is s along the reduced coefficients and ε ℓ_v along v ∈ ker Dρ. Hence eq:blocks has blocks T(I_C, εC, ε²L), eq:efficient has (I_T⁻¹)_ker = L_⊥⁻¹/(Tε²), and eq:leakrate gives Var ĝ ≥ c_g²/(ε²T) "valid when ε√T is large". The Limits paragraph (l.648) says the expansion is assumed. Example A (l.795–805) computes the γγ entry from the drift of eq:leakynoise via the Kutoyants formula, per unit of log γ.

### Literature
- **Papavasiliou, Pavliotis, Stuart 2009, SPA 119** (local PDF) [READ]. They fit the averaged model to continuous data from the averaging problem (1.1). Thm 3.10: lim_{ε→0} lim_{T→∞} (1/T) L(θ; x) = lim_T (1/T) L(θ; X), so the MLE is asymptotically unbiased. The proof leaves a remainder (ε/T)∫L₂Λ dt: this is the O(ε) leak, and it is sent to zero. Covers the reduced-score block only, with ε → 0 *after* T → ∞, not jointly with ε√T. Nothing on information about parameters that enter only at O(ε).
- **Pavliotis, Stuart 2007, J. Stat. Phys. 127** (local PDF) [READ]. Homogenization, not averaging. Thm 4.1: without subsampling the estimators are biased (they recover α and σ). Thms 4.2–4.3: with δ = ε^α, α ∈ (0,1), they are unbiased in law. Remark 4.4: they need ε/δ → 0. This is the precedent that sampling must sit between the scales. It concerns the reduced parameters only.
- **Krumscheid, Pavliotis, Kalliadasis 2013** (local PDF) [READ-summary]. Semiparametric estimation of the effective (homogenized) drift and diffusion. Reduced parameters only.
- **Gailus, Spiliopoulos 2017, SPA** (arXiv:1504.07645) [READ-summary]. Small-noise regime, T fixed, (ε, δ) → 0. Consistency and asymptotic normality of the MLE for θ in the averaged coefficient c̄_θ. Reduced parameters only. **Gailus–Spiliopoulos, discrete-time** (arXiv:1709.02223) [SNIPPET]: high-frequency sampling needs a rate restriction relative to ε.
- **Azencott, Beri, Timofeyev 2010/2011, J. Stat. Phys.; Azencott, Beri, Jain, Timofeyev 2013, CMS** [SNIPPET]. Indirect observability. With subsampling, the MLE of the limit OU is consistent, and they give rates in ε and Δ. Reduced parameters only.
- **Spiliopoulos, Chronopoulou 2013** (arXiv:1301.6413) [SNIPPET]. Small-noise MLE regimes. Reduced parameters only.
- **Andrews, Cheng 2012, Econometrica 80** (local PDF) [READ].
  - Setting (§1): θ = (β, ζ, π) with Assumption A: at β = 0 the criterion does not depend on π.
  - Table I (p. 2164): the regime is semi-strong when β_n → 0 and n^{1/2}β_n → ∞.
  - Thm 3.2 (p. 2177): n^{1/2}B(β_n)(θ̂ − θ_n) → N(0, J⁻¹VJ⁻¹). The summary after Thm 3.2: n^{1/2}β_n(π̂ − π_n) is normal for category II, and ψ = (β, ζ) is n^{1/2}-consistent in all categories.
  - Fit, ⟦HAND⟧: take β = ε, ζ = the reduced coefficients, π = the kernel coordinates other than ε. If the law at ε = 0 depends only on ρ(θ), Assumption A holds. The rate n^{1/2}β_n for π then matches eq:leakrate with n ↔ T.
  - **Gap 1.** In Example A the only direction with L_⊥ > 0 is γ = 1/ε itself. In Andrews–Cheng that coordinate is β, and β is n^{1/2}-consistent (an ordinary rate). The ε²-order information appears only because the coordinate is log γ: Var(log ε̂) = Var(ε̂)/ε² ~ 1/(ε²T). So eq:blocks' powers of ε depend on the coordinate. In the coordinate ε, Example A's kernel block is O(1)·T, not ε²T. The paper does say "per unit of log γ" for Example A. eq:blocks does not say which coordinate it uses.
  - **Gap 2.** Andrews–Cheng assume a correctly specified family with drifting β_n and high-level conditions (B, C, D). Among these is the uniform quadratic expansion of the criterion in a shrinking neighbourhood: exactly the expansion item 1 assumes. They supply rates *given* it. They do not derive it for diffusions.
  - **Gap 3.** Their conditions are high-level. Their applications are discrete-time, including an ARMA(1,1) time-series example. I did not check whether they hold for a continuous record, or for a sampled record of a non-Markov slow variable.
- **LAN for approximate or misspecified models with an O(ε) perturbation in the regime ε√T** [SNIPPET, one search]: nothing found specific to multiscale diffusions. The nearest general frame is local misspecification (Claeskens–Hjort, already in `notes/literature/`). It holds the model fixed and lets the misspecification shrink as n^{-1/2}, which is a different regime from fixed ε.

**Literature outcome.** Every source I found estimates parameters of the limit (averaged or homogenized) coefficients. None computes or bounds the information about a parameter that enters only at O(ε), nor the ε or ε² blocks. NOT FOUND.

### The continuous-record problem: computations
Smallest case: the linear pair dx = (−κx + bz)dt + √(2D)dW with a deterministic fast sector, dz = −γ(z − ax)dt (the analogue of Example A). Values κ = 2, a = b = 1, D = 1/2. The method is Whittle information for the stationary Gaussian record of x:
- continuous record: (1/4π)∫(∂ log S)² dω;
- sampled record: per sample, ∫ over (−π, π].

**Pre-registered (written before the first run, in the script docstring):**
- Prior ⟦HAND⟧: for a continuous record, γ²·I_γγ per unit time scales like γ⁻¹ (log-slope −1, order ε per unit log γ). The cause is an O(ε^{1/2}) filtered-noise term in the innovation drift. If the slope is −2, the prior is defeated.
- For a record sampled at fixed Δ with γΔ ≫ 1: the slope is −2. The ratio to the same quantity from the O(ε) effective model (rate (κ−ab)(1−ab/γ), noise D(1−2ab/γ)) tends to 1. A slope other than −2, or a ratio that does not tend to 1, defeats eq:blocks for sampled records in this case.

**Result (run 2026-12-03, `fisher_gamma_scaling.py`).** Every prediction came out as written.
- Continuous: γ²I_γγ went from 1.81e-2 to 7.73e-4 over γ = 10…320. The log-slopes were −0.78, −0.88, −0.94, −0.97, −0.98.
- Sampled, Δ = 0.5: the slopes were −1.24 … −1.96. The full/effective ratio was 0.21, 0.48, 0.70, 0.84, 0.92, 0.96.
- Sampled, Δ = 0.1: the slopes were −0.90 … −1.81. The ratio was 0.06 … 0.87.
- The effective block is reached slowly in γΔ. At γΔ = 5 the full sampled information is a fifth of the effective-model value.

**Second batch (pre-registered in `fisher_efficient.py`, before running).**
- P1: sampled at Δ = 0.5, with κ, c = ab and D as nuisance. The efficient information about γ has slope ≤ −3, i.e. L_⊥ = 0 at O(ε²). A slope of −2 defeats it.
- P2: continuous, D known (quadratic variation), κ and c as nuisance. The efficient slope stays at −1. A slope of −2 or less defeats it.
- P3: continuous, with fast noise in the averaging scaling (dz = … + √(sγ)dW', s = 1). The slope stays at −1.

**Result (run 2026-12-03).**
- P2: the slopes were −0.81 … −0.99. Efficient information was 3.87e-4 at γ = 320, about half of I_γγ.
- P3: the slopes were −0.91 … −0.99 for I_γγ, and −0.92 … −0.99 for the efficient information.
- P1: efficient information was 1.7e-7 at γ = 10 (I_γγ is 1.0e-2). From γ = 20 on it was below the numerical floor (about 1e-11); the same held with fast noise.
- Descriptive scan, Δ = 0.5, γΔ = 2 to 7 (`fisher_sampled_fine.py`): γ²·I_eff was 3.1e-4, 2.5e-5, 2.0e-6, 1.7e-7, 1.5e-8, 1.5e-9. That is a fall of 12.5 to 10.5 per unit of γΔ, while γ²I_γγ falls only from 2.1e-2 to 6.9e-3.
- So L_⊥ is not of order ε² here. It falls faster than any power in this range. ⟦HAND, unverified⟧: this is consistent with e^{−2γΔ} times a slowly varying factor, from the fast AR root e^{−γΔ} of the sampled ARMA(2,1).

**Independent confirmation of the continuous-record order (`fisher_girsanov_check.py`, pre-registered: agreement with Whittle within 1%; a disagreement above 5% defeats).** This route shares nothing with Whittle.
- With a deterministic fast sector, z_t is a functional of the x path. By Girsanov, I_γγ = b²E[w²]/(2D) with w = ∂_γz, dw = −γw dt − (z − ax)dt. E[w²] comes from the stationary Lyapunov equation of (x, z, w).
- Result: γ²I = 1.8116e-2, 5.7372e-3, 1.5289e-3, 7.7278e-4 at γ = 10, 40, 160, 320. These equal the Whittle values to four digits.
- The hand leading order a²b²/(4γ³) gives γ²I = 7.81e-4 at γ = 320, within 1.1%.
- The state-space sampled code at Δ = 0.01 gives 1.808e-2 at γ = 10 (γΔ = 0.1), against the continuous 1.812e-2 (pre-registered: within 10%). At γ = 40 it gives 5.64e-3 against 5.74e-3. So the sampled and continuous codes agree where they should.

**Hand explanation ⟦HAND⟧.** S(ω) = 2D/|iω + κ − abγ/(iω+γ)|².
- In the band r ≪ ω ≪ γ (r = κ−ab), abγ/(iω+γ) ≈ ab(1 − iω/γ). So S ≈ 2D(1 − 2ab/γ)/ω² = 2D_eff/ω².
- For ω ≫ γ, S → 2D/ω².
- So the apparent diffusion crosses over from D_eff to D near ω ~ γ. On that band ∂_γ log S ~ ab/γ², and the band has width ~γ. Hence I_γγ ~ a²b²/γ³, i.e. γ²I ~ 1/γ.
- A record sampled at Δ cuts the band at ω ~ 1/Δ. That gives ~1/(Δγ⁴), slope −2.
- This short argument explains the probes. So they are withdrawn as evidence beyond this case. The mechanism is general, though: a record that resolves frequencies up to ~1/ε sees D_eff ≠ D. On a continuous record the effective model of eq:leakynoise is mutually singular with the true law, because its quadratic variation is wrong. The Kutoyants computation in Example A is therefore the information of a model the record would reject at fine resolution.
- In the time domain the same thing appears. Given the path of x, z_t − ax_t = −a∫e^{−γ(t−s)}dx_s carries a noise part of size √(D/γ). The innovation drift therefore has an O(ε^{1/2}) fluctuating term, and its γ-derivative is O(γ^{−3/2}). These are the same orders.

### What a hand derivation gives, and what is open
- **Owned:** the reduced block (Papavasiliou et al. Thm 3.10, continuous data, sequential limits). Also, given the expansion, the rates (Andrews–Cheng Thm 3.2, under their high-level assumptions).
- **Formal, sampled at ε ≪ Δ ≪ 1 ⟦HAND, unverified⟧.** Condition on (x_s, z_s). Then E[f(x_{s+Δ})] = e^{ΔL_eff}f + εΦ(x_s, z_s)·∇e^{ΔL̄}f + (a layer of order e^{−Δ/ε}) + O(ε²).
  - Given the sampled past, the law of z_s differs from ν_{x_s} by O(ε^{1/2}) in Example A (the filtered noise). So the Φ term is O(ε^{3/2}).
  - The per-step score is then the effective-model score + O(ε^{3/2}), and the kernel block is ε²L + O(ε^{5/2}).
  - This is unproved: it needs a bound on the conditional law of z given the sampled past. That is a filtering-stability statement. Imkeller et al. on homogenized filters (Ann. Appl. Probab. 2013) is recalled as a lead, not searched this session.
- **Bias when the effective model is fitted instead of the full one ⟦HAND, unverified⟧.** The drift error is O(ε²), so the bias in a kernel coordinate is O(ε²)/ε = O(ε), against a standard error of 1/(ε√T). The bound is attainable by the effective-model estimator only when 1 ≪ ε√T and ε²√T ≪ 1.
- **Against the estimator study** (`notes/estimator_plan.md`, outcomes 2026-11-21 to 2026-11-23, read here).
  - What it observed: at γ = 60, T = 4.8·10⁶, Δ = 0.2 (γΔ = 12), the effective-model fit overestimated u = c² by +29.9% ± 1.2% (pooled, 140 replicates). At Δ = 0.5 the bias was −1.3% ± 1.2%. The +10% crossing sat at Δ = 0.351 (γ = 30) and Δ = 0.301 (γ = 60), a ratio of 0.86. From Δ = 0.6 on the bias was negative. The spread matched the bound at Δ = 0.5 (ratios 0.82 to 1.15).
  - My ε²√T argument: at γ = 60, ε²√T ≈ 0.61, so that cell is not in the regime ε²√T ≪ 1. But the argument predicts a bias that does not depend on Δ at fixed γ. The study's bias depends strongly on Δ, so the argument does not explain it.
  - The slow approach in γΔ seen in the linear pair (full/effective information ratio 0.48 to 0.87 at γΔ of 10 to 32) is qualitatively in the right direction: short Δ is further from the effective model. But the study found the usable interval does not shrink like 1/γ, and my linear ratios are not a function of γΔ alone either. Neither candidate is confirmed.
  - So the sampled Example A already shows an O(1) bias at γΔ = 12 that the ε-expansion does not account for. The smallest open case must specify Δ: whether eq:blocks holds for Example A sampled with Δ fixed and γ → ∞, and at what γΔ it becomes usable.
- **Smallest case still open:** Example A (nonlinear, deterministic or noisy fast sector), sampled at ε ≪ Δ. Open there:
  - whether L_⊥ > 0 at O(ε²), i.e. whether the x⁵ part survives regression on (x, x³) under the *sampled* likelihood rather than the continuous-time Kutoyants formula;
  - whether the full-model information matches ε²L_⊥ as γΔ → ∞.

  The linear pair cannot decide this, because there L_⊥ = 0.

### What this means for the paper (assessment only; not to propagate before a hostile check)
- The paper already hedges in two places. l.541: I_1 is "the information per unit length of what is recorded, at its sampling". l.801: "a record finer than 1/γ sees the filtered fast fluctuations directly". But eq:blocks and eq:leakrate carry no sampling condition and name no coordinate.
- They need a sampling hypothesis (ε ≪ Δ) and a named coordinate (log γ in Example A).
- For a continuous record, or Δ ≲ ε, the kernel block is larger: order ε rather than ε² in the linear case. It comes from the fine-scale crossover, which the effective model does not describe.
- §5.1's sentence "A record long enough … resolves a functional in the approximate grade at the rate the leak sets" is supported only at coarse sampling.
- Example A's 7.5% L_⊥ share is a continuous-time drift computation. Under the sampled likelihood it is unchecked.
- Bearing on the why: what a reduced description hides is not a fixed set. It depends on the resolution of the record as well as its length. At fine resolution the hidden coordinate is seen through the crossover between two apparent noise levels, not through the corrected slow drift.

## Item 2. Conjecture 1

### The conjecture as written (core.tex l.716–724)
L_eff = [F̄ + ε(⟨F·∇ₓΦ⟩ + D⟨ΔₓΦ⟩)]·∇ + [D + ε(⟨F⊗Φ⟩^sym + 2D⟨∇ₓΦ⟩^sym)]:∇², with Φ = (−L₀)⁻¹(F − F̄) centred and averages in ν_x. Derivation: `notes/conjecture1_leaky_correction.md`.

### Literature
- **Pavliotis, Stuart 2008, *Multiscale Methods*** (author's draft PDF from the author's page, page numbers of the draft) [READ].
  - Ch. 10, Result 10.1 and Remark 10.2: averaging at O(1) only, including slow noise.
  - §10.4: derivation to v₀ only.
  - §10.7: the slow-noise averaging problem "is a subcase of the set-up we consider in the next chapter … setting f₀ = 0 … identifying ε here with ε² in that chapter". At that identification the f₀ terms vanish, so it gives nothing at O(ε).
  - Ch. 11, eqs (11.2.1)–(11.3.5), Result 11.1 (homogenization, ⟨f₀⟩ = 0): F = ⟨f₁ + (∇ₓΦ)f₀⟩, AAᵀ = ⟨ααᵀ⟩ + ½(A₀ + A₀ᵀ), A₀ = 2⟨f₀⊗Φ⟩.
  - §11.8: the bibliography for the perturbation approach points to Papanicolaou and to Khasminskii, and to Mori–Zwanzig projection then power series in ε (refs [155, 154] there). No O(ε) correction to *averaging* is stated, and no error bound at that order.
- **Bo, Celani 2017, Phys. Rep. 670 (arXiv:1612.04999)** [READ, §3.1].
  - Eqs (94)–(98): the O(ε) effective generator, but only when the averaged drift and diffusion vanish. Drift U = ⟨u·∇(−M⁻¹u)⟩ and diffusion ⟨u(−M⁻¹u)⟩, which is P–S 11.1.
  - After (97): "in general, the effective equation will contain derivatives of ρ of order higher than 2 … if the diffusion coefficient of the slow variable … does not depend on the fast variable y, the higher-order derivatives vanish". In their centred case they add that the dynamics is Markov at order ε only without slow noise.
  - No F̄ ≠ 0 combined case, no error bound.
- **Majda, Timofeyev, Vanden-Eijnden 2001, CPAM 54** (open copy, math.uh.edu/~ilya/papers/cpam00.pdf) [READ, §4.4].
  - Backward equation −∂_sρ = ε⁻²L₁ρ + ε⁻¹L₂ρ + L₃ρ with PL₂P = 0, i.e. the centred (homogenization) scaling.
  - Effective operator (4.31): PL₃P − PL₂L₁⁻¹L₂P, justified by Kurtz 1973 (Thm 4.4) at leading order.
  - §5 handles PL₂P ≠ 0 only for skew-symmetric fast-wave terms, by time averaging.
  - No O(ε) correction to an averaged drift F̄ ≠ 0 with slow noise.
- **Legoll, Lelièvre 2010, Nonlinearity** (arXiv:0906.4865) [READ-summary, grep]: effective dynamics by conditional expectation, with error estimates on time marginals at leading order. Not this.
- **Not checked this session:** Givon–Kupferman–Stuart 2004 (no verified open copy found), Hairer–Pavliotis 2004, Papanicolaou 1976.
- **Kifer; Bakhtin–Kifer** [SNIPPET; Kifer 2021 READ]. Kifer 2003, Stoch. Dyn. ("L² diffusion approximation for slow motion in averaging"), and Bakhtin–Kifer 2004, PTRF 129 ("Diffusion approximation for slow motion in fully coupled averaging") [SNIPPET]: a diffusion with noise √ε (Hasselmann's equation) approximates the slow motion in L² better than the averaged motion. The exact drift, and whether an O(ε) drift correction is included, were not seen. Kifer, arXiv:2105.01940 [READ, abstract and §1]: homogenization scaling, strong L^p bounds of order ε^δ. It does not give the O(ε) averaging generator.
- **Khasminskii, Yin 2004, SIAM J. Math. Anal. 35, "On averaging principles: an asymptotic expansion approach"** [SNIPPET: title, and citing papers describing an ε-expansion of the Kolmogorov equations]. Also Khasminskii–Yin, "Asymptotic series for singularly perturbed Kolmogorov–Fokker–Planck equations", SIAM J. Appl. Math. [SNIPPET, OSTI abstract: "asymptotic expansions" for singularly perturbed KFP equations]. **These are the most likely owners of the error bound. Unread, paywalled.**
- **Weak-order-1 averaging** [SNIPPET]: e.g. Fu–Wan–Liu–Liu, arXiv:1802.00903 (abstract READ): |E f(x_t) − E f(X̄_t)| = O(ε), proved by expanding the Kolmogorov equation. These bound the O(1) error; the O(ε) coefficient sits inside their proofs and is not stated as a generator.
- **Bréhier 2021** (arXiv:2104.14196) [READ-summary]: averaging of the diffusion coefficient, O(1). Not this.
- **Lammert 2019** (arXiv:1905.07768) [READ-summary]: velocity models, homogenization-type. Not this.
- **van Kampen 1985, Phys. Rep. 124, 69–160, "Elimination of fast variables"** [SNIPPET]: a systematic expansion in the time-scale ratio, described by citing papers. It is a plausible formal owner of the combined case. Unread.

### Term-by-term comparison with Pavliotis–Stuart Result 11.1 ⟦HAND⟧
Formal map: put the averaging problem in P–S 11.2.1 form with f₀ ↔ √ε(F − F̄). A direct transcription of 11.1 gives an O(ε) correction ε⟨(F−F̄)·∇ₓΦ⟩·∇ + ε⟨(F−F̄)⊗Φ⟩^sym:∇².

| Conjecture term | In P–S 11.1 form? | Note |
|---|---|---|
| ε⟨F⊗Φ⟩^sym:∇² | yes | equals ε⟨(F−F̄)⊗Φ⟩^sym since ⟨Φ⟩ = 0; P–S give ½·½(A₀+A₀ᵀ) = ⟨f₀⊗Φ⟩^sym |
| ε⟨(F−F̄)·∇ₓΦ⟩·∇ | yes | P–S F₀ = ⟨(∇ₓΦ)f₀⟩ |
| ε F̄·⟨∇ₓΦ⟩·∇ | **no** | from the O(1) part F̄·∇ of L₁ acting on u₁; nonzero because ⟨∇ₓΦ⟩ ≠ ∇ₓ⟨Φ⟩ = 0 |
| εD⟨ΔₓΦ⟩·∇ | **no** | slow noise is O(1) in L₁ here, but sits in L₂ in P–S, which is too low an order to meet Φ |
| 2εD⟨∇ₓΦ⟩^sym:∇² | **no** | same origin; the cross term |

**Which is right, checked on linear pairs (exact, sympy).**
- (a) Existing `notes/check_averaging_correction.py`, Test 1 (slow noise, deterministic fast sector). ν_x is a Dirac mass, so the P–S-form terms are zero there. The whole correction comes from the three "no" rows.
  - Exact: P_xx = D/(κ−ab)·(1 − ab/γ).
  - Conjecture: D(1 − 2ab/γ)/((κ−ab)(1 − ab/γ)), equal through relative O(1/γ).
  - Direct transcription of 11.1: D/(κ−ab), which misses the −ab/γ.
  - Without the cross term: +ab/γ, the wrong sign.
- (b) New, `check_conj_linear_scaled.py`: fast noise in the true averaging scaling, dz = −ε⁻¹(z − ax)dt + √(s/ε)dW'. This tests ⟨F⊗Φ⟩ at the same order as the others.
  - Pre-registered (2026-12-03, before running): the conjecture is defeated if the exact stationary Var(x), or the exact slow eigenvalue, differs from the conjecture at O(ε).
  - Result: the exact Var to O(ε) is (2D − 2Dabε + b²sε)/(2(κ−ab)), and the conjecture gives the same (difference 0). The exact slow rate to O(ε) is (κ−ab)(1 − εab), as predicted.
  - For a one-dimensional Gaussian Markov reduction these two numbers fix drift and diffusion. So the linear case is checked in full at O(ε).
  - D⟨ΔₓΦ⟩ is zero on linear pairs. Only the Example A Monte Carlo (`check_exampleA_density.py`, coefficient 3abσ²x/γ) tests it. That check is statistical and uses one example.

### Missing hypothesis ⟦HAND⟧
If the slow noise depends on z, D = D(x, z), then L₁ − L̄₁ contains (D − D̄)Δ. So u₁ gains a term ΨΔu₀ with Ψ = (−L₀)⁻¹(D − D̄). The O(ε) solvability then carries ⟨FΨ⟩·∇Δu₀ and ⟨DΨ⟩Δ²u₀: third- and fourth-order terms. ⟨DΨ⟩ = ⟨(D−D̄)Ψ⟩ ≥ 0 is the integrated autocovariance of D and is generally nonzero. So the O(ε) generator is not a diffusion generator. This agrees with Bo–Celani after their eq. (97).
**The conjecture needs "D does not depend on z".** D = D(x) is fine: the term ⟨Φ⟩·(D:∇²∇u₀) vanishes.

### What "the generator to O(ε)" should state ⟦HAND, unverified⟧
The slow process is not Markov, so the conjecture is a statement about one-time marginals. The multiscale expansion with an initial layer gives
E[f(x_t) | x₀, z₀] = e^{tL_eff}f(x₀) + εΦ(x₀,z₀)·∇(e^{tL̄}f)(x₀) + ε w(t/ε; x₀, z₀) + O(ε²).
The layer w solves ∂_τw = L₀w, with w(0) = −Φ·∇f. The condition that the layer decay forces ũ₁(0) = 0.
For z₀ ~ ν_{x₀}, both ε terms average to zero, since ⟨Φ⟩ = 0 and L₀ preserves the ν-average. Candidate statement: sup_{t≤T}|E f(x_t) − e^{tL_eff}f(x₀)| ≤ C_T ε², for smooth f and z₀ ~ ν_{x₀}.
A separate formal adjoint expansion gives the stationary marginal: L̄*p₁ + A*p₀ = 0 with A = ⟨L₁(Φ·∇)⟩. This is the O(ε) stationary density of L̄ + εA, which is what the Monte Carlo checks test.
Neither statement covers multi-time (path) laws. Item 1 shows those differ at O(ε^{1/2}) given the past.

### Smallest case still open
The rigorous bound at O(ε², finite T) even for a one-dimensional slow variable with a non-Gaussian fast sector and ν_x depending on x, e.g. Example A with an OU fast sector. Example A with a deterministic fast sector is a degenerate fast process, outside the Fredholm setting of P–S Ch. 10–11. For its drift, slow-manifold (Fenichel) theory is the likely owner; that is recalled, not checked this session. Nothing I found covers the noisy case.

## Library sources (non-open-access) that would settle the open parts
1. Khasminskii, Yin, "On averaging principles: an asymptotic expansion approach", SIAM J. Math. Anal. 35(6) (2004) 1534–1560. DOI 10.1137/S0036141002403973. Most likely owner of an O(ε) expansion with error bounds.
2. Khasminskii, Yin, "Asymptotic series for singularly perturbed Kolmogorov–Fokker–Planck equations", SIAM J. Appl. Math. DOI 10.1137/S0036139994270085.
3. Khasminskii, Yin, "On transition densities of singularly perturbed diffusions with fast and slow components", SIAM J. Appl. Math. DOI 10.1137/S0036139995282906 (DOI from a Bohrium listing [SNIPPET]).
4. Bakhtin, Kifer, "Diffusion approximation for slow motion in fully coupled averaging", Probab. Theory Relat. Fields 129 (2004). DOI 10.1007/s00440-003-0326-7.
5. Kifer, "L² diffusion approximation for slow motion in averaging", Stoch. Dyn. 3 (2003). DOI 10.1142/S0219493703000693.
6. van Kampen, "Elimination of fast variables", Phys. Rep. 124 (1985) 69–160. DOI not confirmed in a search result; look it up at the publisher.
7. Pavliotis–Stuart 2008, the published book (Springer TAM 53), for page locators. The draft read here is from the author's page.

Item 1 has no library source that I would expect to settle it: none of the leads concerns information about O(ε) parameters.

## Bearing on the why
A reduced view is correct to leading order, and its first correction is computable. But how much of the hidden part a record reveals is set by the record's resolution. In the cases checked, the hidden coordinate shows up where the record sees two noise levels disagree, not where the slow law is corrected. The local view and the fine view disagree, and that disagreement is what a record can read.
