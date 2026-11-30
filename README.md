# Backward error analysis of reduced-order dynamical models

An exposition note. When a full dynamical model is fitted through statistics that a reduced model predicts, what does a good fit establish about the full model?

**Status:** a working note, not peer reviewed. Every result in it is credited to its owner and nothing is claimed as new. Much of the text is machine-drafted under the author's direction.

The note: [`paper/core.pdf`](paper/core.pdf) (20 pages).

## The question, on one case

A slow variable *x* is recorded. A fast variable *z* is hidden.

    dx/dt = ε₀ x − b x z
    dz/dt = −γ (z − a x²),        γ large

The fast variable settles to *z* ≈ *a x²*, and the recorded variable then follows a reduced model, d*x*/d*t* ≈ ε₀ *x* − *ab* *x*³. The full model has four parameters (ε₀, *a*, *b*, γ). The record depends on them almost only through two numbers: ε₀ and the product *ab*. Double *a* and halve *b*: the full model has changed and the record has not.

Numerical analysis has words for this. A model that reproduces the data has a small *forward error*: its output is close to the data. Its *backward error* is how far its parameters can be from the true ones while it still does so. For a claim, the backward error is at most the forward error times the claim's *condition number*.

- A claim about *ab* is well conditioned. Its condition number is the reduced model's own when the reduction is exact, and at least that when it is not.
- A claim about *a* or *b* alone has an infinite condition number. Rescaling the hidden variable trades one for the other and leaves the record as it was, so no amount of this record fixes it.
- A claim about γ is fixed only by the small correction the fast variable leaves in the record, of size 1/γ. Its condition number grows without bound as γ grows.

## What the note contains

The note sharpens one concept, backward error, for one new use, and builds up from the case where the concept is already standard.

- **The concept in numerical analysis.** Forward error, backward error and condition number, with two standard cases: a linear system, and a numerical scheme for a differential equation.
- **The definition** for a model fitted through a statistic of its record, reached from those errors stated on the state of a differential equation, without noise and with it.
- **A reduction.** Which claims about the full model a record fixes: those that depend on the parameters only through the reduced coefficients. Also the claim that degeneracy gives robustness, read as a prediction, with a measure of how much a claim varies across the full models a record cannot tell apart.
- **Several conditions.** More conditions and independent measurements enlarge what is fixed.
- **A leak.** What a small departure from the reduction adds, and at what record length, with one statement of the bound on a claim's backward error (Proposition 4).
- **Worked examples** in the appendix. The arguments in the body are general; the particulars are here. One example of a numerical scheme: an oscillator and a logistic equation solved by Euler's method. Three for reductions, set against the sections of the body in one table: the slow–fast system above, a Landau free energy with a slaved variable, and a two-variable linear Gaussian process with one variable recorded.

The results are assembled from known ones: invariance and identification in statistics and econometrics, backward error analysis, sloppy models, and others. The note names the owner beside each. A `[CHECK: …]` mark in the text flags a source not yet read at the level cited.

## Layout

| Path | Contents |
|---|---|
| `paper/` | The note: `core.tex`, `core.pdf`, `refs.bib`, and the script that draws the computed figures. |
| `notes/` | Prior-art searches and audits (`AUDIT_*`, `SCOUT_*`), numerical checks (`check_*.py`), and a simulation study of one estimator (`estimator_*`, results in `estimator_results/`). |
| `doc/LOG.md` | The dated working log: predictions written down before each check, outcomes, audits and corrections. Long and unpolished. |
| `archive/` | Material set aside from the note, kept whole with an index (`archive/README.md`). At present: what a record fixes about the response to an intervention; which unseen directions only relabel hidden variables; inputs split into parameters and a starting state. |

Some algebraic steps are machine-checked in Lean 4. Those files are in a separate repository and are not included here.

## Building and checking

    cd paper && latexmk -xelatex core.tex      # needs XeLaTeX, biber and the Georgia font
    python3 notes/check_forward_error_through_reduction.py      # needs numpy

Most scripts need only numpy and scipy. Two also use sympy, the figure script uses matplotlib, and the two `exampleA_*jax.py` scripts use jax.

## Related

The application to a whole-brain model fit: [tvb-error-analysis](https://github.com/pmahon3/tvb-error-analysis).
