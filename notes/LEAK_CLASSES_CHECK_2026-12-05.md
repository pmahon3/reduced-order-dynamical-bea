reviewed: false

# Hostile check of the §2.1 leak classes (2026-12-05)

This checks the rewrite of §2.1 of `paper/core.tex` (lines 242–252) against the snapshot
`/Users/pmahon/.claude/jobs/898b1db8/tmp/core_before_classes.tex` and the record `notes/LEAK_CLASSES_2026-12-05.md`.
- My scripts are in `/Users/pmahon/.claude/jobs/898b1db8/tmp/classes_check/` (`c_sym.py`, `c_num.py`, `c_fibre.py`,
  `c_info_split.py`, `fisher_weak.py`, `fisher_weak2.py`, `counts.py`). None of them reuses the record's scripts.
- Each run took under 2 min under a 120 s alarm. Memory was not measured; the largest arrays are about 2·10⁶ doubles.
- core.tex was not edited. Every `old` string below occurs exactly once in core.tex (`counts.py`, `count == 1`).

**Tally: 4 WRONG, 15 NIT** (NIT 0–14). WRONG 2 and WRONG 6 of the first draft were downgraded to NIT 13 and NIT 14 after review; their numbers are kept below. The rest is CONFIRMED.

## 1. The class definitions

### Opening paragraph
- **CONFIRMED.** It keeps the standing assumption: leak and first derivatives O(ε), "here and in eq:flowobs".
- **NIT 0 (writing).** "Reductions differ in what controls the leak $\Psi-\Lambda\circ\rho$." announces what follows. The
  four italic heads already say it. Cut it.

### Exact
- **CONFIRMED** ⟦HAND⟧.
  - If ρ(θ)=ρ(θ′) implies Ψ(θ)=Ψ(θ′), then Λ is well defined on ρ(Θ) and the leak is 0.
  - Invariance source: pr∘h = pr and h_*P_θ = P_{hθ} give Ψ(hθ) = pr_*h_*P_θ = Ψ(θ).
  - Propositions 1–3 are stated at ε=0, so they apply. Proposition 4(i) applies.
  - The grade is exact along the fibre, and Proposition 1(iii) gives zero information there.
- **NIT 1.** "The identity with $\Lambda=\Psi$ is always exact, so the class has content only for
  $\dim\mathcal{C}<\dim\Theta$."
  - It may be redundant, if "lower-dimensional" at line 237 means dim 𝒞 < dim Θ; it may mean the state dimension.
    The NIT stands on the next point alone.
  - Dimension is the wrong test. ρ(θ₁,θ₂)=(θ₁,θ₁²,θ₁³) has dim 𝒞 = 3 > 2 and line fibres. What counts is the rank
    of Dρ.
  - Repair (cut): old `The identity with $\Lambda=\Psi$ is always exact, so the class has content only for $\dim\mathcal{C}<\dim\Theta$. ` → new `` (empty).
- **NIT 2.**
  - Λ is defined only on ρ(Θ). For Proposition 1(iii) and eq:fisher it must extend to 𝒞 with a root density
    differentiable in L². "Under their own hypotheses" covers this, but only implicitly.
  - The invariance source makes ρ exact only when the fibres of ρ lie within orbits. That is unstated.

### Asymptotic
- **WRONG 1. eq:fisher does not follow from an expansion "in a stated metric".**
  - Counterexample (`fisher_weak.py`, `fisher_weak2.py`): p_{c,t}(y) = φ(y−c)(1 + t·sin(y/ε²))/Z, with ρ = c and
    Λ(c) = N(c,1). Z = 1 + t·e^{−1/(2ε⁴)}·sin(c/ε²) normalises it; Z − 1 is 6.7e−5 at ε = 0.5, c = 0.37, and below 1e−16
    at ε ≤ 0.3. With Z, I_tt and the distances below are unchanged at c = 0 and c = 0.37; W₁(∂_c leak) is 9.4e−3 and
    4.1e−3 at ε = 0.3 and 0.2.
  - In W₁ or bounded-Lipschitz distance, the leak and its t- and c-derivatives are O(ε²). For example W₁(leak) at t=0.2
    is 3.3e−2, 1.15e−2 and 5.1e−3 at ε = 0.5, 0.3 and 0.2. So the class holds with Ψ⁽¹⁾ = 0, uniformly.
  - But I_tt = 0.5155 at every ε. The kernel block is O(1), not O(ε).
  - eq:kernel is unaffected: it holds by the definition of a reduced observable (eq:flowobs with derivatives).
  - eq:fisher needs the expansion in Hellinger distance, that is, root densities in L² with derivatives. Then
    I = 4⟨∂√p,∂√p⟩ = I_{Λ∘ρ} + O(ε) ⟦HAND⟧.
  - Repair: old `for $\Psi$, \eqref{eq:kernel} and \eqref{eq:fisher} hold up to the leak.` → new `for $\Psi$, \eqref{eq:kernel} holds up to the leak, and \eqref{eq:fisher} where the metric is the Hellinger distance.`
- **CONFIRMED (item 1).** The departure from eq:factor on a continuous record (√ε, eq:factor only in a weaker sense) is
  stated, with a pointer to §4.2.
- **NIT 13 (was WRONG 2). The √ε sentence leans on §4.2's convention, and one of the paper's own examples falls outside
  it.**
  - The sentence points to §4.2, and line 545 says the slow noise is fixed by the quadratic variation and is not a
    coordinate. Under that reading the σ_x direction below is not in Θ. So the evidence in the next three bullets is
    reading-dependent.
  - Hold the printed coefficients (α−μμ′/δ, σ_x²+μ²σ_z²/δ²) fixed and move σ_x² against σ_z. This direction lies in the
    fibre and changes the quadratic variation of x.
  - Its Whittle information per unit time grows in proportion to the cutoff Ω, so it is infinite on a continuous record
    (`c_fibre.py`). At δ = 10 and Ω = 10δ, 100δ, 1000δ it is 49.9, 621 and 6351.
  - A fibre direction with σ_x fixed converges: 1.608e−6 at every cutoff.
  - The leg that does not depend on the reading: C's printed Markov noise q = σ_x² + μ²σ_z²/δ² differs from σ_x², so
    the law of Λ∘ρ is mutually singular with Ψ on a continuous record (see 2(c)). The leak itself is not O(√ε) there,
    and eq:factor does not hold "in that weaker sense" either. That is a missing condition on the reduced model, not on
    Θ.
  - Repair: old `For the whole of a continuous record of a slow--fast system the leak's derivative` → new `For the whole of a continuous record of a slow--fast system whose reduced model keeps the slow noise level, which the quadratic variation fixes, the leak's derivative`
- **CONFIRMED.**
  - "Propositions 1–3 hold for Λ∘ρ; for Ψ only eq:kernel and eq:fisher carry over" (eq:fisher with the Hellinger
    repair). Proposition 2's only-if fails under a leak.
    - Smallest example ⟦HAND⟧: Ψ(θ₁,θ₂) = N(θ₁, e^{εθ₂}), ρ = θ₁, Λ(c) = N(c,1).
    - The variance is a reduced observable: it is 1 + O(ε) with derivative O(ε).
    - It identifies θ₂ ∉ 𝒜_ρ.
  - Proposition 4(ii) holds in any class with a leak. It is block algebra: any positive definite JᵀJ can be written as
    eq:blocksJ for any ε > 0.
  - The coordinate convention (log γ) agrees with §4.2, line 532.
- **NIT 3.** Writing Ψ = Λ∘ρ + εΨ⁽¹⁾ + o(ε) "in a stated metric on 𝒫(Y)" needs a norm on signed measures, since
  Λ∘ρ + εΨ⁽¹⁾ need not lie in 𝒫(Y). Say "norm".
- **NIT 4.** "Sources are the elimination of fast variables:" reads as exhaustive. The system-size expansion and
  large-N limits with a rate also qualify. Repair: old `Sources are the elimination of fast variables` → new `Sources include the elimination of fast variables`.

### Truncation
- **WRONG 3. As written, the definition admits every reduction.**
  - Take any (Λ,ρ) and put Ψ₁ = Λ∘ρ, Ψ₂ = Ψ − Λ∘ρ, m = 1. The kept part depends on θ only through ρ, and the terms are
    signed measures.
  - So every reduction is a truncation, uncontrolled closures included. Then classes 3 and 4 are not disjoint, and
    class 3 is not defined by a control.
  - The record knows this ("why class 3 needs m→∞"), but the text requires neither m→∞ nor anything else.
  - A repair must not expel C, which is a two-term expansion. So "tail → 0 as m → ∞" will not do. It must also agree
    with the telescoping sentence, which builds the terms from the reduced models themselves. So "terms fixed without
    reference to the reduction" will not do either: printed Markov model then exact four-coefficient model is a
    convergent two-step sequence.
  - Repair: make the class what its heading says, a control. Require a bound on the tail, with first derivatives, given
    before the leak is computed (the same test class 4 uses) ⟦HAND⟧. This also absorbs NIT 5.
    - The trivial split: in class 3 only if the leak already has such a bound; otherwise class 4. The classes become
      disjoint.
    - C: the second pole is explicit, so the slow-pole truncation stays. Kept whole it is exact. C stays.
    - Telescoping: a convergent sequence is an expansion. It is in the class where its tail has such a bound. The
      two-step C sequence qualifies, since everything in C is explicit.
    - A: its series in 1/γ is asymptotic and stays in class 2. B: no expansion; it stays exact.
  - Repair, two strings:
    - old `An expansion $\Psi=\sum_k\Psi_k$, in signed measures` → new `An expansion $\Psi=\sum_k\Psi_k$ with a bound on its tail, with first derivatives, given before the leak is computed, in signed measures`
    - old `A bound on the tail with its first derivatives, where there is one, is $\epsilon$.` → new `In the units of \eqref{eq:beta} that bound is $\epsilon$.`
- **WRONG 4. The ε→0 limits and the grade do not transfer to m→∞.**
  - Raising m changes ρ, its fibres, the split (c,k) and the blocks. It does not change Ψ.
  - κ_g (eq:condg) depends only on J and Dg, and J comes from Ψ. So κ_g is the same for every m ⟦HAND⟧.
  - Proposition 4(ii)'s limit εκ_g → c_g holds the blocks fixed while the full model approaches the reduced one. With Ψ
    fixed and the tail bound ε_m → 0, ε_m κ_g → 0, not c_g.
  - The grade (eq:betav) uses Ψ, φ, V and U only. With φ fixed it cannot change with m. Only the membership v ∈ ker Dρ_m
    changes.
  - Instance, C: the response δ/(αδ−μμ′) has κ_g = ∞ from the full J (rank 4, line 815). That holds at m = 1 (slow
    pole kept) and at m = 2 (exact). Only the reading changes: through (ii) at m = 1, through (i) at m = 2.
  - Repair: old `The results are those of the asymptotic class, with its limits only where the bound tends to zero with $m$; the grade of a direction can change with $m$.` → new `The results are those of the asymptotic class without its limits: for a fixed statistic, raising $m$ changes $\rho$, its fibres and the blocks of \eqref{eq:blocksJ}, not $\Psi$, $\cond_g$ or the grade of a direction, only whether the direction lies in $\ker D\rho$.`
- **CONFIRMED** ⟦HAND⟧.
  - "Any convergent sequence of reduced models is a truncation by telescoping": Σ_{k≤m} = Λ_m∘ρ_m, so it is an
    expansion. With the WRONG 3 repair it is in the class where its tail has a bound given in advance. That makes
    padding the sequence with Ψ harmless, without relying on any reading of "lower-dimensional" at line 237.
  - "A finite expansion kept whole is exact": C.
  - "Terms can be negative": see 2(a).
  - "Need not bound it in the units of eq:beta": see 2(c).
- **NIT 5.** "A bound on the tail with its first derivatives … is ε" should say "in the units of eq:beta". Otherwise
  this ε is not eq:factor's ε, by the class's own previous sentence. The WRONG 3 repair covers it.

### Uncontrolled
- **CONFIRMED** as a definition. The exclusion of closures proved to be limits agrees with Schnoerr et al. §4.3.2, which
  reports that normal moment closures agree order by order with the system-size expansion at large volume.
- **NIT 6.** A moment closure yields moments, not a law. Schnoerr et al. §4.3.2: "moment closure methods only give
  approximate moments and not an approximation of the process or distributions." So Λ∘ρ ∈ 𝒫(Y) does not exist, and the
  leak lives only at the level of statistics (eq:flowobs).
- **NIT 7.** The class contains a leak with a computable a posteriori bound on the residual, as in certified reduced
  bases, and still calls it "uncontrolled". The record admits this is a choice. ⟦from memory, not opened⟧: that
  community calls such bounds certified.

### Examples paragraph and the cases in no class
- **B:** CONFIRMED. ∫exp(−βk(z−cm²)²/2)dz = √(2π/(βk)), independent of m.
- **A:** CONFIRMED in substance. The appendix derives eq:correction by hand without noise. With noise it rests on
  eq:leff, Conjecture 1.
  - **NIT 8.** Class 2 also needs the expansion of the law with derivatives, uniformly, and Limits (line 664) says the
    score expansion is "assumed and not derived". Repair: old `A asymptotic in $\epsilon=1/\gamma$, with noise only under Conjecture~\ref{conj:leaky};` → new `A asymptotic in $\epsilon=1/\gamma$, with noise only under Conjecture~\ref{conj:leaky} and the assumed expansion of the score;`
- **C:** "exact with four coefficients" is CONFIRMED.
  - "Truncation … with the kept pole to leading order … so asymptotic too" is true. The exact slow pole (λ₁, A₁) is not
    constant on the printed fibre. For example D(λ₁,A₁)·v = (7.8e−4, 1.6e−3) at δ = 10 along a fibre direction. So the
    printed reduction is not a truncation of the pole terms, and the wording rightly avoids saying so.
  - **NIT 9.** On a continuous record it is not asymptotic either, because the laws are singular. Repair: old `with the kept pole to leading order in the fast time scale, so asymptotic too.` → new `with the kept pole to leading order in the fast time scale, so asymptotic too for a sampled record.`
- **"A limit with no rate … is in none":** true by the definitions.
  - **NIT 10.** The reason is imprecise. Proposition 4(ii)'s limit needs a leading term, not just a rate: a leak
    ε·sin(1/ε)·Ψ⁽¹⁾ is O(ε) and its blocks do not converge.
  - A rate-free limit whose derivatives converge still meets eq:factor, with ε taken as its measured size. So it gets
    the class-4 results; it is excluded only by fiat.
  - Repair: old `the limits of Proposition~\ref{prop:forward}(ii) a rate.` → new `the limits of Proposition~\ref{prop:forward}(ii) a leading term.`
- **Mori–Zwanzig:** correct as a type. It lies outside 𝒞 open in a Euclidean space, and the orthogonal noise law is in
  general infinite-dimensional too.
  - For C itself the memory is finite ⟦HAND⟧. Integrating z gives K(t) = μμ′e^{−δt}. The generalised Langevin
    equation has 5 coefficients (α, δ, μμ′, σ_x², μ²σ_z²), and the 4 of ρ are functions of them.
  - **NIT 11.** Repair: old `such as the Mori--Zwanzig projection with its memory.` → new `such as the Mori--Zwanzig projection with its memory in general.`

## 2. Example C, own code

**Conventions.**
- S(ω) = Σ A_i/(ω²+λ_i²). A one-pole OU process dx = −r x dt + √q dW has S = q/(ω²+r²); at μ = 0, eq:sxx reduces to
  σ_x²/(ω²+α²).
- Two scalings:
  - "δ alone": δ grows with α = 1, μ = 0.5, μ′ = ±0.7, σ_x = σ_z = 1.
  - "Fast scaling": δ = d/ε, μ′ = m/ε, σ_z = s/√ε, with d = 1, m = 0.7, s = 1, α = 1, μ = 0.5, σ_x = 1.

**eq:sxx** — CONFIRMED. It equals [(iω+B)⁻¹Σ(iω+B)^{-*}]₁₁ exactly (sympy).

**(a)** — CONFIRMED.
- The poles are the eigenvalues of the drift matrix, λ₁+λ₂ = α+δ and λ₁λ₂ = αδ−μμ′. They are real iff
  (α−δ)²+4μμ′ > 0.
- At (1,1,1,−1,1,1) the discriminant is −4, the poles are 1 ± i, and the weights 0.5 ∓ 0.5i are complex.
- A₁ = (K−σ_x²λ₁²)/(λ₂²−λ₁²) and A₂ = (σ_x²λ₂²−K)/(λ₂²−λ₁²), with A₁+A₂ = σ_x² (sympy, and numerically to 4e−15).
- Negative weights are reproduced: A₁ = −0.11277 at (1,0.2,0.3,−0.3,1,0.1), and A₂ = −3.86e−4 at (1,50,0.5,−0.7,1,1).
- Series in 1/δ:
  - λ₁ = α − μμ′/δ − αμμ′/δ² + O(δ⁻³);
  - A₁ = σ_x² + (μ²σ_z² − 2μμ′σ_x²)/δ² + O(δ⁻³);
  - A₂ = (2μμ′σ_x² − μ²σ_z²)/δ² + O(δ⁻³).

**(b)** — CONFIRMED, with one addition.
- The printed coefficients match S(0) exactly (sympy), so the total leak at ω = 0 is 0: the gap and the second pole
  cancel there.
- Relative to S, for δ = 10…160 with μ′ = 0.7, fitted slopes in log δ:

  | ω | gap | dropped pole |
  |---|---|---|
  | 0 | δ⁻⁴ (cancels the pole) | δ⁻⁴ |
  | 0.5 | 1.69e−3 → 5.5e−6, slope −2.06 | slope −4.03 |
  | 2 | slope −2.04 | slope −4.03 |
  | δ | slope −2.03 | slope −2.05 |

  μ′ = −0.7 gives the same slopes.
- Fast scaling, slopes in ε:
  - at ω = 0.5 the gap is O(ε) (2.6e−3 at ε = 0.01) and the pole O(ε³) (3.0e−7);
  - at ω = 1/ε both are O(ε).
- These numbers match the record's, from my own code.
- The addition: as ω → ∞ the relative leak tends to −μ²σ_z²/(δ²σ_x²), which is −2.51e−3 at δ = 10 against −2.50e−3
  predicted. A constant relative gap at infinity is what makes the laws singular.
- So "its leak is the second pole" is false for the printed coefficients at ω = O(1).

**(c)** — CONFIRMED.
- 2(C(0)−C(τ))/τ as τ → 0 gives:

  | point | true law | printed one-pole | exact slow pole |
  |---|---|---|---|
  | (1,10,.5,.7,1,1) | 0.9999995 (= σ_x²) | 1.0024995 (= q) | 0.9947323 (= A₁) |
  | (1,50,.5,−.7,1,1) | 0.9999995 | 1.0000995 | 1.0003855 |

- The quadratic variations differ, so by Lévy–Baxter the path laws are mutually singular on any [0,T]. This holds both
  for the printed reduction and for the exact-slow-pole truncation.

**The fibre and where the information sits.**
- Along a printed-fibre direction with σ_x fixed (`c_fibre.py`), ∂S/S at ω = O(1) is mostly the slow-pole shift.
  - At δ = 10 and ω = 0.5: 3.7e−4 against −3.1e−5 for the second pole.
  - At δ = 40: 4.6e−6 against −2.9e−8.
- Whittle information on the band ω < 5, from each part alone (`c_info_split.py`):

  | δ | slow-pole shift | second pole |
  |---|---|---|
  | 10 | 1.35e−6 | 5.3e−8 |
  | 40 | 2.5e−10 | 6e−14 |

- Above that band the two parts are each large but nearly cancel, because ∂A₁ = −∂A₂ with σ_x fixed. There the
  information is in the second pole's position (ω ~ δ).
- Totals (both parts together), band ω < 5 against band 5 < ω < 1000δ:

  | δ | ω < 5 | ω > 5 |
  |---|---|---|
  | 10 | 9.1e−7 | 7.0e−7 |
  | 40 | 2.4e−10 | 1.3e−9 |
  | 160 | 5.7e−14 | 1.5e−12 |

  On a continuous record the high band dominates as δ grows, so the information sits mostly at the second pole. For a
  record sampled at intervals of order one, it sits in the slow-pole shift.

### Repairs to Appendix C

- **WRONG 2 (was WRONG 5), line 801.**
  - old: `the reduction a practitioner would fit; its leak is the second pole of \eqref{eq:sxx}.`
  - new: `the reduction a practitioner would fit. These are the slow pole's rate and weight only to leading order in $1/\delta$. Its leak is the second pole of \eqref{eq:sxx} together with the gap between the two, which leads at nonzero frequencies of order one.`
  - At ω = 0 the gap and the pole cancel exactly, hence "nonzero". The quadratic-variation point is already at
    line 815.
- **Line 803 stands.**
  - Variance: the relative difference is 3.4e−3 at δ = 10 and 2.2e−4 at δ = 40.
  - Leading rate: the difference λ₁ − r is 3.7e−3 and 2.2e−4.
  - Both are O(δ⁻²), within the leak's order. The second pole is not a reduced observable.
- **NIT 14 (was WRONG 6), line 815.** The paragraph is about the full x-path. On a continuous record with δ large the
  information along a σ_x-fixed fibre direction sits mostly at ω ~ δ, the second pole, so the sentence holds there. It
  fails for a record sampled at intervals of order one, where the slow-pole shift carries it; and at δ = 10 the two
  bands are comparable.
  - old: `The Markov reduction has a leak, the second pole, and that is where any information about the discarded coordinate sits.`
  - new: `The Markov reduction has a leak, the second pole and the shift of the slow pole from its coefficients. On a continuous record with $z$ fast the information about the discarded coordinates sits mostly at the second pole; on a record sampled at intervals of order one, in the shift.`

## 3. The A and B pointers
- **B:** CONFIRMED.
- **A:** CONFIRMED, with NIT 8 above. "ε a function on Θ" fits A, where ε = 1/γ is a fibre coordinate.
- The rescaling (a,b,z) ↦ (λa, b/λ, λz) is exact within A. "A reduction can combine classes" covers it.

## 4. Prior art
- **Kuehn, arXiv:1505.02190.** Opened v2 (29 Sep 2015). §3.4 is "Geometric Closure", and it reads: "regarding the
  question (Q2) on approximation accuracy of moment closure, no completely general results are available."
  - The cited claim is CONFIRMED.
  - Journal reference: Control of Self-Organizing Complex Systems, Springer 2016, pp. 253–271.
  - **NIT 12.** Give "v2", since the locator is v2's. Only v1 and v2 exist. Repair: old `C.~Kuehn, arXiv:1505.02190 (2015), \S3.4;` → new `C.~Kuehn, arXiv:1505.02190v2 (2015), \S3.4;`
- **Schnoerr, Sanguinetti and Grima, arXiv:1608.06582v2** (12 Jan 2017). §4.3.2 is "Properties and recent
  developments", and it reads: "moment closures are not an expansion in any small parameter, and one can therefore
  generally not expect that increasing the closure order leads to a higher accuracy."
  - The cited claim is CONFIRMED.
  - The DOI 10.1088/1751-8121/aa54d9 is shown on the arXiv page.
  - "50 (2017) 093001" is not verified: the arXiv page gives no volume.
- **No novelty statement.** This is consistent with the project rule ("nothing is claimed").
- **Unverified lead.** ⟦from memory, not opened; drives nothing⟧ Pavliotis–Stuart's work on parameter estimation for
  multiscale diffusions (subsampling) bears on NIT 13 and 2(c). Worth a check before more text is written on continuous
  records.

## 5. Writing

§2.1 runs from line 242 to 252, 763 words against 115 before. These candidates can be cut without losing a condition:

| # | Cut | Why | Words saved |
|---|---|---|---|
| 1 | "Reductions differ in what controls the leak $\Psi-\Lambda\circ\rho$." | Announces what follows | about 10 |
| 2 | The `dim` sentence (NIT 1) | Wrong test; possibly redundant with line 237 | about 20 |
| 3 | The invariance source, down to one clause pointing to the Opening and Proposition 1's footnote | A third home for Lehmann | about 25 |
| 4 | "The grade of §4.1 is exact along the fibre, and by Proposition 1(iii) no record carries information along it." | Restates Proposition 1 and the §4.1 display | about 25 |
| 5 | "The leak is $\epsilon\Psi^{(1)}$ to leading order." | Restates the expansion | about 10 |
| 6 | "The order depends on the metric…", and the √ε sentence cut to a pointer: "in the units of eq:beta its order depends on the record (§4.2)" | The √ε statement now has three homes (line 53, line 545, §2.1). Keep the repaired condition in §4.2 | about 40 |
| 7 | "What the leak resolves is set by Proposition 4(ii)… where the leak reaches." | Applies to every class with a leak, so it belongs once after the four, as one sentence without the grade clause | about 20 |
| 8 | "Sources …" list | Shorten to the footnote | — |

Together these remove about 150–180 words, about 0.25 page, with no condition lost. After WRONG 1–4 are repaired, the
section would still be about 0.75 page. The repairs add about 60 words.

## Verdicts in one line each
- WRONG 1: eq:fisher does not follow from an expansion in an arbitrary metric (W₁ counterexample, I_tt = 0.5155 at every
  ε). It needs Hellinger distance.
- WRONG 2: Appendix C line 801, "its leak is the second pole": the O(δ⁻²) coefficient gap leads at nonzero ω = O(1);
  the dropped pole is O(δ⁻⁴).
- WRONG 3: the truncation definition admits every reduction via Ψ₁ = Λ∘ρ, Ψ₂ = leak. Repair: require an a priori tail
  bound.
- WRONG 4: for a fixed statistic, m → ∞ leaves Ψ, κ_g and the grade unchanged. So Proposition 4(ii)'s limits do not
  transfer, and "the grade can change with m" is false.
- Downgraded to NIT: the √ε sentence (NIT 13) and line 815 (NIT 14).
- **Example C:** (a), (b) and (c) are all confirmed independently. (b) holds under both scalings: δ alone, gap δ⁻²
  against pole δ⁻⁴; fast scaling, ε against ε³. Line 803 stands.
