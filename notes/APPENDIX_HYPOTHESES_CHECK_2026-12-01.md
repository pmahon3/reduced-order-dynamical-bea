reviewed: false

# The appendix examples against the repaired hypotheses (2026-12-01)

Scope: every worked example in `paper/core.tex` Appendix A (S, A, B, C), each cell of the grid table (`tab:examples`) and each row
of the checks table (`tab:checks`). Each is checked against the hypotheses the body carries after the repairs of 2026-11-30 and
2026-12-01 (`doc/LOG.md`). The paper is not edited. Scripts are in `/Users/pmahon/.claude/jobs/898b1db8/tmp/appendix_check/`:
`a_checks.py`, `b_checks.py`, `c_checks.py`, `c_markov.py`, and copies of the `notes/check_*.py` scripts that were rerun. Every
script was run once, under a 120 s alarm (300 s for `b_checks.py`). Hand steps are marked ⟦HAND⟧. They were done by an LLM and
have not been checked by anyone else.

Grades: **MEETS**; **MEETS WITH A STATED EXCEPTION** (there is a set where the hypothesis fails that the text should name;
"unstated" means the text does not name it yet); **FAILS** (with the counterexample or the computed value); **UNCHECKABLE HERE**
(with the reason).

## Example S (Euler's scheme)

| Result used | Hypothesis | Grade | Evidence |
|---|---|---|---|
| §2.2 residual, eq:structured, eq:residualshift | F_θ Lipschitz; x̂ differentiable | MEETS | F_θ = A_θ x is linear. x̂ = e^{tA_θ̂}x(0) is smooth. Rerun: the residual equals (A_θ̂ − A_θ0)x̂ at 21 times to 3.6e-11 (paper: 4e-11). |
| §2.2 eq:carried, oscillator | x̂ C¹; x̂(0) = x_θ(0); F_θ C¹ | MEETS | Smooth curve and linear F. Rerun: largest gap 2.1e-16 over the steps. |
| §2.2 eq:sensitivity, "size 0.100 against 0.105" | F_θ and start C¹ in θ | MEETS | Rerun: 0.0997 and 0.1049 at t = 2. |
| §2.2 eq:carried, logistic ("holds for it all the same") | x̂ C¹; a polygon is only checked numerically | MEETS WITH A STATED EXCEPTION (unstated in the appendix) | The body says a polygon is checked, not derived. The appendix sentence claims the formula holds without saying for which curve. Rerun on the polygon: gap 3.5e-16 (paper: 4e-16). For a C¹ curve through the record it holds by the theorem, since the logistic F is C¹. Repair R12. |
| §2.2 unstructured residual ("No change of θ makes the added term") | none beyond the above | MEETS | ⟦HAND⟧ x(1−x)(1−2x) is not a constant multiple of x(1−x). Rerun: θ' = 0.98692, misfits 5.36e-3, 3.30e-3 (62%) and 1.98e-4. |
| Lemma 1, eq:settled ("0.0499 and 0.0518") | norms from inner products, chosen and stated | MEETS WITH A STATED EXCEPTION (unstated: the norm) | The script stacks the 20 recorded states into one vector and uses Euclidean norms on it and on θ. Both are inner-product norms, but the paper names neither. Rerun: \|θ̂−θ0\| = 0.049862, κ = 0.1867, κ times the misfit 0.2776 gives 0.051823, ratio 0.962. Repairs R11 and R11b. |
| Lemma 1 last clause and §2.4 ("κ_g infinite" for g = θ1, frequency statistic) | J of constant rank near the point | MEETS | J = (0, 1) everywhere. Rerun: the derivative in the growth rate is −5.6e-11 and in the frequency 1.000000. |

## Example A (slow–fast pitchfork)

| Result used | Hypothesis | Grade | Evidence |
|---|---|---|---|
| Standing assumptions (§3): Θ open, ρ smooth | Θ open; a law of the record exists | MEETS WITH A STATED EXCEPTION (unstated) | ρ = (ε0, ab) is smooth. The text never says γ > 0. The grid's long-run distribution of x needs a stationary law. ⟦HAND⟧ With noise σ on x that law exists iff ab > 0, or ab = 0 with ε0 < 0. For ab < 0 the quartic term repels and paths escape. Repair R6 (ab > 0, γ > 0). |
| §3.2, grid cell "Reduced observables" | eq:flowobs holds; a long-run law exists | MEETS WITH A STATED EXCEPTION (unstated, same set) | Fixed points do not move under eq:correction, so they are reduced observables exactly. The long-run law is reduced up to O(1/γ), on ab > 0. Repair R6. |
| Prop 1, grid cell "Lines and fibres" | θ not isolated in its fibre; √p_c differentiable in L² at ρ(θ) | MEETS | Where (a,b) ≠ 0 the fibre has dimension 2 (γ, and the rescaling of a and b). ⟦HAND⟧ The stationary law is an exponential family in (ε0, ab) with statistics (x², x⁴), so the Fisher clause holds. Dρ·(0,a,−b,0) = 0 and (a+ta)(b−tb) = ab(1−t²): both as stated. |
| Prop 2 global, grid cell "identified algebra" | Λ injective | MEETS (on ab > 0) | ⟦HAND⟧ The stationary law ∝ exp((2/σ²)(ε0x²/2 − c x⁴/4)) with σ known is an exponential family with affinely independent statistics, so it is injective in c = (ε0, ab). sgn ε0 is not differentiable, so it falls under the global form only, which suffices. |
| Prop 2 local; "away from ab = 0 where the fibre fails to be a manifold" | constant rank of Dρ, and of [Dρ;Dg] | MEETS WITH A STATED EXCEPTION (stated, wider than needed) | Computed: the 2×2 minors of Dρ are a and b. The rank is 2 except at a = b = 0, where it is 1. At a point with exactly one of a and b zero the rank is 2. The fibre through it, the whole level set {a'b' = 0}, crosses itself at a' = b' = 0, so it is not a manifold as a set, but near θ it is one. The grid sentence is therefore true of the whole fibre. Proposition 2 needs only a ≠ 0 or b ≠ 0. x*² = ε0/ab needs ab ≠ 0 anyway. Under R6 the clause is empty. Optional repair R6b. |
| Prop 2 at ε = 0: "γ, a and b are not" | ε = 0 | MEETS WITH A STATED EXCEPTION (unstated) | Computed (`a_checks.py` §3): (a, b, z) ↦ (λa, b/λ, λz) leaves both equations unchanged. So for a stationary record the law of x is the same, and a and b are not identified at any ε. For a transient from a known z(0) ≠ 0 the start is rescaled too. A's θ omits the start, and then a deterministic record sees a through z(0)/a, as the text's first bullet allows (O(1) information about every parameter). γ is unidentified only at ε = 0. The ε > 0 information about γ is O(T) (grid cell §5.2, same table). Repair R7. |
| §3.6 one basin or two | Chernoff between Λ(c0) and Λ(c1) | MEETS | A function of ρ. No further hypothesis. |
| §3.7 / §5.1 grade, "Changing γ leaves the long-run distribution unchanged to leading order in 1/γ" | a bounded U on which the leak is uniformly O(ε) | UNCHECKABLE HERE | The O(1/γ) law of eq:leakynoise rests on Conjecture 1. U has to keep γ away from 0 and bounded. ε = 1/γ is itself a coordinate along e_γ (`notes/REPAIRS_VERIFY_2_2026-12-01.md` §5.1). The γ·TV ≈ 0.45 at γ = 10, 30 and 100 in `doc/LOG.md` was not rerun here (Monte Carlo). |
| §3.7 eq:kernelprediction second half, "changing a at fixed b does not" | v ∉ ker Dρ gives a nonzero derivative | MEETS WITH A STATED EXCEPTION (unstated: b = 0) | At b = 0, changing a leaves ab = 0, so v = e_a lies in ker Dρ. ⟦HAND⟧ Off b = 0, the ab-score −x⁴/(2σ²) + const has positive variance, so the derivative is nonzero. R6 excludes b = 0. |
| Prop 3, "A, two conditions" | each Λ_k injective near ρ_k(θ); constant rank of R and of [R;Dg] | MEETS | Computed: rank R = 3 at u = 1, b = 1. It is 2 at b = 0 and 2 at u = 0, matching the stated "(u ≠ 0, b ≠ 0)". For g = a and g = b, rank [R;Dg] = rank R = 3. b and a are functions of the two ρ_k off b = 0, so the rank is constant. For g = γ, rank [R;Dg] is 4 and ker R = span e_γ. Local injectivity of Λ_k is stated as a presumption in the text ("presumes the reduced observables recover both coefficients"). |
| Prop 4 / eq:blocks, "A, information about the fibre" | Dρ onto near θ; A positive definite; L_⊥ positive definite for (ii) | MEETS WITH A STATED EXCEPTION (unstated) | Dρ is onto where (a,b) ≠ 0. A is positive definite: the 3×3 drift information at γ = 10 has eigenvalues 3.7e-5, 0.54 and 10.7. **L_⊥ is not positive definite on the two-dimensional kernel**: the rescaling is an exact symmetry (row above), so L_⊥ vanishes along it. The text uses only the γ entry. This is an exception, not a FAILS, only because §5.2 says eq:efficient holds as a quadratic form on the range of L_⊥, and the singular-L_⊥ bullet of Limits covers it: C^⊤n = 0 for the rescaling, so every g ∈ 𝒜_ρ passes. L_⊥ is singular at every θ, not on a thin set. The appendix does not say so. The rescaling is exact for the stationary record, which is the bullet the text is in. Repair R5. |
| §5.2 I_1 = lim I_T/T finite at the record's sampling | I_1 finite at a stated sampling | UNCHECKABLE HERE | The γγ display is the continuous-record information about the drift alone (Kutoyants) for eq:leakynoise. It is finite: 4.96e-4 per unit time at γ = 10. The 7.5% is the drift's share only. No sampling is named, so I_1 itself cannot be evaluated. ⟦HAND, unverified⟧ (1) In eq:leakynoise the noise amplitude depends on γ and ab, so a continuous record of that equation would carry unbounded information. eq:leakynoise is valid only on times long against 1/γ. (2) In the full system eq:small, z is a functional of the x-path and the noise on x is σ, so a continuous record should carry finite information. (3) At an interval Δ ≫ 1/γ the noise part is of order 1/(γ⁴Δ), comparable to the drift part at γ = 10. The text already says "This counts the drift" and that the noise part depends on time resolution, so no repair is proposed. A does not record the whole state, so the general I_1 of §5.2 is the right one. |
| Numbers 7.5%; 40% against 6% at \|x\| < 0.7; 14% at γ = 80 | the same | MEETS | Rerun (`a_checks.py`): ratio 0.075; shares 0.40 (efficient) against 0.06 (diagonal); 0.142 at γ = 80. They are unchanged by the repairs. |
| Conjecture 1, eq:leakynoise | none (a conjecture) | UNCHECKABLE HERE | Monte Carlo checks not rerun. |

## Example B (Landau free energy)

| Result used | Hypothesis | Grade | Evidence |
|---|---|---|---|
| Standing assumptions; existence of the law | Θ open; e^{−βF} normalisable; β_th known | MEETS WITH A STATED EXCEPTION (unstated) | The z-integral is finite iff k > 0, and the m-integral needs b > 0 (or b = 0 with a > 0). Neither is stated, nor is it said that β_th is known. Repair R9. |
| eq:factor exact (ε = 0); grid cells §3.2 "every statistic of m", §3.7 "exactly unchanged", §5.2 "every … record length" | Ψ = Λ∘ρ for the record as the text uses it | MEETS WITH A STATED EXCEPTION (unstated: the record must be equal-time draws) | The text gives the record's law as the Boltzmann marginal, so equal-time draws are the stated reading. §2.1 defines a record as a time series, though, and the text does not exclude a path. For an equal-time draw the marginal is exact: computed difference 2.2e-16 between (c,k) = (0,1) and (1.5,4) at (a,b) = (1,1). Under overdamped Langevin dynamics on (m,z) with β = 1 and a = b = 1, one Euler–Maruyama run per setting (4000 paths, step 2e-3, lag 0.5): var m is 0.467, 0.469 and 0.465, but the lag-0.5 autocorrelation of m is 0.351, 0.513 and 0.622 for (c,k) = (0,1), (1.5,1), (1.5,4). A path of m under those dynamics, which the paper does not state, therefore sees (c,k). The difference is far outside sampling spread, but each setting is one run. This finding stays in the note and is not proposed for the paper. Repair R9 names the record. |
| Grid cell "Lines and fibres" (body remark after Prop 1) | none | MEETS | The fibre {(c,k)} is a coordinate plane, a half-plane once k > 0. A line in it stays in the fibre while it stays in Θ, and with a k-component it leaves Θ at k = 0. |
| Prop 1 | θ not isolated; √p_c differentiable | MEETS | The fibre is 2-dimensional (c, k > 0). The law is an exponential family in (a,b). |
| Prop 2 global and local, grid cell "identified algebra" | Λ injective; constant rank of Dρ and [Dρ;Dg] | MEETS | ⟦HAND⟧ An exponential family with statistics (m², m⁴) is injective. Dρ = [I 0] has rank 2 everywhere. m*² = −a/b and the susceptibility are smooth functions of (a,b). sgn a uses the global form. The strain E z = c E m² has a nonzero c-derivative because E m² > 0, so it is outside 𝒜_ρ at every point. |
| Prop 3, two temperatures | Λ_T injective near ρ_T(θ); constant rank of R and [R;Dg] | MEETS WITH A STATED EXCEPTION (unstated: a0 ≠ 0; θ re-coordinatised) | In θ = (a0, Tc, b, c, k) the computed 3×3 minor on (a0, Tc, b) is a0(T1 − T2). The rank is 3 generically and 2 at a0 = 0 or T1 = T2. With one temperature, rank 2 on (a0, Tc, b): one direction is lost. The text switches θ from (a,b,c,k) to (a0,Tc,b,c,k) without saying so. Repair R10. |
| §3.6 ordered or disordered | as for A | MEETS | — |
| Prop 4(i), grid cell §5.2 ("bound … infinite") | Dρ onto; A positive definite; I_1 finite | MEETS (given R9) | Dρ is onto. A = I_𝒞 per draw is the covariance of (m², m⁴), nonsingular. For independent draws I_1 is the information per draw, which is finite. |

## Example C (two-dimensional OU, x recorded)

Record used per row: the injectivity, fibre and push rows use the continuous-time law (the autocovariance, or eq:sxx). The information row uses either a truncated continuous Whittle integral or exact sampled information, as it says.

| Result used | Hypothesis | Grade | Evidence |
|---|---|---|---|
| Standing assumptions; "the stationary x-process" | Θ open; stationarity; constant rank | MEETS WITH A STATED EXCEPTION (unstated) | Stationarity needs α+δ > 0 and αδ−μμ' > 0, which are not stated. Computed: the gcd of the 4×4 minors of Dρ is 4σ_x. The rank is 4 except at σ_x = 0, where it is 3. The rank stays 4 at μ = 0. Repair R3. eq:sxx was re-derived ⟦HAND⟧ from (iω+M)^{-1}; it matches. |
| Prop 2 global: "the record determines exactly four combinations"; grid cell "identified algebra" | Λ injective | MEETS WITH A STATED EXCEPTION (unstated: the pole–zero cancellation set, codimension one, containing μ = 0; Λ is injective at the checked point) | Computed. At μ = 0, δ = 2 and δ = 3 (α = 1, μ' = 0.5, σ = 1) give the same x-autocovariance to 8 decimals, while ρ = (3,2,1,4) against (4,3,1,9). So g = α+δ, "a decay rate", is not identified there. With μ ≠ 0, (α,δ,μ,μ',σ_z) = (3,1,1,−1,√3) at σ_x = 1 has the same autocovariance as a one-pole OU with rate 2 and μ = 0. ⟦HAND⟧ Off the set where the numerator and denominator of eq:sxx share a root, S in lowest terms with a monic denominator fixes (s², p², σ_x², q). Stability fixes the signs. So Λ is injective there. The set is a union of fibres. Repair R2. |
| Prop 2 local; fibre a manifold | constant rank Dρ | MEETS (σ_x > 0) | Computed rank 4 at the checked point (1,2,1,0.5,1,1). The fibre has dimension 2. |
| Grid cell "Lines and fibres" | none | MEETS | ⟦HAND⟧ The line through θ along (0,0,μ,−μ',0,−σ_z) gives (1+t)(1−t)μμ' = μμ'(1−t²), so the line leaves the fibre and the scaling is a curve, as stated. |
| Prop 1 | θ not isolated; √p_c differentiable | MEETS | 2-dimensional fibre. ⟦HAND⟧ A stationary Gaussian law with a smooth autocovariance in c is differentiable in quadratic mean (unverified beyond the standard result). |
| §3.2 Markov reduction, "variance and leading decay rate" reduced | eq:flowobs, up to O(ε) | MEETS | Computed with μ' = 0.5δ and σ_z = δ (`c_markov.py`). The variance gap times δ is −1.36, −1.43, −1.46 and −1.48, and the slow-rate gap times δ is −0.249 to −0.250, at δ = 10 to 80. Both gaps are O(1/δ). |
| §3.6 one pole or two | none | MEETS | Whether there is one pole is a function of the law, so it is identified whether or not Λ is injective. Its null hypothesis "one pole" is exactly the cancellation set where Proposition 2 fails (row above). |
| §3.7 trade, response δ/(αδ−μμ'), diameter ≠ 0 | none beyond Prop 2 off the cancellation set | MEETS | `check_example_C.py` (copied, not altered) and `c_checks.py`: the trade pair has the same autocovariance and different responses. |
| Prop 3, push u on z: "With μ known the four spectral combinations give μ' and σ_z as well" | eq:rank: Dg ∈ rowspan R | **FAILS** | Computed at (1,2,1,0.5,1,1), u = 1. R (4 spectral rows and the mean shift −μu/p) has rank 5 and kernel (½, −½, 0, ½, 0, 1): the trade, which moves μ' and σ_z. g = μ is in the row span (rank [R;Dg] = 5). g = μ' and g = σ_z are not (rank 6). Explicit pair: μ = 1 in both, (α,δ,μ',σ_z) = (1,2,0.5,1) and (1.2,1.8,0.66,1.3266). They have the same autocovariance to 8 decimals and the same mean shift, 0.6667 per unit push. "Cuts the scaling direction entirely" and "the trade survives" both hold. R has full row rank 5, which is open, so the rank hypotheses hold near the point. Repair R1. |
| Prop 4(i) / §5.2, grid cell "Information about the fibre": "Whittle information of eq:sxx has rank four" | I_1 finite at the record's sampling; A positive definite | MEETS WITH A STATED EXCEPTION (sampling unstated) | For a continuous record the σ_x entry diverges. The Whittle σ_xσ_x entry is 31.0, 62.8 and 126.5 on \|ω\| ≤ 50, 100 and 200 (linear in the cutoff). The script's rank check uses \|ω\| ≤ 50. For x sampled at interval Δ, the exact Gaussian information of 400 samples per unit time has σ_xσ_x entry 9.27, 19.2 and 39.2 at Δ = 0.2, 0.1 and 0.05 (≈ 2/Δ), and rank 4 at each Δ. So I_1 is finite and A is positive definite only at a stated sampling. Repair R4. The sampled check is outside `notes/` (see R4). At a fixed sampling interval, aliasing with complex eigenvalues may break global injectivity. Not checked. |
| Prop 4(i), κ_g = ∞ for the response | D_ker g ≠ 0 | MEETS | The script's null-space component of Dg is nonzero. It holds at every sampling, because the null space is the fibre. |

## The checks table (tab:checks)

| Row | Hypothesis now carried | Grade | Evidence |
|---|---|---|---|
| Prop 2, global (Lean) | Λ injective | UNCHECKABLE HERE | Lean not recompiled in this check. The statement-audit card is owed (`notes/LEAN_CARDS_props1-3_2026-12-01.md`). |
| Prop 2, local (Lean) | as body | MEETS, with a notation mismatch | The row writes the slice map as γ, the proof now as χ, and γ is also Example A's rate. Repair R13. |
| Prop 3 (Lean) | each Λ_k injective near ρ_k(θ) | MEETS | The Lean hypothesis (every Λ_k injective) is stronger, and the row says so. |
| Prop 4 (script) | — | MEETS | Rerun: FIC map to 1e-14, singular case 400/400, limits as stated. |
| S, residual on the state | — | MEETS | Rerun, numbers above. |
| S, residual carried forward | — | MEETS | Rerun: 2.1e-16, 0.1049, 0.0997, 0 and 1, logistic 3.5e-16. |
| Residual with noise | eq:pathdistance "given X(0)", stationary | MEETS | Rerun: 0.521 against 0.5; 1.179 ± 0.088 against 1.125. The script's log-likelihood ratio has only the Girsanov increments and no starting-law term, and it starts from the stationary law of θ*. That matches "given X(0)". |
| Reach in the first limit | — | MEETS | Rerun: 3.5e-15 for the L_⊥ form, 0.76 for the L form. |
| eq:leakrate as κ_g = c_g/ε | — | MEETS (script); Lean UNCHECKABLE HERE | `check_condition_number.py` rerun. |
| eq:leakynoise | rests on Conjecture 1 | UNCHECKABLE HERE | Monte Carlo not rerun. |
| Conjecture 1 | — | UNCHECKABLE HERE | Not rerun. |
| A, information about the fibre | — | MEETS; the C rank check needs a sampling | 7.5% and 14% reproduced. The rank check for C is on \|ω\| ≤ 50, where the σ_x entry depends on the cutoff (see C). Repair R4. |
| B, the exact reduction (Lean) | iid draws of m | UNCHECKABLE HERE (Lean not rerun) | It is consistent with the equal-time reading only (see B). |
| C, the four combinations | — | MEETS | The trade pair is equal to 8 decimals. |
| The factor T | — | MEETS | Rerun: information about the rate grows with T. About the hidden start it is flat at 4.513 from T = 40 on. |
| S, the oscillator | — | MEETS | Rerun: 0.2776 (paper 0.28), 0.0499 and 0.0518. The 0.28 is the stacked norm over 20 steps. The text's 0.105 is the error at t = 2 alone. Both are right, but the paper names neither norm (R11, R11b). |

**Numbers against the repaired body.** Every appendix number that was rerun reproduces: S 0.050, 0.33%, 0.100 and 0.105, 0.0499 and 0.0518, 62%, 0.28; noise 0.52 and 1.18; A 7.5%, 40%, 6% and 14%; reach 0.76. None was computed under the old "largest value" wording or the old Conclusion grid. The A grid cell for §3.7 was already updated today. Not rerun: γ·TV ≈ 0.45, the eq:leakynoise density, Conjecture 1 and the Lean receipts.

## Repairs (old → new)

Every old string occurs exactly once in `paper/core.tex` (Python `count == 1`), and no two overlap. Not applied.

**R1 (C, FAILS).**
- old: `With $\mu$ known the four spectral combinations give $\mu'$ and $\sigma_z$ as well. One interventional condition therefore cuts the scaling direction of the fibre entirely. The trade between $\alpha$ and $\delta$ survives it.`
- new: `With $\mu$ known the scaling is fixed. One interventional condition therefore cuts the scaling direction of the fibre entirely. The trade between $\alpha$ and $\delta$ survives it, and along it $\mu'$ and $\sigma_z$ still vary.`

**R2 (C, FAILS: Λ not injective on the cancellation set).**
- old: `and the fibre is two-dimensional.`
- new: `and the fibre is two-dimensional. Where the numerator and the denominator of \eqref{eq:sxx} share a root, as at $\mu=0$, the record has one pole and does not determine $\rho(\theta)$. Proposition~\ref{prop:target} applies off that set.`

**R3 (C, domain).**
- old: `with record $x$. The stationary`
- new: `with record $x$, $\alpha+\delta>0$, $\alpha\delta-\mu\mu'>0$ and $\sigma_x>0$. The stationary`

**R4 (C, sampling).** The new text matches what `notes/check_efficient_information.py` computes: a Whittle integral cut at |ω| ≤ 50. A sampled-record version, exact Gaussian information at Δ = 0.2, 0.1 and 0.05 with rank 4 at each, exists only in `/Users/pmahon/.claude/jobs/898b1db8/tmp/appendix_check/c_checks.py` §4. If the paper should say "sampled at a fixed interval", that check has to move to `notes/` first. The new text goes before the old so that "its null space" in the cell still refers to the information.
- old: `The Whittle information of \eqref{eq:sxx} has rank four at the checked point`
- new: `A continuous record fixes $\sigma_x$ exactly by its quadratic variation. The Whittle information of \eqref{eq:sxx} on $|\omega|\le50$ has rank four at the checked point`

**R4b.** Withdrawn: R4 now carries the cutoff.

**R5 (A, L_⊥ singular on the kernel).**
- old: `With $\varepsilon_0$ and $ab$ unknown and $\sigma$ known only $L_\perp$ counts.`
- new: `The rescaling $(a,b,z)\mapsto(\lambda a,b/\lambda,\lambda z)$ leaves the law of $x$ exactly unchanged, so $L_\perp$ vanishes along it and only $\gamma$ is left (Limits). With $\varepsilon_0$ and $ab$ unknown and $\sigma$ known only $L_\perp$ counts.`

**R6 (A, domain).**
- old: `with $\theta=(\varepsilon_0,a,b,\gamma)$. The fast`
- new: `with $\theta=(\varepsilon_0,a,b,\gamma)$, $ab>0$ and $\gamma>0$. The fast`

**R6b (A, optional; empty once R6 is in).**
- old: `so, away from $ab=0$ where the fibre fails to be a manifold, $\operatorname{sgn}\varepsilon_0$`
- new: `so $\operatorname{sgn}\varepsilon_0$`

**R7 (A, ε qualifier).**
- old: `$\gamma$, $a$ and $b$ are not.`
- new: `$a$ and $b$ are not, in a stationary record at any $\epsilon$; $\gamma$ is not at $\epsilon=0$.`

**R8.** Withdrawn: see the A §5.2 row (UNCHECKABLE HERE; the text already says it counts the drift).

**R9 (B, domain and record).**
- old: `stationary distribution $\propto e^{-\beta_{\mathrm{th}}F}$ at inverse temperature $\beta_{\mathrm{th}}$ and record $m$.`
- new: `stationary distribution $\propto e^{-\beta_{\mathrm{th}}F}$ at a known inverse temperature $\beta_{\mathrm{th}}$, with $b>0$ and $k>0$, and record $m$ drawn independently at equilibrium.`

**R10 (B, temperatures).**
- old: `Temperatures are conditions with $\rho_T(\theta)=(a_0(T-T_c),\,b)$. Two temperatures identify $a_0$ and $T_c$ and no single temperature does.`
- new: `Temperatures are conditions with $\theta=(a_0,T_c,b,c,k)$ and $\rho_T(\theta)=(a_0(T-T_c),\,b)$. Two temperatures identify $a_0$ and $T_c$ where $a_0\neq0$, and no single temperature does.`

**R11 (S, norms).**
- old: `Over twenty steps the two sides of \eqref{eq:settled} are $0.0499$ and $0.0518$ (Table~\ref{tab:checks}).`
- new: `With the twenty recorded states stacked into one vector and Euclidean norms, the two sides of \eqref{eq:settled} are $0.0499$ and $0.0518$ (Table~\ref{tab:checks}).`

**R11b (checks table, S).**
- old: `the forward error of the intended model $0.28$ over 20 steps`
- new: `the forward error of the intended model $0.28$ over 20 steps, stacked`

**R12 (S, logistic and eq:carried).**
- old: `Equation \eqref{eq:carried} holds for it all the same: it asks nothing of the form of the residual.`
- new: `Equation \eqref{eq:carried} holds for it all the same, for a continuously differentiable curve through the record and numerically for the polygon (Table~\ref{tab:checks}): it asks nothing of the form of the residual.`

**R13 (checks table, notation).**
- old: `$g\circ\gamma$ is constant on the piece iff $Dg\circ D\gamma=0$ on it; $Dg\circ D\gamma=0$ iff $Dg$ kills the range of $D\gamma$`
- new: `$g\circ\chi$ is constant on the piece iff $Dg\circ D\chi=0$ on it; $Dg\circ D\chi=0$ iff $Dg$ kills the range of $D\chi$`

## Hypotheses no example applies

- Hudde et al. Thm 1.1 (eq:carried path-wise with noise): no example uses it. The noise row of the checks table uses only the residual shift and eq:pathdistance.
- Θ_tol(y) inside one constant-rank neighbourhood (eq:forwardrho): no example states a tolerance, so no example applies the bound.
- An unbiased estimator for eq:leakrate: B and C ("bound … infinite") use Prop 4(i) (κ_g = ∞). The estimator hypothesis enters only through the variance reading. That reading is not made explicit and was not checked.
- The [Dρ;Dg] constant rank for the pointwise form of Prop 2 is checked above only for the smooth functionals named (A: x*², ab; B: m*², susceptibility).

## Counts

56 uses graded (S 7, A 14, B 8, C 11, checks table 16): MEETS 34; MEETS WITH A STATED EXCEPTION 14; FAILS 1; UNCHECKABLE HERE 7.
The "eq:leakrate" row is counted as MEETS for its script; its Lean part was not rerun. Active repairs: R1, R2, R3, R4, R5, R6, R6b (optional), R7, R9, R10, R11, R11b, R12, R13 (R4b and R8 withdrawn).
