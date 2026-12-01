reviewed: false

# Hostile check of prose pass 2 (credit into notes, scope into standing assumptions)

Date: 2026-12-01. Compared `core_before_pass2.tex` against `core_candidate.tex` with
`git diff --no-index --word-diff=plain`, reading every hunk. Line numbers are in `core_candidate.tex`.
Every repair is an old→new string pair. Each old string was checked with `grep -cF` against the current
`paper/core.tex` and occurs exactly once there.

Grades: **must fix** means the assertion or the credit changed. **should fix** means the pass introduced an ambiguity.
**ok** means checked and fine.

## Must fix

### M1. Higham and Higham credited for equation (structured) (l. 232)
- Old (§2.2 body): "So $\Delta\theta$ is the backward error confined to the changes of the equation the parameters can
  make: a structured backward error \parencite[(2.1)]{higham1992}." The source is cited for the *term* that names
  $\Delta\theta$.
- New (note): "Structured backward error \eqref{eq:structured}: \textcite[(2.1)]{higham1992}." With their locator
  (2.1) printed beside our \eqref{eq:structured}, the note reads as if the residual condition for ODEs were their
  equation (2.1). Their (2.1) concerns structured linear systems. The brief's own example produced this entry.
- Repair:
  - old: `Structured backward error \eqref{eq:structured}: \textcite[(2.1)]{higham1992}.`
  - new: `The term structured backward error: \textcite[(2.1)]{higham1992}.`

### M2. Rothenberg credited for the rank condition outright (l. 501)
- Old (inside the proof of Prop. 3): "\emph{Owner.} The condition is of Rothenberg's type \parencite{rothenberg1971};
  his theorems concern $\theta$ itself, and the row-span form for a functional is the estimability criterion.
  \CHECK{confirm whether Rothenberg 1971 states the functional form}". The author credited only the *type*, and the
  CHECK flags this exact question as open.
- New: "Rank condition \eqref{eq:rank}: \textcite{rothenberg1971} \CHECK{…}. The condition is of Rothenberg's type; …".
  The first sentence credits \eqref{eq:rank}, which is the functional form, to Rothenberg. The qualifier comes only
  afterwards.
- Repair:
  - old: `Rank condition \eqref{eq:rank}: \textcite{rothenberg1971} \CHECK{confirm whether Rothenberg 1971 states the functional form}. The condition is of Rothenberg's type; his theorems concern $\theta$ itself, and the row-span form for a functional is the estimability criterion.`
  - new: `Rank condition \eqref{eq:rank}: of the type of \textcite{rothenberg1971}, whose theorems concern $\theta$ itself; the row-span form for a functional is the estimability criterion \CHECK{confirm whether Rothenberg 1971 states the functional form}.`

## Should fix

### S1. The standing assumption "A claim $g$ is scalar" narrows (leakrate) (l. 516)
- Old: the only scalar qualifier sat on the `gather*` display: "Then, for a scalar $g$,". The bound
  $\operatorname{Var}\hat g\ge c_g^2/(\epsilon^2T)$ with $c_g^2=D_{\ker}g\,L_\perp^{-1}D_{\ker}g^\top$ was unqualified.
  For $g$ with values in $\mathbb{R}^q$ it reads as a Loewner-order Cramér–Rao bound, and Definition 3 allows $g$ in
  $\mathbb{R}^q$.
- New: the assumption now heads §5.2, so it also covers \eqref{eq:blocks}–\eqref{eq:leakrate} and the regimes paragraph.
  Nothing else is affected:
  - Prop. 4 already says "scalar";
  - the \eqref{eq:fic} focus is scalar;
  - the proof's "So for a scalar $g$" is now redundant but harmless;
  - Limits and Conclusion lie outside §5.2 and cite Prop. 4, which is scalar.
- The wording "A claim $g$ is scalar." also reads like a definition of "claim".
- Repair, which restores the old scope (two pairs):
  - old: `\emph{Standing assumptions.} A claim $g$ is scalar.\n\n` → new: `` (delete; mind the blank line)
  - old: `the whole record in the units of \eqref{eq:beta}. Then` → new: `the whole record in the units of \eqref{eq:beta}. Then, for a scalar $g$,`
- Alternative, if the author accepts the narrowing: new `\emph{Standing assumptions.} Every claim $g$ below is scalar.`

### S2. "None of this is new" widened from Prop. 4 to all of §5 (l. 609)
- Old: the sentence sat directly after Prop. 4 and its $A$-display, so "this" meant Prop. 4.
- New: it opens the second Notes paragraph, after the entries for §5.1–§5.2. "This" now reads as all of §5, including
  the leak information bound, which the old text never called not new.
- Repair:
  - old: `None of this is new. The bound \eqref{eq:forwardrho}:`
  - new: `None of Proposition~\ref{prop:forward} is new. The bound \eqref{eq:forwardrho}:`

### S3. The body lost the "assumed expansion" caveat on (leakrate) (l. 533, 607)
- Old body: "Equation \eqref{eq:leakrate} is only the information bound for an assumed expansion of the score, valid
  when $\epsilon\sqrt{T}$ is large."
- New: "valid when … large" moved into the body. "Only … for an assumed expansion" went into the Andrews note. This is
  a scope remark about the paper's own result, not about the source. It survives only in a credit paragraph and in
  Limits. The §5.2 body states the score expansion as fact ("To leading order the score of the record is…").
- Repair (the note may stay):
  - old: `to leading order in $\epsilon$ and valid when $\epsilon\sqrt{T}$ is large, with $D_{\ker}g$`
  - new: `to leading order in $\epsilon$ and valid when $\epsilon\sqrt{T}$ is large, for the assumed expansion of the score, with $D_{\ker}g$`

### S4. (carried) is now asserted with no source or name in the body (l. 95–100)
- Old: "This is the nonlinear variation-of-constants formula of Alekseev and Gröbner, as stated by …". The next
  sentence, "For a curve with corners … is checked numerically, not derived", contrasted with that.
- New: the formula stands bare. "Not derived" has nothing to contrast with, so the body now seems to claim the
  formula on its own authority. Naming the formula is mathematical content, not credit.
- Repair:
  - old: `For a curve with corners, such as the polygon of Euler's scheme`
  - new: `This is the nonlinear variation-of-constants formula. For a curve with corners, such as the polygon of Euler's scheme`

### S5. The "degeneracy manifold" lost its owner (l. 421, 450)
- Old: "A theory that regards the many-to-one as a virtue \parencite{haken1980,jirsa2020} holds that the degeneracy
  manifold confers robustness."
- New: the body has "A theory … holds" with no referent, and the term arrives with "the" and no source. The note
  credits only "Many-to-one as virtue". The robustness claim and the term are no longer attached to anyone.
- Repair:
  - old: `Many-to-one as virtue: \parencite{haken1980,jirsa2020}.`
  - new: `Many-to-one as a virtue, and the degeneracy manifold as the source of robustness: \parencite{haken1980,jirsa2020}.`

### S6. The FIC entry is labelled with our equation, and "their" is orphaned in Limits (l. 597, 609, 632)
- Old: "The quadratic form \eqref{eq:split} is that of the focused information criterion of \textcite{claeskens2003}
  … Take … their narrow model … their wide model … their focus."
- New:
  - the note reads "Focused information criterion \eqref{eq:fic}: claeskens2003". But \eqref{eq:fic} is this paper's
    dictionary, with $\cond_g^2$ on its left;
  - the body sentence "In the criterion this form…" keeps the identity, so the assertion survives;
  - Limits, l. 632, still says "with $k$ for their further parameters $\gamma$", and "their" now has no antecedent.
- Repairs:
  - old: `Focused information criterion \eqref{eq:fic}: \textcite{claeskens2003}`
  - new: `Focused information criterion, whose quadratic form \eqref{eq:fic} matches to \eqref{eq:split}: \textcite{claeskens2003}`
  - old: `with $k$ for their further parameters $\gamma$`
  - new: `with $k$ for the criterion's further parameters $\gamma$`

### S7. Equation labels on reading-only credits (l. 446, 448)
- The old texts cited Machta for an *observation*, with \eqref{eq:fisher} "that observation for a general reduction".
  They cited Fillion 2021 for a *reading* of the identified algebra.
- The new labels "Sloppy directions \eqref{eq:fisher}:" and "Identified algebra \eqref{eq:algebra}:" read, at a
  skim, as credit for our equations. The sentences after each label set this right, so the credit itself is not
  changed.
- Repairs:
  - old: `Sloppy directions \eqref{eq:fisher}: \textcite{machta2013} observed`
  - new: `Sloppy directions as discarded directions: \textcite{machta2013} observed`
  - old: `Identified algebra \eqref{eq:algebra}: in Fillion's terms it is`
  - new: `A reading of the identified algebra \eqref{eq:algebra}: in Fillion's terms it is`

## Ok (checked)

### Opening
- The Lehmann note (ch. 6) matches the old cite.
- The related-work sentence (corless/fillion) stays inline, as the brief allows.

### §2
- corless2016 §2 for "errors written as changes" is unchanged.
- arioli2004 for $\kappa$ is unchanged.
- "To first order … is $\partial_\theta F\,\Delta\theta$" became "$+o(\|\Delta\theta\|)$". That is correct pointwise in
  $t$ for $F$ differentiable in $\theta$; the old words assumed the same.
- The Alekseev–Gröbner/hudde2024/corless2025 note is verbatim, CHECK kept (body issue in S4).
- Girsanov/dupuis2015: the old cite also sat on the whole display, so the credit is unchanged.
- Fillion 2014/2018, "reads (beta), (forward) as what a fit establishes": moved whole, with its figure pointer.

### §3
- haken1980 and pillai2017 are item-for-item.
- transtrum2016 for limiting approximations is verbatim.
- "None of this is new" became "Proposition~\ref{prop:kernel} is not new". This matches the old position, right after
  Prop. 1 and its remark.
- The fillion2018 quote is verbatim, CHECK kept.
- Watanabe for "parametrisations with fibres" matches the antecedent of "such parametrisations".
- Molinari, identification region: the caveat "stated there for parameters; the image under a claim is my reading"
  survives in its CHECK, which was also its only home before.
- The Fillion 2021 sentence used "identified algebra" before its definition in §3.4. In the Notes it now follows the
  definition, which fixes a forward use.

### §4
- Molinari "can only shrink" is the same claim.
- The experimental-design / Chis / Villaverde / transtrum2016 sentence moved whole; both CHECKs are kept.
- The Rothenberg "Owner" paragraph was in a proof but supported no step, so moving it was allowed (credit issue in M2).

### §5
- chis2014: the same claim.
- The jirsa2020 strong/weak invariance sentence moved whole.
- Andrews: "by the size of $\sqrt n\beta_n$" and "theirs is a theorem for extremum estimators" both survive in the note.
- hashemi2024 is the same claim.
- higham2002/corless2016 "the standard one for the fit": pinning it to \eqref{eq:forwardrho} matches the old position.
- Arioli: "for a linear function of a least-squares solution, with only the data vector perturbed, for full column rank"
  is all kept.
- maclaren2019 is verbatim.
- transtrum2014, raue2009 (CHECK unread) and kreutz2012 are the same items. "Definitions" was dropped for Raue, which
  does not change the credit.
- "In the vocabulary of identifiability analysis …" moved up into the body; the mapping is unchanged.
- "Theirs is the limiting MSE" became "In the criterion this form is the limiting MSE"; the meaning is kept.

### Terms
- No term is newly undefined except "degeneracy manifold" (S5) and the FIC's narrow model, wide model and focus.
  "In the focused information criterion" scopes those three, so they are acceptable.
- "Identification region", $\sqrt n\beta_n$ and $\gamma$ were undefined before the pass as well.

### Unchanged by the pass, noted for the record
- The §4 Notes paragraph is followed by `\section{A leak}` with no blank line. This is layout only.
