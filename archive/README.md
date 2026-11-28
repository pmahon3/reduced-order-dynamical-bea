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
- **Leans on.** In the paper: the setup and Propositions 1–3. In `hidden_coordinates/` below (moved out of the
  paper later the same day): the fibre as content, the definition of a covariant intervention and `prop:kinds`.
  Labels still in the paper: `eq:blocks`, `eq:efficient`, `eq:leakrate`, `eq:datametric`,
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
  calls the misfit the forward error, written Δφ, and a difference between two fitting models the backward error,
  written Δθ. The archived text also writes cond for the condition number (now κ) and κ, κ′ for the couplings of
  Example C (now μ, μ′). Known rough spots, from the assessment of 2026-11-27: two dead ends told as narrative ("It is tempting…",
  "one expects… It is not"), "ours" in the status column of the class table, a 350-word caption on Figure 4, and a
  footnote crediting an audit by date.

## `hidden_coordinates/`: which unseen directions are facts about the system

- **What.** The second half of the section "The fibre as content": the definition of a change of hidden coordinates
  (a relabelling of the unrecorded variables that leaves every recorded trajectory unchanged) and of a covariant
  intervention; the Proposition "two kinds of fibre direction"; the list of neighbouring work; the definition of
  the *content* of a fibre as the fibre modulo such changes. With it: the Opening's paragraph on the same point, one
  sentence of the Conclusion, one clause of §1.7, the vocabulary sentence that named coordinates "recorded" and
  "hidden", and the last sentence of Example A's entry on two conditions.
- **File.** `hidden_coordinates/hidden_coordinates_cut_2026-11-27.tex`, verbatim. Typeset: `paper/core.pdf` at commit
  `fbd1b81`, pages 1, 2, 4, 9–10 and 13.
- **Why set aside** (2026-11-27). The paper now treats a model as inputs in and the regularity of the record out.
  Nothing in Propositions 1 to 4 mentions what is inside the model. The distinction is used by the intervention
  material above and would be used by a treatment of nested scales.
- **What it adds when brought back.** It separates two kinds of direction the record cannot see: a relabelling of
  hidden variables (the same system, described differently) and a real difference between systems. Without it the
  paper counts both as different models that the record cannot tell apart, which is true but coarser.
- **Leans on, still in the paper.** The reduction ρ and its fibres; `sec:content` (now titled "The fibre as a
  prediction"), which keeps the opening of the old section.
- **Checks.** None of its own. Its one mark for unread sources (the neighbours) moved with it. The Lean lemmas on
  hidden rescalings in Examples A and B are listed under `interventions/`.

## `parameters_and_state/`: inputs split into parameters and a starting state

- **What.** A paragraph of §1.1 written and removed on the same day: a model has two kinds of input, parameters θ
  (what its dynamics holds fixed) and a state X = (x, z) (what it updates); the model is Ψ(θ, X); the record is
  assumed long enough to forget its start. With it: one sentence each from §1.2, §1.4 and Limits, and a clause of
  Example A.
- **File.** `parameters_and_state/parameters_and_state_cut_2026-11-27.tex`, verbatim. Typeset: `paper/core.pdf` at
  commit `fbd1b81`, pages 2, 3, 10 and 13.
- **Why set aside** (2026-11-27). The general treatment needs no such split: every input, the starting state
  included, is written θ. A starting state the dynamics forgets is then one more direction the record cannot see,
  and the assumption about long records is not needed.
- **What it adds when brought back.** Names for what is handed between levels in a nested treatment: a state held
  frozen goes down as a parameter, and an average over states comes up as a coefficient. Example A already shows
  both (Appendix A.1).
- **Sources and records.** The three-letter convention and the remark that a parameter appended to the state "does
  not possess any forgetting property" (Kantas et al. 2015); the split between a residual in the equation and a
  shifted start (Corless 2025); the search report `notes/SCOUT_notation_parameters_states_2026-11-27.md`; the worked
  case `notes/check_parameter_against_state.py`; `doc/LOG.md`, entries of 2026-11-27.
- **Kept in the paper from this episode.** y for the record and z for the hidden variable of each example; one
  sentence in §2.3 saying the factor T is for inputs the dynamics does not forget, with its check in Table 2.
