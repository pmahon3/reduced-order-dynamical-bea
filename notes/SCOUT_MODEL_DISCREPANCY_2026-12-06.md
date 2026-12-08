reviewed: false

# Scout: model discrepancy, calibration, inverse problems (2026-12-06)

Running log, appended as I go. Read depth tags: [READ] / [READ-abstract] / [SNIPPET].
Shelf check: no calibration / discrepancy source on `notes/literature/` or in `paper/refs.bib` (only dashti_stuart_2013, claeskens2003, pavliotis_stuart_2007, nolen_pavliotis_stuart_2012).

## Tuo and Wu 2015, Efficient calibration for imperfect computer models (Ann. Statist.; arXiv 1507.07280)
[READ] arXiv preprint text (July 2015 version, "Submitted to the Annals"), pp. 2-4 (Intro, §2 eq. 2.1-2.2), Theorems 1-3 located. Journal volume/pages not verified.
- Because the "true" calibration parameter of Kennedy-O'Hagan is unidentifiable for an imperfect model, calibration is defined as the L2 projection theta* = argmin ||zeta - y^s(., theta)||_L2 (eq. 2.2). L2 calibration: asymptotically normal, semiparametrically efficient under Gaussian errors (Thm 1, 2); OLS is consistent for the same theta* but inefficient (Thm 3). Kennedy-O'Hagan's estimator can give unreasonable estimates (Tuo-Wu 2014, cited there, not read).
- Answers: part 2 (mismatch) by redefining the target as the pseudo-true parameter; REDUCED/computer model fitted. Says nothing on which claims of the full process are fixed.
- Relation: FRAMES ONLY for Prop 4(ii) and A_rho/kappa_g (the target is a projection, not a claim about the full model); OVERLAPS Limits item 3 only as "fitted reduced parameter converges to a projection, not the full-model value" (White-type).
- Cite: Limits item 3 / Opening (calibration with an inexact model targets the L2 projection).

## Plumlee 2017, Bayesian calibration of inexact computer models (JASA 112(519):1274-1285)
[READ] publisher author-version PDF (ohio-state journal-club copy): §2.1 p.1275-6, §2.2, Theorem 1 (eq. 8), Theorem 3 (orthogonality). Not shelved (copy is a third-party host).
- Defines the best parameter theta as the minimiser of a loss L (assumption iii) of y - f(., t); with L2 loss the first-order condition is the orthogonality of the discrepancy to the gradient D_t f (Thm 1, eq. 8). Prior on the discrepancy made orthogonal to that gradient (Thm 3); posterior is consistent for theta so defined.
- Explicit on physical meaning, §2.1 p.1276: cites that some parameters have physical meaning and others none, then makes "no such distinction"; the parameter is "an artifact" of nature's function, the model and the loss. So the pseudo-true parameter is declared a definition, not a claim about the system.
- Answers: part 2, reduced (computer) model fitted. Never asks which functionals of a true or fuller parameter the data fix.
- Relation: FRAMES ONLY for Prop 4(ii), A_rho, kappa_g. For Limits item 3: the projection/orthogonality condition is the exact analogue of the note's "part of the leak a change of rho imitates" (C^T n != 0 case): the discrepancy component along the model's gradient is what biases. OVERLAPS (as pseudo-true parameter, with Tuo-Wu).
- Cite: Limits item 3 and the opening, next to Tuo-Wu 2015, as the calibration field's answer: define the target as the projection.

## Brynjarsdottir and O'Hagan 2014, Learning about physical parameters: the importance of model discrepancy (Inverse Problems 30, 114007)
Paper itself: [READ-abstract] (tonyohagan.co.uk/academic/abs/simmach.html; full text not reachable open-access). Content below is from O'Hagan's talk slides on the same paper, [READ] ("Inverting an Imperfect Model", Warwick, Feb 2015; slides 5-9, 12, 20-23, 28; URL warwick.ac.uk/fac/sci/maths/research/events/2014-15/nonsymposium/uccm/). Treat the slides as secondary for the paper's precise theorems; the paper's own "theoretical arguments" (abstract) were not read.
- Distinguishes physical parameters (true values of interest) from tuning parameters (slide 5). Gives the parameter a meaning outside the simulator by defining it as a functional of reality: slide 9 (simple machine: beta = gradient at the origin of the true curve, 0.65; hot-and-cold: theta_1 = gradient at origin, theta_2 by the log gradient at the inflection point). These are claims g(zeta) "well defined for reality".
- Reduced model fitted, no discrepancy term: estimates converge to values that depend on the design range and are wrong, "more data, more sure of wrong values" (slides 11-12, tables: beta from 0.605 to 0.529 across x ranges; true 0.65). Extrapolation biased for the same reason (slide 19).
- With a Kennedy-O'Hagan GP discrepancy: theta and delta not identifiable ("for any theta there is a delta that matches reality", slide 21); posterior wide and does not narrow with data; physical parameter learned only through prior information on delta (slides 22-24, 28). Example: a prior saying delta(0)=0, delta'(0)=0 recovers the gradient-at-origin claim (slide 25).
- Answers: parts 2 and 3 for the REDUCED model fitted; the one source that frames physical parameters as claims defined by the true system and shows by example that the fitted value depends on where the record samples (design range).
- Relation to the note: OVERLAPS Limits item 3 (bias of the reduced fit, dependence on sampling) and the per-claim view in outline (a claim defined on the true system, whether the data fix it). Does NOT own: no condition number, no fibre structure, no order 1/epsilon; their route to learning g is prior information on the discrepancy, not a fit of the full model. Says when a physical parameter can be learned: only with informative priors on the discrepancy, not from data alone (slide 28).
- Cite: Opening, as the field's statement of "the parameter has a meaning outside the model and a wrong model gives it a wrong value"; Limits item 3 (bias depends on design range). A referee will expect this. Read the paper before citing for anything but the abstract.

## Kaipio and Somersalo, approximation error approach (2005 book; 2007 JCAM 198:493-504, "Statistical inverse problems: discretization, model reduction and inverse crimes"; Arridge et al. 2006 Inverse Problems 22:175, "Approximation errors and model reduction with an application in optical diffusion tomography")
[SNIPPET]/[READ-abstract]: abstract-level records (Aalto, MaRDI) and the UEF group page, which says the error is treated as random, propagated to an additive term and marginalised, with a normal approximation of the likelihood. Full texts not reached (Arridge et al. PDF returned 403). Maclaren et al. (arXiv 1810.04350, abstract only, already on the shelf as maclaren_nicholson_2019) restate the method: the correction avoids over-confident and biased posteriors from a coarse model.
- What it proposes: fit the cheap (reduced) model; model the error f_accurate(theta) - f_reduced(theta) by its sample statistics (usually Gaussian, independent of the parameter in the basic version) and fold it into the noise. The unknown estimated is the shared parameter (e.g. a conductivity field), with "uninteresting" distributed parameters left unestimated.
- Answers: part 2 (how to account for the mismatch), REDUCED model fitted. The error is a nuisance variance, not a bias to be analysed per claim.
- Relation: FRAMES ONLY. In the basic version the leak is treated as parameter-independent noise, which is the opposite of the note's point that how the leak varies along the fibre sets kappa_g. Enhanced (parameter-dependent) versions not read; unverified whether any does this.
- Cite: Opening / Limits item 3, as the inverse-problems answer to "how to account for the mismatch" (reduced fit, error marginalised). Read at least Arridge et al. 2006 before citing in detail.

## Cotter, Dashti, Stuart 2010, Approximation of Bayesian inverse problems for PDEs (SIAM J. Numer. Anal. 48(1):322-345; arXiv 0909.2126)
[READ] ar5iv text, first 100000 of 113402 characters: Assumption eq. (2.6), Theorem 2.4, Corollary 2.5, Theorem 2.6 (Eulerian case, Thm 5.3 no rate).
- Theorem 2.4: if the potential obeys |Phi(u) - Phi^N(u)| <= K exp(eps||u||^2) psi(N), psi(N) -> 0, then d_Hell(mu, mu^N) <= C psi(N), C independent of N; moments, mean and covariance O(psi(N)) close. Cor. 2.5: same for the data-misfit potential from a forward-map approximation. Thm 2.6: weaker (ball-wise) bound gives convergence without rate.
- The full-model posterior mu is the target; mu^N (reduced forward map) approximates it. Same parameter u in both. This is the "forward error in the potential" = the note's leak, measured in Hellinger distance, at fixed data.
- Answers: part 2, in the limit of vanishing approximation error, either model's posterior; the reduced fit as an approximation to the full fit. 
- Relation: OVERLAPS the leak/forward-error notion and the Hellinger device used in §2.1 Class A (the leak Hellinger-small); FRAMES ONLY for kappa_g: no per-claim statement, no fibre (the map u -> G^N(u) is not a reduction ρ with a kernel; the reduced model has the same parameter). No data-size asymptotics, so nothing on information in a forgotten direction.
- Cite: §2.1 Definition 3 and §4.1 (grades), as the posterior-level counterpart of the leak, next to dashti_stuart_2013.
- Stuart 2010 Acta Numerica 19:451-559 "Inverse problems: a Bayesian perspective": [not opened] cited from memory for the same device (well-posedness, Hellinger stability of the posterior in the data and the forward map, Thm 4.2/4.6 by memory, unverified). Check before citing numbers.

## Spantini, Cui, Willcox, Tenorio, Marzouk 2017, Goal-oriented optimal approximations of Bayesian linear inverse problems (SIAM J. Sci. Comput. 39(5):S167-S196; arXiv 1607.01881v2)
[READ] abstract, §1 eqs. (1.1)-(1.4), Lemma 2.2, Theorem 2.3 with eqs. (2.10)-(2.12) (text from arXiv PDF). Proofs and §3-4 not read.
- Setup: Y = G X + E, prior N(0, Gamma_pr), quantity of interest Z = O X (a claim, linear in the FULL parameter). Posterior of Z: covariance O Gamma_pos O^T (1.4). Proposes the optimal low-rank negative update of the prior covariance of Z (Thm 2.3: generalised eigenpairs of the pencil (G Gamma_pr O^T Gamma_Z^-1 O Gamma_pr G^T, Gamma_Y); optimal for the Riemannian/Forstner distance, KL and Hellinger with exact mean). The directions selected are "informed by the data and relevant to the QoI" (abstract).
- Fits the FULL parameter's linear model; the forward operator G is exact (no model error considered: a text search for model error, misspecification, reduced model found none in the body). 
- Answers: part 1 (fit the full parameter, aim at a quantity), in the linear Gaussian case, with prior filling unidentified directions. Not parts 2 or 3.
- Relation: OVERLAPS the per-claim view. In the flat-prior limit the posterior variance of Z is O H^-1 O^T with H = G^T Gamma_obs^-1 G, the same quadratic form as kappa_g^2 = Dg (J^T J)^-1 Dg^T (Prop 4 proof). Their "relevant and informed directions" is the per-claim split in a linear problem. It does NOT own: a reduction rho with a fibre, the leak epsilon, the 1/epsilon order for a forgotten claim, the classification of claims by whether they are constant on fibres. 
- Cite: §2.5 / §4 (per-claim condition number): the linear-Gaussian posterior variance of a linear claim is this quadratic form; Opening, as the field that fits the full parameter and asks about a claim.

## Lieberman and Willcox 2013, Goal-oriented inference (SIAM Review 55(3):493-519, SIGEST; original SIAM J. Sci. Comput. 34(4):A1880-A1904, 2012, DOI 10.1137/110857763)
[READ-abstract] (MIT dspace record, search snippet; reprint PDF at kiwi.oden.utexas.edu rejected on certificate; core.ac.uk 403). Citation: the journal/year given in search results disagreed; both SIAM entries above are from the records, verify.
- Abstract: end goals in the inference lead to goal-oriented algorithms that target the parameters most relevant to prediction; in the linear case, balanced-truncation concepts give a "dimensionally optimal subspace regularizer"; also a low-dimensional parameterisation.
- Fits the full parameter, reduces it by the goal. Answers part 1, linear case. Relation as Spantini et al.: OVERLAPS the per-claim idea; OWNS nothing of Prop 4(ii), A_rho or the leak. Spantini et al. §1 says it extends the earlier [63] (probably Lieberman-Willcox; numbering unconfirmed).

## Calvetti, Dunlop, Somersalo, Stuart 2018, Iterative updating of model error for Bayesian inversion (Inverse Problems 34(2):025008; arXiv 1707.04246)
[READ-abstract] (arXiv/Caltech records via search; body not read).
- Replace an accurate forward model by a cheaper one; treat the modelling error as a random variable whose distribution is estimated from an estimate of the unknown's distribution and folded into the inversion; iterate; in the linear Gaussian case with finite-dimensional data the iteration converges geometrically (abstract). Point estimates beat those neglecting the error (numerics).
- Fits the reduced forward model to recover the SAME unknown as the accurate model; error is a Gaussian nuisance. Part 2, reduced model fitted.
- Relation: FRAMES ONLY (same family as Kaipio-Somersalo; error depends on the unknown only through its estimated distribution). Not read, so whether the error's dependence on a fibre direction is analysed is unknown.
- Cite: Opening / Limits item 3 with Kaipio-Somersalo.

## Sargsyan, Huan, Najm 2019, Embedded model error representation for Bayesian model calibration (Int. J. Uncertainty Quantification 9(4):365-394 by memory, unverified; arXiv 1801.06768)
[READ-abstract] (OSTI/Sandia records; body not read).
- Model error represented by a polynomial-chaos perturbation embedded in the model's own parameters (additive), so the corrected model stays physically structured; aims at approximate likelihood construction, model error estimation and separating model from data error.
- Reduced/imperfect model fitted. Part 2. Relation: FRAMES ONLY; closest in spirit to the note's "the leak imitates a change of c" (an embedded perturbation of the model's coefficients IS the part of the leak that a change of rho imitates), unverified.
- Cite: Limits item 3, as the calibration field's answer that puts the discrepancy inside the parameters.

## Berry and Harlim 2014, Linear theory for filtering nonlinear multiscale systems with model error (Proc. R. Soc. A 470(2167); arXiv 1311.1831)
[READ-abstract] (arXiv abstract page via search results; body not read).
- Linear Gaussian multiscale system, only slow variables observed: one specific choice of the reduced model's parameters (matching the actual error covariance) gives optimal filtering; nonlinear case: damping plus additive and multiplicative stochastic forcing; parameters estimated online.
- Reduced model fitted, aimed at the filtering/forecast, not at the full model's parameters. Part 2/3 for prediction. Relation: FRAMES ONLY. Closest to the "data assimilation: structural model error when the reduced model is fitted" item. Majda-Chen 2018 (already read, FRAMES ONLY) is the same group's line.

## Shelved (open-access)
`notes/literature/tuo_wu_2015_efficient_calibration/` (arXiv 1507.07280 preprint, July 2015 version), `notes/literature/spantini_2017_goal_oriented/` (arXiv 1607.01881v2), `notes/literature/ohagan_2015_inverting_imperfect_model/` (talk slides, Warwick). Plumlee 2017 not shelved (third-party host of a publisher copy). Cotter-Dashti-Stuart read from ar5iv, not shelved (arXiv 0909.2126, open: shelve if cited).

## Kennedy and O'Hagan 2001, Bayesian calibration of computer models (JRSS B 63(3):425-464)
[READ-abstract]: Summary read from the author-hosted PDF; body text garbled in extraction.
- Proposes calibration with a Gaussian-process discrepancy term to "correct for any inadequacy of the model ... revealed by discrepancy ... from even the best-fitting parameter values" (Summary, paraphrase). Reduced (imperfect) model fitted; part 2. Posterior of theta not given a meaning outside the model (Plumlee §2.2 and Tuo-Wu both say K-O'H gave no formal definition of the "true" theta; Tuo-Wu 2015 p.4, Plumlee §2.2).
- Relation: FRAMES ONLY. Cite: Opening, as the origin of the discrepancy term.

## White 1982, Maximum likelihood estimation of misspecified models (Econometrica 50(1); pages 1-25/26 by records, verify)
[SNIPPET] (Econometric Society page and secondary descriptions; not opened). The QMLE converges to the pseudo-true parameter (KL minimiser) with a sandwich covariance (Huber 1967 earlier for the sandwich). 
- Relation: OWNS the statement behind Limits item 3 that a reduced fit converges to a projection of the true law, not to the full model's parameter; the note's bias formula is the first-order form of pseudo-true minus true under local misspecification (Claeskens-Hjort 2003 already cited does the local-alternative version). Cite in Limits item 3 next to claeskens2003. Page numbers unverified.

## Frazier, Robert, Rousseau 2020, Model misspecification in ABC (JRSS B 82(2):421-444; arXiv 1708.01974)
[READ-abstract] (search record). Adjacent field (summary-statistic fits, i.e. reduced observables, of a misspecified model): ABC posterior concentrates on a pseudo-true value defined through the summaries; frequentist coverage lost; regression adjustment gives a different pseudo-true value. Reduced observables fitted; FRAMES ONLY for Limits item 3. Outside the assigned field; flagged because the note's setting (a fit through reduced observables) is the ABC/indirect-inference setting.

## Others met, abstract level only
- Gu and Wang 2018, An improved approach to Bayesian computer model calibration (S-GaSP; arXiv 1707.08215v2) [READ-abstract plus first page]: bridges L2 and GP calibration; calibrated model can fit poorly when the parameters are unidentifiable. FRAMES ONLY.
- Arendt, Apley, Chen 2012, Quantification of model uncertainty: calibration, model discrepancy, identifiability (J. Mech. Des. 134(10):100908) [SNIPPET]: confounding of calibration parameter and discrepancy; multiple responses help. FRAMES ONLY.
- Goldstein and Rougier 2009, Reified Bayesian modelling and inference for physical systems (JSPI 139(3):1221-1239) [READ-abstract]: probabilistic links between the model, a hypothetical improved model and the system. Closest in spirit to "a full model behind a reduced one", but statistical-judgement framing; no per-claim result found. FRAMES ONLY, unread beyond abstract.
- Van Beek et al. arXiv 2608.31047 (Aug 2026) and Colebank-Consagra arXiv 2610.09261 (Oct 2026) [READ-abstract]: local Fisher-geometry diagnostic of calibration identifiability; structural constraints on the discrepancy. FRAMES ONLY; recent, unreviewed preprints. Neither mentions identifiable functions of parameters (abstract only).
- Xie and Xu 2021 Bayesian projected calibration (arXiv 1803.01231) [SNIPPET]: same L2-projection definition as Tuo-Wu.

# Synthesis

## Verdict per source (one line each)
- Kennedy-O'Hagan 2001: FRAMES ONLY (origin of the discrepancy term; reduced model fitted).
- Brynjarsdottir-O'Hagan 2014: OVERLAPS Limits item 3 and the claim-defined-on-the-system view; nothing on condition numbers or 1/epsilon. [paper abstract; slides read]
- Tuo-Wu 2015: FRAMES ONLY / OVERLAPS Limits item 3 (pseudo-true target = L2 projection). [READ]
- Plumlee 2017: same as Tuo-Wu; says explicitly it makes no distinction between physical and tuning parameters. [READ]
- Kaipio-Somersalo / Arridge et al. / Calvetti et al. 2018: FRAMES ONLY (reduced fit, error marginalised as noise). [abstract level]
- Cotter-Dashti-Stuart 2010: OVERLAPS the leak (forward-error potential, Hellinger); FRAMES ONLY for kappa_g. [READ]
- Stuart 2010 Acta Numerica: not opened.
- White 1982: OWNS the pseudo-true statement behind Limits item 3. [SNIPPET]
- Lieberman-Willcox 2013, Spantini et al. 2017: OVERLAP the per-claim view (full parameter, claim of interest, informed-and-relevant directions) in the linear Gaussian case with exact forward model; own neither Prop 4(ii) nor A_rho. [abstract; Spantini READ in part]
- Berry-Harlim 2014, Sargsyan et al. 2019, Arendt et al. 2012, Gu-Wang 2018, Goldstein-Rougier 2009, Frazier et al. 2020, two 2026 preprints: FRAMES ONLY. [abstract/snippet]
- Nothing found OWNS Prop 4(ii) (a forgotten claim has finite condition number of order 1/epsilon set by the leak along the fibre and by the sampling), A_rho, or the leak classes.

## Against the three statements asked about
- Prop 4(ii): not found in this field. Nearest: the flat-prior posterior variance of a linear claim, O H^-1 O^T (Spantini et al. 2017, eq. 1.4 with a flat prior; ⟦HAND⟧ identification with kappa_g^2 = Dg (J^T J)^-1 Dg^T, same form), which gives the formula but has no fibre/leak block structure. The block-inverse Schur-complement display is plain linear algebra applied to a leaky reduction.
- Per-claim view (A_rho, kappa_g): the idea "inference aimed at a quantity of interest, directions both informed and relevant" is owned by goal-oriented inference (Lieberman-Willcox 2012/13; Spantini et al. 2017) and, for a claim defined on the true system, by Brynjarsdottir-O'Hagan 2014 (physical parameter as a functional of reality). The A_rho classification (which claims are constant on fibres of rho) is not found. Continues the earlier finding (NPS answer per prediction) that "per claim" alone is not new.
- Limits item 3 (bias of a reduced fit): OWNED in kind: pseudo-true parameter (White 1982; Tuo-Wu 2015; Plumlee 2017), design-dependent bias shown by example (Brynjarsdottir-O'Hagan 2014 slides 11-12), local-misspecification form (Claeskens-Hjort 2003, already cited). The note's addition is the specific form omega^T(k-k0) tied to the fibre coordinates, not claimed.

## The three sources a referee would most expect
1. Kennedy and O'Hagan 2001 (the discrepancy term; how to account for the mismatch).
2. Brynjarsdottir and O'Hagan 2014 (the physical parameter is a claim about the system; a wrong reduced model gives it a wrong value; learning it needs more than data).
3. Kaipio and Somersalo (2007; Arridge et al. 2006), the approximation error approach (model-reduction error in an inverse problem). Tie: Tuo-Wu 2015 with White 1982 for the pseudo-true target in Limits item 3.

## Does the framing survive?
Partly. "The literature answers from the reduced side" holds for the "how to account for the mismatch" question: Kennedy-O'Hagan, Tuo-Wu, Plumlee, Kaipio-Somersalo, Calvetti et al., Sargsyan et al., Berry-Harlim all fit the reduced or imperfect model and either add a discrepancy term, marginalise the error as noise, or redefine the target as a projection. Cotter-Dashti-Stuart take the full posterior as the target but only as the limit of vanishing approximation error. The field does NOT take "the other side" in the note's sense (the full model fitted through a reduction with a leak, and the question which claims the record fixes, with a rate). But two parts of the sentence need softening: (a) "fit the full parameter, aim at a claim" is the standing setup of goal-oriented inference (exact forward model, linear Gaussian), so the note's side is not empty, only its leak and fibre structure are; (b) Brynjarsdottir-O'Hagan already pose the claim-meaning question for the reduced fit and answer it negatively (identification only through prior information on the discrepancy), so the note's contrast should be put as: they ask whether a claim defined on the system can be learned through a wrong model and answer by priors; the note asks which claims are fixed by the record under a leak, and how badly, with the full model fitted and no prior on the discrepancy. Hold that sentence only after Brynjarsdottir-O'Hagan's paper (not slides) and the Kaipio-Somersalo/Arridge enhanced (parameter-dependent) error model are read.

## Limits of this scout
About 24 searches and fetches. Read in the body: Tuo-Wu (first pages, Thm 1-3 located), Plumlee (§2.1-2.2, Thm 1), O'Hagan slides, Cotter-Dashti-Stuart (to Thm 2.6), Spantini (to Thm 2.3). Abstract or snippet only: Brynjarsdottir-O'Hagan paper, Kennedy-O'Hagan body, Kaipio-Somersalo, Arridge, Calvetti, Sargsyan, Berry-Harlim, Lieberman-Willcox, White, Stuart 2010, Frazier, Arendt, Goldstein-Rougier. Journal pages from memory or records, flagged where unverified. Not searched: Tuo-Wu 2016 JUQ body, Bayarri et al. 2007, Higdon et al. 2004, Hjort-Claeskens model-average work beyond the shelf.
