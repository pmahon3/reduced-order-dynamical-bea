import sys,re
p=sys.argv[1]; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,('MISSING',a[:80]); t=t.replace(a,b)
R("""  `c_info_split.py`, `fisher_weak.py`, `counts.py`). None of them reuses the record's scripts.
- Each run took under 2 min and under 200 MB.""","""  `c_info_split.py`, `fisher_weak.py`, `fisher_weak2.py`, `counts.py`). None of them reuses the record's scripts.
- Each run took under 2 min under a 120 s alarm. Memory was not measured; the largest arrays are about 2·10⁶ doubles.""")
R("**Tally: 6 WRONG, 13 NIT** (NIT 0–12).","**Tally: 4 WRONG, 15 NIT** (NIT 0–14). WRONG 2 and WRONG 6 of the first draft were downgraded to NIT 13 and NIT 14 after review; their numbers are kept below.")
# WRONG 1 normalisation
R("""  - Counterexample (`fisher_weak.py`): p_{c,t}(y) = φ(y−c)(1 + t·sin(y/ε²)), with ρ = c and Λ(c) = N(c,1).""",
"""  - Counterexample (`fisher_weak.py`, `fisher_weak2.py`): p_{c,t}(y) = φ(y−c)(1 + t·sin(y/ε²))/Z, with ρ = c and
    Λ(c) = N(c,1). Z = 1 + t·e^{−1/(2ε⁴)}·sin(c/ε²) normalises it; Z − 1 is 6.7e−5 at ε = 0.5, c = 0.37, and below 1e−16
    at ε ≤ 0.3. With Z, I_tt and the distances below are unchanged at c = 0 and c = 0.37; W₁(∂_c leak) is 9.4e−3 and
    4.1e−3 at ε = 0.3 and 0.2.""")
# WRONG 2 -> NIT 13
R("""- **WRONG 2. The √ε sentence is stated for every slow–fast system, and Example C's Markov reduction refutes it.**
  - The paper's own convention, in §4.2 at line 545, is that the slow noise is fixed by the quadratic variation. The
    §2.1 sentence does not carry it.""",
"""- **CONFIRMED (item 1).** The departure from eq:factor on a continuous record (√ε, eq:factor only in a weaker sense) is
  stated, with a pointer to §4.2.
- **NIT 13 (was WRONG 2). The √ε sentence leans on §4.2's convention, and one of the paper's own examples falls outside
  it.**
  - The sentence points to §4.2, and line 545 says the slow noise is fixed by the quadratic variation and is not a
    coordinate. Under that reading the σ_x direction below is not in Θ. So the evidence in the next three bullets is
    reading-dependent.""")
R("""  - The leak itself is infinite there too: the law of Λ∘ρ is mutually singular with Ψ (see 2(c)).""",
"""  - The leg that does not depend on the reading: C's printed Markov noise q = σ_x² + μ²σ_z²/δ² differs from σ_x², so
    the law of Λ∘ρ is mutually singular with Ψ on a continuous record (see 2(c)). The leak itself is not O(√ε) there,
    and eq:factor does not hold "in that weaker sense" either. That is a missing condition on the reduced model, not on
    Θ.""")
# WRONG 3 repair
R("""  - A repair must not expel C, which is a two-term expansion. So "tail → 0 as m → ∞" will not do. Instead require the
    terms to be fixed before the reduction ⟦HAND⟧.
    - Tested on C: the pole terms are fixed by Ψ. Kept with m = 1 they give ρ₁ = (λ₁, A₁), dim 2. Kept whole they give
      the exact four-coefficient ρ. C stays.
    - Tested on A: its series in 1/γ is asymptotic, so it stays in class 2.
    - Tested on B: no expansion, so it stays exact.
    - The trivial split is excluded, because Ψ₂ refers to the reduction.
  - Repair: old `An expansion $\\Psi=\\sum_k\\Psi_k$, in signed measures` → new `An expansion $\\Psi=\\sum_k\\Psi_k$, its terms fixed without reference to the reduction, in signed measures`""",
"""  - A repair must not expel C, which is a two-term expansion. So "tail → 0 as m → ∞" will not do. It must also agree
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
    - old `An expansion $\\Psi=\\sum_k\\Psi_k$, in signed measures` → new `An expansion $\\Psi=\\sum_k\\Psi_k$ with a bound on its tail, with first derivatives, given before the leak is computed, in signed measures`
    - old `A bound on the tail with its first derivatives, where there is one, is $\\epsilon$.` → new `In the units of \\eqref{eq:beta} that bound is $\\epsilon$.`""")
# WRONG 4 repair + C instance
R("""  - Repair: old `The results are those of the asymptotic class, with its limits only where the bound tends to zero with $m$; the grade of a direction can change with $m$.` → new `The results are those of the asymptotic class without its limits: raising $m$ changes $\\rho$, its fibres and the blocks of \\eqref{eq:blocksJ}, not $\\Psi$, $\\cond_g$ or the grade of a direction, only whether the direction lies in $\\ker D\\rho$.`""",
"""  - Instance, C: the response δ/(αδ−μμ′) has κ_g = ∞ from the full J (rank 4, line 815). That holds at m = 1 (slow
    pole kept) and at m = 2 (exact). Only the reading changes: through (ii) at m = 1, through (i) at m = 2.
  - Repair: old `The results are those of the asymptotic class, with its limits only where the bound tends to zero with $m$; the grade of a direction can change with $m$.` → new `The results are those of the asymptotic class without its limits: for a fixed statistic, raising $m$ changes $\\rho$, its fibres and the blocks of \\eqref{eq:blocksJ}, not $\\Psi$, $\\cond_g$ or the grade of a direction, only whether the direction lies in $\\ker D\\rho$.`""")
R("""  - "Any convergent sequence of reduced models is a truncation by telescoping": Σ_{k≤m} = Λ_m∘ρ_m. This holds once
    "reduced model" means lower-dimensional (line 237), which blocks padding the sequence with Ψ itself.""",
"""  - "Any convergent sequence of reduced models is a truncation by telescoping": Σ_{k≤m} = Λ_m∘ρ_m, so it is an
    expansion. With the WRONG 3 repair it is in the class where its tail has a bound given in advance. That makes
    padding the sequence with Ψ harmless, without relying on any reading of "lower-dimensional" at line 237.""")
R("""- **NIT 5.** "A bound on the tail with its first derivatives … is ε" should say "in the units of eq:beta". Otherwise
  this ε is not eq:factor's ε, by the class's own previous sentence.""",
"""- **NIT 5.** "A bound on the tail with its first derivatives … is ε" should say "in the units of eq:beta". Otherwise
  this ε is not eq:factor's ε, by the class's own previous sentence. The WRONG 3 repair covers it.""")
R("""  - It is redundant: line 237 already makes the reduced model "lower-dimensional".
  - Dimension is also the wrong test.""","""  - It may be redundant, if "lower-dimensional" at line 237 means dim 𝒞 < dim Θ; it may mean the state dimension.
    The NIT stands on the next point alone.
  - Dimension is the wrong test.""")
R("""| 2 | The `dim` sentence (NIT 1) | Redundant with line 237 | about 20 |""","""| 2 | The `dim` sentence (NIT 1) | Wrong test; possibly redundant with line 237 | about 20 |""")
R("""  - "Truncation … with the kept pole to leading order … so asymptotic too" is true. The exact slow pole (λ₁, A₁) is not
    constant on the printed fibre. For example D(λ₁,A₁)·v = (7.8e−4, 1.6e−3) at δ = 10 along a fibre direction. So the
    printed reduction is not itself a truncation, and the wording rightly avoids saying so.""",
"""  - "Truncation … with the kept pole to leading order … so asymptotic too" is true. The exact slow pole (λ₁, A₁) is not
    constant on the printed fibre. For example D(λ₁,A₁)·v = (7.8e−4, 1.6e−3) at δ = 10 along a fibre direction. So the
    printed reduction is not a truncation of the pole terms, and the wording rightly avoids saying so.""")
# info split: add totals
R("""- Above that band the two parts are each large but nearly cancel, because ∂A₁ = −∂A₂ with σ_x fixed. There the
  information is in the second pole's position (ω ~ δ).""",
"""- Above that band the two parts are each large but nearly cancel, because ∂A₁ = −∂A₂ with σ_x fixed. There the
  information is in the second pole's position (ω ~ δ).
- Totals (both parts together), band ω < 5 against band 5 < ω < 1000δ:

  | δ | ω < 5 | ω > 5 |
  |---|---|---|
  | 10 | 9.1e−7 | 7.0e−7 |
  | 40 | 2.4e−10 | 1.3e−9 |
  | 160 | 5.7e−14 | 1.5e−12 |

  On a continuous record the high band dominates as δ grows, so the information sits mostly at the second pole. For a
  record sampled at intervals of order one, it sits in the slow-pole shift.""")
R("""- **WRONG 5, line 801.**
  - old: `the reduction a practitioner would fit; its leak is the second pole of \\eqref{eq:sxx}.`
  - new: `the reduction a practitioner would fit. These are the slow pole's rate and weight only to leading order in $1/\\delta$, and they match $S_{xx}(0)$ exactly. Its leak is the second pole of \\eqref{eq:sxx} together with the gap between the two, the larger part at frequencies of order one. On a continuous record its law and that of $x$ are mutually singular, since their quadratic variations differ.`""",
"""- **WRONG 2 (was WRONG 5), line 801.**
  - old: `the reduction a practitioner would fit; its leak is the second pole of \\eqref{eq:sxx}.`
  - new: `the reduction a practitioner would fit. These are the slow pole's rate and weight only to leading order in $1/\\delta$. Its leak is the second pole of \\eqref{eq:sxx} together with the gap between the two, which leads at nonzero frequencies of order one.`
  - At ω = 0 the gap and the pole cancel exactly, hence "nonzero". The quadratic-variation point is already at
    line 815.""")
R("""- **WRONG 6, line 815.**
  - old: `The Markov reduction has a leak, the second pole, and that is where any information about the discarded coordinate sits.`
  - new: `The Markov reduction has a leak, the second pole and the shift of the slow pole from its coefficients, and that is where any information about the discarded coordinates sits; at frequencies of order one it is almost all in the shift.`""",
"""- **NIT 14 (was WRONG 6), line 815.** The paragraph is about the full x-path. On a continuous record with δ large the
  information along a σ_x-fixed fibre direction sits mostly at ω ~ δ, the second pole, so the sentence holds there. It
  fails for a record sampled at intervals of order one, where the slow-pole shift carries it; and at δ = 10 the two
  bands are comparable.
  - old: `The Markov reduction has a leak, the second pole, and that is where any information about the discarded coordinate sits.`
  - new: `The Markov reduction has a leak, the second pole and the shift of the slow pole from its coefficients. On a continuous record with $z$ fast the information about the discarded coordinates sits mostly at the second pole; on a record sampled at intervals of order one, in the shift.`""")
# one-line verdicts
i=t.index("## Verdicts in one line each")
t=t[:i]+"""## Verdicts in one line each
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
"""
open(p,'w').write(t)
