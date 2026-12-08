reviewed: false

# Scout: the work after Forchini–Hillier 2005 and Pötscher 2002 (2026-12-08)

One literature scout (sonnet), asked for a map of where the frontier lies on one question, not for a novelty verdict.
Its report is below as returned. Nothing in it has been checked by a second reader, and nothing from it is in the
paper. Its access labels say how each statement was obtained; statements marked abstract, snippet or summary are
pointers, not facts.

The question put to it: how well data fix a claim g(θ), measured by the condition number of the functional, when the
near-singularity of the information comes from a model reduction with a small parameter ε (blocks (A, εCᵀ; εC, ε²L)),
with orders that depend on the sampling of the record (coarse 1/ε, continuous 1/√ε).

---

## Search report: how well data fix a claim g(θ) when near-singularity comes from slow-fast reduction (rates in ε and sampling)

Access labels used throughout:
- **[PDF-read]**: I viewed the page images myself (pages given).
- **[HTML-summary]**: a small-model summary of the page text, with its character range. Quotes and theorem numbers from these are weaker.
- **[abstract]**: abstract or catalogue record only.
- **[snippet]**: search-result blurb only. Not citable for statements or theorem numbers.

I did not open any source with a login, and I solved no CAPTCHA.

### Names searched
- Condition number / generalised derivative of a functional; Fisher information and ill-posedness; lower risk bound for a functional.
- Weak, nearly-weak and semi-strong identification; nearly singular Jacobian; second-order identification; singular information matrix.
- Slow-fast / multiscale / homogenisation / averaging diffusions; subsampling; filtered data; eigenfunction estimating equations; time-scale separation parameter.
- Hypoelliptic / degenerate / integrated diffusions; LAMN for hidden processes; CARMA high-frequency sampling; aliasing (Phillips).
- Sloppy models / model manifold boundary; prediction profile likelihood; practical identifiability under quasi-steady-state / singular-perturbation reduction.
- Closely spaced exponentials / statistical resolution limit.
- Goal-oriented optimal experimental design; Bayesian numerical homogenisation.

### Sources checked
- Econometrics and statistics: Han–McCloskey, Andrews–Mikusheva, Antoine–Renault, Rotnitzky et al., Dovonon–Renault, Escanciano, Forchini, Pötscher.
- Applied probability and statistics of SDEs: Gailus–Spiliopoulos (two papers), the filtered-data and eigenfunction papers, Azencott et al., Krumscheid et al., Manikas–Papavasiliou, Gloter–Yoshida, Gloter–Gobet, Ditlevsen–Samson.
- Physics: Quinn et al. review.
- Systems biology: Kreutz et al.
- Inverse problems: goal-oriented OED, Abdulle–Di Blasio.
- Citation lists from Semantic Scholar's API: Pötscher 2002 (68 papers), Gailus–Spiliopoulos 1709.02223 (10 papers). The Han–McCloskey list returned 404 (the cemmap Forchini–Hillier citer list was not available).

### Findings

**A. Closest to the question: the functional / condition-number tradition**

1. **Forchini & Hillier**, "Ill-conditioned problems, Fisher information and weak instruments", cemmap CWP04/05 (5 April 2005), DOI 10.1920/wp.cem.2005.0405. PDF: https://cemmap.ac.uk/wp-content/uploads/2020/08/CWP0405.pdf. [abstract only, via the cemmap page; I did not open the PDF.]
   - Title correction: "Ill-posed Problems and Instruments' Weakness" is a different, earlier item. It is the 2004 Econometric Society Australasian Meetings paper (RePEc 357). I did not open it.
   - The cemmap page lists no journal version. The Southampton eprint pages (80159, 33409) returned 403 or were not opened, so "no journal version" rests on the cemmap page only.
   - Stated result (abstract): modifies Pötscher's oscillation to a generalised derivative of the functional. It links this derivative to Fisher information, identification and condition numbers. It starts parametric and extends to nonparametric models, with the covariance of the efficient influence function replacing inverse Fisher information.
   - Applications named in the abstract: structural equation model, spectral density, variance and precision.
   - Stops (from abstract): no small parameter, and no slow-fast or dynamical model. I could not check dependent data or rates.
2. **Pötscher 2002**, Econometrica 70(3), 1035–1065, DOI 10.1111/1468-0262.00318. [abstract only.]
   - Its Semantic Scholar citer list [API result, titles only] includes Forchini–Hillier 2005, Forchini 2005 and 2009 on unidentified-parameter tests, Escanciano 2016, Canay 2012, Paindaveine et al., Leeb 2005, Müller 2008, and Dufour (identification review).
   - No citer on the list states an order of a condition number or minimax risk in a small parameter that makes the information nearly singular. That statement is from titles only. I did not open these citers.
3. **Escanciano**, "Semiparametric identification and Fisher information", Econometric Theory 38(2), 301–338 (2022); arXiv 1609.06421. [abstract only, via arXiv summary.]
   - Regular identification means positive Fisher information; irregular means zero. It gives a generalised Fisher information.
   - It is about a functional (the finite-dimensional parameter in a semiparametric model). It has no small parameter, no rates in a weakness parameter, and no dynamics.
4. **Forchini**, "Some properties of tests for parameters that can be arbitrarily close to being unidentified", J. Statist. Plann. Inference 139(9), 3193–3199 (2009). [snippet/abstract]
   - Uniformly consistent tests do not exist for weakly identified parameters; similar tests can have type II error up to 1 minus the size. About tests, not about the order of a condition number.

**B. Weak and nearly-weak identification**

5. **Han & McCloskey**, "Estimation and inference with a (nearly) singular Jacobian", Quantitative Economics 10(3), 1019–1068 (2019). Open PDF: https://research-information.bris.ac.uk/ws/files/274881663/Han_McCloskey_2019.pdf [PDF-read: journal pp. 1019–1023 (intro), 1028–1041 (Section 3 and start of Section 4).]
   - The Jacobian of the model restrictions has deficient rank on a known subspace (Assumption ID, p.1028; null-space condition Assumption Jac, p.1029).
   - A reparameterisation (Procedure/Algorithm 3.1, Theorem 3.2, pp.1030–1033) splits the parameters into an always-well-identified part and a part that is unidentified when β=0. Theorem 3.1 (p.1032): the criterion does not depend on the unidentified part when β=0.
   - Local sequences β_n with n^{1/2}β_n → b ∈ ℝ_∞ (p.1040) give weak/nonidentification when ‖b‖ < ∞. Subvectors are rotated; one direction converges at √n and the other is inconsistent (p.1040).
   - Intro (p.1022): the asymptotic size of the standard Wald test for the full vector is 1 under some admissible sequences.
   - Gives uniform inference on one-dimensional subvectors and low-dimensional functions, via data-dependent critical values (abstract and p.1023).
   - Stops: the weakness parameter is β with a √n scaling. It is not a model-reduction ε, and there is no condition-number order. The data assumption is stated through bivariate laws of (W_i, W_{i+m}) (p.1038, fn 16); I did not read the dependence conditions, and no continuous-time sampling is considered.
   - It says "none of them" of the earlier underidentification papers handle near or local underidentification (p.1022). It cites Sargan 1983, Phillips 1989, Choi–Phillips 1992, Antoine–Renault 2009/2012, Andrews–Cheng 2014 and Phillips 2016 as users of rotation arguments (p.1023).
   - Semantic Scholar citer list: request returned 404. Not retrieved.
6. **Andrews & Mikusheva**, "Maximum likelihood inference in weakly identified DSGE models", Quantitative Economics 6(1), 123–152 (2015) (DSpace MIT 1721.1/104014); and "Weak identification in maximum likelihood: a question of information", AER P&P 104(5), 195–199 (2014). [abstract/snippet only.]
   - Score tests for the full parameter, a subvector test exact when nuisance parameters are strongly identified, and the gap between two information estimates as a diagnostic.
   - I did not open the full text. I cannot say whether there is a rate in a weakness parameter or any dependent-data treatment beyond martingale methods.
7. **Antoine & Renault**, "Efficient GMM with nearly-weak instruments", Econometrics Journal 12(S1), S135–S171 (2009); later "GMM with nearly-weak identification", Econometrics and Statistics 30 (2024) 36–59. [snippet only.]
   - Weakness enters as a drift of the moments at rate n^{-δ}, 0 ≤ δ < 1/2, with a rotation of the parameter space. Inference stays standard without knowing δ. Han–McCloskey (p.1023) confirms the rotation approach.
   - Not opened. Whether it covers a functional or subvector rate is unverified.
8. **Rotnitzky, Cox, Bottai & Robins**, Bernoulli 6(2), 243–284 (2000). Project Euclid page returned empty. [snippet only.]
   - Rank p−1 singular information; a reparameterisation gives the last p−1 components a rate faster than √n (the text was cut off).
   - I could not confirm the n^{-1/4} claim or the Bernoulli example. The follow-up Ekvall & Bottai (arXiv 2103.10236) is snippet only.
9. **Dovonon & Renault 2013** (Econometrica 81(6), 2561–2586): degenerate Jacobian at the true parameter, giving a non-χ² J-test. [snippet only.] Dovonon & Hall 2018 (J. Econometrics): not opened. Lee–Chesher 1986, Sargan 1983, Stock–Wright 2000 and Kleibergen: not opened. I cite them only as cited in Han–McCloskey's introduction [PDF-read p.1020–1023].

**C. Slow-fast: parameters of the slow drift only**

10. **Gailus & Spiliopoulos 2017**, "Statistical inference for perturbed multiscale dynamical systems", Stoch. Proc. Appl. 127(2), 419–448; arXiv 1504.07645. [PDF-read: pp.4–7 of arXiv v-current: Conditions 1–2, Theorem 1, Lemma 1, Conditions 3–4, Theorem 2. Theorem 3 and Section 8 [HTML-summary, chars 0–99999 and 99999–end].]
    - Continuous record of the slow component. Small noise √ε, time-scale parameter δ (δ ≤ ε^α for Theorem 3).
    - Only θ in the slow drift c_θ is estimated. The likelihood Z^ε_θ is replaced by the averaged limit Z̄_{θ,θ0}, which involves c_θ only through the integral against the invariant measure μ_x of the fast process (Section 4, eq. (5), p.6). The identifiability Condition 4 is stated on c̄ (p.7).
    - The fast-process coefficients f, τ are fixed and enter only through μ_x. They are never estimated.
    - Theorem 3 (asymptotic normality with scaled moments) and a Fisher information I(θ) free of ε, giving fluctuations of order √ε [HTML-summary only; two summaries disagreed on whether I depends on ε. The PDF pages I read do not show the statement, so treat as unverified].
    - Section 8 (summary): fast-process parameters estimation "seems" feasible but harder, since "the limiting behavior of the MLE may then depend upon the limiting behavior of the ratio ϵ/δ" [HTML-summary; quote unverified in the PDF].
11. **Gailus & Spiliopoulos 2018**, "Discrete-time statistical inference for multiscale diffusions", arXiv 1709.02223v2 (Sept 2018). [PDF-read: pp.1–9 (abstract through the start of Section 4).]
    - Discrete observations of the slow process only, T fixed, Δ = T/n, small noise ε and separation δ.
    - Parameter θ enters b_θ and c_θ (p.2). Both regimes studied: ε/δ → ∞ (homogenisation, with a centering condition) and ε/δ → γ (averaging) (p.1).
    - Condition 5 (identifiability, p.9) is stated on the deterministic limit X̄^θ_{t_k}. So identification is only through the averaged drift coefficient λ̄_θ = (γ b_θ + c_θ) or (∇χ·g + c)_θ, not through fast-scale parameters.
    - Lemma 1 (stated p.2 and p.9): the limiting variance of the minimum contrast estimator tends, as n→∞, to the Cramér–Rao bound of the continuous-data problem. The simplified estimator (SMCE) is not efficient in general.
    - Conditions: Theorem 7 (consistency) needs ε = o(Δ); Theorem 8 (MCE normality) ε = o(Δ²); Theorem 9 (SMCE normality) ε = o(Δ) [HTML-summary of intro; p.2 text agrees]. Authors: "despite our best efforts, we have not managed to relax these assumptions" (p.2). Simulations suggest the conditions may be weakenable.
    - Cites [3]: ε could in principle be estimated from quadratic variation (Remark 4) [HTML-summary only].
    - Stops: only the slow-drift parameter that survives the limit. No fast-scale parameter, no Fisher information for forgotten directions, no condition number of a functional.
    - Citing papers (Semantic Scholar [titles only]): Abdulle et al. 2020 (filtered data); Garegnani 2021 "Robust estimation of effective diffusions from multiscale data"; Manikas 2018 "Robust volatility estimation for multiscale diffusions with zero quadratic variation"; Bourguin et al. 2020 "Discrete-time inference for slow-fast systems driven by fractional Brownian motion"; Hirsch 2024 "Stochastic gradient descent in continuous time for drift identification in multiscale diffusions"; Saha 2026 "Learning stochastic multiscale models through normalizing flows".
12. **Papavasiliou, Pavliotis & Stuart 2009** (credited): MLE is asymptotically unbiased under averaging but biased under homogenisation; subsampling at an intermediate rate fixes it. [Re-seen via snippets only; not reopened.]
13. **Azencott, Beri & Timofeyev**, J. Stat. Phys. 139(6), 1066–1089 (2010), and Azencott, Beri, Jain, Timofeyev, Comm. Math. Sci. 11(4), 939–970 (2013). [snippet only; open PDFs at math.uh.edu/~ilya/papers.]
    - Subsampling conditions ε→0, Δ→0, Δ/ε→∞, NΔ→∞ give L² convergence. Not opened further.
14. **Krumscheid, Pavliotis & Kalliadasis**, "Semi-parametric drift and diffusion estimation for multiscale diffusions", SIAM MMS 11(2), 442–473 (2013). [snippet only.] Unbiased estimators via an optimal subsampling rate. **Manikas & Papavasiliou**, "Diffusion parameter estimation for the homogenized equation", SIAM J. (2019?; DOI 10.1137/18M120138X). [abstract/snippet only] The effective diffusion coefficient is estimated using quadratic variation over local extrema, avoiding the choice of ε-based subsampling rates.
15. **Abdulle, Garegnani, Pavliotis, Stuart & Zanoni**, "Drift estimation of multiscale diffusions based on filtered data", Found. Comput. Math. (2021/22); Abdulle–Pavliotis–Zanoni, eigenfunction martingale estimating functions, Stat. Comput. 2022. [abstract/snippet only.]
    - Filtered MLE unbiased in homogenised and multiscale regimes (Theorems 3.12 and 3.18, as given in the snippet). Both target the effective (coarse) drift parameters.
16. **Lindner, Schmeißer, Trolldenier & Wegener**, "Data-driven subsampling rates for diffusion parameter estimation of SDEs", arXiv 2606.13615 (11 June 2026). [abstract only] Selects subsampling rates from "monotone runs". The page says nothing about ε or information.
17. **Borodavka, Krumscheid & Pavliotis**, "A minimum distance estimator approach for misspecified ergodic processes", arXiv 2506.12432 (2025). [title/outline only; the PDF text layer was not readable and I did not read the pages.]
18. **Abdulle & Di Blasio**, "A Bayesian numerical homogenization method for elliptic multiscale inverse problems", arXiv 1807.10636. [snippet only.] Well-posedness of the effective posterior and G-convergence to the fine-scale model; the reduced model is fitted. Abdulle–Garegnani–Zanoni (arXiv 1908.05495) estimates the homogenisation error. No identifiability of fine-scale quantities is stated in the snippets.

**D. Hypoelliptic, partially observed, CARMA, aliasing**

19. **Gloter & Yoshida**, "Adaptive and non-adaptive estimation for degenerate diffusion processes", arXiv 2002.10164 / EJS 15 (2021) 1424–1472. [abstract only.]
    - θ3 (drift of the undiffused component) converges "much faster" than the others (abstract). Rates and sampling-step conditions not read.
    - Related later work notes Δ_n = o(n^{-1/2}) was needed (snippet only).
20. **Gloter & Gobet**, "LAMN property for hidden processes: the case of integrated diffusions", AIHP 44(1), 104–128 (2008); arXiv 0707.0257. [snippet only.] Observation is local means of X; parameter in the diffusion coefficient; information said to equal that of ordinary discrete sampling. The drift/fast-scale case is not addressed in the snippet.
21. **Ditlevsen & Samson**, Ann. Appl. Stat. 8 (2014), Morris–Lecar with particle filter and stochastic EM. [snippet only.] Methods, no Fisher information versus Δ.
22. **CARMA** (Brockwell–Lindner; Brockwell–Ferrazzano–Klüppelberg, high-frequency sampling; Kevei; Ferrazzano–Fuchs). [snippets only.] Behaviour of the sampled ARMA as Δ→0 is given; no source retrieved gives Fisher information versus Δ for a fast pole.
23. **Phillips 1973**, McCrorie 2003, Blevins 2017 on aliasing and identification from discrete data. [snippets only.] Nothing on Fisher information rates in a fast-mean-reversion parameter.

**E. Sloppy models and prediction identifiability**

24. **Quinn, Abbott, Transtrum, Machta & Sethna**, "Information geometry for multiparameter models: new perspectives on the origin of simplicity", arXiv 2111.07176; published 2022/23. [HTML-summary, chars 0–100000 only.]
    - Section 2.1: Fisher eigenvalues observed roughly evenly spaced on a log scale (empirical).
    - Sections 3.1–3.3: for analytic predictions, the model manifold is bounded in a hyper-parallelepiped with geometrically decaying axes (error bound ~T^N/(1−T)).
    - Section 4.1: the manifold boundary approximation method (MBAM) finds a parameter combination that goes to zero at the boundary.
    - The summary finds no formula for the rate at which a prediction outside the reduced model becomes unconstrained as a function of a small parameter. Open problems stated in Section 4.3: nested-model geometry, "generalized singularities", extending MBAM to reduced models not on the boundary. Section 8 was not read.
25. **Kreutz, Raue & Timmer**, prediction profile likelihood (arXiv 1107.0013; FEBS J. 2013 review). [snippet only.]
    - Confidence intervals for predictions of dynamic states despite complex parameter confidence regions. This is a method; no order in a small parameter was seen.
26. **Systems-biology reduction/identifiability** (snippets only; no source with an ε-rate found):
    - An arXiv power-systems study (2412.18663) states that parameters tied to the fastest time scales tend to be unidentifiable.
    - ERK-kinetics paper (ar5iv 2112.00688) finds both full and reduced models practically non-identifiable, source "not completely clear".
27. **Goal-oriented OED**: Attia–Alexanderian–Saibaba (arXiv 1802.06517); Wu–Chen–Ghattas (arXiv 2102.06627); arXiv 2411.07532. [snippets only.] The goal is a functional of θ, in the linear Gaussian setting for PDE problems. No homogenisation or model-reduction small parameter appeared in the retrieved snippets.
28. **Closely spaced exponentials / resolution limit** (arXiv 2311.03178 on Vandermonde conditioning; 2610.32018; PMC4053535). [snippets only.] The searched ε^{-2k} Fisher-information scaling for confluent exponentials is not confirmed by any retrieved snippet. It is a structurally similar near-singular-information setting, offered only as a lens.

### Closest prior work (map, part a)
- **Forchini–Hillier 2005** is the only source that ties a condition number of a functional to Fisher information and Pötscher's risk bound. It has no small parameter and no model reduction. [abstract only; the PDF was not opened.]
- **Gailus–Spiliopoulos (2017, 2018)** are the closest on the slow-fast side. They give a Cramér–Rao / efficiency statement and explicit Δ–ε conditions, but only for slow-drift parameters that the limit keeps (identifiability through averaged coefficients [PDF-read]). The forgotten fast parameters appear only as a stated extension (Section 8, HTML-summary).
- **Han–McCloskey 2019** gives a general theory of a nearly singular Jacobian: subvector and function inference and local rates in a drifting β_n (√n scaling). It lacks a model-reduction ε, any condition-number order, and the continuous-time setting. A reduction-induced ε could be mapped onto β_n, but the paper does not do this.

### (b) Limit theory for forgotten (fast-scale) parameters as a function of sampling
None found in the sources I opened. No source gave a Fisher information, Cramér–Rao bound or LAN statement for the fast-scale parameters of a slow-fast system as a function of ε and Δ. The slow-fast literature I read treats them as nuisance (fixed, or entering only through the invariant measure). The partially observed / hypoelliptic literature (Gloter–Yoshida, Gloter–Gobet, CARMA) is the likely place for a fast-pole or hidden-coordinate version, but I read only abstracts or snippets there, so I cannot confirm they do not contain it. I found no explicit statement of the two regimes you describe (1/ε at coarse sampling, 1/√ε with a continuous record) in any source.

### (c) Not opened and why
- Forchini–Hillier PDF (never fetched).
- Rotnitzky et al. (Project Euclid returned empty).
- Andrews–Mikusheva, Antoine–Renault, Dovonon–Hall, Lee–Chesher, Sargan, Stock–Wright, Kleibergen (snippets/abstracts or not at all).
- Han–McCloskey citer list (404).
- Southampton eprints (403).
- arXiv 2506.12432 (text layer unreadable).
- Gailus–Spiliopoulos Section 8 and Theorem 3 pages (not viewed as pages).
- Gloter–Yoshida rates; Azencott et al. PDFs; Krumscheid et al.; filtered-data and eigenfunction papers (abstracts/snippets).
- Spiliopoulos–Chronopoulou, Bishwal, Pokern–Stuart–Wiberg, Zanoni (not searched or not found).
- The citers of Forchini–Hillier 2005 (not retrieved; only citers of Pötscher 2002 by titles).

### (d) Statements resting on abstract / snippet / summary only
Everything in sections A items 1–4, B items 6–9, C items 12–18, D and E, except the specific claims marked [PDF-read]. The Gailus–Spiliopoulos Theorem 3, the ε-independence of I(θ) and the Section 8 quote are HTML-summary only. The n^{-1/4} rate for Rotnitzky et al. and Dovonon–Hall is unverified. Nothing here comes from my own memory without a mark; where a source was not reached, I say so.

### Bearing on WHY.md (lens only, gap stated)
- The slow-fast reading is the "local view that forgets": the slow record is correct as far as it goes and determines only the averaged coefficients (identifiability condition on the limit, [PDF-read]). What it says about the forgotten directions is what the near-singular information block would carry. This is an analogy to panarchy (fast and slow processes composing), not an application.
- No bridge literature on intransitive competition, polycentric governance or belief propagation was searched; I report none.

### Assessment
Probability a close owner was missed: moderate. The abstract-only coverage of the hypoelliptic, CARMA, aliasing and Gloter–Yoshida lines, and the unretrieved citer lists for Forchini–Hillier, are the most likely places for a miss. I found no journal version of Forchini–Hillier 2005; this rests on the cemmap page only.

Files: none written. PDFs read were saved by the fetch tool under the session's `tool-results/` folder (Han–McCloskey, 1709.02223, 1504.07645, 2506.12432).
