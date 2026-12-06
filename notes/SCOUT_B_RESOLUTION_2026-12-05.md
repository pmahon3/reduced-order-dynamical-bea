reviewed: false

# Scout B: is the sampling-resolution information result owned? (2026-12-05)

Scope: hostile prior-art search for the four claimed results (continuous / Δ ≲ ε order ε; fixed Δ ≫ ε order ε², ε⁴, exp-small; per-pair order ε² with zero at τ₀ ≈ 4.5ε²; nonlinear pitchfork example with effective-equation formula).
Sources of the claims read: `BLOCKS_REVERSAL_CHECK.md` §4 (verdict and corrected statement), `EXAMPLE_A_COARSE_REVERSAL_CHECK.md` §§1-3, `REDUCTION_MAPPING_SECOND_READ_2026-12-03.md` (verdict table, S8 and S8-zero rows), and grep of `REDUCTION_MAPPING_C_2026-12-03.md` for the τ₀ passages (lines 188-201, 301-306).
Effort: about 14 web searches, 8 fetches, plus the shelf PDFs converted with pdftotext. Search tools return snippets and summaries by a small model, so most items below are [SNIPPET] or [READ-abstract], not full reads. "Not found" means not found in this budget, not absent.

Marks: [READ] full or targeted passage read from text; [READ-abstract] abstract/landing page only; [SNIPPET] search-result text only.

## 1. What each shelf/web item says about the fast scale

| Item | Mark | Locator | Does it estimate the fast scale γ (or ε), or give Fisher information against Δ? |
|---|---|---|---|
| Pavliotis-Stuart 2007, "Parameter estimation for multiscale diffusions" (shelf `literature/pavliotis_stuart_2007/`, arXiv math/0603668) | [READ-abstract]; grep for "information", "estimat... ε": 0 hits | abstract | No. Estimates homogenised (slow) coefficients; shows MLE fails if sampled too finely, works when subsampled. ε is taken as given. No Fisher information. |
| Papavasiliou-Pavliotis-Stuart 2009 (shelf, arXiv 0806.3248) | [READ-abstract]; grep: no Fisher | abstract | No. MLE for drift of fast/slow systems, model/data mismatch at small scales. |
| Krumscheid-Pavliotis-Kalliadasis 2013 (shelf, arXiv 1111.1916) | [READ] one passage, l. 1300-1318 of text | §3.2 intro | No. Estimates effective coefficients; says "ε is unknown" only to mean the method does not need it. |
| Kalliadasis-Krumscheid-Pavliotis 2015 (shelf, arXiv 1409.1787) | [READ-abstract]; grep: no Fisher | abstract | No. Coarse-grained model from slow observations. |
| Abdulle-Garegnani-Pavliotis-Stuart-Zanoni 2021, filtered data (shelf, arXiv 2009.13457); Abdulle-Pavliotis-Zanoni 2022 (arXiv 2104.10587) | [READ-abstract] and [SNIPPET] | abstract | No. Slow drift only. Treats two sampling regimes (rate independent of / dependent on ε); condition on δ vs ε for bias. No information bound. |
| Azencott-Beri-Jain-Timofeyev (CMS 2013, "Sub-sampling and parametric estimation for multiscale dynamics"; Azencott-Beri-Timofeyev JOSS 2010) | [SNIPPET] | search result; pdfs at math.uh.edu/~ilya/papers/azbejati_cms13.pdf, azbeti_joss10.pdf | No fast-scale estimation found. Method is ε-free: reads a curve of estimates across sampling intervals to subsample. Slow parameters only. Not read beyond snippet. |
| Papavasiliou 2010, "Coarse-grained modeling of multiscale diffusions: the p-variation estimates" (arXiv 1002.3241) | [READ] §"Estimating the scale separation variable ε", l. 1476-1600 of text | pdftotext of the arXiv PDF | Closest to estimating ε. A heuristic: with T = ε^α, compare p-variation estimators σ̃_p and pick p̂, then α̂ = 2 - p̂. It is a path-statistic heuristic on a fully observed fast-oscillating coordinate, with no likelihood, no Fisher information and no dependence on a sampling interval. Not an owner of results 1-4. |
| Gailus-Spiliopoulos (arXiv 1504.07645, "Statistical inference for perturbed multiscale dynamical systems") | [READ-abstract] | abstract | No. Small-noise limit; MLE limiting variance of "a parameter of interest"; fast scale not named. |
| Papanicolaou-Spiliopoulos (arXiv 1607.06158, dimension reduction, partially observed multiscale) | [READ-abstract] | abstract | Not decided from the abstract. Reduced-dimension estimation of unknown parameters; no sampling-interval information statement visible. |
| Lindner et al. 2026 (arXiv 2606.13615), data-driven subsampling rates | [READ-abstract] | abstract | No. Chooses subsampling rate by run lengths; avoids ε. |

Finding for the first group: none of the multiscale-estimation papers targets γ. All treat the fast scale as a nuisance to be averaged or filtered out, which is the "direction the slow model forgets". Within what was read, nothing gives Fisher information for γ against Δ.

## 2. Other fields

| Item | Mark | Locator | Bearing |
|---|---|---|---|
| Aït-Sahalia-Mykland (RFS 2005, NBER w9611), "How often to sample a continuous-time process in the presence of market microstructure noise" | [SNIPPET]/[READ-abstract] of NBER page | nber.org/papers/w9611 | Same shape of question for a different object: information about the noise-free volatility as a function of the sampling interval, with a finite optimal frequency when noise is ignored, and "sample as often as possible" when noise is modelled. The fast component there is iid noise (MA(1) in returns), not a mean-reverting hidden coordinate, and the target is the slow volatility, not the fast scale. Overlap in structure, not in result. Full text unread. |
| Zhang-Mykland-Aït-Sahalia 2005 (JASA, NBER w10111) | [SNIPPET] | nber.org/papers/w10111.pdf | Estimator for the slow quantity; the noise variance is a by-product. No Fisher information for the fast scale. |
| Aït-Sahalia-Yu 2009 (arXiv 0906.1444) | [SNIPPET] | search result | Decomposes volatility into fundamental and noise parts. Noise is iid. |
| Gobet 2002 (Ann. IHP 38(5):711-737, LAN for ergodic diffusions with discrete observations; on the Compass shelf as `gobet_2002_lan_...pdf`) | [SNIPPET] on this pass | numdam AIHPB_2002__38_5_711_0 | Full observation of a diffusion, not a partially observed pair. |
| Gloter-Gobet 2008 (LAMN for integrated diffusions, arXiv 0707.0257) | [SNIPPET] | search result | States that discrete sampling of only the first d components of a multidimensional process is left to future work. This is the partial-observation case of the setting here and it is flagged open there (2008). Later work not checked. |
| Gaudlitz-Gökalp 2026 (arXiv 2606.30443), partially observed fully coupled 2-d OU | [READ-abstract] | abstract | Continuous record, T → ∞, LAN and efficiency for the coupling parameter in the observed drift. Neighbour of the setting (2-d OU, one coordinate observed), not about the fast scale or about Δ. |
| Kutoyants 2019 (hidden ergodic OU, Stat. Inference Stoch. Process.); arXiv 2304.08857 | [SNIPPET] | search results | Hidden OU with continuous observation. Not read. |
| Browning et al. 2025 (arXiv 2503.19241), structural identifiability of partially observed linear SDEs | [READ-abstract] | abstract | Differential-algebra identifiability for a general 2-d OU with one coordinate observed. Structural, from moments; abstract does not mention Fisher information or sampling intervals. |
| Brockwell-Lindner 2019 (JTSA 40:163-181, "Sampling, embedding and inference for CARMA processes") | [SNIPPET] | search result | Sampling-structure results (sampled CARMA as ARMA), inference with an information matrix. Whether it gives information against Δ unread. |
| Phillips 1973; Hansen-Sargent; Brockwell classical aliasing | not located | | Not found by the searches. Aliasing and identifiability of sampled CAR(2) is known (EPFL: non-uniqueness of under-sampled CAR(2) has measure zero in pole plane; [SNIPPET]). That is identifiability, not Fisher information against Δ. |
| Fisher information of two-timescale Markov generators (arXiv 1409.4193) | [SNIPPET] | search result | Fisher matrix for decay modes with two timescales, on Markov jump generators. Different object; not read. |
| EEG vs fMRI time-constant identifiability | [SNIPPET] | Jansen-Rit inference, arXiv 2406.05002 | Time constants recoverable from simulated EEG, partial identifiability. Qualitative; no information-against-Δ law. |

## 3. Textbook background that probably owns part of the method (⟦HAND⟧, unverified, not a search finding)

- For a stationary Gaussian record the Fisher information is given by the Whittle formula: continuous record, (T/4π)∫(∂_θ log f)² dλ; sampled at Δ, the same with the aliased spectral density, and T/Δ points. (Whittle; Dzhaparidze; Brockwell-Davis.) If so, the continuous-record order ε is a consequence of where ∂_γ log f is supported (frequencies of order γ), and the fixed-Δ orders come from the aliased density. The claimed results would then be a computation inside a known framework, not a new framework. I have not run this from the formula; the notes' numerical routes are independent of it.
- A pair of Gaussian values with parameter map θ ↦ (c₀, c_τ) has singular information wherever the Jacobian vanishes. A fold of the map is then a zero of information by the chain rule. This explains the τ₀ zero as a general fact. What is specific is its location (γ²τ₀ → 4.5 at B = 0) and its dependence on which coordinates are known.

## 4. Per-result list

Format: nearest owner | status | owned / partly / not found.

1. **Continuous record or Δ ≲ ε: information of order ε per unit log γ.**
   Nearest owner: the Whittle / continuous-record spectral Fisher information (textbook; ⟦HAND⟧ link above). For a hidden fast OU there is no paper found that states the order. Gaudlitz-Gökalp 2026 (2-d OU, one coordinate observed, LAN) is the nearest published setting, but for the coupling parameter in the observed drift. | [READ-abstract] / [SNIPPET] | **Partly** (method owned, statement not found).
2. **Fixed Δ ≫ ε: order ε² (σ known), ε⁴ (σ unknown), exponentially small (second hidden coordinate); constant grows like 1/Δ, meets continuous order at Δ ~ ε.**
   Nearest owner: Aït-Sahalia-Mykland for the structure "information about a fast component as a function of the sampling interval, with a crossover"; Pavliotis-Stuart and Abdulle et al. for the observation that sampling interval relative to ε decides what is estimable (slow parameters only). Nothing found stating these orders for γ. | [SNIPPET]/[READ-abstract] | **Not found** as stated; the crossover structure is **partly** owned by analogy (microstructure noise).
3. **Per delay pair: ε² on both sides of τ ~ ε; (τ/ε)⁴ below ~2.7ε; zero at τ₀ ≈ 4.5ε² (fold).**
   Nearest owner: none for the pair law with a hidden fast coordinate. The fold-implies-zero step is a general fact (§3). Searches for a "blind lag" or information zero in sampled OU/CARMA found nothing. The aliasing literature for CAR(2) gives identifiability failures at isolated pole configurations, a different object. | [SNIPPET] | **Not found** (the fold mechanism is general; the specific numbers are unowned as far as searched).
4. **Nonlinear slow-fast pitchfork: same orders; effective-equation formula for the coarse record differs from the naive drift-only formula.**
   Nearest owner: the homogenisation/averaging literature (Pavliotis-Stuart, Papavasiliou-Pavliotis-Stuart, Abdulle et al.) supplies the effective equation and the fact that drift-only (MLE on the slow drift) is biased at fine sampling. None gives Fisher information for γ. The Example A reversal check shows the display is the correct drift-only continuous formula and that the sampled record with γ in drift and noise gives 0.13-0.34 of it (EXAMPLE_A_COARSE_REVERSAL_CHECK §3), checked by a second numerical route. | [READ] shelf abstracts, [READ] reversal check | **Not found** for the Fisher-information claim; the effective-equation ingredient is **owned**.

## 5. Overall verdict

Not found as a stated result, but not cleared. In the multiscale-estimation literature on the shelf and the web (Pavliotis-Stuart through Abdulle-Pavliotis-Zanoni, Azencott et al., Krumscheid et al., Gailus-Spiliopoulos), no paper estimates γ or gives its Fisher information against Δ; all treat the fast scale as something to average out. The one ε-estimator found (Papavasiliou 2010, p-variation heuristic) has no likelihood and no information analysis. Two neighbours own the machinery or the shape: the Whittle/aliased-spectrum information formula (for results 1-2, by ⟦HAND⟧ argument not yet confirmed from a source) and Aït-Sahalia-Mykland (information against sampling interval with a fast iid noise component). The honest reading is: a computation in a known framework applied to an object (a hidden mean-reverting fast coordinate, the fast scale as target) that the multiscale literature has not treated. That reading is conditional on the unread sources in §7.

## 6. What remains unowned (precisely, conditional on §7)

- The order of Fisher information for the fast rate γ of a hidden OU coordinate, from the x-record of a linear slow-fast pair, as a function of Δ: ε per unit log γ continuous or Δ ≲ ε; ε² at fixed Δ ≫ ε with σ_x known; ε⁴ with it unknown; exp-small with a second hidden coordinate; and the 1/Δ growth of the constant.
- The per-pair (x(t), x(t+τ)) information law: ε² on both sides of τ ~ ε, (τ/ε)⁴ below ~2.7ε, and the exact zero at τ₀ ≈ 4.5ε² with its dependence on D_x and u known.
- The nonlinear (pitchfork) coarse-record information with the effective-equation formula, and the numbers 0.13-0.34 relative to drift-only.
- Not claimed as unowned: the effective equation itself, the fact that fine sampling breaks slow-parameter MLE, the aliased-spectrum framework, fold implies singular information.

## 7. Sources a NOVEL verdict still needs read beyond abstract

1. Aït-Sahalia-Mykland 2005 (RFS 18:351-416 / NBER w9611): Fisher information vs Δ for the noise and volatility parameters; check whether a hidden mean-reverting component is treated.
2. Aït-Sahalia-Mykland 2003 (Econometrica, "The effects of random and discrete sampling when estimating continuous-time diffusions") and Aït-Sahalia-Mykland-Zhang 2005 (microstructure noise with dependent noise): information loss from sampling; any AR(1) noise case would be the nearest.
3. Brockwell-Lindner 2019 (JTSA 40:163-181) and Brockwell-Ferrazzano-Klüppelberg (high-frequency sampling of CARMA): whether the sampled-CARMA information matrix against Δ is given, and in what limit.
4. Gloter-Gobet 2008 (arXiv 0707.0257) and anything citing its "first d components" open remark: partially observed hypoelliptic diffusions, discrete sampling, rates. The later hypoelliptic LAN literature (Gloter, Jacod, Ditlevsen-Samson) was not searched.
5. Azencott-Beri-Jain-Timofeyev 2013 and Azencott-Beri-Timofeyev 2010 full text (math.uh.edu): the OU-pair examples; check if any quantity about the fast rate appears.
6. Papanicolaou-Spiliopoulos (arXiv 1607.06158) full text: which parameters are estimated and at what rate.
7. Whittle/Dzhaparidze continuous-record spectral information (textbook) and Gaussian CAR(p) discrete-time Fisher information (Hansen-Sargent 1983; Phillips 1973 not located): to confirm or kill the §3 ⟦HAND⟧ link.
8. Kutoyants 2019 and arXiv 2304.08857 (hidden ergodic OU), Gaudlitz-Gökalp 2026 full text: LAN rates for partially observed OU, any dependence on the fast rate or sampling.
9. Gobet 2002 (on the shelf) is not directly relevant (full observation). Low priority.
10. Not searched: stochastic-thermodynamics literature on hidden fast states beyond the two snippets above (arXiv 1309.2226, 1409.4193); time-scale identifiability in neuroscience beyond the EEG snippet.
