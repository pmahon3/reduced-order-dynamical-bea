reviewed: false

# Independent check of the 14 appendix repairs (2026-12-01)

What was checked: the 14 active old→new pairs in `notes/APPENDIX_HYPOTHESES_CHECK_2026-12-01.md`, against `paper/core.tex` (body Propositions 1–4, §5.1–5.2, Limits, Appendix A).
Who checked: a hostile referee who did not reuse the drafter's scripts.
Where the scripts are: `/Users/pmahon/.claude/jobs/898b1db8/tmp/verify_app/`. They are `vC.py`, `vC2.py`, `vC3.py`, `vAB.py`, `vS.py` and `apply.py`. Each ran once under a 120 s alarm.
The fixed copy is `core_fixed.tex` in the same folder. It holds all 14 pairs, R7 included, plus the two fixes below.
Hand steps are by an LLM and are marked ⟦HAND⟧. No `.tex` file in the project was edited.

## Grades

| Repair | Grade | One line |
|---|---|---|
| R1 (C, push) | ACCEPT | Counterexample reproduced exactly (below). |
| R2 (C, common roots) | ACCEPT | Non-injectivity on the common-root set confirmed. Injective off it ⟦HAND⟧. |
| R3 (C, domain) | ACCEPT WITH FIX | Add σ_z > 0: rank Dρ drops to 3 at δ = 0, σ_z = 0, inside R3's domain. |
| R4 (C, cutoff) | ACCEPT | It claims no sampled check. The Whittle rank 4 on \|ω\| ≤ 50 was reproduced. |
| R5 (A, rescaling) | ACCEPT | The symmetry is exact (symbolic). |
| R6 (A, ab > 0, γ > 0) | ACCEPT | γ > 0 is already implied by 0 < ε in eq:slowfast. Harmless. |
| R6b (A, optional) | ACCEPT | The clause is empty under R6. |
| R7 (A, ε qualifier) | ACCEPT WITH FIX | As drafted it drops the true ε = 0 claim for a and b in any record. |
| R9 (B, domain, record) | ACCEPT | b > 0 and k > 0 are exactly the normalisability conditions. |
| R10 (B, temperatures) | ACCEPT | The minor is a₀(T₁ − T₂). |
| R11 (S, norms) | ACCEPT | 0.049862 and 0.051823 were reproduced with J at θ₀. |
| R11b (checks table, S) | ACCEPT | Stacked 0.2776 reproduced. |
| R12 (S, logistic) | ACCEPT | It matches the body's §2.2 sentence on the polygon. |
| R13 (χ rename) | ACCEPT | The proof uses χ. γ is A's rate. |

Counts: ACCEPT 12, ACCEPT WITH FIX 2, REJECT 0.

### Fixes (old → new, against the copy with all 14 pairs applied; each old string has count 1 there)

**R3-fix.**
- old: `$\alpha\delta-\mu\mu'>0$ and $\sigma_x>0$.`
- new: `$\alpha\delta-\mu\mu'>0$, $\sigma_x>0$ and $\sigma_z>0$.`

**R7-fix.**
- old: `$a$ and $b$ are not, in a stationary record at any $\epsilon$; $\gamma$ is not at $\epsilon=0$.`
- new: `$\gamma$, $a$ and $b$ are not at $\epsilon=0$; in a stationary record $a$ and $b$ are not at any $\epsilon$.`

## Evidence

### R1: Example C under a push. The FAILS claim was rebuilt independently.

The spectrum was derived from eq:ou:
- From (iωI + M)X = noise, the x-row is (iω + δ, −μ)/det.
- `vC.py` §1 (sympy): the spectrum minus eq:sxx simplifies to 0.

The push response was derived the same way:
- A push u on z gives the stationary mean M⁻¹(0, u).
- Its x-component is −μu/(αδ − μμ′), as the grid says.
- A constant push does not change the autocovariance of x.

The stacked matrix at (α, δ, μ, μ′, σ_x, σ_z) = (1, 2, 1, 0.5, 1, 1) with u = 1:
- R is the four rows of Dρ plus the mean shift. It has rank 5.
- Its kernel is (½, −½, 0, ½, 0, 1).
- rank [R; Dμ] = 5, so μ is identified.
- rank [R; Dμ′] = 6 and rank [R; Dσ_z] = 6, so neither is identified.

My own second point:
- Keep μ = 1, α + δ = 3, αδ − μμ′ = 1.5 and δ²σ_x² + μ²σ_z² = 5, and take α = 1.2.
- This gives (α, δ, μ, μ′, σ_x, σ_z) = (1.2, 1.8, 1, 0.66, 1, √1.76 = 1.32665).
- The x-autocovariance on τ ∈ [0, 10] matches to 2.8e-16 (Lyapunov solution, then e^{−Mτ}).
- The mean shifts are −0.6667 for both.
- The eigenvalues of M are equal: 0.634 and 2.366.
- The note's rounded pair (0.66, 1.327) has a gap of 1.0e-4. That comes from rounding σ_z. The exact value gives 3e-16. The note's "to 8 decimals" holds only for the exact σ_z.

**Reproduced.** By hand, with μ fixed, the three equations s, p, q leave a one-parameter family in (α, δ, μ′, σ_z).

Verdict on R1: the old sentence is false and the new text is true.
- "The scaling is fixed": the scaling moves μ.
- "μ′ and σ_z still vary": they move along the kernel above.
- The edit is minimal.
- The checked point is off the common-root set (resultant 2.75 ≠ 0), so Proposition 3's hypothesis that each Λ_k is injective near ρ_k(θ) holds there.

### R2: C's common roots

`vC.py` §4 checked two pairs:
- μ = 0, δ = 2 against δ = 3: the autocovariances match to 7e-17.
- (3, 1, 1, −1, 1, √3) against a one-pole OU process with rate 2: the autocovariances match to 5e-17.

The resultant of the characteristic polynomial of M and δ²σ_x² + μ²σ_z² − σ_x²λ² factors as −μ·(…). So μ = 0 lies in the set, and the set has one further hypersurface.

On the set, every point gives the same law as a μ = 0 point with the cancelled pole free, so Λ is not injective. The set depends only on ρ, so it is a union of fibres. It is closed, so its complement is open.

Off the set ⟦HAND⟧, injectivity holds:
- The spectrum in lowest terms with a monic ω⁴ denominator fixes p², s² − 2p, σ_x² and q.
- p > 0 and s > 0 then fix s and p.
- A point on the set has a degree-2 reduced denominator, so it cannot match a point off it.

R2 is true and minimal. "The record determines exactly four combinations" stands one clause before it. That is tolerable because R2 qualifies it at once.

### R3: C's domain, and a fault in the drafter's evidence

- α + δ > 0 and αδ − μμ′ > 0 are exactly the conditions that −M is Hurwitz (`vC.py` §5: 0 mismatches in 20 000 random 2×2 matrices).
- The note says the rank is 4 except at σ_x = 0 and stays 4 at μ = 0. **That is false.** A gcd of minors does not give the zero set.
- `vC2.py` solves for all 4×4 minors equal to zero with σ_x ≠ 0. The solutions are {δ = μ = 0}, {μ = μ′ = 0} and {δ = 0, σ_z = 0}.
- At (1, 2, 0, 0, 1, 1) the rank is 3. That point lies in R2's set.
- At (1, 0, 1, −1, 1, 0) the rank is 3. This point is stable (s = 1, p = 1), has σ_x = 1 and lies off the common-root set (resultant μ²μ′²σ_x⁴ ≠ 0). There q = 0, and the fibre is one-dimensional, not two.
- {δ = μ = 0} has p = 0, so the stability conditions exclude it.
- With σ_z > 0 added, the only rank drop left in the domain is μ = μ′ = 0, inside R2's set.
- The restriction costs nothing: σ_z ↦ −σ_z leaves the law unchanged, and σ_z = 0 is the only point excluded.
- Hence R3-fix.

### R4: the cutoff statement

What R4 says:
- R4 adds "A continuous record fixes σ_x exactly by its quadratic variation".
- It qualifies the Whittle rank with "on |ω| ≤ 50".
- It claims no sampled check.

What the scripts show:
- `notes/check_efficient_information.py`, Gate C, integrates on |ω| ≤ 50 and prints eigenvalues. It does not print a rank: two eigenvalues ~1e-15 and four positive give rank 4.
- My Whittle integral (`vC3.py`) gives rank 4 at cutoffs 25, 50, 100 and 200.
- The σ_xσ_x entry is 15.1, 31.0, 62.8 and 126.5. It is linear in the cutoff, so the quadratic-variation sentence is right.

Where the sampled check lives:
- A sampled check, exact Gaussian information at Δ = 0.2, 0.1 and 0.05, is in `notes/repair_checks_2026-12-01/appendix/c_checks.py` §4.
- So the drafter's "exists only in tmp" is out of date.

§5.2's I_1 is "at its sampling". A frequency cutoff is not a sampling, so the cell does not meet that hypothesis literally. The cell's conclusion, an infinite bound, does not need A positive definite: ker J contains the fibre either way. If the paper wants I_1 at a stated sampling, it can now cite `c_checks.py` §4 from `notes/`. That would be a further edit, not part of R4.

### R5, R6, R6b, R7: Example A

**R5.**
- `vAB.py` A1: under (a, b, z) ↦ (λa, b/λ, λz), F is unchanged and G′ = λG.
- So (x, λz) solves the rescaled system pathwise, noise on x included.
- So the law of the x-path from a stationary start is unchanged at every γ.
- So the leak score along the rescaling is zero, and C⊤n = 0 there (Limits, singular L_⊥ bullet). R5 is true.

**R6.** ab > 0:
- ⟦HAND⟧ Deterministic: with y = x², V = (γa/2b)(y − y* ln y) + ½(z − z*)² has V̇ = −γ(z − z*)² (`vAB.py` A4, symbolic). It is a Lyapunov function for ε₀ > 0, ab > 0, γ > 0.
- Noisy, `vC3.py`: one Euler–Maruyama run of 200 paths, ε₀ = 1, γ = 10, σ = 0.45, step 1e-3, to t = 50.
- At ab = −1, 200/200 paths exceed |x| = 10³. At ab = 1, 0/200 do.
- The existence of a stationary law with noise at ab > 0 is ⟦HAND, unverified⟧.
- γ > 0 is implied by 0 < ε in eq:slowfast. Stating it is redundant, not wrong.

**R6b.**
- The 2×2 minors of Dρ are a and b (`vAB.py` A2).
- So the clause is true but empty once ab > 0. Removing it is fine.

**R7.**
- The defect as drafted: "a and b are not, in a stationary record at any ε" replaces "γ, a and b are not".
- The new wording confines a and b to stationary records. At ε = 0 every statistic factors through ρ, so a and b are unidentified in any record.
- R7-fix keeps that and adds the stationary claim at every ε, which R5 supports.
- "γ is not at ε = 0" follows the paper's own convention: γ is free on each fibre and ε = 0 is the limit γ → ∞.
- At ε > 0, γ has nonzero leak information (7.5% share). The contrast with a and b holds locally. Global identification of γ at ε > 0 was not checked.

A conflict outside the repairs (not a repair):
- §2.1 says "The parameters are everything the model is given, the starting state included."
- If z(0) is a parameter, the rescaling also sends z(0) to λz(0). Then a and b are unidentified in a deterministic record too.
- That contradicts A's first bullet, "O(1) information about γ, as about every parameter", as far as a and b go.
- A's θ = (ε₀, a, b, γ) omits the start. The text should say which reading holds. Flagged for the user; no pair proposed.

### R9, R10: Example B

**R9.**
- The z-integral is √(2π/(β_th k)), independent of m and c, when β_th k > 0 (`vAB.py` B2).
- The m-integral needs b > 0, or b = 0 with a > 0. So "b > 0 and k > 0" is no stronger than needed on an open set.
- "Known β_th": ρ = (a, b) presumes it.
- Against the body: §2.1 calls the record "the time series". A sequence of independent equilibrium draws is such a series. The B grid cells ("record length" = number of draws, "every statistic of m") still read correctly.
- No conflict. The drafter found that a Langevin path of m would see (c, k). That makes the restriction necessary for "exact" (one run per setting; not rechecked here).

**R10.**
- The stacked 3×3 minor on (a₀, T_c, b) is a₀(T₁ − T₂).
- The rank is 3 there. With one temperature it is 2 (`vAB.py` B1).
- Globally, a₀ = (a₁ − a₂)/(T₁ − T₂), and T_c = T₁ − a₁/a₀ needs a₀ ≠ 0.
- "Two temperatures" implies T₁ ≠ T₂. True and minimal.

### R11, R11b, R12, R13: S and the checks table

**R11 and R11b.** In `vS.py`:
- The record is reproduced at θ̂ to 3e-16.
- ‖θ̂ − θ₀‖ = 0.049862.
- The stacked forward error over states 1–20 is 0.277629. The error at t = 2 alone is 0.104854.
- κ = 1/σ_min(J) at θ₀ is 0.1867, and κ times the misfit is 0.051823.
- With J at θ̂, κ is 0.1729 and the right side is 0.0480 < 0.0499. So the stated pair holds only with J at θ₀, the θ of Lemma 1. That is consistent with the Lemma, which is first order at θ.
- κ times the misfit does not change under a uniform rescaling of the record norm, so RMS gives the same 0.0518.
- R11 names what the body requires ("chosen and stated").

**R12.** The body §2.2 already says the polygon is checked numerically, not derived. R12 aligns the appendix with it.

**R13.** The proof of Proposition 2 uses χ (`paper/core.tex` lines 385–387). The rename removes a clash with A's γ.

## Conflicts

- No repair conflicts with another. Each old string occurs once, before and after the earlier pairs are applied, and no two overlap.
- No repair conflicts with a Proposition. R2 limits where Proposition 2 is applied. R3-fix keeps the local form's constant-rank hypothesis true off R2's set.
- R7 alone weakens a true ε = 0 statement (R7-fix).
- The §2.1 start-in-θ tension above is not caused by any repair.

## Build

`core_fixed.tex` was built with xelatex, then biber, then xelatex twice, each under a timeout.
- The build used `refs.bib` and `fig_leak.pdf` copied from `paper/`.
- It produced 0 errors and 0 undefined references.
- It wrote `core_fixed.pdf`.
