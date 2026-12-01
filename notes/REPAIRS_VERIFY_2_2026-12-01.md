reviewed: false

# Hostile check of three edits to paper/core.tex (2026-12-01)

The edits are in `git diff paper/core.tex`: (1) the cut chain in §3.7 (sub:ex7); (2) the new setting before Proposition 4 in §5.2; (3) local grades in §5.1 (sub:grades). Other repairs in the diff were not checked. No .tex file was edited.

**Scripts.** Mine, in `~/.claude/jobs/898b1db8/tmp/verify3/`. Each was run under `perl -e 'alarm shift; exec @ARGV' 120`.
- `ou_partial.py`: the 2-D OU process with only x recorded.
- `ou_extra.py`: T = 1, 2; the parameter σ_x; extrapolation in 1/T.
- `grade_local.py`: the counterexample N(c+εk, 1).
- `exA_density_gamma.py`: a side finding (last section).

My own hand arguments are marked ⟦HAND⟧. Nobody else has checked them.

**Grades.** Edit 1 ACCEPT. Edit 2 ACCEPT WITH FIX. Edit 3 ACCEPT WITH FIX.

Each fix's old string was confirmed to occur exactly once with Python `text.count(old) == 1`.

---

## Edit 1: §3.7, the cut chain. ACCEPT

**The left side was always 0.** ⟦HAND⟧ The cut chain needed θ ∈ Θ_tol(y) and ε = 0 for its first step. Then the whole fibre lies in Θ_tol(y) (Prop. 1, last clause). The second step needs Θ_tol(y) inside one neighbourhood N of the kind the constant rank theorem gives, with Dg vanishing on ker J there. Ψ is constant on the fibre, so the fibre lies in one level set of the binding function inside N. That level set is connected (the image of a cube slice), and g is constant on it. So diam g(fibre) = 0. Where these hypotheses fail, for example when the fibre is unbounded, the chain did not apply at all. So the chain was either vacuous or inapplicable, and cutting it loses nothing.

**Nothing else refers to it.** I grepped for `diam`, `sub:ex7`, `sec:content` and `last clause`. The chain had no label. The remaining uses are:
- eq:diam itself;
- the joint-fibre inequality in §4, which uses only eq:diam;
- the Conclusion: "How much such a claim varies over a fibre is its diameter there (§3.7)". The definition is still there, so this pointer still lands.
- the appendix grid row for §3.7. Its column C says the response has nonzero diameter over the fibre. That response is outside A_ρ, so it never fell under the chain.

Prop. 1's last clause (the whole fibre lies in Θ_tol(y)) is no longer cited by name. Limits still uses it in substance ("Θ_tol(y) runs the length of the fibre"). This is not a defect.

**Reading.** The paragraph now reads: definition of diam, then "zero over every fibre exactly when g ∈ A_ρ", then the identification region, then the allowance m. It flows, with no dangling "for θ ∈ Θ_tol(y)".

**Later text.** The Opening, Limits, the Conclusion and the fig:leak caption do not use the chain. Limits ties Θ_tol(y) to the fibre through L_⊥, not through diam. No condition or claim that later text needs was removed.

---

## Edit 2: §5.2, I_1 = lim I_T/T. ACCEPT WITH FIX

**Small example: the edit fixes a real defect.** The old text said "J^⊤J = I_1 = I_T/T". For a partly observed process this is false at every finite T.

The model is the 2-D OU process with drift −A, A = [[α, μ],[μ', δ]], (α, δ, μ, μ') = (1, 2, 0.5, 0.8) and σ_x = σ_z = 1. Only x is recorded. The parameter is α.
- **Exact information.** x is sampled at step dt on [0, T], which gives a Gaussian vector. Its information is I = ½ tr(Σ⁻¹Σ_α Σ⁻¹Σ_α). Σ comes from the Lyapunov equation and the matrix exponential.
- **The limit.** The continuous-time Whittle integral (1/4π)∫(∂_α log S_xx)² dω. S_xx comes from the transfer function (iω + A)⁻¹, independently of the paper. It agrees with eq:sxx to rounding at ω = 0, 0.3, 1, 3 and 10.
- **Whole state recorded.** eq:pathdistance gives I_1 = P_xx/σ_x² = 0.60938.

| dt | T=1 | T=5 | T=10 | T=20 | T=40 | T=80 | T=160 | fitted a in a + b/T |
|---|---|---|---|---|---|---|---|---|
| 0.1 | | 0.7395 | 0.6608 | 0.6214 | 0.6017 | 0.5919 | 0.5869 | 0.58201 |
| 0.05 | 1.3695 | 0.7405 | 0.6618 | 0.6224 | 0.6027 | 0.5928 | 0.5879 | 0.58300 |
| 0.025 | | 0.7408 | 0.6620 | 0.6226 | 0.6029 | 0.5931 | | 0.58324 |

The continuous-record limit (Whittle) is **0.58333**.

What the table shows:
- I_T/T falls with T as I_1 + b/T, with b ≈ 0.79 at all three steps.
- The limit exists. As dt → 0 it tends to the Whittle value: 0.58201, then 0.58300, then 0.58324, against 0.58333.
- The limit differs from the full-state closed form: 0.583 against 0.609, which is 4.3% lower. Recording less loses information, as it should.
- At short T, I_T/T exceeds even the full-state value: 1.37 at T = 1. This is the O(1) information in the stationary law of the start, which "given X(0)" removes from eq:pathdistance.

**Checks asked for.**
- **J^⊤J = I_1.** This now holds by definition, since ‖JΔθ‖² := Δθ^⊤I_1Δθ.
- **tol = T^{-1/2}.** The efficient estimator has covariance (T I_1)⁻¹ to leading order in T. The one-standard-deviation ellipsoid is Δθ^⊤ I_1 Δθ ≤ 1/T, so in the J-norm its radius is T^{-1/2}. For any linear functional u, the half-width of this ellipsoid in u equals the standard deviation of uᵀθ̂. ⟦HAND⟧
- **κ_g² = Dg I_1⁻¹ Dg^⊤.** This follows by Cauchy–Schwarz, as in the proof of Prop. 4, and needs I_1 invertible. With ε > 0 and I_C, L_⊥ positive definite, the Schur complement makes I_1 invertible.
- **c_g²/(ε²T) = (κ_g·tol)².** We have (κ_g tol)² = [D_C g I_C⁻¹ D_C g^⊤ + ε⁻² w L_⊥⁻¹ w^⊤]/T, with w = D_ker g + O(ε). With D_ker g ≠ 0 the leading term in ε is ε⁻² c_g²/T, so "to leading order in ε" is right. In fact (κ_g tol)² is exactly the Cramér–Rao bound Dg (T I_1)⁻¹ Dg^⊤ at leading order in T. Only the step to c_g uses ε.
- **Prop. 4(ii), last sentence.** It reads "which is c_g of eq:leakrate when J^⊤J = I_1". When J^⊤J = I_1, A = I_C, and C and L are the blocks of I_1. So L_⊥ = L − C A⁻¹ C^⊤ = L − C I_C⁻¹ C^⊤, which is the L_⊥ of eq:leakrate. The ε → 0 limit with the blocks held fixed gives (D_ker g L_⊥⁻¹ D_ker g^⊤)^{1/2} = c_g. **Correct**, provided the bracket of eq:blocks is the bracket of I_1. See defect (a).
- **Two senses of I_1?** No incompatibility. For a full-state record of drift parameters, stationary and given X(0), Girsanov gives I_T = T·I_1(eq:pathdistance) exactly for every T. So the limit is the same matrix. §5.2 says so ("eq:pathdistance gives I_1 in closed form"). Line 210 uses the closed form only within its own hypotheses. The symbol is defined twice, but the two definitions agree wherever both apply.
- **"Given X(0)" at the end of the new sentence.** It is idle. The limit does not depend on conditioning on the start: in the table the start's O(1) information vanishes as 1/T. It is not wrong, because it attaches to the closed form at finite T. Not a blocker.

**Defects.**

(a) **The setting is no longer tied to eq:blocks.** eq:blocks writes I_T = T·(bracket) "to leading order", and the text after it states that the O(1) information about a start is dropped. The display after Prop. 4 ("whole record, units above: A = I_C, C, L of eq:blocks"), the identity c_g²/(ε²T) = (κ_g tol)², and Prop. 4(ii)'s last sentence all need that bracket to be I_1. At T = 1 the exact I_T is 1.37 against I_1 = 0.583, so the bracket is not the information of one unit of record. It is the large-T rate. The new sentence should say so.

(b) **The limit can be infinite.** The new general definition dropped "drift parameters". Example C's θ contains σ_x and σ_z.
- For σ_x, I_T/T at T = 20 is 9.88, 19.87, 39.86 and 79.86 at dt = 0.2, 0.1, 0.05 and 0.025. dt·I_T/T is 1.98 to 2.00, so the information grows like 2/dt (quadratic variation).
- For a continuous record the Whittle integrand tends to (2/σ_x)² = 4: it is 3.98, 4.00 and 4.00 at ω = 10, 100 and 1000. So the integral diverges.

For a noise parameter of a continuous record, I_1 is infinite. Prop. 4 needs A finite and positive definite. The limit also depends on the sampling step (0.582 at dt = 0.1 against 0.583 continuous), so "what is recorded" includes the sampling.

**Fix (old string occurs once):**
- old: `Let $I_1=\lim_{T\to\infty}I_T/T$ be the information per unit length of what is recorded, let`
- new: `Let $I_1=\lim_{T\to\infty}I_T/T$ be the information per unit length of what is recorded, at its sampling, where the limit is finite. To leading order in $\epsilon$ it is the bracket of \eqref{eq:blocks}. Let`

The text that follows (` $\|J\Delta\theta\|^{2}=\Delta\theta^{\top}I_1\,\Delta\theta$, and let the tolerance be one standard deviation.`) is unchanged and still reads correctly.

The step "it is the bracket of eq:blocks" is ⟦HAND⟧. It holds because eq:blocks drops the O(1) start terms, so its T-linear part is lim I_T/T.

Optional: drop ", given $X(0)$" at the end of the same sentence, since the limit does not depend on it.

---

## Edit 3: §5.1, local grades. ACCEPT WITH FIX

**The counterexample.** Take Ψ(θ) = N(c + εk, 1), ρ(θ) = c, Λ(c) = N(c, 1), φ the mean and v = e_k. Then θ + tv stays in the fibre for every t.

The old sup over all t is ε|t|, which is unbounded. At ε = 0.1 and t = 10², 10⁴, 10⁶ it is 10, 10³, 10⁵. So the grade was "none" for every ε > 0.

Take U to be the ball of radius r about θ = (0.3, 0.7). The new sup is ε r exactly:

| ε | r = 0.5 | r = 1 | r = 2 |
|---|---|---|---|
| 0.1 | 0.05 | 0.10 | 0.20 |
| 0.01 | 0.005 | 0.010 | 0.020 |
| 0.001 | 0.0005 | 0.0010 | 0.0020 |

The leak on the line within U is at most ε(|k₀| + r). The grade is O(ε), and the edit cures the counterexample.

**The cases display.**
- **At ε = 0.** Ψ = Λ∘ρ and ρ is constant on the fibre, so the forward error is 0 for every statistic φ. True.
- **At ε > 0 where the leak reaches v.** ⟦HAND⟧ Write e(θ) = φ(Ψ(θ)) − φ'(ρ(θ)), which is the O(ε) term of eq:flowobs. For θ + tv in U and in the fibre, ρ(θ + tv) = ρ(θ). So |Δφ| = |e(θ + tv) − e(θ)| ≤ 2 sup_U |e| = O(ε). True, but this needs the O(ε) **of eq:flowobs for φ** to be uniform on U. The edit names only "the leak", which is the O(ε) of eq:factor on distributions. That implies the bound only for φ Lipschitz in the matching metric on distributions. Defect (a).
- **"Where the leak does not reach v".** This is 0 if "does not reach" means Ψ is constant along v in U. The phrase is used informally elsewhere too (§5.2). Acceptable.

**Defect (b): the grade now depends on U.** The table shows the grade is ε·r, linear in the radius of U. At a fixed tol, a kernel direction is "approximate" for small U and "none" for large U. A non-kernel direction can also fall below tol in a small enough U. The display's O(ε) hides a constant that depends on U. The sentence "A record long enough to bring tol below ‖Δφ‖_v resolves a functional in the approximate grade…" is still meaningful once U is fixed. But a reader comparing grades needs to know U was fixed. One sentence fixes it.

**Example A.** Here ε = 1/γ is itself a coordinate, along e_γ. "O(ε) uniformly on U" parses when U is bounded and stays at γ comparable to γ₀ (for example |γ − γ₀| ≤ γ₀/2). Then ε stays within a factor 2 of its value at θ. ε = 0 is not a point of Θ there, only the limit. This is not a defect of the edit, but a referee may ask.

**Later text: does any of it speak of grades globally?**
- The paragraph after the display ("The tolerance decides…", "the algebra a record identifies grows with the record") is consistent with local grades.
- §5.2 does not use the grades.
- Limits, "Θ_tol(y) runs the length of the fibre", concerns the compatible set, not the grades.
- Limits, "The approximate grade rests on an expansion…", has no conflict.
- The Notes, "strong and weak invariance (jirsa2020)", have no conflict.
- The Conclusion and the fig:leak caption do not mention grades.
- The fig:reduction tikz label "Δθ along the fibre: κ = ∞" and line 321 "The statement concerns the whole fibre" are both at ε = 0 (Prop. 1), so there is no conflict.
- The appendix has no grades row.

No later text conflicts.

**Fix (old string occurs once):**
- old: `Fix a bounded neighbourhood $U$ of $\theta$ on which the leak is $O(\epsilon)$ uniformly.`
- new: `Fix a bounded neighbourhood $U$ of $\theta$ on which the leak and the $O(\epsilon)$ of \eqref{eq:flowobs} for $\varphi$ are uniform. The grade depends on $U$ as well as on $\tol$.`

---

## Side finding, outside the three edits (does not move a grade)

The appendix grid row for §3.7, column A, says: "Changing $\gamma$ leaves the long-run distribution of $x$ unchanged". With the leak, this holds only to leading order.

The stationary density of eq:leakynoise was computed in closed form (1-D Itô: π ∝ s⁻² exp∫2f/s²), with ε₀ = a = b = 1 and σ = 0.45. Its total variation distance from the γ = ∞ density is:

| γ | TV | γ·TV |
|---|---|---|
| 10 | 0.0434 | 0.434 |
| 30 | 0.0150 | 0.450 |
| 100 | 0.0046 | 0.458 |

So the change is O(1/γ), as eq:kernelprediction allows. But "unchanged" overstates it.

This rests on eq:leakynoise, which follows from the conjectured eq:leff (Conjecture 1). The checks table says its density matches a Monte Carlo of the full system to next order.

Suggested wording, if wanted (old string occurs once):
- old: `Changing $\gamma$ leaves the long-run distribution of $x$ unchanged;`
- new: `Changing $\gamma$ leaves the long-run distribution of $x$ unchanged to leading order in $1/\gamma$;`
