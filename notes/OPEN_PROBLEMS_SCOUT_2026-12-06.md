reviewed: false

# Open problems the paper answers or sharpens (scout, 2026-12-06)

Paper: `paper/core.tex` (Opening, §§1-4 headings, Limits, Conclusion read; TVB paper not re-read). About 14 searches/fetches. Shelf checked first: Machta 2013, Transtrum 2015, Raju 2018, Wieland-adjacent (Raue 2009, Villaverde 2016, Fillion-Corless 2014) are local PDFs; Nolen-Pavliotis-Stuart is NOT in `refs.bib` (Pavliotis-Stuart 2007 is). Quotes under 15 words. Locators marked "approx" were not pinned to a page.

## Ranked candidate driving questions

### 1. Nolen, Pavliotis, Stuart (2012; arXiv 1009.2943, 2010), Introduction [READ]
- Quote: "whether a low-dimensional representation of the unknown parameter is sufficient to make additional predictions" (Intro, p. 2 of the arXiv text).
- Companion: "how should we account for the mismatch between the true parameters and the low-dimensional representation?" (same paragraph).
- Bears: ANSWERS in the paper's setting. A claim is settled by the reduced fit iff it is constant on fibres (Prop. on target / A_rho); off A_rho, kappa_g is infinite (exact) or of order 1/eps (leak). The mismatch is the leak.
- Already answered? Partly, in their setting. Their notes answer it for linear elliptic homogenisation with function-valued parameters (homogenised estimators recover the homogenised coefficient, not the fine one). Must be cited as the posed question and the prior treatment, not claimed. Not in `refs.bib`.
- Gap: theirs is PDE, function-valued, Bayesian, consistency-based. The paper is finite-dimensional, dynamical, first order in the leak, and gives a condition number per claim. No result here covers their PDE class.

### 2. Machta, Chachra, Transtrum, Sethna (2013; arXiv 1303.6738v1), Sec. V (approx) [READ]
- Quote: "how well we could infer microscopic parameters of the model from data that is coarsened" (Sec. V, approx; text continues "in space").
- Also abstract: "predictions are possible despite large uncertainties in the microscopic parameters" (Abstract).
- Bears: SHARPENS. They pose it for renormalisable models (Ising decimation, diffusion blurring) and read it off Fisher-metric eigenvalues. The paper restates it for an arbitrary reduction, at the level of claims (not parameters), with a finite kappa_g once the leak is kept.
- Already answered? For RG-class models, yes: Raju, Machta, Sethna (2018) show "irrelevant directions contract at a rate given by their RG exponent" (Intro, arXiv text) and relevant ones are unchanged. Both on the shelf and already cited (machta2013; check raju is cited in text). The paper's footnote at the fibre/Fisher passage already credits Machta 2013. A driving question here must say the paper is a general-reduction, claim-level version, nothing more.
- Gap: the paper's leak rate (1/eps vs 1/sqrt(eps)) is conjectural in places (Conjecture 1); the RG results are exact in their class.

### 3. Wieland, Hauber, Rosenblatt, Tönsing, Timmer (2021), Curr. Opin. Syst. Biol. 25, "On structural and practical identifiability" [READ, full text via arXiv 2102.05100v2]
- Quotes: "biologically meaningful re-parameterisation ... remains a challenging task" (section "Re-parameterising structurally non-identifiable models", p. 6-7; ellipsis mine). "for which no comprehensive method yet exists to our knowledge" (Conclusions, on plausible re-parameterisations).
- Companion: "fixing parameters can decrease the interpretative relevance of the model's predictions" (section "Achieving practical identifiability by reducing model complexity").
- Bears: ANSWERS in part. A_rho is a re-parameterisation by the full-model functionals the reduced data do fix; it does not fix parameters, so interpretation is kept for claims in A_rho. kappa_g says how far to trust claims outside it.
- Already answered? Not as stated. Related: Transtrum-Qiu 2014/2016 (limiting approximations; parameters a limit removes become unidentifiable) and Chis et al. on reparametrisation, both on shelf; Massonis et al. (arXiv 2012.09826, cited by Wieland, not read) on meaningful reparametrisation. Must check Massonis before claiming.
- Gap: their problem is structural non-identifiability of an exact model, algebraic. The paper's reduction is a different source of non-identifiability (a forgotten direction), and the paper does not offer a general algorithm for finding A_rho beyond a rank condition.

## Remaining hits (one line each)

4. Cai, Jiang, Yang, He (2026; arXiv 2607.24874, v2 15 Aug 2026), abstract [READ-abstract]: asks whether "inferred parameters support physiological interpretation"; argues fit and recovery are different levels of evidence. MOTIVATES (TVB application); bears: kappa_g of a claim like G is the missing level. Not answered there; I did not read the body. A 2026 preprint; treat as unvetted.
5. Xie et al. (bioRxiv 2018, 480012, later published; PMC6326747 [authors/venue not verified]) [SNIPPET]: connectome Wilson-Cowan model with global coupling gives identical outputs for different parameters; "inherent identifiability problem" (paraphrase from search summary, not a verified quote). MOTIVATES; the paper's fibre is the formal version. Fetch failed (403); read before citing.
6. Hashemi et al. (2024, Mach. Learn.: Sci. Technol.) and the VBI toolkit (eLife 106194) [SNIPPET]: say SBI "can deal with" degeneracy; VBI reports coupling recovery varies by model. REFRAMES: recovering a posterior is not settling a claim; the paper's `hashemi2024` footnote already points at SBI for estimating the blocks. Not read for a quotable call.
7. Transtrum et al. (2015), Intro, arXiv 1501.07668 [READ]: "number of challenges and questions, both technical and profound". Generic; also "many different multi-parameter microscopic theories typically collapse onto one coarse-grained model" (Sec. on emergent theories, approx). MOTIVATES. The fibre is that collapse stated for a reduction; no specific question posed.
8. Quinn et al. (2022/2023; arXiv 2111.07176) [READ, grep of full text]: "The topological relationship among potential models remains largely unexplored" (Sec. 8.4, approx); also "remains an open question" (on a boundary-model method, Sec. 5-6, approx). Weak fit; not about identification of claims.
9. Batterman and Rice (2014), Phil. Sci. 81(3): 349-376, abstract [READ-abstract]: models explain "because the details that distinguish them are irrelevant." No stated open problem. REFRAMES: the paper makes "irrelevant" operational (constant on fibres, with a leak). Critiques (Lange 2015; Rice 2018 on "holistic distortions") say the isolation of irrelevant details fails for many idealisations; this matches the leak. Not read.
10. Weisberg and Reisman 2008; Levins 1966 [SNIPPET]: robustness analysis identifies theorems shared across models. Not a stated question. REFRAMES at most.
11. Breakspear (2017), Nat. Neurosci. 20: 340-352 [SNIPPET]: model inversion as the route to estimating biophysical parameters. No identifiability statement confirmed. MOTIVATES at most.
12. Corless-Fillion (2013 book, 2014 paper) [READ local Fillion-Corless 2014, grep]: no stated open programme found by keyword search. Nothing to cite as a call.
13. Villaverde et al. (2016) PLoS CB; Raue et al. (2009) [READ, grep]: structural identifiability checks are "seldom" done; analysis of some models "remains elusive". About tools, not reductions. Not a fit.
14. Majda and Chen (2018, PMC7513168, "Model error, information barriers...") [SNIPPET]: model error in slow-fast systems and fast-scale inference. Possible prior art for the leak; not read. Check before the leak section is called new.
15. Wieland-adjacent: Meshkat and Shiu (2025) overview of compartmental identifiability with open questions [SNIPPET]; not read; not about reductions.

## Not found
- No Craver-side statement that a fitted mean-field model licenses (or fails to license) a mechanistic claim, in the searches run. Not searched in depth.
- No physics EFT text stating "what do IR data determine about UV parameters" as a question beyond Machta/Transtrum.
- Backward error for modelling error as an open programme: nothing found.
- Cai 2026 and Xie 2018 should be checked in full before any use.

## Honest distance
- The paper's own text says it is assembled from known pieces. No hit asks the paper's exact question (claim-level condition number through an approximate reduction). Nos. 1-3 pose near neighbours and have partial answers on the shelf.
- Which is cleanest for the opening: No. 1 states the question in the paper's own terms (parameter versus prediction after reduction). No. 2 is the physics ancestor and is already credited in the paper. No. 3 is the best cross-field "call", but is about structural identifiability of exact models.
