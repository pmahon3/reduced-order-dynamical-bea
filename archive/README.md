# Archive: material set aside

Content that is relevant but off the paper's main line goes here, whole, so that pieces can be brought back later.
Nothing here is part of the paper and nothing here is claimed.

**How an entry is logged.** One folder per topic, the text moved verbatim, and one entry below that says:
what it is, the commit it was cut from, why it was set aside, what it leans on in the paper, what is checked, and
what bringing it back would take. The full text as last typeset is always recoverable from the commit named.

## `interventions/`: what a record fixes about the response to an intervention

- **What.** Sections 4 ("What interventions add") and 5 ("What the record fixes, by class") of the note as it stood
  at 27 pages, with the two Opening paragraphs and two Conclusion paragraphs that summarised them, the appendix
  entries of Examples A, B and C that belonged to them, and Figure 4.
- **File.** `interventions/interventions_cut_2026-11-27.tex`, verbatim. It does not compile alone. Typeset version:
  `paper/core.pdf` at commit `e6bb0d2`, pages 1, 11–18 and 19–24.
- **Why set aside** (2026-11-27). The paper's line is the backward-error reading of a fit made through a reduced
  model. The intervention material answers a different question and was half the length.
- **What is in it.**
  - The gap between two families of laws on one parameter space (record; record under an intervention), and the
    remark that a gap defined inside the record alone is empty by the Cramér–Rao inequality.
  - Definition: the reduced effect of an intervention.
  - Proposition: the projection criterion (response = time-integrated correlation with the intervention's score
    projected on the recorded path), with a counterexample showing it is sufficient only, and the exact condition
    through Fisher's identity.
  - Proposition and two corollaries: the equilibrium case (conditional mean of the perturbing potential).
  - Proposition: the averaged reduced effect across a time-scale separation (conditional covariance).
  - The intervention clause of the leaky-correction conjecture. The generator itself stays in the paper
    (Appendix A.1, Conjecture 1).
  - Proposition: pushes on a recorded coordinate out of equilibrium (recorded increment minus current velocity).
  - Proposition and remark: the static response in the linear Gaussian class.
  - The table of classes (linear Gaussian, finite hidden Markov, exact marginalisations, nonlinear diffusions).
  - Example entries: the calibration gap in A; A with a noisy fast variable and the estimator study; B under a
    field on the hidden variable; C's trade, its fast-sector version and the table of responses.
- **Leans on, still in the paper.** The setup and Propositions 1–3; the fibre as content and the definition of a
  covariant intervention (§2.5); labels `eq:blocks`, `eq:efficient`, `eq:leakrate`, `eq:datametric`,
  `eq:jointmetric`, `eq:forwardg`, `eq:correction`, `eq:correctioncoef`, `eq:leakynoise`, `fig:reduction`,
  `prop:kinds`, `sec:content`, `app:exB`, `app:examples`.
- **Figure 4** is `paper/fig_instantiated.pdf`, drawn by `paper/fig_instantiated.py`. Both stay in `paper/`, since the
  same script draws Figure 3.
- **Citations used only there** (entries remain in `paper/refs.bib`): abramov2013, agarwal1972, allman2009,
  anderson1969, baiesi2009, basu2018, beckers2019approx, bonhomme2022, chetrite2008, glynn2019, hairer2010,
  kaplan2011, lindquist1979, louis1982, lucente2022, maes2020, pavliotis2007, petrie1969, prost2009, rubenstein2017,
  seifert2010, speck2006, vanschuppen1986.
- **Checks cited only there.**
  - Lean (separate repository): `ReductionExamples.response_sq_le_var_mul_info`, `effective_potential_hasDerivAt`,
    `conditional_mean_of_recorded`, `averaged_drift_hasDerivAt`, `tilt_integral_hasDerivAt`, `reversible_inverse`,
    `exampleC_response_x`, `response_decomposition`, `response_split`, `response_split_noinv`,
    `local_mean_velocity_matrix`, `exampleA_leaky_effect`, `exampleA_hidden_rescaling`, `exampleB_hidden_rescaling`,
    `exampleC_fast_sector_points`, `integrated_autocov_symmetric_part`.
  - Scripts and records in `notes/`: `PROJECTION_REVERSAL_CHECK.md`, `check_averaging_correction.py`,
    `check_exampleA_noisyfast.py`, `check_leaky_gap.py`, `check_response_split.py`, `check_increment_variance.py`,
    `estimator_run.py`, `estimator_plan.md`, `condition_number.md`.
- **Status.** Audited as not new, with owners credited in the text: `notes/AUDIT_projection_2026-11-21.md`,
  `notes/projection_criterion_prior_art_2026-11-21.md`, `notes/PROJECTION_REVERSAL_CHECK.md`,
  `notes/TIMESCALE_AND_PUSH_CHECK.md`. Sources not read at the level cited are marked `\CHECK{}` in the text.
- **To bring a piece back.** Section and proposition numbers typed by hand in the text are those of the 27-page
  version. Its letters and names are also the older ones: y for the hidden variable (the paper now writes z and keeps y
  for the record); a model Ψ(θ) with no starting state (now Ψ(θ, X)); and the two errors named the other way round.
  There the misfit is the "backward error" BE and the spread among parameters the "forward error" FE. The paper now
  calls the misfit the forward error FE and the spread among parameters the backward error BE. Known rough spots, from the assessment of 2026-11-27: two dead ends told as narrative ("It is tempting…",
  "one expects… It is not"), "ours" in the status column of the class table, a 350-word caption on Figure 4, and a
  footnote crediting an audit by date.
