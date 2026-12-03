reviewed: false

# Footnotes pass, 2026-12-03

Request: "put appendix in new page, references in new page, move notes to footnotes, we have a lot of them so see if there any that are resolved/can be cut".

File changed: `paper/core.tex` only (and `paper/core.pdf` rebuilt). Snapshot before the pass: `~/.claude/jobs/898b1db8/tmp/pass/core_before_footnotes.tex`.
Scripts: `~/.claude/jobs/898b1db8/tmp/pass/fn/scripts/{apply.py,check.py,record.py}`.

## What changed

- The 7 `notes` environments are gone. Their 36 items are 32 footnotes plus 1 cut. Item N4.a was split into two footnotes, one for each of its two sentences. Three sentences carry more than one item: N2.e+N2.f+N2.j, N3.a+N3.b and N3.c+N3.d.
- `\newenvironment{notes}`, the `endnotes` package, the `\makeenmark`/`\enoteformat` styling, `\notesname` and `\theendnotes` are removed.
- `\CHECK{#1}` is now `\unskip\footnote{Not read at the level cited: #1}`. The `\unskip` removes the space before the mark.
- A new macro `\CHECKin{#1}` prints `[not read at the level cited: #1]`. It replaces `\CHECK` for the four marks that now sit inside a footnote, because a footnote inside a footnote breaks. `grep '\\CHECK'` still finds all six.
- `\clearpage` was added before `\appendix` and before `\printbibliography`.
- Edits inside footnote text, apart from `\CHECK` becoming `\CHECKin`:
  - `\parencite` became `\textcite` where it stood bare after a "Topic:" colon (N1.a, N3.a, N3.b, N3.i, and the first citation in N3.j);
  - N3.h lost its self-pointer "(\S\ref{sub:ex3})", since the footnote now sits in that subsection.
  - Every key and locator is unchanged.
- No body sentence changed. No footnote sits in a tabular, a caption, a float, a section title or math.
- Kept as is: `\NUM` and `\PRO` are defined but unused. They are outside this pass.

## Cut (1)

- N3.g, "A reading of the identified algebra … the semantic layer … \parencite{fillion2021}". Cut under rule (c): it is an aside, a reading or interpretation, and it credits nothing the paper uses. "Semantic layer" appears nowhere else in the paper. `fillion2021` was cited only here, so it drops out of the printed bibliography. Its `refs.bib` entry is unchanged.

Considered for a cut and kept:
- N2.a, errors written as changes (`corless2016` §2). The same key and locator appear inline at l.78, but they credit the definition of backward error, not the Δ notation, and the place differs, so rule (a) does not strictly hold. The item is anchored at Definition 1, where Δθ is defined.
- N1.a against N3.e (both cite `lehmann2005` ch. 6). They credit different things: the theorem in the Opening, and Proposition 1's status. Rule (d) does not apply.
- N2.e, N2.f and N2.j all concern accepting a model within the data error. Each credits a different owner, so they are merged into one footnote and none is cut.
- N7.g, `kreutz2012`. Its topic, the response to an intervention, is still named in the Opening as set aside. The item is anchored there.
- N3.h, `watanabe2009`. It is prior art on parametrisations with fibres, and keeping it follows "if unsure, keep".

## \CHECK marks (6): all kept

None of the six sources is recorded as read. READS_A and READS_B (2026-12-03) cover Fillion–Corless, Fillion–Moir, Rothenberg, Andrews–Cheng, Arioli, Claeskens–Hjort, Raue, Molinari, Chis and Villaverde. Their marks were already removed before this pass, so the snapshot holds none of them. None of the six flagged clauses was cut.

| # | mark | where now | decision | evidence |
|---|------|-----------|----------|----------|
| 1 | Morozov 1966 and Engl, Hanke and Neubauer 1996: unread | inside footnote N2.e/f/j (`\CHECKin`) | keep | `doc/LOG.md` l.3451, "Engl–Hanke–Neubauer, Morozov: unread" |
| 2 | Alekseev–Gröbner formula: the original papers and Hairer, Nørsett and Wanner, Thm I.14.5, unread | inside footnote N2.g (`\CHECKin`) | keep | LOG l.3093, "stay unread"; SCOUT_unread_sources l.74 |
| 3 | Lee 2012, Thm 4.12: unread | body, proof of Prop. 2 (*Locally*), footnote | keep | LOG l.3398, "Lee Thm 4.12 (unread)" |
| 4 | Chernoff 1952; Cover and Thomas 2006, Thm 11.9.1: recalled, unread | body, §2.6 first paragraph, footnote | keep | LOG l.3243, "the Chernoff exponent is uncited" |
| 5 | estimability criterion: no source cited | inside footnote N4.b (`\CHECKin`) | keep | LOG l.3244 and l.3701 ("the mark stays"); READS_A Mark 4 |
| 6 | the quasi-steady-state literature beyond Transtrum and Qiu 2016: unread | inside footnote N4.c (`\CHECKin`) | keep | no read recorded |

One inconsistency is left as it was. `lee2012` Thm 4.12 is cited a second time, in the proof of Prop. 4 (*The bound*), without a mark.

## Counts and pages

- Notes items: 36, split into 37 pieces because N4.a was split. 35 became footnotes and 1 was cut.
- Footnotes in the paper: 34. Of these, 32 come from the notes and 2 from `\CHECK` marks in the body.
- Pages: 22 before (clean build of the snapshot), 23 after. The appendix starts on p. 17 and the references on p. 22.

## Build and checks

- Clean build in `~/.claude/jobs/898b1db8/tmp/pass/fn/after/`: xelatex, biber, xelatex, xelatex, each under `perl -e 'alarm shift; exec @ARGV' 180`. All four exited with code 0.
- The log has no `!` errors and no undefined or multiply-defined references or citations.
- Remaining warnings, all present before the pass:
  - biber's duplicate key `machta2013`;
  - two overfull hboxes at the `\printbibliography` line (2.2pt and 12.3pt).
- The PDF was copied to `paper/core.pdf`.
- `check.py` results:
  - All 49 (locator, key) pairs in the snapshot's notes are now in a footnote of the new `core.tex`, except one. That one, `fillion2021` with no locator, is found in this record's cut entry, under the heading `### N3.g`. The script reads this file to check it.
  - The body is identical once footnotes and `\CHECK` are stripped from both files, apart from the two `\clearpage`s and `\theendnotes`.
  - No footnote sits inside a tabular, float, caption, title, `$…$` or display. The script flagged 6 positions as inside a display, a false positive from `\\[2pt]` row spacing; a rerun that ignores `\\[` found none.
  - No footnote is nested inside another.
- `apply.py` asserts that each block's items, joined, equal the block's text after whitespace normalisation, so no remark sentence was dropped.

## Items

Line numbers are those of the snapshot. "Footnote text (changed)" appears only where the footnote differs from the verbatim item.

### N1.a

Verbatim: Lehmann's theorem: \parencite[ch.~6]{lehmann2005}.

Footnote: \section*{Opening}, snapshot line 57, at the end of the sentence.

> Behind this is Lehmann's theorem: an invariant statistic and an equivariant model give a distribution that depends on the parameter only through its orbit.

Footnote text (changed): Lehmann's theorem: \textcite[ch.~6]{lehmann2005}.


### N2.a

Verbatim: Errors written as changes: \textcite[\S2]{corless2016}.

Footnote: \subsection{The models a record admits}, snapshot line 194, at the end of the sentence.

> A \emph{backward error} of $\theta$ is a change $\Delta\theta=\theta'-\theta$ to a model $\theta'\in\Theta_{\unc}(y)$.


### N2.b

Verbatim: The symbol $\kappa$ for a condition number: \textcite{arioli2004}.

Footnote: \subsection{The models a record admits}, snapshot line 204, after "The \emph{condition number of the fit}".

> The \emph{condition number of the fit} is [display]


### N2.c

Verbatim: The term structured backward error: \textcite[(2.1)]{higham1992}.

Footnote: \subsection{The errors on the state}, snapshot line 125, at the end of the sentence.

> So $\Delta\theta$ is the backward error confined to the changes of the equation the parameters can make: a structured backward error.


### N2.d

Verbatim: Data uncertainty: standard and expanded uncertainty, Type A evaluation by statistics and Type B by other means, \textcite[clauses 2.2.3, 2.3.1--2.3.6, 6.2.1]{jcgm2008}.

Footnote: \subsection{Objects}, snapshot line 102, at the end of the sentence.

> $\unc$ belongs to the record, not to any model.


### N2.e

Verbatim: A backward error compared with the size of any uncertainty in the data: \textcite[\S1]{higham1992}; with data errors or modelling errors, \textcite[p.~3]{corless2016}.

Footnote: \subsection{The models a record admits}, snapshot line 186, at the end of the sentence. Shares one footnote with N2.f, N2.j.

> So equality cannot test a fit (\S\ref{sub:base}), and the level set gives way to the inverse image of the ball about the data.


### N2.f

Verbatim: Accepting what fits within the noise level, the discrepancy principle: \textcite[(4.4)]{clason2020}, after Morozov and Engl, Hanke and Neubauer \CHECK{Morozov 1966 and Engl, Hanke and Neubauer 1996: unread}.

Footnote: \subsection{The models a record admits}, snapshot line 186, at the end of the sentence. Shares one footnote with N2.e, N2.j.

> So equality cannot test a fit (\S\ref{sub:base}), and the level set gives way to the inverse image of the ball about the data.

Footnote text (changed): Accepting what fits within the noise level, the discrepancy principle: \textcite[(4.4)]{clason2020}, after Morozov and Engl, Hanke and Neubauer \CHECKin{Morozov 1966 and Engl, Hanke and Neubauer 1996: unread}.


### N2.g

Verbatim: Residual carried forward \eqref{eq:carried}: the nonlinear variation-of-constants formula of Alekseev and Gr\"obner, as stated by \textcite[(2)]{hudde2024} \CHECK{Alekseev--Gr\"obner formula: the original papers and Hairer, N{\o}rsett and Wanner, Thm I.14.5, unread}; \textcite[(4)]{corless2025} uses it.

Footnote: \subsection{The errors on the state}, snapshot line 132, at the end of the sentence.

> This is the nonlinear variation-of-constants formula.

Footnote text (changed): Residual carried forward \eqref{eq:carried}: the nonlinear variation-of-constants formula of Alekseev and Gr\"obner, as stated by \textcite[(2)]{hudde2024} \CHECKin{Alekseev--Gr\"obner formula: the original papers and Hairer, N{\o}rsett and Wanner, Thm I.14.5, unread}; \textcite[(4)]{corless2025} uses it.


### N2.h

Verbatim: With the same noise, almost surely: \textcite[Thm~1.1]{hudde2024} with $f$ the identity and $B=\sigma$, where its Skorohod integral and its second-order term vanish. It asks that the computed trajectory be an It\^o process on the same Brownian motion with predictable drift, that the solution be twice continuously differentiable in its start, and moment bounds, its (5)--(6) among them, for some $p>4$.

Footnote: \subsection{The errors on the state}, snapshot line 167, at the end of the sentence.

> For a computed trajectory driven by the same noise as the exact one, from the same start, \eqref{eq:carried} holds almost surely at each time when the noisy solution is twice continuously differentiable in its start, with bounded moments.


### N2.i

Verbatim: Relative entropy \eqref{eq:pathdistance} by Girsanov's theorem: \textcite[(A.8)--(A.9)]{dupuis2015}.

Footnote: \subsection{The errors on the state}, snapshot line 175, after "then by Girsanov's theorem".

> If the record is stationary, and the drifts meet a Novikov-type condition and are regular enough for the expansion below, then by Girsanov's theorem the relative entropy, given $X(0)$, of the distribution of records under $\theta$ from that under $\theta'$ is [display]


### N2.j

Verbatim: Reading \eqref{eq:beta} and \eqref{eq:forward} as what a fit establishes follows the acceptance test of \textcites[\S4, pp.~1462--1465]{fillion2014}[\S3.2, p.~747 and \S4, p.~755]{fillion2018}: a backward error within the data or modelling error, with conditioning to bound the forward error (Figure~\ref{fig:classical}).

Footnote: \subsection{The models a record admits}, snapshot line 186, at the end of the sentence. Shares one footnote with N2.e, N2.f.

> So equality cannot test a fit (\S\ref{sub:base}), and the level set gives way to the inverse image of the ball about the data.


### N3.a

Verbatim: Eliminating fast variables: \parencite{haken1980}.

Footnote: \subsection{The reduction as a factorisation}, snapshot line 269, at the end of the sentence. Shares one footnote with N3.b.

> Only \eqref{eq:factor} is used, however the coefficients arise: eliminating fast variables, symmetry breaking, a renormalisation flow, truncating a spectrum.

Footnote text (changed): Eliminating fast variables: \textcite{haken1980}.


### N3.b

Verbatim: Symmetry breaking: \parencite{pillai2017}.

Footnote: \subsection{The reduction as a factorisation}, snapshot line 269, at the end of the sentence. Shares one footnote with N3.a.

> Only \eqref{eq:factor} is used, however the coefficients arise: eliminating fast variables, symmetry breaking, a renormalisation flow, truncating a spectrum.

Footnote text (changed): Symmetry breaking: \textcite{pillai2017}.


### N3.c

Verbatim: Sloppy directions as discarded directions: \textcite{machta2013} observed that the sloppy directions of a microscopic model are the ones a renormalisation or continuum limit discards, and \eqref{eq:fisher} is that observation for a general reduction.

Footnote: \subsection{The kernel of the reduction is the kernel of every reduced observable}, snapshot line 353, at the end of the sentence. Shares one footnote with N3.d.

> Its small eigenvalues lie along the directions the reduction nearly forgets: stiff along $\mathcal{C}$, sloppy along $\ker D\rho$.


### N3.d

Verbatim: \textcite{transtrum2016} make it for limiting approximations, the equilibrium and quasi-steady-state approximations among them: the parameters a limit removes are unidentifiable in the limit model.

Footnote: \subsection{The kernel of the reduction is the kernel of every reduced observable}, snapshot line 353, at the end of the sentence. Shares one footnote with N3.c.

> Its small eigenvalues lie along the directions the reduction nearly forgets: stiff along $\mathcal{C}$, sloppy along $\ker D\rho$.


### N3.e

Verbatim: Proposition~\ref{prop:kernel} is not new. It is the invariant statistic and equivariant model of the theory of invariance \parencite[ch.~6]{lehmann2005}, in the vocabulary of Koopmans and Reiers{\o}l and of Rothenberg, with the group generated by the maps that carry one point of a fibre to another. What is particular to reductions is that the reduction supplies the fibres (Figure~\ref{fig:reduction}).

Footnote: \subsection{Non-identification along the fibre}, snapshot line 360, at the end of the sentence.

> Then $\theta'$ is observationally equivalent to $\theta$ with respect to every reduced observable; $\theta$ is not identified within its fibre by any of them, locally or globally; $v^{\top}I(\theta)v=0$ for every $v\in\ker D\rho(\theta)$; and if $\theta\in \Theta_{\unc}(y)$ then the whole fibre of $\theta$ lies in $\Theta_{\unc}(y)$.


### N3.f

Verbatim: Equally good models: by \textcite{fillion2018}, backward error together with conditioning determines ``which mathematical models in a class of \ldots\ neighboring models are just as good as the exact one'' (abstract); in the body, conditioning determines ``when we have a nearby problem that is just as good as the specified one'' \parencite[\S4, p.~755]{fillion2018}. Here that class is the entire fibre.

Footnote: \subsection{Non-identification along the fibre}, snapshot line 378, at the end of the sentence.

> Its last clause is \eqref{eq:tube} at one point.


### N3.g

Verbatim: A reading of the identified algebra \eqref{eq:algebra}: in Fillion's terms it is the semantic layer at which the record makes determinate claims \parencite{fillion2021}.

Decision: cut: (c). An aside, a reading of the identified algebra in Fillion's terms. It credits nothing the paper uses; "semantic layer" appears nowhere else in the paper. `fillion2021` no longer prints in the bibliography; its `refs.bib` entry is untouched.


### N3.h

Verbatim: Parametrisations with fibres (\S\ref{sub:ex3}): Watanabe's singular learning theory treats them \parencite{watanabe2009}.

Footnote: \subsection{Target functionals and the identified algebra}, snapshot line 383, at the end of the sentence.

> A posterior on $\theta$ does not remove the gap between $\theta$ and a claim: at $\epsilon=0$, conditioned on a fibre the posterior equals the prior, so a posterior statement about a functional outside the identified algebra is, given $\rho(\theta)$, a prior statement.

Footnote text (changed): Parametrisations with fibres: Watanabe's singular learning theory treats them \parencite{watanabe2009}.


### N3.i

Verbatim: Many-to-one as a virtue, and the degeneracy manifold as the source of robustness: \parencite{haken1980,jirsa2020}.

Footnote: \subsection{Class-level claims as tests; the fibre as a prediction}, snapshot line 436, at the end of the sentence.

> A theory that regards the many-to-one as a virtue holds that the degeneracy manifold, the fibre, confers robustness.

Footnote text (changed): Many-to-one as a virtue, and the degeneracy manifold as the source of robustness: \textcite{haken1980,jirsa2020}.


### N3.j

Verbatim: Identification region of a functional: \parencite[\S1.4, Thm~SIR-2.1, \S4.3.3]{molinari2020}, where for a component of the parameter it is the image of the parameter's region. For a general claim the image follows from the definition of the region as the values that can generate the observed distribution under some data-generating process consistent with the assumptions \parencite[\S1.1]{molinari2020}; it is not stated there.

Footnote: \subsection{Class-level claims as tests; the fibre as a prediction}, snapshot line 442, after "s the identification region of the claim".

> With no leak and $\Lambda$ injective the fibre is the set of parameters observationally equivalent to $\theta$ (Proposition~\ref{prop:target}), $g$ of it is the identification region of the claim, and that the details make no difference to $g$ reads, against an allowance $m$, [display]

Footnote text (changed): Identification region of a functional: \textcite[\S1.4, Thm~SIR-2.1, \S4.3.3]{molinari2020}, where for a component of the parameter it is the image of the parameter's region. For a general claim the image follows from the definition of the region as the values that can generate the observed distribution under some data-generating process consistent with the assumptions \parencite[\S1.1]{molinari2020}; it is not stated there.


### N4.a1

Verbatim: Shrinking of $\mathcal{F}(\theta)$: a further assumption likewise can only shrink an identification region, by the definition of the region \parencite[\S1.1]{molinari2020}.

Footnote: \section{Several conditions}, snapshot line 469, at the end of the sentence.

> ... so a further condition or constraint can only shrink it.


### N4.a2

Verbatim: A refutable assumption can empty it \parencite[\S5]{molinari2020}, as the set above that the records admit together can be empty; $\mathcal{F}(\theta)$ itself contains $\theta$ when $\theta\in\Theta_{\mathrm{adm}}$.

Footnote: \section{Several conditions}, snapshot line 473, at the end of the sentence.

> Where it is empty no model in the class is adequate to all the records at once.


### N4.b

Verbatim: Rank condition \eqref{eq:rank}: \textcite[Thm~8, p.~586]{rothenberg1971}, after Wald, gives it for one component of $\theta$. There the distribution depends on $\theta$ only through a globally identified reduced form, and the matrix is the Jacobian of the reduced form stacked on that of the constraints \parencite[Assumptions VI--VIII, (5.2)]{rothenberg1971}. Where this matrix, and this matrix with the component's unit row appended, have constant rank near a point, the component is locally identifiable there if and only if the two ranks are equal. Local identifiability is meant in Wald's sense, which compares other points only with that one. \eqref{eq:rank} puts $Dg$ in place of the unit row; for a linear functional this row-span form is the estimability criterion \CHECK{estimability criterion: no source cited}.

Footnote: \section{Several conditions}, snapshot line 475, at the end of the sentence.

> Let $\epsilon=0$, let $\theta\in\Theta_{\mathrm{adm}}$ be a point near which $g$ is differentiable and the stacked matrix $R=[D\rho_1;\dots;D\rho_K;Dh]$ and the augmented matrix $[R;Dg]$ have constant rank, and let each $\Lambda_k$ be injective near $\rho_k(\theta)$.

Footnote text (changed): Rank condition \eqref{eq:rank}: \textcite[Thm~8, p.~586]{rothenberg1971}, after Wald, gives it for one component of $\theta$. There the distribution depends on $\theta$ only through a globally identified reduced form, and the matrix is the Jacobian of the reduced form stacked on that of the constraints \parencite[Assumptions VI--VIII, (5.2)]{rothenberg1971}. Where this matrix, and this matrix with the component's unit row appended, have constant rank near a point, the component is locally identifiable there if and only if the two ranks are equal. Local identifiability is meant in Wald's sense, which compares other points only with that one. \eqref{eq:rank} puts $Dg$ in place of the unit row; for a linear functional this row-span form is the estimability criterion \CHECKin{estimability criterion: no source cited}.


### N4.c

Verbatim: Experimental design for identifiability: for ordinary differential equation models it is done, for example, with the profile likelihood, which suggests measurements that resolve a non-identifiability \parencite[\S4, p.~1926 and \S5]{raue2009}; for reduced models the nearest is the quasi-steady-state literature on enzyme kinetics, where the equilibrium approximation leaves only $K_d=k_r/k_f$ identifiable \parencite{transtrum2016} \CHECK{the quasi-steady-state literature beyond Transtrum and Qiu 2016: unread}.

Footnote: \section{Several conditions}, snapshot line 506, at the end of the sentence.

> Applying \eqref{eq:rank} needs the $\rho_k$, $Dh$ and a way to decide when a family of conditions spans the directions a claim requires: experimental design for identifiability.

Footnote text (changed): Experimental design for identifiability: for ordinary differential equation models it is done, for example, with the profile likelihood, which suggests measurements that resolve a non-identifiability \parencite[\S4, p.~1926 and \S5]{raue2009}; for reduced models the nearest is the quasi-steady-state literature on enzyme kinetics, where the equilibrium approximation leaves only $K_d=k_r/k_f$ identifiable \parencite{transtrum2016} \CHECKin{the quasi-steady-state literature beyond Transtrum and Qiu 2016: unread}.


### N4.d

Verbatim: Nonsingular information and local identification: \textcite[Thm~1, p.~579]{rothenberg1971}, under his Assumptions I--V, among them an open parameter set and an information matrix continuous in the parameter. He concludes only that no other point near the given one is observationally equivalent to it; injectivity near the point is the stronger statement argued above.

Footnote: \section{Several conditions}, snapshot line 500, at the end of the sentence.

> It does when $c\mapsto\sqrt{p_c}$ is continuously differentiable into $L^{2}$, since $I_{\mathcal{C}}=4\,D\sqrt{p_c}^{\,\top}D\sqrt{p_c}$ and a continuously differentiable map with injective differential is injective near the point.


### N5.a

Verbatim: Sloppiness against structural unidentifiability: \textcite{chis2014}.

Footnote: \subsection{Exact, approximate, none}, snapshot line 523, at the end of the sentence.

> So the algebra a record identifies grows with the record, and sloppy does not mean structurally unidentifiable.


### N5.b

Verbatim: Exact and approximate grades: one theory of reductions calls them a strong and a weak invariance \parencite{jirsa2020}.

Footnote: \subsection{Exact, approximate, none}, snapshot line 519, at the end of the sentence.

> ... as \emph{exact} ($\|\Delta\varphi\|_v=0$), \emph{approximate} ($0<\|\Delta\varphi\|_v\le\unc$) or \emph{none} ($\|\Delta\varphi\|_v>\unc$).


### N6.a

Verbatim: Weak, semi-strong and strong identification: \textcite[\S2.3, Table~I, p.~2164]{andrews2012}, by the limits of $\sqrt{n}\,\beta_n$ and of $\beta_n$; the estimator's limits in each category are their Theorems~3.1 and~3.2. Theirs are theorems for extremum estimators under their assumptions; \eqref{eq:leakrate} is only the information bound for an assumed expansion of the score.

Footnote: \subsection{Information}, snapshot line 567, at the end of the sentence.

> The regimes in $\epsilon\sqrt{T}$ for a coarse record, and in $\sqrt{\epsilon T}$ for a continuous one, have the form of weak, semi-strong and strong identification, with the leak setting the strength.


### N6.b

Verbatim: Estimating the blocks: by simulation-based inference, \textcite{hashemi2024}.

Footnote: \subsection{Information}, snapshot line 569, at the end of the sentence.

> Simulation-based inference can estimate them; in the cases I know they are not reported.


### N7.a

Verbatim: None of Proposition~\ref{prop:forward} is new. The bound \eqref{eq:forwardrho}: the standard one for the fit \parencite{higham2002,corless2016}, taken for the diameter of a set.

Footnote: \subsection{The condition number of a claim}, snapshot line 597, at the end of the sentence.

> ... with $\cond_g$ its supremum on that neighbourhood.


### N7.b

Verbatim: Partial condition number: \textcite[\S2]{arioli2004}; in the journal version, \S2 and, for the data vector alone, \S2.1, p.~421; for a linear function of a least-squares solution with full column rank, with only the data vector perturbed, $\cond_g$ is that number.

Footnote: \subsection{The models a record admits}, snapshot line 208, after "n $\mathbb{R}^{q}$, the condition number".

> For a differentiable functional $g$ of the parameters with values in $\mathbb{R}^{q}$, the condition number is [display]


### N7.c

Verbatim: Identifiability as conditioning: \textcite[Thm~25]{maclaren2019}, who put it as well-posedness and conditioning, with the condition number of the whole parameter and not of a claim.

Footnote: \subsection{The models a record admits}, snapshot line 230, at the end of the sentence.

> At a point, $\cond_g$ is finite exactly when $Dg$ vanishes on $\ker J$.


### N7.d

Verbatim: Focused information criterion, whose quadratic form is matched to \eqref{eq:split} in \eqref{eq:fic}: \textcite[(2.2), (3.1) with $S$ the full model]{claeskens2003}, where $Q$ is written $K$; also the authors' review \parencite[eqs.~(3)--(5) and \S3.1]{claeskens2026}.

Footnote: \subsection{The condition number of a claim}, snapshot line 646, at the end of the sentence.

> \emph{The focused information criterion.} Take the reduced coefficients for the parameters of the narrow model, the kernel coordinates for the further parameters of the wide model and the claim for the focus.


### N7.e

Verbatim: A misspecification of fixed size lies outside the criterion's asymptotics, and modelling bias then dominates once the sample is large \parencite[\S8, p.~914]{claeskens2003}, except for a focus linear in the mean parameters of a linear regression model, where the criterion's formula (3.1) gives the mean squared error exactly at every sample size \parencite[\S5.5, pp.~907--908]{claeskens2003}.

Footnote: \section{Limits}, snapshot line 680, at the end of the sentence.

> The criterion's asymptotics hold the model fixed, let the misspecification shrink as the inverse square root of the sample size \parencite[(2.1)]{claeskens2003} and take an information matrix of full rank \parencite[\S2.1, p.~901]{claeskens2003}, singular here at $\epsilon=0$; whether they cover $\epsilon\to0$ for a leak nonlinear in $k$ is not decided here.


### N7.f

Verbatim: Structural and practical non-identifiability: in Fisher terms \textcite[\S II]{transtrum2014}; by profile likelihood \textcite[\S2.3, Def.~1 and \S4, (10)]{raue2009}.

Footnote: \subsection{The condition number of a claim}, snapshot line 653, at the end of the sentence.

> In the vocabulary of identifiability analysis the fibre at $\epsilon=0$ is structural non-identifiability and case (ii) with $D_{\ker}g\neq0$ is not structural: a long enough record resolves $g$ (\S\ref{sub:ex5}).


### N7.g

Verbatim: Identifiability of predictions: under a new stimulation, \textcite{kreutz2012}.

Footnote: \section*{Opening}, snapshot line 70, at the end of the sentence.

> Two questions are set aside (\path{archive/}): which of the directions a reduction forgets are facts about the system and which only relabel what is hidden, and what the record fixes about the response to an intervention.

