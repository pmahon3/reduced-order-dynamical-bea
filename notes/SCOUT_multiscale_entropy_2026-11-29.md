# Literature search: multiscale entropy, its tolerance, rescaling, and entropy at a resolution (2026-11-29)

One search agent (sonnet), about 25 searches and 25 fetches. Registered beforehand in `doc/LOG.md`, entry of
2026-11-29. Part 1 is the agent's report, verbatim. Part 2 is what was then read at the page in the main session.
A source listed in Part 1 only is "reported by a search", not read.

## Part 1. The agent's report (verbatim)

## Search report: fixed tolerance r, scaling and rescaling in multiscale entropy (MSE), and entropy at finite resolution

Date of search: 2026-11-29. About 25 searches and 25 fetches. I did not read WHY.md. I wrote no files.

**Limits on what I read.**
- The fetch tool returns model-summarised excerpts, quoted at 125 characters or less per quote. Quotations below are those excerpts. They are not full-page transcripts.
- Several PDFs came back as unreadable compressed streams: Costa 2005 PRE, Cencini 2000 PDF, Boffetta 2002 PDF, the Aktaruzzaman-Sassi CinC paper, the Richman-Moorman chapter, and arXiv 2306.11965. None of these were read.
- The Nikulin comment and the Costa reply (PRL 92, 089803 and 089804) could not be opened. No open text was found. Scilit shows bibliographic data only.

### 1. Sources opened

Read levels: FT = full-text fetch, partial (the fetch tool returns excerpts only); AB = abstract or landing page; SR = search-result summary only.

| Source | URL | Read | Serves |
|---|---|---|---|
| Kosciessa, Kloosterman & Garrett 2020, PLoS Comput Biol 16(5):e1007885 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7241858 | FT, characters 0–100k and 100k–288k | Q1, Q5a |
| Gao, Hu, Liu & Cao 2015, Front Comput Neurosci 9:64, "Multiscale entropy analysis of biological signals: a fundamental bi-scaling law" | https://pmc.ncbi.nlm.nih.gov/articles/PMC4451367/ | FT | Q1, Q2, Q4 |
| "Systematic bias of entropy calculation in the MSE algorithm" | https://pmc.ncbi.nlm.nih.gov/articles/PMC8225042/ | FT | Q1 |
| Nikulin & Brismar comment (record) | https://www.scilit.net/publications/4dacc23d9ff8f99fe35fca2df61f794a | SR | Q1 |
| Costa, Goldberger & Peng reply (record) | https://scilit.com/publications/beb97ee166efaf78e85ff4fce4ba5bd2 | SR, no abstract | Q1 |
| PhysioNet MSE tutorial | https://physionet.org/files/mse/1.0/tutorial/node5.html | SR | Q1 |
| Valencia et al. 2009, IEEE TBME 56(9):2202 | https://www.pubmed.gov/19457745/ | SR (abstract) | Q1 |
| Costa, Peng & Goldberger 2008, Cardiovasc Eng 8:88 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4801222 | FT | Q1 |
| Humeau-Heurtier, "Multiscale Entropy Approaches and Their Applications" (Entropy 2020) | https://pmc.ncbi.nlm.nih.gov/articles/PMC7517182/ | FT | Q1 |
| Costa et al. 2005 PRE 71, 021906 | https://physionet-open.s3.amazonaws.com/mse/1.0/papers/pre-2005.pdf | Not readable (compressed PDF) | Q2 |
| Costa PRL 2002 | https://alpha.physionet.org/files/mse/1.0/papers/prl-2002.pdf | SR only | Q2 |
| PhysioNet sampen page | https://physionet.org/content/sampen/1.0.0/ | SR | Q2 |
| Richman & Moorman chapter | https://wavemetrics.com/sites/default/files/2018-10/04RichmanMoorman_SampleEntropyChapter.pdf | Not readable (bookmarks only) | Q2 |
| Moorman lecture slides, ISINP 2017 | https://isinp.github.io/isinp-1/ISINP2017-Como-Talks/ISINP2017-Como-Moorman-lecture2.pdf | 404 on fetch; SR only | Q2 |
| Aktaruzzaman & Sassi, CinC 2013 | https://www.cinc.org/archives/2013/pdf/0429.pdf | Not readable (compressed PDF) | Q2 |
| Parametric SampEn for AR models, Biomed Signal Process Control 2014 | https://dx.doi.org/10.1016/j.bspc.2014.07.011 | SR | Q2 |
| Cencini et al., arXiv nlin/0002018 (PRE 62, 427) | https://arxiv.org/abs/nlin/0002018 and https://ar5iv.labs.arxiv.org/html/nlin/0002018 | AB plus ar5iv (partial) | Q3 |
| Boffetta et al., arXiv nlin/0101029 (Phys Rep 356, 367) | https://ar5iv.labs.arxiv.org/html/nlin/0101029 | ar5iv, characters 0–200k only | Q3 |
| Tavares & Lucena, arXiv cond-mat/0302033 | https://arxiv.org/abs/cond-mat/0302033 | AB | Q4 |
| Granero-Belinchon, Roux & Garnier, arXiv 1912.03172 | https://arxiv.org/abs/1912.03172 | AB | Q4 |
| Mollaei, Darooneh & Karimi, Physica A 2019 | https://ideas.repec.org/a/eee/phsmap/v528y2019ics0378437119307812.html | SR | Q4 |
| Saparin, Witt, Kurths & Anishchenko 1994, Chaos Solitons Fractals 4:1907 | https://www.bohrium.com/paper-details/the-renormalized-entropy-an-appropriate-complexity-measure/812446683685191681-96759 | SR | Q4 |
| Solomon et al. 2026 (preprint) | https://www.biorxiv.org/content/10.64898/2026.04.09.717268v1 | AB (landing page) | Q5c |
| Solomon et al. 2026, Imaging Neuroscience | https://pmc.ncbi.nlm.nih.gov/articles/PMC13697247 | FT, characters 0–100k of 131k | Q5c |
| McIntosh, Kovacevic & Itier 2008, PLoS Comput Biol 4(7):e1000106 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2429973/ | FT | Q5c |
| McIntosh & Jirsa 2019, Network Neurosci 3:994 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6777946 | FT | Q5b, Q5c |
| Shen, McFadden & McIntosh 2021, Sci Rep 11:20192 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8511087 | FT | Q5c |
| Mišić, Vakorin, Paus & McIntosh 2011, Front Syst Neurosci 5:90 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3225043 | FT | Q5c |
| Vakorin, Mišić, Krakovska & McIntosh 2011, Front Syst Neurosci | https://pmc.ncbi.nlm.nih.gov/articles/PMC3222882 | FT | Q5b, Q5c |
| Courtiol et al. 2016, J Neurosci Methods | https://www.bohrium.com/paper-details/the-multiscale-entropy-guidelines-for-use-and-interpretation-in-brain-signal-analysis/811147514026655744-10975 | SR; paywalled | Q5a |

### 2. Findings per question

**Q1. The fixed-tolerance criticism and the reply**

*The criticism exists in print, in secondary sources.* I could not open Nikulin & Brismar 2004 itself.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8225042/ (FT). Quoted: "Nikulin and Brismar first observed that MSE not purely measures entropy but both entropy and variation at different scales."
- Same source: "a problem of the MSE algorithm is the use of the same matching criterion r for all scales."
- Same source: "the moving-average based coarse-graining process automatically scales down the subsampled signal at different time scales."
- Gao et al. 2015 (FT) give Nikulin & Brismar's result as "a variance-like parameter is better than MSE with varying block size parameter." From the same source, I take it that this finding means the block size matters less than the tolerance scale.
- Kosciessa et al. 2020 (FT) cite Nikulin & Brismar [29] for the point, and say:
  - "As a result of filtering, the scale-wise signal SD decreases relative to the global, scale-invariant similarity bound."
  - "coarse-graining successively reduces the signal's SD."
  - "the similarity bound becomes increasingly liberal towards pattern similarity at coarser scales."
  - "Crucially, in 'Original' applications, the similarity bound is calculated only once from the original broadband signal."
  - "To overcome this limitation, we recomputed the similarity bound for each scale factor."
  - They recommend that the field "abandon global similarity bounds in favor of scale-specific bounds."
- Kosciessa et al. also report that reviewer #1 wrote: "The effect of the signal variance ... on the original formulation of MSE is long known (e.g., from Valencia et al.)."
- Valencia et al. 2009 (abstract only) name "the artificial MSE reduction due to the coarse graining procedure" as a problem and propose a refined MSE (RMSE). I did not read their tolerance-rescaling rule.

*The original authors' defence of fixed r: not obtained.* The Costa-Goldberger-Peng reply (PRL 92, 089804) was not retrievable. Scilit shows "no abstract."
- I have no sentence from them on what the variance change means.
- Kosciessa et al. state only that standard applications compute the bound once from the original signal.

*What Kosciessa et al. show.*
- The similarity bound is "defined by a constant r, by which the signal SD is multiplied."
- "coarse-scale entropy strongly reflects high frequency power" (Fig 8 caption).
- Global bounds render "coarse MSE scales sensitive to differences in higher frequency power."
- "the variance of 1fx signals is dominated by the amplitude of low frequencies."
- "Fine-scale entropy characterizes scale-free 1/f slopes when broadband signals include slow frequency content."
- "entropy age differences dominantly arise from linear power differences."
- Spectral variance differences "can account for a large proportion of reported MSE effects."
- Point averaging "is equivalent to a low-pass finite-impulse response (FIR) filter, which can introduce aliasing."
- Their abstract-level summary (search result): fine-scale entropy depends strongly on broadband spectral power, and the standard bound lets high-frequency activity bias coarse scales.

**Q2. Analytic forms**

*Gao et al. 2015 (FT) is the main hit.* It says "no analytic results for MSE or multivariate MSE have been reported" and derives the following.
- Sample entropy is the correlation entropy K₂(ε) at a fixed finite scale ε.
- Eq. 22: K₂(ε) ~ −ln ε. This is claimed "for any stationary noise process, irrespective of its correlation structure," anchored by the independent-variable case (H = 1/2).
- Eq. 10–11: smoothing over a block of size b_s maps the scale ε to b_s^(H−1)·ε. In symbols, K₂^(bs)(b_s^(H−1) ε) = K₂(ε).
- Eq. 23 (the "bi-scaling law"): K₂^(bs)(ε) ~ (H − 1) ln b_s − ln ε.
- Eq. 24: for white noise (H = ½), K₂^(bs)(ε) ~ −½ ln b_s.
- Not stated in the excerpts: the sign convention of the "~", and the range of H.
- The paper does not use the word "renormalization." It does not discuss the tolerance r. It calls ε "more or less arbitrarily chosen."

*Costa 2002 PRL and 2005 PRE (search-result summary only).* The PRL gives an analytic SampEn of coarse-grained white noise "written as an integral involving the error function," and a constant analytic value for 1/f noise. I could not open either text, so I have no printed equation to quote.

*Gaussian AR processes.* The Aktaruzzaman-Sassi CinC 2013 paper, whose text I could not read, is said by a search summary to give integral expressions over tolerance boxes. The 2014 Biomed Signal Process Control paper is said to give an analytic SampEn for AR models. Both are search summaries only. Neither was read.

*Sample entropy and the correlation sum.*
- PhysioNet: "Sample Entropy is the negative natural logarithm of an estimate of the conditional probability that subseries (epochs) of length m that match pointwise within a tolerance r also match at the next point."
- Richman, Lake & Moorman (search summary): the original formulation "closely followed the Grassberger–Procaccia correlation integral."
- A Moorman slide (search summary) states QSE = −log(C_P(2r)) and QSE = SampEn + log(2r). I could not open the slides.
- Explicit identification of SampEn with K₂ at resolution r in print: Gao et al. 2015 (read). I did not find Lake et al. 2002 or Richman-Moorman 2000 text making the same identification.
- The Wikipedia line that SampEn "is not a real measure of information but an approximation" appeared in search results. It is a secondary source and I did not open it.

**Q3. Entropy at a finite resolution**

*Cencini et al. 2000 (ar5iv, partial).*
- Abstract, as paraphrased by the fetch tool: they classify a signal as stochastic or deterministic "at a given resolution ε" from the dependence of h(ε,τ) and of the finite-size Lyapunov exponent λ(ε) on ε.
- Quoted fragments: "h_m(ϵ)=const+O(ϵ)≥h_KS" for embedding dimension above the attractor's information dimension. That is a plateau at small ε, bounded below by the KS entropy.
- For a stationary Gaussian process with spectrum S(ω) ∝ ω⁻², they give h(ε,τ) ∝ 1/ε² as τ → 0. They expect the same ε⁻² scaling for Brownian motion.
- The fetch tool also said: "If one of these quantities is constant over a range, the signal is classified as deterministic or stochastic on that range." It added that the two summary tables "don't fully agree," so the mapping needs checking against the original.
- The ε^(−1/H) result for fractional Brownian motion was not in the text I read.

*Boffetta et al. 2002 (ar5iv, characters 0–200k).*
- ε-entropy "measures the amount of information for reproducing a trajectory with accuracy ϵ in phase-space."
- It is "the counterpart, in information theory, of the FSLE" (finite-size Lyapunov exponent).
- Shannon and Kolmogorov introduced the concept; Gaspard and Wang used it to characterise a wide range of processes.
- Section 8 is stated to discuss "a pragmatic classification of signals."
- Stochastic case: h ~ 1/ε² for spectrum ∝ ω⁻². The ε-dependence "can reveal properties of the underlying stochastic process." The 1/ε² behaviour "may be hard to observe experimentally," mainly because of the choice of sampling time τ.
- The remainder of the Section 8 text, from character 200k on, was not read.

*Other.* A search summary attributes to some paper (the search result did not say which) a Kolmogorov-type result: for a Gaussian process with mean-square increments ∝ Δt^(2α), ε-entropy ∝ ε^(−1/α) as τ → 0. I did not read the paper, so this is not verified.

*Not obtained:* Kolmogorov-Tikhomirov 1959, Gaspard-Wang 1993, and the Shannon rate-distortion papers (not retrieved).

**Q4. Renormalisation and rescaling**

*Closest hit: Gao et al. 2015* (FT). It contains the rescaling step as an explicit relation: "Equation (10) states that the scale ε for the original data is transformed to a smaller scale," with factor b_s^(H−1). The ε-map, the Hurst-exponent link and K₂ are all in the same paper. It does not use the word "renormalization" or name an invariance requirement. This is a scale-covariance relation for the sample-entropy estimate under block averaging. It is not an RG fixed-point argument.

*Other hits.*
- Granero-Belinchon et al. (arXiv 1912.03172, abstract only). A search summary says the entropy rate of fBm grows linearly in log scale with slope H. I did not confirm that in the text.
- Tavares & Lucena (arXiv cond-mat/0302033, abstract only). Resolution-dependent entropy for fBm in a wavelet basis. The abstract does not mention renormalization or rescaling.
- Mollaei et al. 2019 (search result). Empirical q-exponential fits of MSE for fGn against H. Not analytic.
- Bosl et al. (search result). Coarse-graining at power-of-two scales is identical to Haar wavelet approximations.
- Arxiv 2306.11965 ("Symmetry's Edge in Cortical Dynamics"). A search summary says it uses RG-inspired temporal coarse-graining and checks for invariance. It is not MSE or SampEn, and the PDF was unreadable. I did not read it.

*Saparin et al. 1994 "renormalized entropy"* is a different concept. It is the entropy difference ΔS, built on Klimontovich's S-theorem and applied to Fourier spectra (search-result summary). Quiroga et al. (PRE 2000) showed it is a modified Kullback-Leibler relative entropy (search-result summary). It is not coarse-graining plus rescaling.

*Misses.* About 8 queries tried, with phrases including "multiscale entropy renormalization group", "renormalized entropy", "entropy rate coarse-graining scaling", "multiscale entropy Hurst exponent analytic", "(ε,τ)-entropy renormalization rescaling", and "scale-dependent entropy self-similar". I found no source that explicitly connects MSE or (ε,τ)-entropy to the RG rescaling step or to an invariance requirement under change of scale, other than Gao et al.'s scale-covariance relation.

**Q5. What MSE can and cannot tell apart**

*(a) Is MSE a function of the power spectrum alone?*
- No source I read says that MSE of a linear Gaussian process is a function of the spectrum alone. I found no explicit theorem.
- McIntosh et al. 2008 (FT) say "spectral density and variability are not completely interdependent." Jittering Fourier phases leaves spectral density unchanged but alters MSE. They also say boosting low-frequency coefficients in adult EEG reproduces child-like MSE.
- Solomon et al. 2026 (FT) say phase-randomised surrogates left the behavioural patterns largely unchanged, which they read as effects mostly reflecting linear temporal structure shared with spectral power. They cite McIntosh 2008 as showing that phase randomisation can alter MSE even with unchanged spectrum.
- Shen et al. 2021 (FT): "Changes in MSE can occur with changes in spectral power." In their data, spectral power could not separate patients with non-neurological comorbidities. MSE could.
- Kosciessa et al. (FT): reviewer comments say "The Courtiol paper, for example, does make this point" and "The Courtiol et al work also notes this sensitivity to nonlinearities." Courtiol 2016 is paywalled. I did not read it. A search summary says it compares MSE with power spectrum analysis and multiscale root-mean-square successive difference analysis.
- Vakorin & McIntosh: not found as a source for this question.

*(b) MSE as a fitting target for neural-mass or whole-brain models.*
- The TVB literature: two queries tried. I found no use of MSE as a fitting target. The nearest hit was a 2021 Frontiers paper on whole-brain entropy across parcellation scales, which is not MSE and not used for fitting (search summary).
- Vakorin et al. 2011 (Front Syst Neurosci, FT) is a neural-mass-style synthetic model paired with MSE. Quoted: the fine-scale relation (scale factors 1–5) was reproduced by varying time delay in coupling (r = 0.73). The coarse-scale relation (scale factors 16–20) was better matched by coupling strength, but its model correlation was r = −0.08, not significant.
- McIntosh & Jirsa 2019 (FT) do not mention multiscale entropy or sample entropy. They discuss the Epileptor and a timescale-separation parameter μ.

*(c) How the McIntosh-lab sources set r and read fine versus coarse scales.*
- McIntosh 2008: single-trial MSE with "m = 2, r = 0.5." Scales above 14 were excluded (fewer than 50 points). The text does not say whether r is recomputed per scale or whether the SD is global. They used the area under the MSE curve.
- Mišić et al. 2011: m = 2 and r = 0.5, "chosen following" Richman & Moorman. "coarse-graining acts as a low-pass filter."
- Vakorin et al. 2011 (Front Syst Neurosci): fine and coarse scales as above.
- Shen et al. 2021: m = 2, r = 0.5. The text does not say whether the SD is global or per scale. Fine versus coarse scales are called relative terms. Reported: "a global shift towards greater signal complexity in finer time scales and lower signal complexity in coarser time scales." Kosciessa is not cited.
- Solomon et al. 2026 (Imaging Neuroscience): r = "0.5 × S.D." Whether the SD is global or per scale is not stated in the part I read.
  - "coarse time scale entropy mainly reflects long-range dynamics."
  - "the coarse-graining process in MSE effectively acts as a low-pass filter."
  - It cites Kosciessa for "standard MSE largely reflects spectral power at the time scales set by coarse graining."
  - Abstract: "Age was associated with increased fine scale and decreased coarse scale entropy."
- Not obtained: McIntosh et al. 2014 (PubMed page returned a cookie challenge; I did not try another route) and Vakorin, Lippé & McIntosh 2011 (NeuroImage; not found).
- McIntosh & Jirsa 2019 is an Epileptor and flows-on-manifolds paper (FT, PMC6777946). It has no MSE content and does not discuss r.

*The 2026 Solomon preprint exists. Identifiers from the page itself:*
- Title: "Interactions between age and sex in multiscale entropy and spectral power changes across the lifespan."
- Authors: Jack P. Solomon, Simon G. J. Dobri, Kelly Shen, Vasily A. Vakorin, Sylvain Moreno, Anthony R. McIntosh.
- bioRxiv DOI 10.64898/2026.04.09.717268, posted 13 April 2026. N = 587 (Cam-CAN).
- Published version: Imaging Neuroscience 2026, doi:10.1162/IMAG.a.1407, PMC13697247.

### 3. Not obtained / could not verify
- Nikulin & Brismar 2004 and the Costa reply: text not open. The original authors' defence of fixed r is therefore unquoted.
- Costa 2005 PRE (appendix, equations): PDF unreadable.
- Costa 2002 PRL (closed form): PDF unreadable.
- Courtiol 2016: paywalled.
- McIntosh 2014: PubMed cookie challenge; not retried by another route.
- Vakorin, Lippé & McIntosh 2011 (NeuroImage): not found.
- Gaspard & Wang 1993; Kolmogorov & Tikhomirov 1959: not retrieved.
- Boffetta Section 8 text: not read.
- Cencini 2000: the ε^(−1/H) result is not in the text I read.
- Valencia 2009: tolerance rule not seen.
- The 2014 AR-model SampEn paper and CinC 2013: not read.
- The Costa bibliographic discrepancy: the Scilit record of the Nikulin comment gives the original Costa letter as "89, 068102 (2002)"; PhysioNet gives "89:062102." Unresolved.
- No arXiv/open copy found of Lake et al. 2002 or Richman-Moorman 2000.

### 4. Recalled from memory, not read
- Nikulin & Brismar argued that the result depends on the similarity criterion scale, and Costa et al. defended fixed r as encoding that the variance change reflects genuine structure. I could not verify the second half.
- Costa et al.'s 2005 PRE appendix derives the white-noise value of SampEn via an error-function integral.
- Kolmogorov-Tikhomirov ε-entropy for Gaussian processes scales as ε^(−1/α).
- Gaspard & Wang h(ε) ∝ ε⁻² for Brownian motion.
- Richman & Moorman 2000 tying SampEn to K₂.

### 5. Corrections to the requester's recalled claims

(i) A published criticism says fixed r mixes loss of variance with loss of structure. **Supported in secondary sources only.** Kosciessa 2020 and PMC8225042 attribute to Nikulin & Brismar the point that the same r across scales makes MSE reflect variance as well as entropy. The primary comment is unread. The original authors' defence is not obtained.

(ii) Sample entropy estimates an entropy at resolution r, and for Gaussian processes r enters as −log r. **Partly supported.**
- Gao et al. 2015 (read) identify SampEn with K₂(ε) at fixed ε and give K₂(ε) ~ −ln ε for stationary noise.
- That is an asymptotic "~". The paper's own wording is "~ −ln ε".
- It describes the large-ε / small-ε limit only loosely, and r itself is not discussed.
- The exact analytic forms (error-function integral for white noise; AR integrals) are, per search summaries only, probability integrals in r. I did not read them.
- The QSE = SampEn + log(2r) identity is from a search summary.

(iii) Entropy at resolution ε diverges as ε → 0 for continuous stochastic signals, and its scaling is used to classify signals. **Supported** for the Gaussian ω⁻² case: h ∝ 1/ε² (Cencini 2000 and Boffetta 2002, ar5iv). The classification-by-dependence-on-ε claim is in both abstracts. The general power or logarithm for other process classes was not quoted from a primary text. The ε^(−1/α) result is a search summary only.

(iv) MSE as usually computed has no rescaling step of the kind the RG has. **Supported.** Kosciessa: "the similarity bound is calculated only once from the original broadband signal." No source I read calls the missing step "renormalization." Gao et al. 2015 give the scale map ε → b_s^(H−1) ε, which is the rescaling for fractal noise.

### Assessment
- Q1: well covered at the secondary level. The gap is the primary pair (Nikulin; Costa reply).
- Q2: partly covered. The primary closed forms are unread.
- Q3: partly covered. The ε⁻² result is read.
- Q4: Gao et al. found by search with the Hurst-exponent query, so a miss elsewhere is plausible.
- Q5a: no explicit statement that MSE of a linear Gaussian process is a function of the spectrum alone. Expect that gap to persist.

## Part 2. Read at the page in the main session (2026-11-29)

Full texts downloaded from Europe PMC as XML into `notes/literature/` (local only); titles confirmed; quotations
found in the extracted text.

- **Kosciessa, Kloosterman and Garrett 2020** (PMC7241858), "Standard multiscale entropy reflects neural dynamics
  at mismatched temporal scales: What's signal irregularity got to do with it?" Printed: "Crucially, in 'Original'
  applications [11, 12], the similarity bound is calculated only once from the original broadband signal. As a
  result of filtering, the scale-wise signal SD decreases relative to the global, scale-invariant similarity
  bound"; "As a result, the similarity bound becomes increasingly liberal towards pattern similarity at coarser
  scales, thereby reducing entropy estimates"; "(D) With global similarity bounds, coarse-scale entropy strongly
  reflects high frequency power due to the proportionally more liberal similarity threshold"; "We therefore
  recommend the MSE field to abandon global similarity bounds in favor of scale-specific bounds." Its reference
  list contains both the 2004 comment (Nikulin and Brismar, Phys Rev Lett 92(8), 10.1103/PhysRevLett.92.089803)
  and the reply (Costa, Goldberger and Peng, 10.1103/PhysRevLett.92.089804). Neither was obtained.
- **Gao, Hu, Liu and Cao 2015** (PMC4451367), "Multiscale entropy analysis of biological signals: a fundamental
  bi-scaling law". Printed: "So far, however, no analytic results for MSE or multivariate MSE have been reported";
  "(10) var(X^(bs)) = σ² b_s^(2H−2). Equation (10) states that the scale ε for the original data is transformed to
  a smaller scale b_s^(H−1) ε for the smoothed data. Using the self-similarity property of the 1/f^(2H−1) noise, we
  therefore obtain, (11) K₂^(bs)(b_s^(H−1) ε) = K₂(ε)"; "(22) K₂(ε) ~ −ln ε. Combining Equations (22) and (11), we
  arrive at a fundamental bi-scaling law for K₂^(bs)(ε) for fractal time series: (23) K₂^(bs)(ε) ~ (H − 1) ln b_s
  − ln ε"; "we derive a fundamental bi-scaling law for fractal time series, one for the scale in phase space, the
  other for the block size used for smoothing"; "While MSE analysis normally only focuses on the scale parameter
  b_s with ε more or less arbitrarily chosen".
- **McIntosh, Kovacevic and Itier 2008** (PMC2429973). Printed: "We first calculated single trial MSE using the
  algorithm available at www.physionet.org/physiotools/mse/ with parameter values m = 2, r = 0.5."
- **Shen, McFadden and McIntosh 2021** (PMC8511087). Printed: "(m = 2), with the condition that data points were
  considered to have indistinguishable amplitude from one another if the absolute difference in amplitude between
  them was ≤ 50% of the standard deviation of the time series (r = 0.5)."
- **Solomon, Dobri, Shen, Vakorin, Moreno and McIntosh 2026** (PMC13697247; Imaging Neuroscience), "Interactions
  between age and sex in multiscale entropy and spectral power changes across the lifespan". Printed: "patterns of
  m (m = 2) successive data will remain within a similarity criterion (defined by a threshold r = 0.5 × S.D.)";
  "These observations are consistent with the mechanistic analysis of Kosciessa et al. (2020). They demonstrated
  that standard MSE largely reflects spectral power at the time scales defined by coarse graining"; "our results
  suggest that resting-state MEG signals, such as those in the CamCAN dataset, primarily lie within the linear
  regime described by Kosciessa et al. (2020)".

**Not established at the page:** whether the lab's analyses take the spread once from the record or at each window.
That the PhysioNet algorithm takes it once is Kosciessa et al.'s description of the original algorithm.

**The worked case** that followed is `notes/check_tolerance_multiscale_entropy.py`; its registration and outcome
are in `doc/LOG.md`, 2026-11-29.
