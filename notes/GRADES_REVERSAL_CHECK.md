reviewed: false

# Reversal check: the grades of §5.1 (2026-12-03)

Hostile check of the claim in `notes/seams/SEAM_A_2026-12-03.md` (A1, A1′, A2.3, §8): the grade of eq:betav reads the
leak within a fibre (L), resolution needs its part normal to the reduced image (L_⊥), so a direction can be graded
*none* and never be resolved. Paper read: `paper/core.tex` §3.2 (eq:factor, eq:flowobs, eq:tube), §5.1, §5.2, Limits,
Conclusion. Hand mathematics below is ⟦HAND⟧. The shadows were checked by a grid run (1 run each, 4001² grid,
admitted points projected on θ₂; inline script, not saved): scalar case, shadow [−1, 1] at U = 0.02 and 0.001;
two-component case, half-width 0.2825 against √2U/ε = 0.2828 (U = 0.02) and 0.0705 against 0.0707 (U = 0.005); window
case below.

## Verdict: PARTLY CONFIRMED

Against the rubric: one sentence is false as worded (§5.2, line 538), which would be CONFIRMED. I grade PARTLY because
the sentence the claim targets (§5.1, line 520) is hedged for the claim's own example and is off only in its threshold.
- **Firm leg:** line 538, and its contradiction with the paper's own Limits item on a singular L_⊥.
- **Soft leg:** the §5.1 threshold in a partly tangential case. A hostile reader can call a constant factor outside
  what a rate sentence claims.

- The mathematical claim is right. The grade depends on the leak's variation within the fibre, L at first order, not on
  L_⊥.
- The §5.1 resolution sentence carries a hedge that covers the pure case (scalar example). It is not false for that
  case. It is wrong in its threshold for a leak that is partly tangential.
- One §5.2 sentence is false as worded: "Where the leak reaches $g$ the record resolves it once $\epsilon\sqrt{T}$ is
  large." The scalar example is a counterexample.
- Elsewhere the paper already handles the point: the Opening ("does not imitate a change of them"), the singular-L_⊥
  item of Limits (C^⊤n ≠ 0, "the leak imitates a change of c"), and the Conclusion table (it assumes L_⊥ positive
  definite). The repair is local.

## 1. eq:betav read literally ⟦HAND⟧

‖Δφ‖_v(θ) = sup_{θ+tv∈V} ‖φ(Ψ(θ+tv)) − φ(Ψ(θ))‖. For v along the fibre, eq:flowobs gives
φ∘Ψ = φ′∘ρ + e with ρ constant along the segment. So ‖Δφ‖_v = sup_t ‖e(θ+tv) − e(θ)‖. This is the leak's spread
along the segment, with no profiling over c. To first order it is ε|t|‖J_k v‖ = ε|t|(vᵀLv)^{1/2}, with L the block of
eq:blocksJ. L_⊥ does not appear. The display after eq:betav ("where the leak reaches v") also uses the within-fibre
sense: the leak varies along v.

**Example.** Θ = ℝ × [−1, 1], ρ = θ₁, φ′ = id, φ∘Ψ = F = θ₁ + εθ₂; ε = 0.1, U = 0.02, θ = (0, 0.3), v = (0, 1), V
containing the fibre segment.
- ‖Δφ‖_v = sup_{t∈[−1.3, 0.7]} ε|t| = 0.13 > U. Graded *none*. In a smaller V of radius r along v: εr. The grade is
  *approximate* if εr ≤ U and *none* otherwise. As U → 0 it is *none* for every r > 0.
- Blocks: J = (1, ε), so A = 1, C = 1, L = 1, L_⊥ = 0. The leak reaches v (L = 1), and the display in §5.1 places v in
  the "leak reaches v" row.
- The admitted set is the strip |θ₁ + εθ₂ − y| ≤ U. For every θ₂ ∈ [−1, 1] the coefficient θ₁ = y − εθ₂ fits exactly.
  So the θ₂-shadow is all of [−1, 1] for every U. g = θ₂ is never resolved, at any T.
- Reason: F = θ₁ + εθ₂ factors exactly through ρ̃ = θ₁ + εθ₂. The leak is a change of the coefficient.

**Mixed case** (the threshold). F = (θ₁, θ₁ + εθ₂) in ℝ², Euclidean, y = F(θ). A = 2, C = 1, L = 1, L_⊥ = ½. Along v
with V of radius r: ‖Δφ‖_v = εr. The θ₂-shadow of the admitted set has half-width √2U/ε (SEAM_A §1, checked by hand).
For εr/√2 ≤ U < εr the direction is graded *none*, each fibre is cut, yet the admitted set still covers V along θ₂.
Resolution begins only at U < εr/√2, the L_⊥ threshold. Grid run: ε = 0.1, r = 0.2, θ₂ = 0.3, U = 0.016. The grade is
*none* (εr = 0.02 > U). The θ₂-shadow is [0.074, 0.526], which covers V = [0.1, 0.5]. In general the factor is (vᵀLv / vᵀL_⊥v)^{1/2} at first
order.

## 2. Sentences that tie the grade to resolution

§5.1 (line 520):
> A record long enough to bring $\unc$ below $\|\Delta\varphi\|_v$ resolves a functional in the approximate grade at
> the rate the leak sets unless the leak only shifts the reduced coefficients (\S\ref{sub:ex5}).

- The pure case (scalar example) is excluded by "unless the leak only shifts the reduced coefficients". §5.2 line 533
  gives that phrase its meaning: L_⊥ is singular there. So for the claim's own example this sentence is **not** false.
- The mixed case is not excluded ("only" fails), and the threshold "bring $\unc$ below $\|\Delta\varphi\|_v$" is
  then wrong by the factor above. "At the rate the leak sets" survives if the rate is read as eq:leakrate, which uses
  L_⊥. The sentence also never says the grade itself reads L. A reader takes *none* to mean resolved.

§5.2 (line 538):
> Where the leak reaches $g$ the record resolves it once $\epsilon\sqrt{T}$ is large. Where it does not, the record
> resolves nothing at this order.

- Line 533 separates "does not reach" from "only shifts the reduced coefficients". This dichotomy drops the second.
  In the scalar example the leak reaches θ₂, ε√T grows without bound, and θ₂ is never resolved. **False as worded.**
- It is not rescued by the positive-definite hypothesis of eq:efficient. Under that hypothesis every kernel direction
  is reached, and "where it does not" would be vacuous. The paragraph is meant for singular L_⊥ too ("the inverse is
  taken on its range"). Off the range, eq:efficient and eq:leakrate do not apply.
- The paper's own Limits item ("A singular $L_\perp$") settles it: cond_g < ∞ iff w·n = 0 for every n ∈ ker L_⊥.
  Scalar example, g = θ₂: D_𝒞g = 0, so w = D_ker g = 1. ker L_⊥ = ℝ, n = 1, w·n = 1 ≠ 0, so cond_g = ∞ at every ε > 0.
  Limits contradicts line 538.

Not in scope but noted: the display after eq:betav labels O(ε) "(approximate)" whatever U is. The definition makes it
*none* once U < O(ε). The next sentence ("The data uncertainty decides…") covers this loosely.

## 3. Hostile counter-arguments tried

- *"Only shifts" already means L_⊥ singular, so §5.1 is fine.* It holds for the pure case only. The threshold in the
  mixed case remains.
- *eq:betav is a grade of the forward error, not of resolution, so nothing is claimed.* §5.1 line 520 and §5.2
  line 538 do claim resolution. The second has no hedge.
- *Limits already treats singular L_⊥.* It does, for cond_g. That treatment contradicts line 538 rather than rescuing
  it.

## 4. Minimal repair (exact old → new; each old string occurs once in `paper/core.tex`, checked by grep)

**R1, §5.1.**

Old:
```
A record long enough to bring $\unc$ below $\|\Delta\varphi\|_v$ resolves a functional in the approximate grade at the rate the leak sets unless the leak only shifts the reduced coefficients (\S\ref{sub:ex5}).
```
New (recommended, minimal):
```
The grade reads the leak within one fibre, $L$ of \eqref{eq:blocksJ} to first order; a record resolves only its part that a change of the reduced coefficients cannot imitate, $L_\perp$ of \eqref{eq:split}. A record long enough to bring $\unc$ below that part along $v$ resolves a functional in the approximate grade at the rate the leak sets (\S\ref{sub:ex5}). Where the leak only shifts the reduced coefficients no record resolves it, even with $\|\Delta\varphi\|_v>\unc$.
```
Optional, after it: "With $\rho=\theta_1$ and $\varphi\circ\Psi=\theta_1+\epsilon\theta_2$, $\theta_2$ is never
resolved." (L and L_⊥ both come from the blocks of eq:blocksJ, the ones for a statistic φ, not from eq:blocks.)

**R2, §5.2.**

Old:
```
Where the leak reaches $g$ the record resolves it once $\epsilon\sqrt{T}$ is large. Where it does not, the record resolves nothing at this order.
```
New:
```
Where $D_{\ker}g$ lies in the range of $L_\perp$ the record resolves $g$ once $\epsilon\sqrt{T}$ is large. Where it does not, because the leak does not reach $g$ or only shifts the reduced coefficients along it, the record resolves nothing at this order.
```
To leading order in ε this condition is the Limits condition w·n = 0 on ker L_⊥, since w → D_ker g as ε → 0.

## 5. Bearing on the question

A local view (one fibre) can be cut by the data and still add up to no answer. The cut can be undone by moving to
another fibre. The grade sees the local cut. Resolution needs the cut to survive the move. That gap is the claim, and
it stands.
