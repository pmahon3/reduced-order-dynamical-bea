# E_s5 (§5 "A leak", Proposition 4): pass 2 record

Checks run on the output (script, 2026-11-30): the `proposition` and `proof` environments are byte-identical to the input;
every citation key with its locator is present (no key missing, none added); the four `\CHECK{}` marks are identical;
the 12 labels are the same and in the same order; 16 `\begin` and 16 `\end`; braces balance. No figure, table or heading
was touched.

## 1. Word counts

Counted by script outside `equation`, `gather*`, `\[...\]`, `proposition`, `proof` and the Notes paragraph. Inline math
counts as one word, a citation as one word, `\CHECK{}` text not at all. (This counter gives 700 for the input; the last
pass's counter gave 685. The method differs slightly; the difference below is like for like.)

- Running prose before: 700
- Running prose after: 543
- Notes and references: 170

## 2. Citations moved

| Citation (with mark) | From | To note entry |
|---|---|---|
| `\parencite{chis2014}` | §5.1, "…sloppy does not mean structurally unidentifiable". The sentence stays, without the citation. | "Sloppiness against structural unidentifiability" (as `\textcite`) |
| `\parencite{jirsa2020}` | §5.1, "One theory of reductions calls the exact case a strong invariance…". Credit only; moved whole. | "Exact and approximate grades" |
| `\parencite[Table~I, Thm~3.2]{andrews2012} \CHECK{numbering from the discussion-paper version}` | §5.2, "The regimes in $\epsilon\sqrt{T}$ have the form of…". The body keeps "The regimes in $\epsilon\sqrt{T}$ have the form of weak, semi-strong and strong identification, with the leak setting the strength" (Limits points here for these terms). "by the size of $\sqrt{n}\,\beta_n$" and the scope remark "Theirs is a theorem for extremum estimators…; (leakrate) is only the information bound for an assumed expansion…" moved to the note. | "Weak, semi-strong and strong identification" (as `\textcite`) |
| `\parencite{hashemi2024}` | §5.2, "Simulation-based inference can estimate them". The sentence stays, without the citation. | "Estimating the blocks" (as `\textcite`) |
| `\parencite{higham2002,corless2016}` | "None of this is new. The bound is the standard one for the fit…". Credit only; moved whole, "None of this is new." included (it opens the second Notes paragraph). | "The bound (eq:forwardrho)" |
| `\textcite[\S2]{arioli2004} \CHECK{2007 journal version unread}` | Same paragraph, the partial condition number sentence. Credit only; moved whole. The mark was after "for full column rank"; it now sits right after the citation, as the brief requires. | "Partial condition number" |
| `\textcite[Thm~25]{maclaren2019}` | Same paragraph. Credit only; moved whole. | "Identifiability as conditioning" |
| `\textcite{claeskens2003}`, `\parencite[eqs.~(3)--(5) and \S3.1]{claeskens2026} \CHECK{the 2003 paper and the 2008 book unread}` | Same paragraph, "The quadratic form (eq:split) is that of the focused information criterion of…". The body keeps the dictionary and (eq:fic), now opening "In the focused information criterion take…"; "their narrow/wide model" became "the narrow/wide model". | "Focused information criterion (eq:fic)" (merged, one entry) |
| `\textcite[\S II]{transtrum2014}`, `\textcite{raue2009} \CHECK{unread}` | Last paragraph, "The distinction in Fisher terms is that of…; the profile-likelihood definitions are those of…". Credit only; moved whole. The body keeps the structural/practical sentence. | "Structural and practical non-identifiability" (merged, one entry) |
| `\textcite{kreutz2012}` | Same sentence. | "Identifiability of predictions" |
| `\parencite[Thm 4.12]{lee2012}` | Not moved: in the proof, supporting a step. | — |

The scope sentence "Theirs is the limiting mean squared error of an estimator and (eq:forwardrho) bounds the diameter of
a set" stays in the body, since it guards the reading of (eq:fic). "Theirs" lost its antecedent: the sentence now reads
"In the criterion this form is the limiting mean squared error of an estimator; (eq:forwardrho) bounds the diameter of a
set."

## 3. Standing assumptions written

One, at the head of §5.2:

> `\emph{Standing assumptions.} A claim $g$ is scalar.`

It replaced "for a scalar $g$" in "Then, for a scalar $g$," before the `gather*`. Repetitions not deleted: "Let $g$ be a
scalar claim" in Proposition 4 (statement, untouchable) and "So for a scalar $g$" in its proof (a clause inside a step,
not a scope sentence; the proof stays byte-identical). It narrows nothing in Proposition 4, which already says "scalar".

Considered and not written:
- The expansion of the score ("To leading order the score of the record is $\epsilon\,\ell_v$ along…"). It governs
  (eq:blocks) to the `gather*`, but a standing assumption at the head of §5.2 would also put Proposition 4 and the
  reduced-observables case at $\epsilon=0$ under it, and neither uses it. The opening sentence stays as it was. "For an
  assumed expansion of the score" went with the Andrews scope remark into the note.
- "Parameters the dynamics does not forget" (the factor $T$). The text states it as the scope of the factor $T$ and then
  says what happens otherwise. It does not assume it for the whole subsection, and Proposition 4 does not need it.
- "To leading order in $\epsilon$" for all results. Proposition 4 is exact matrix algebra; a blanket order assumption
  would change its reading. The order phrases on (eq:blocks), (eq:leakrate) and the `gather*` stay.
- "$\theta+tv$ stays in the fibre" for §5.1. The cases display needs it, so writing it would close a gap. Recorded as
  Gap 1.

One scope clause moved inside the body rather than deleted: "valid when $\epsilon\sqrt{T}$ is large" (from the Andrews
sentence, which went to the notes) now follows (eq:leakrate): "to leading order in $\epsilon$ and valid when
$\epsilon\sqrt{T}$ is large".

## 4. Order-notation changes

None. The only stated order in running prose, $O(\epsilon)$ in the §5.1 cases display, is already in a display. The
remaining phrases ("block by block to leading order", "to leading order in $\epsilon$" after (eq:leakrate) and in the
`gather*`) name no order for the remainder, so writing $+O(\cdot)$ would invent one.

## 5. Gaps

1. **§5.1, the cases display for $v\in\ker D\rho$.**
   - Used: that $\varphi\circ\Psi$ does not change along the whole line $\theta+tv$ at $\epsilon=0$, and changes by $O(\epsilon)$ uniformly in $t$ for $\epsilon>0$.
   - Where: the display after (eq:betav), whose definition takes $\sup_t$ over the whole line.
   - Missing: the line staying in the fibre. $v\in\ker D\rho(\theta)$ is only tangent, and Appendix~\ref{app:grid} shows the line leaving the fibre in Example A ($ab(1-t^2)$), so at $\epsilon=0$ the supremum is not $0$ in general. (That $\varphi$ depends on $\theta$ through $\rho$ is not missing: (eq:factor) gives it for every statistic, as Proposition 2 notes.)
   - Repair: replace "For $v\in\ker D\rho$," with
     `For $v\in\ker D\rho$ with $\theta+tv$ in the fibre of $\theta$ for every $t$,`
2. **(eq:blocks), the factor $T$.**
   - Used: Fisher information linear in $T$.
   - Where: (eq:blocks), and through it (eq:efficient), (eq:leakrate) and the `gather*`.
   - Missing: stationarity (or ergodicity) of the record. §2.2 states (eq:pathdistance), the source of the per-unit-length $I_1$, only "if the record is stationary"; §5.2 states only "parameters the dynamics does not forget".
   - Repair: `The factor $T$ is for a stationary record and for parameters the dynamics does not forget;`
3. **(eq:efficient), "exactly", and the singular case.**
   - Used: $I_{\mathcal{C}}$ and $L_\perp$ invertible (block inversion by Schur complement).
   - Where: "The kernel block of the inverse is exactly" (eq:efficient); then "the inverse is taken on its range" for singular $L_\perp$.
   - Missing: positive definiteness of $I_{\mathcal{C}}$ (never stated in §5.2) and of $L_\perp$ for the matrix identity. With $L_\perp$ singular $I_T$ has no inverse, and the kernel block of its pseudo-inverse is not $L_\perp^{+}/(T\epsilon^2)$ as a matrix (one 4×4 example: diagonal $0.204$ against $0.167$). As a quadratic form on the range of $L_\perp$ the two agree, which is what (eq:leakrate) uses: the kernel of $I_T$ is $\{(-I_{\mathcal{C}}^{-1}C^{\top}k,k):k\in\ker L_\perp\}$, so $(0,d)$ with $d\perp\ker L_\perp$ lies in the range of $I_T$, and the variational form gives $d\,L_\perp^{+}d^{\top}/(T\epsilon^2)$ ⟦HAND⟧; same example, $0.135$ both ways. So the on-range reading holds only as a form.
   - Repair: `With $I_{\mathcal{C}}$ and $L_\perp$ positive definite the kernel block of the inverse is exactly` and, for the singular case, `the inverse is taken on its range, as a quadratic form.`
4. **(eq:leakrate), the variance bound.**
   - Used: the Cramér–Rao inequality.
   - Where: "So a functional $g\notin\mathcal{A}_\rho$ has the information bound".
   - Missing: unbiasedness of $\hat g$ (or a stated bias correction). Also, when $L_\perp$ is singular and $D_{\ker}g$ has a part outside its range, the bound is infinite, not $c_g^2$ with the inverse on the range.
   - Repair: `So an unbiased estimator $\hat g$ of a functional $g\notin\mathcal{A}_\rho$, with $D_{\ker}g$ in the range of $L_\perp$, has the information bound`
5. **`gather*`, $\tol=T^{-1/2}$.**
   - Used: the tolerance equal to one standard deviation of the statistic over the record.
   - Where: the `gather*` before Proposition 4.
   - Missing: §2.4 sets the tolerance "at a stated level of confidence", which multiplies $T^{-1/2}$ by a quantile. The identity $c_g^2/(\epsilon^2T)=(\cond_g\tol)^2$ holds only at one standard deviation.
   - Repair: `Take for the observable in \eqref{eq:condg} the whole record in the units of \eqref{eq:beta}, and the tolerance at one standard deviation.`
6. **`gather*`, $c_g^2/(\epsilon^2T)=(\cond_g\tol)^2$.**
   - Used: Proposition 4(ii) at small $\epsilon$, which needs $L_\perp$ positive definite and $D_{\ker}g\neq0$ (otherwise $c_g=0$ and $\cond_g$ stays finite).
   - Where: second line of the `gather*`.
   - Missing: both conditions. The nearest stated one is "$g\notin\mathcal{A}_\rho$" at (eq:leakrate), which is global and does not give $D_{\ker}g(\theta)\neq0$.
   - Repair: `Then, for $D_{\ker}g\neq0$ and $L_\perp$ positive definite,`
7. **`gather*`, $J^{\top}J=I_1$.**
   - Used: $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\Delta\theta$, i.e. that the units of (eq:beta) for the whole record make $J^\top J$ the Fisher information per unit length.
   - Where: first line of the `gather*`.
   - Missing: §2.3 derives this from (eq:pathdistance), which holds under §2.2's conditions: noise with $\sigma$ known and invertible, drift parameters, the whole state recorded, a stationary record. A reduction records only part of the state (Examples A and C), and §5.2 states none of these.
   - Repair: `Take for the observable in \eqref{eq:condg} the whole record in the units of \eqref{eq:beta}, with $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$.`
8. **Proposition 4, the coordinates $(c,k)$.**
   - Used: a chart near $\theta$ with $c=\rho(\theta)$ as coordinates and $k$ along the fibres.
   - Where: statement, "In coordinates $(c,k)$ near $\theta$"; also §5.2 "coordinates that split $\Theta$ into reduced coefficients and kernel".
   - Missing: $\rho$ a submersion near $\theta$ ($D\rho$ onto). Otherwise $\rho$ cannot be part of a chart.
   - Repair (statement): `Let $D\rho$ be onto near $\theta$. In coordinates $(c,k)$ near $\theta$, with $c=\rho(\theta)$ the reduced coefficients and $k$ along the fibres, write`
9. **Proposition 4, the bound: regularity of the binding function.**
   - Used: the constant rank theorem \parencite[Thm 4.12]{lee2012}, stated there for smooth maps.
   - Where: proof, "The bound".
   - Missing: any regularity of the binding function beyond having a Jacobian. ⟦HAND⟧ the $C^1$ constant rank theorem would also serve, but the cited form is smooth.
   - Repair (statement): `Let the binding function be smooth, $J$ have constant rank and $Dg$ vanish on $\ker J$ near $\theta$.`
10. **Proposition 4, "its largest value on that neighbourhood".**
   - Used: a finite maximum of $\cond_g$ over the neighbourhood.
   - Where: last line of the statement; the proof's "a differential of norm $\cond_g$".
   - Missing: that the maximum exists and is finite. $g$ is only differentiable, so $\cond_g$ need not be continuous or bounded.
   - Repair (statement): `with $\cond_g$ its supremum on that neighbourhood, assumed finite.`
11. **Proposition 4(ii), "which is $c_g$ of (eq:leakrate)".**
    - Used: $A=I_{\mathcal{C}}$ and $C$, $L$ those of (eq:blocks), so that the two $L_\perp$ agree.
    - Where: last sentence of (ii).
    - Missing: that the observable is the whole record in the units of (eq:beta). This is given only in the display after the proof.
    - Repair (statement): `which is $c_g$ of \eqref{eq:leakrate} when the observable is the whole record in the units of \eqref{eq:beta}.`
12. **Proposition 4(i), "the condition number of the claim in the reduced model".**
    - Used: $A=D\varphi'^{\top}D\varphi'$ and $D_{\mathcal{C}}g$ as the differential of the claim in the reduced coefficients.
    - Where: (i).
    - Missing: that the observables are reduced observables. Again given only in the display after the proof.
    - Repair (statement): `the condition number of the claim in the reduced model when the observables are reduced observables.`

## 6. Flagged

1. Carried from the last pass, still open: "the reduced score $s$ of (eq:fisher)" (eq:fisher defines no score); $\ell$ against $\ell_v$; "the data metric" stretched to $\epsilon>0$.
2. Proposition 4(ii), $(A-C^\top L^{-1}C)^{-1}$: $L$ is invertible because $L=L_\perp+CA^{-1}C^\top\succeq L_\perp\succ0$. Follows from the hypotheses; the proof does not say it. ⟦HAND⟧
3. Proof, "The bound": from "values within $2\tol$" to $\|\Delta g\|\le2\cond_g\tol$ is a mean-value step along the image submanifold, with path length equal to the distance to first order. Unwritten; "to first order in $\tol$" in the statement covers it. ⟦HAND, unverified⟧
4. (eq:leakrate) is stated for $g\notin\mathcal{A}_\rho$, but its content is about $D_{\ker}g(\theta)$. A $g\notin\mathcal{A}_\rho$ with $D_{\ker}g(\theta)=0$ gives $c_g=0$ and a void bound. Not false, but the condition stated is not the one used (see Gap 6).
5. The Notes paragraph sits at the end of §5.2, so it also carries §5.1's two citations. Limits cites "the regimes of weak, semi-strong and strong identification (\S\ref{sub:ex5})": the terms stay in the §5.2 body, and the credit for them is in the note.
6. (eq:flowobs)-type $O(\epsilon)$ for a general statistic needs its functional of the regularity to be Lipschitz; not stated anywhere, minor.
