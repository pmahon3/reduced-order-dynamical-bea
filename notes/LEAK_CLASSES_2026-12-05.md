reviewed: false

# Classes of reduction by control of the leak (2026-12-05)

Rewrite of §2.1 "The reduction as a factorisation" in `paper/core.tex`. The three-line case display is replaced by four
classes (exact, asymptotic, truncation, uncontrolled), each defined abstractly with the results that apply to it.
No other section changed. Snapshot of the paper before the pass:
`/Users/pmahon/.claude/jobs/898b1db8/tmp/core_before_classes.tex`. Check scripts:
`/Users/pmahon/.claude/jobs/898b1db8/tmp/classes/check_{C_partial_fractions,C_markov_leak,C_fast_scaling,B_marginal}.py`.

## Prior art

Question: is there a standard classification of model reductions by how their error is controlled (exact or sufficient;
asymptotic or perturbative; truncation or projection with a tail or a posteriori bound; closures without control)?

Result: **no owner found.** Every source found classifies by method or by type of equation. Some sources comment on
rigour method by method, or split two of the four classes inside one field. The paper therefore says nothing about
novelty. Credits in the text are only for facts it uses.

- [READ §1, §1.2 with Table 1, §3 end (p. 14), §4 end (p. 22), §5.3 comments (p. 32)] Hummel, Ashwin, Kuehn,
  "Reduction methods in climate dynamics: a brief review", arXiv:2209.12240v1 (2022). This is the closest source.
  - Its classification (§1.2, Table 1) is by the equation type a method maps from and to.
  - It comments on rigour per method. Characteristic scales: "oftentimes no direct estimates for approximation errors"
    (p. 14). Invariant manifolds: "rigorously described with explicit estimates for the approximation error" (p. 22).
    Homogenisation: "most difficult to justify in a rigorous manner" (p. 32). Moment closure is placed where "no direct
    rigorous deterministic reduction … is available" (§1.1).
  - It is not a classification by error control. Not cited: no fact in the new text depends on it.
- [READ §1 and opening of §3.4, arXiv v2] C. Kuehn, "Moment closure—a brief review", arXiv:1505.02190 (2015); also in
  a Springer volume, DOI 10.1007/978-3-319-28028-8_13.
  - §3.4: "regarding the question (Q2) on approximation accuracy of moment closure, no completely general results are
    available."
  - §1 steps S0–S3, where S3 is justification. Cited in footnote 15 for class 4.
- [READ §4.3.2 and §5.3, arXiv v2] D. Schnoerr, G. Sanguinetti, R. Grima, J. Phys. A 50 (2017) 093001 (arXiv:1608.06582).
  - §4.3.2: "In contrast to the system size expansion, moment closures are not an expansion in any small parameter, and
    one can therefore generally not expect that increasing the closure order leads to a higher accuracy."
  - §5.3: "the system size expansion is a systematic expansion in a small parameter, moment closure approximations are
    an ad hoc approximation."
  - This splits classes 2 and 4 within stochastic kinetics. §4.3.2 also says closures agree with the system-size
    expansion at large volume. Hence the sentence that a closure proved to be a limit belongs to class 2 or 3.
  - Cited in footnote 15, with the §4.3.2 locator. The journal version's section numbering was not checked against
    arXiv v2.
- [SNIPPET] Antoulas, *Approximation of Large-Scale Dynamical Systems* (SIAM 2005), and the Antoulas–Sorensen overview.
  - They split methods into SVD-based ones (balanced truncation, with a global a priori error bound), Krylov ones
    (moment matching, no general bound) and SVD–Krylov ones.
  - This is a split by error bound within linear model order reduction. Not read. Not cited.
- [READ-abstract] Givon, Kupferman, Stuart, Nonlinearity 17 (2004) R55–R127.
  - Its four model-problem types are stochastic or deterministic at the micro level crossed with stochastic or
    deterministic at the macro level. That is not error control.
  - No open copy: the scispace link returned HTML, and the 2026-11-27 scout found no copy either.
- [READ-abstract] Snowden, van der Graaf, Tindall, Bull. Math. Biol. 79 (2017) 1449. Classifies by method: timescale,
  sensitivity, optimisation, lumping, SVD.
- [SNIPPET] A 2024 survey of a posteriori error estimators for projection-based reduced models (Springer
  s40323-024-00260-8). Its bounds come from residuals. See "fits no class" below.
- [SNIPPET] Chorin–Hald–Kupferman / Chorin–Stinis on Mori–Zwanzig. The generalized Langevin equation is formally exact;
  the t-model has an O(t²) error estimate.
- Shelf (`notes/literature/`): searched PDF text for moment closure, a posteriori error, classification of reduction,
  exact lumping and closure approximation. No hits. `kuo_1969.pdf` is jet sufficiency (see below).
- Bib entries that would be needed to cite these properly: Kuehn 2016, Schnoerr et al. 2017. **Not added**, because
  `refs.bib` was outside the edit scope. Footnote 15 gives them as plain text.

## §2.1: old → new

Old (lines 242–250 of the snapshot):
```
The $O(\epsilon)$ term is the \emph{leak}, the error of the reduced model as an approximation to the full one, of order $\epsilon$, as are its first derivatives in $\theta$, here and in \eqref{eq:flowobs}. By kind, with the examples of Appendix~\ref{app:examples},
\[
\Psi-\Lambda\circ\rho=\begin{cases}
0 & \text{exact marginalisation (B, at equilibrium)},\\
O(\epsilon),\ \epsilon\ \text{its small parameter} & \text{asymptotic elimination (A, slow--fast, }\epsilon=1/\gamma),\\
\text{what it truncated} & \text{truncation (C, Markov reduction: the second pole of \eqref{eq:sxx})}.
\end{cases}
\]
Only \eqref{eq:factor} is used, however the coefficients arise: eliminating fast variables, symmetry breaking, a renormalisation flow, truncating a spectrum.\footnote{Eliminating fast variables: \textcite{haken1980}. Symmetry breaking: \textcite{pillai2017}.} The fibres of $\rho$ are the sets of full parameters with the same reduced coefficients.
```

New (lines 242–253 of `paper/core.tex`):
```
The $O(\epsilon)$ term is the \emph{leak}, the error of the reduced model as an approximation to the full one, of order $\epsilon$, as are its first derivatives in $\theta$, here and in \eqref{eq:flowobs}. The fibres of $\rho$ are the sets of full parameters with the same reduced coefficients. Only \eqref{eq:factor} is used, whether the coefficients arise from symmetry breaking, a renormalisation flow or another route.\footnote{Symmetry breaking: \textcite{pillai2017}.} Reductions differ in what controls the leak $\Psi-\Lambda\circ\rho$.

\emph{Exact.} Let $\Psi(\theta)$ be the marginal on $Y$ of a law $P_\theta$ on $Y\times Z$, with $Z$ the hidden variables. The reduction is exact if $\rho(\theta)=\rho(\theta')$ implies $\Psi(\theta)=\Psi(\theta')$; $\Lambda$ is then the induced map on $\rho(\Theta)$ and the leak is zero. The identity with $\Lambda=\Psi$ is always exact, so the class has content only for $\dim\mathcal{C}<\dim\Theta$. One source is invariance: a group acting on $\Theta$, and on $Y\times Z$ by maps that fix $y$, that carries $P_\theta$ to the law at the image of $\theta$. $\Psi$ is then constant on orbits \parencite[ch.~6]{lehmann2005}. Propositions~\ref{prop:kernel} to~\ref{prop:rank} hold under their own hypotheses, as does Proposition~\ref{prop:forward}(i). The grade of \S\ref{sub:grades} is exact along the fibre, and by Proposition~\ref{prop:kernel}(iii) no record carries information along it.

\emph{Asymptotic.} A small parameter $\epsilon\ge0$, a constant or a function on $\Theta$, with $\Psi=\Lambda\circ\rho+\epsilon\,\Psi^{(1)}+o(\epsilon)$ in a stated metric on $\mathcal{P}(Y)$. The expansion holds uniformly with first derivatives on compact sets of the other coordinates, those along the fibres in a coordinate in which the leak enters at order $\epsilon$ (\S\ref{sub:ex5}). The leak is $\epsilon\Psi^{(1)}$ to leading order. Sources are the elimination of fast variables: singular perturbation, slow manifolds, averaging, homogenisation.\footnote{Eliminating fast variables: \textcite{haken1980}. Averaging and homogenisation: \textcite{pavliotis2008}.} The order depends on the metric, so on what is recorded. For the whole of a continuous record of a slow--fast system the leak's derivative along the fibre is of order $\sqrt{\epsilon}$ in the units of \eqref{eq:beta}, and \eqref{eq:factor} holds only in that weaker sense (\S\ref{sub:ex5}). Propositions~\ref{prop:kernel} to~\ref{prop:rank} hold for $\Lambda\circ\rho$; for $\Psi$, \eqref{eq:kernel} and \eqref{eq:fisher} hold up to the leak. What the leak resolves is set by Proposition~\ref{prop:forward}(ii), which holds in every class with a leak once the blocks of \eqref{eq:blocksJ} are known, and by the grades of \S\ref{sub:grades}, approximate or none where the leak reaches. The limits of Proposition~\ref{prop:forward}(ii) as $\epsilon\to0$, and the regimes of \S\ref{sub:ex5}, need this class.

\emph{Truncation.} An expansion $\Psi=\sum_k\Psi_k$, in signed measures or in a quantity that fixes the law (Galerkin modes, moments, cumulants, the pole terms of a spectral density), whose kept part $\sum_{k\le m}\Psi_k$ depends on $\theta$ only through $\rho$, which depends on $m$. $\Lambda\circ\rho$ is the law the kept part fixes, where it fixes one: terms can be negative. The leak is the remainder $\sum_{k>m}\Psi_k$. A sequence of reduced models that converges to $\Psi$ is one, with $\Psi_k$ the differences of successive models, and a finite expansion kept whole is exact. The leak decays only as fast as the tail, in the norm of the expansion, which need not bound it in the units of \eqref{eq:beta}. A bound on the tail with its first derivatives, where there is one, is $\epsilon$. The results are those of the asymptotic class, with its limits only where the bound tends to zero with $m$; the grade of a direction can change with $m$.

\emph{Uncontrolled.} $\Lambda\circ\rho$ comes from an ansatz, a closure, with no parameter or remainder that bounds the leak before it is computed: a moment closure, the mean-field approximation of a given finite network.\footnote{Moment closures: no general accuracy results, C.~Kuehn, arXiv:1505.02190 (2015), \S3.4; not an expansion in a small parameter, D.~Schnoerr, G.~Sanguinetti and R.~Grima, \emph{J.\ Phys.\ A} 50 (2017) 093001, \S4.3.2 of arXiv:1608.06582v2.} A closure proved to be a limit, or a term of a convergent sequence, is not in this class. The leak has a size $\epsilon$ only once it is measured with its first derivatives on the neighbourhood in use, by simulating the full model or by a computable bound on a residual; the results are then those of the asymptotic class without its limits.

Examples (Appendix~\ref{app:examples}): B exact for the equilibrium record; A asymptotic in $\epsilon=1/\gamma$, with noise only under Conjecture~\ref{conj:leaky}; C exact with four coefficients, its Markov reduction a truncation of the pole terms of \eqref{eq:sxx} with the kept pole to leading order in the fast time scale, so asymptotic too. A reduction can combine classes. A limit with no rate, or without convergence of first derivatives in $\theta$, is in none: \eqref{eq:kernel} needs the derivatives and the limits of Proposition~\ref{prop:forward}(ii) a rate. Nor is an exact reduction with infinitely many coefficients, such as the Mori--Zwanzig projection with its memory.

```
The sentence about where coefficients come from now names only the routes the classes do not cover (symmetry breaking,
a renormalisation flow). "Eliminating fast variables", with its Haken credit, moved to the asymptotic class. "Truncating
a spectrum" is now the truncation class. Both footnote credits stay: Pillai–Jirsa in fn 13, Haken in fn 14.
Pavliotis–Stuart 2008 was added to fn 14 (existing key).

## Class membership of the examples

**B (exact).** ⟦HAND⟧ The conditional law of z given m is N(cm², 1/(β k)). Integrating out z gives √(2π/(βk)), which
does not depend on m (sympy, `check_B_marginal.py`). So the marginal of m is ∝ exp(−β(am²/2+bm⁴/4)), ρ = (a,b), and B
is exact. It is also an instance of the invariance source:
- the map (m,z) ↦ (m, c′m² + √(k/k′)(z−cm²)) fixes m;
- it carries P_{(a,b,c,k)} to P_{(a,b,c′,k′)};
- so the fibre {(c,k)} is one orbit. ⟦HAND⟧

**A (asymptotic, ε = 1/γ), as the appendix states it.**
- ε = 1/γ is a coordinate on the fibre, not an external index. The class definition therefore allows ε to be a function
  on Θ, with the derivatives along the fibre taken in a coordinate where the leak enters at O(ε): log γ, as in §4.2.
- The O(ε) term is derived by hand without slow noise (eq:correction). With noise it rests on Conjecture 1, and the
  expansion of the score is assumed (Limits). So A is in class 2 as assumed; the §2.1 pointer says "with noise only under
  Conjecture 1".
- In the metric of eq:beta, for a continuous record, the leak's derivative is O(√ε) (§4.2). That is why the class says
  the order depends on the metric.
- ⟦HAND⟧ A is also partly exact. The rescaling (a,b,z) ↦ (λa, b/λ, λz) fixes x and leaves the law of x unchanged at
  every γ (Appendix A, "Information about the fibre"). So the class can differ by direction along one fibre. The grade of
  §4.1 already covers this ("where the leak does not reach v").

**C, partial fractions.** ⟦HAND, checked by sympy and numerically⟧
- eq:sxx agrees with the transfer-function computation G Σ G* for the OU system (sympy, exact).
- With s = ω², tr = α+δ and D = αδ−μμ′, the denominator is (s+λ₁²)(s+λ₂²), with λ₁+λ₂ = tr and λ₁λ₂ = D.
- The poles are real and distinct iff (α−δ)²+4μμ′ > 0. Otherwise they are a complex pair, and no real one-pole
  truncation exists.
- Partial fractions: S = A₁/(ω²+λ₁²) + A₂/(ω²+λ₂²), with
  - A₁ = (K − σ_x²λ₁²)/(λ₂²−λ₁²),
  - A₂ = (σ_x²λ₂² − K)/(λ₂²−λ₁²),
  - K = δ²σ_x² + μ²σ_z²,
  - A₁ + A₂ = σ_x² (sympy identity).
- **Weights can be negative.**
  - The kept (slow) weight: at (α,δ,μ,μ′,σ_x,σ_z) = (1, 0.2, 0.3, −0.3, 1, 0.1), A₁ = −0.113. Here z is not fast
    (δ < α), so the one-pole kept part is not a spectral density.
  - In the fast regime (δ → ∞, others fixed), A₂ = (2μμ′σ_x² − μ²σ_z²)/δ² + O(δ⁻³), which can be negative. At
    (1, 50, 0.5, −0.7, 1, 1), A₂ = −3.9e−4.
  - Hence the class text says the kept part fixes a law "where it fixes one: terms can be negative".
- **The four-coefficient reduction is exact (class 1).** The law of the stationary Gaussian x-process is fixed by S_xx,
  and S_xx depends on θ only through ρ. It is also the whole two-term pole expansion kept, which is exact by the class 3
  text. Off the common-root set (μ = 0), Λ is injective (appendix).
- The scaling direction is an invariance: z ↦ z/λ fixes x. The α–δ trade is exact but is not of that form, so
  invariance is one source of exactness, not the only one.

**C, the Markov reduction: class 3 and class 2 together, not class 3 alone.** (`check_C_markov_leak.py`)
- Exact slow pole, from the sympy series in 1/δ:
  - λ₁ = α − μμ′/δ − αμμ′/δ² + …
  - A₁ = σ_x² + (μ²σ_z² − 2μμ′σ_x²)/δ² + …
- Appendix C's Markov coefficients: rate α − μμ′/δ and noise σ_x² + μ²σ_z²/δ². They differ from (λ₁, A₁) at
  O(1/δ²) in both the rate and the noise. They match S(0) exactly: q/r² = K/D².
- So the printed reduction is the slow-pole truncation with its coefficients taken to leading order in the fast rate.
  That is adiabatic elimination.
- Relative size of the two parts of its leak (α=1, μ=0.5, μ′=0.7, σ_x=σ_z=1):

  - coefficient mismatch (printed against exact slow pole): ~δ⁻² at ω = O(1) (1.6e−3 at δ=10, ω=0.5; 1.4e−5 at δ=100),
    and ~δ⁻² at ω ~ δ;
  - dropped second pole: ~δ⁻⁴ at ω = O(1) (6e−5 at δ=10; 6e−9 at δ=100), and ~δ⁻² at ω ~ δ.

- **Second scaling** (`check_C_fast_scaling.py`): δ = d/ε, μ′ = m/ε, σ_z = s/√ε, so z is fast with O(1) variance and
  an O(1) effect on x.
  - Printed rate α − mμ/d = λ₁ + O(ε).
  - A₁ = σ_x² + ε(μ²s² − 2mμσ_x²)/d² + O(ε²), against the printed noise σ_x² + εμ²s²/d².
  - A₂ = εμ(2mσ_x² − μs²)/d² + O(ε²), of either sign.
  - Relative leak at ω = 0.5: the mismatch is O(ε) (2.6e−3 at ε = 0.01, 2.6e−4 at 0.001). The dropped pole is O(ε³)
    (3.0e−7, 3.0e−10). At ω = 1/ε both are O(ε).
  - Same conclusion under both scalings; the orders differ.
  - These are checks by my own scripts only, with no independent route.
- **Consequence for Appendix C (not edited, outside scope).** "its leak is the second pole of eq:sxx" (line 801 of the
  new file, 799 of the snapshot) holds for the truncation that keeps the exact slow pole. It does not hold for the
  printed coefficients: their leading leak at ω = O(1) is the O(δ⁻²) coefficient shift. The same applies to "for the
  Markov reduction … but not the second pole" (reduced observables) and to "The Markov reduction has a leak, the second
  pole" (information). The §2.1 pointer is worded to be true of the printed reduction.
- **Metric.** On a continuous record the one-pole model's quadratic variation is q·t, with q = A₁ or the printed noise.
  That is not σ_x² t (A₁ + A₂ = σ_x²), so the two path laws are mutually singular. ⟦HAND⟧ The truncation is small only
  for a coarse record or in the spectral-density norm. Hence the class 3 sentence: "in the norm of the expansion, which
  need not bound it in the units of eq:beta".

## Fits no class (stated as limits in §2.1, or noted here)

1. **A limit with no rate, or with no convergence of first derivatives in θ.** Example: convergence in law from an
   averaging theorem without a rate. This is in no class: eq:kernel needs the derivatives, and the limits of
   Proposition 4(ii) need a rate. In §2.1.
2. **An exact reduction with infinitely many coefficients:** Mori–Zwanzig with its memory kernel. It lies outside the
   standing assumption that 𝒞 is open in a Euclidean space. In §2.1. Its Markovian truncations fall in class 2, 3 or
   4, depending on what controls the memory.
3. **A leak bounded only a posteriori by a computable residual estimate** (reduced-basis methods). This is folded into
   class 4: the class is defined as having no bound "before it is computed", and a computable residual bound is one way
   to measure the leak. A single projection with a certificate is not a convergent sequence, so it is not class 3.
   ⟦HAND, a choice⟧
4. **Not in the paper.** Truncation controlled qualitatively by determinacy, as in jet sufficiency (Kuo 1969, on the
   shelf). The remainder can be of any size in the metric yet leaves the topological type unchanged. That controls a
   discrete class-level claim (§2.6), not ε. This is outside the four classes, which measure size. It is a candidate for
   a later look, not added.

## Other ⟦HAND⟧ claims in the new text

- If a group acts on Y×Z by maps that fix y and carries P_θ to P_{hθ}, then pr_* P_{hθ} = (pr∘h)_* P_θ = pr_* P_θ. So
  Ψ is constant on orbits, and a ρ whose fibres are orbits is exact.
- Any convergent sequence of reduced models gives a telescoping expansion. This is why class 3 needs m → ∞. Without it,
  every single reduction would be a "truncation" with two terms.
- Proposition 4(ii) is algebra in the blocks, so it holds in any class with a leak once the blocks are known. Only
  ε κ_g → c_g, and the regimes in ε√T, need a small parameter.
- The sources assigned to class 2: elimination of fast variables, singular perturbation, slow manifolds, averaging,
  homogenisation. Symmetry breaking and a renormalisation flow were left unassigned.
- The L_⊥ remark was dropped in the trim, because it already lives in §4.1: L_⊥ singular along n iff ∂_nΨ^{(1)} lies in
  the span of ∂_cΛ.
- After review the asymptotic paragraph no longer says Propositions 2–3 hold "for Ψ up to the leak". Their only-if
  halves fail once the leak reaches a direction. Only eq:kernel and eq:fisher (Proposition 1's clauses) carry over;
  Proposition 4(ii) and the grades say what the leak resolves.
- Classes 3 and 4 get the asymptotic results without the ε→0 limits. For class 3 the limits apply only where the tail
  bound tends to zero with m.

## Build and pages

- Clean build in `/Users/pmahon/.claude/jobs/898b1db8/tmp/classes/build/final3/`: xelatex, biber, xelatex, xelatex,
  each under a 180 s alarm. All exit 0.
- No errors and no undefined references.
- Overfull boxes:
  - 0.11 pt at the Remark display (pre-existing);
  - 2.2 pt and 12.3 pt in the bibliography, the Chis et al. and Corless–Fillion entries. Pre-existing: the same in the
    snapshot build `build/before/`. Fixing them needs `refs.bib`, which was outside scope.
  - So the "no overfull box over 5 pt" criterion is not met. The cause is outside §2.1.
- Pages: 24 before, 24 after.
  - §2.1 before: p. 6, lines 1–23, about 0.35 page.
  - §2.1 after: all of p. 6 and 3 lines of p. 7, about 1.0 page with three footnotes.
  - Growth about 0.65 page, over the half-page target.
- `paper/core.pdf` updated. Page 6 (and 7) rendered with pdftoppm and inspected.
