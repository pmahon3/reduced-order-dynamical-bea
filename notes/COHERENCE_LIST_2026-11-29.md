# What has to cohere across the domains (2026-11-29)

reviewed: false. Machine-drafted at the user's request: "lets make a list of what we need to cohere cross domains
including, backwards error/error analysis, statistical mechanics (renormalization group/theory), perturbation theory,
information geometry, and philosophical underpinnings and desiderata for a data driven theory of order reduced
dynamical models and 'model free' or 'model relative' order parameter inference."

Each row is one thing that every domain has under its own name. For the theory to cohere, the names in a row must be
shown to be the same object, or the difference must be stated. "Here" says where the project stands on it today.
Entries not marked as read are from memory or reported by a search; the reading record is in `doc/LOG.md` and the
two `SCOUT_*` notes.

## A. The objects

| # | What must be one thing | Error analysis | Statistical mechanics, renormalisation | Perturbation theory | Information geometry and statistics | Here |
|---|---|---|---|---|---|---|
| 1 | What is held fixed, against what moves | the data of the problem, in parts (matrix and right-hand side; equation and starting condition) | couplings, against configurations that are summed over (read) | constants of the equation, against constants of integration, which get renormalised (read) | coordinates on the family of distributions | θ covers every input in one sentence of §2.1; undecided |
| 2 | The rule, against its solution | the equation, against the computed solution; the leftover is computed on the rule (read) | the Hamiltonian or generator, against the distribution it gives | the differential equation, against its expansion | the model, against a point of the family | Ψ is the solution; the rule has no name; undecided |
| 3 | What a record is a sample of | the exact solution | the equilibrium or path distribution | the true trajectory | a distribution; a point on a manifold | "regularity"; read as the lab's "possibility space", gap stated |
| 4 | The coarse description | (none of its own) | block variables; relevant variables; order parameter | slow variables; amplitudes; normal-form coordinates | a statistic; a sufficient statistic | statistic φ, reduced observables, reduced coefficients. "Order parameter" is not defined in the paper |
| 5 | The reduction as two maps, one on records and one on parameters | (the approximate method) | coarse-graining, with renormalised couplings induced by it (read) | a near-identity change of variables, with the reduced equation's coefficients (reported) | a map between families induced by a statistic | φ and ρ; checked on one step of decimation. Whether the reduced model lives in the same space, so the map can be repeated: open |

## B. The errors and their sizes

| # | What must be one thing | Error analysis | Statistical mechanics, renormalisation | Perturbation theory | Information geometry and statistics | Here |
|---|---|---|---|---|---|---|
| 6 | Forward error, backward error, and which part of the input carries it | settled (read); leftover in the equation, or a shifted start | (not named this way) | the residual of a truncated expansion as a backward error (read: Corless and Fillion) | bias and misfit; nuisance directions | Δφ and Δθ; settled case recovered on the oscillator; a shifted start is not treated |
| 7 | The leak: what the reduced description gets wrong | the method's forward error | corrections from irrelevant directions | higher-order terms; transients and layers | misspecification of a narrow model inside a wide one (read: Claeskens and Hjort) | ε; Proposition 4; one conjecture. The match with corrections to scaling is unchecked |
| 8 | The tolerance, or scale of resolution | size of uncertainty in the data | a cutoff, a precision, a sample size (reported) | the order of truncation | sampling variability; record length | tol; T to the power −1/2 for a whole record |
| 9 | A distance between regularities | a norm on solutions | relative entropy between coarse distributions (reported) | a norm on trajectories | Fisher metric; Kullback–Leibler divergence | through a statistic, or Fisher for the whole record. The divergence of the user's parked note is in the other repository. Not unified |

## C. Sensitivities and what data fix

| # | What must be one thing | Error analysis | Statistical mechanics, renormalisation | Perturbation theory | Information geometry and statistics | Here |
|---|---|---|---|---|---|---|
| 10 | Sensitivity, read both ways | condition number of a problem and of its inverse | relevant and irrelevant directions; exponents; how information about each direction changes with the level of coarsening (read: Machta et al.) | secular growth; stiffness | stiff and sloppy directions; eigenvalues of the Fisher metric | κ for the fit; robustness read forwards in §3.7. How it multiplies across levels: set aside |
| 11 | What the data fix, and the classes they cannot split | models "just as good as the exact one" | universal quantities; universality classes (read: Batterman and Rice) | what the normal form retains | identified functions; observational equivalence | identified algebra; fibres; class-level tests are one thin subsection; exponents absent |

## D. Across levels

| # | What must be one thing | Error analysis | Statistical mechanics, renormalisation | Perturbation theory | Information geometry and statistics | Here |
|---|---|---|---|---|---|---|
| 12 | Roles that change with the level: a state at one level held fixed at the next faster one; averages handed up as coefficients | (none found) | background field; flow of couplings; fixed points | frozen slow variable; averaging; the renormalisation-group equation as the amplitude equation (read: Chen, Goldenfeld and Oono) | (none found) | archived (`archive/parameters_and_state/`); nested scales set aside on the user's word |
| 13 | Where it fails | no backward error exists; ill-conditioning | at a transition; no scale invariance | no separation of scales; limits that do not commute | singular models; weak identification (read: Andrews and Cheng) | Limits; the three limits after Proposition 4 |

## E. What the theory is for

| # | What must cohere | Sources | Here |
|---|---|---|---|
| 14 | An explication must recover the settled case in *each* domain it borrows from | Carnap, through the Stanford Encyclopedia (read) | error analysis: recovered on the oscillator. Renormalisation: one step of decimation computed, not in the paper. Perturbation theory and information geometry: no settled case stated |
| 15 | Mechanism without reduction: which claims about the rule the coarse behaviour warrants; what interventions add | Kaplan and Craver (read); Batterman and Rice (read); Ross, Jirsa and McIntosh (read) | propositions 1 to 4; interventions archived; the programme question searched once (`PROGRAM_PRIOR_ART_2026-11-23.md`) |
| 16 | Order parameters inferred from the record alone, against order parameters relative to a class of models | (not yet searched for this project) | the delay-embedding notes in the mathematics repository take the record first; the paper assumes a model class. Not joined |
| 17 | Who owns each piece, and what the arrangement adds | the two audits | every piece owned so far; the arrangement is the only candidate contribution |

## Decisions the list shows are tangled together

- Rows 1, 2, 5 and 12 are one decision seen four ways: what Ψ is, what θ is, whether the reduction can be repeated,
  and how roles change with the level.
- Rows 6 to 9 need one choice of distance between regularities and one meaning of tolerance.
- Rows 14 and 16 decide the scope: one concept sharpened for one use (the paper now), or a theory that also infers
  the order parameters.
