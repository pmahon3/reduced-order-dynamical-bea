reviewed: false

# Second read of `COLLAPSE_2026-12-07.md` and `HUB_2026-12-07.md` (2026-12-07)

Independent hostile check, by an agent that did not write either note. Appended as the work went; verdicts are not
revised in place, a later correction is added below the earlier line. My own hand mathematics is ⟦HAND⟧. Scripts are in
`~/.claude/jobs/898b1db8/tmp/secondread/` (session folder, not kept in the project); none of the scripts that test a
number of the notes imports the notes' code, except where it is said (to reproduce a table). Each was run once unless
stated, under a timeout, with `python3 -I`.

Verdicts: CONFIRMED (how) / GAP (what is missing, with the fix) / FALSE (counterexample). "Replace:" gives the exact
wording for anything that must change. The outcome that would refute the note was written in this file before
`s2_whittle.py`, `s2b_holonomy.py`, `s3_identity.py`, `s4_flat.py`, `s5_seamA.py` and `s6_area.py` were run. For
`s1_submersion.py` it is in the script's first lines only. `s7_regimes.py`, `s8_kappa_orders.py`, `s9_B0.py` and
`s6b_gridbias.py` were run with no criterion written beforehand; their results are reported as observations.

## Registered before the scripts were run

- `s2_whittle.py table` (the four points of §§3–4 and §7 (1), by a route from the stochastic differential equation:
  Lyapunov equation, matrix exponential, folded spectrum, Whittle integral; no λ_j, K_j, μ and no sampled-ARMA closed
  form). Refutes the note's table if any of a_κ, a_D, b, F, Ĩ_k, det S differs from the note's value by more than
  1e−3 relative. The same run gives M_kk beside Ĩ_k: if r′ = F² M_kk²/det S (the resolution the note's §4 asked for,
  ε²L) is ≥ 0.01 at some point, "below resolution" depends on which resolution is meant.
- `s2_whittle.py grid` (γ = 10 … 320 at interval 1). Refutes the "by hand" paragraph of §7 (1) if the log-slope of
  Ĩ_k in γ is not near −4, or that of F not near +1, over the longer grid; and shows whether det S is a constant.
- `s2b_holonomy.py`: the horizontal lift integrated round the one-standard-error ellipse at (γ = 10, interval 1) and
  T = T_res. Refutes "to first order the shift is |F| times the area" at that T if the integrated shift differs from
  |F| × area by more than 50 %.

## 1. `COLLAPSE` §1 and §2

**1a. Horizontal directions. CONFIRMED** ⟦HAND⟧ and Lean `horizontal_iff`. (0, κ′)·M(u, κ) = κ′ᵀ(εCu + ε²Lκ) = 0 for
all κ′ iff κ = −ε⁻¹L⁻¹Cu. Needs L invertible and ε ≠ 0.

**1b. Base form. CONFIRMED** ⟦HAND⟧ and Lean `base_form`: uᵀAu − 2uᵀCᵀL⁻¹Cu + uᵀCᵀL⁻¹Cu = uᵀ(A − CᵀL⁻¹C)u. "Free of ε"
is the bookkeeping M_ck = εC, M_kk = ε²L: S = M_cc − M_ck M_kk⁻¹ M_kc for any M.

**1c. Two splits. CONFIRMED** ⟦HAND⟧ (block inverse with the Schur complement S) and Lean `cond_sq_split`,
`cond_sq_split_base`, `two_splits_agree`. One wording point: "a claim in 𝒜_ρ (d_k = 0)". Membership gives d_k = 0;
d_k = 0 at a point does not give membership (the paper's own θ₁ + θ₂² at θ₂ = 0).
Replace: "For a claim with d_k = 0 at the point (every differentiable claim in 𝒜_ρ, where Dρ is onto) it gives …".

**1d. "In statistics' words". CONFIRMED** ⟦HAND⟧, one reader before this. A − CᵀL⁻¹C = M_cc − M_ck M_kk⁻¹M_kc and
ε²L⊥ = M_kk − M_kc M_cc⁻¹M_ck are the two efficient informations. Exact form of the last clause: for the lift
h_i = e_i − a_i e_k of e_i, the directional score ∂_{h_i}ℓ = ℓ_i − a_iℓ_k is the efficient score for c_i, and
E[ℓ_k ∂_{h_i}ℓ] = 0. Source for the names still unverified (the note says so).

**1e. "What is forced". FALSE in one clause.** "All of the above holds for any positive definite M and any
splitting" and "every surjective linear map … is a submersion onto the quotient form": CONFIRMED. But the note says the
reading "a Riemannian submersion" says something only if (B) and (F) both hold. A Riemannian submersion is (B)
alone. (F), integrability of the horizontal field, is not part of it and fails for standard ones (the Hopf map; the
Heisenberg group over the plane). Counterexample (`s1_submersion.py`, symbolic): M = (1, 0, 0; 0, 1 + x², −x; 0, −x, 1)
on base (x, y), fibre k. Then a = (0, −x), S = identity at every point, so (B) holds and M is a Riemannian submersion
onto the flat plane; F = −1, so (F) fails. The reverse also occurs: M = diag(e^k, 1, 1) has a = 0, F = 0 and
∂_k S ≠ 0. So (B) and (F) are independent, and neither is forced.
Replace the sentence "So the reading … says something only if two further things hold on a neighbourhood, and
neither is forced:" by: "Two further properties are conditions on a neighbourhood, independent of each other, and
neither is forced. (B) is what the reading 'a Riemannian submersion with fibre metric ε²L and base metric
A − CᵀL⁻¹C' needs. (F) is a separate property of a submersion (a flat connection), not part of that reading."
§3's "b < 10⁻⁶: … the submersion reading holds in this case" already uses (B) alone and stands.

**1f. (B), "At ε = 0 it is (it is I_𝒞∘ρ)". GAP.** At ε = 0 exactly the form on the quotient is A = I_𝒞∘ρ, constant on
fibres: CONFIRMED ⟦HAND⟧. But the base form of §1 is not defined at ε = 0 (Lean `base_form_needs_eps_ne_zero`), and
its limit as ε → 0 with the blocks fixed is A − CᵀL⁻¹C, not A. In the note's own system at interval 1 the base form
does not tend to the reduced block: ‖S − M_cc‖/‖M_cc‖ = 0.182, 0.168, 0.164 at γ = 10, 40, 320, and det S falls like
ε² (log-slope −2.03 at γ = 320) while S keeps one eigenvalue of order one (0.66, 0.73) (`s2_whittle.py`, table and
grid). So "the limit is basic" (§3, prior) is not the statement that S tends to I_𝒞∘ρ. What does hold there: S
converges as γ → ∞, so b, taken per unit log γ, falls like 1/γ (slopes −0.81 … −0.99).
Replace the parenthesis by: "At ε = 0 the form on the quotient is I_𝒞∘ρ, which is basic. For ε ≠ 0 the base form is
A − CᵀL⁻¹C; it does not tend to A as ε → 0 unless CᵀL⁻¹C → 0."

**1g. (F). CONFIRMED** ⟦HAND⟧. For M of class C¹ the horizontal field has rank dim c; a line field is integrable, so
one reduced coefficient always passes; for two or more it is Frobenius' condition, and integral leaves are graphs
over c, labelled by fibre coordinates λ with M(∂_{c_i}|_λ, ∂_λ) = 0, and conversely. Forced cases the note gives
elsewhere and could name here: a form that is a Hessian in the (c, k) chart (item 3).

**1h. §2, "κ_g = O(1) ⟺ d_k g = O(ε)". CONFIRMED** ⟦HAND⟧ from the second split, for a family of claims with the blocks
fixed and S, L positive definite: both terms are nonnegative, the second is ε⁻² d_k L⁻¹ d_kᵀ, and with d_k = O(ε)
h = d_c − ε⁻¹d_kL⁻¹C = O(1). For a continuous record (L = L_f/ε in the paper) the same argument gives d_k g = O(√ε).
"What is identified at tolerance m … is {g : κ_g U ≤ m}, which grows with the record": CONFIRMED as a definition; for
the diameter over the admitted set the paper's bound is 2κ_g U, so against a tolerance on the spread it is 2κ_g U ≤ m.

**1i. §2, "with a leak the length is of order ε times the displacement along the fibre in L". GAP.** True to first
order in the displacement: d(P_θ, P_φ(θ)) ≈ ε‖L^{1/2}δk‖ for a small fibre displacement δk ⟦HAND⟧. For a finite
displacement it is only an upper bound along a path, and the cost of every fibre-preserving map is at most twice the
size of the leak, whatever the displacement: d(Ψθ, Ψφθ) ≤ d(Ψθ, Λρθ) + d(Λρφθ, Ψφθ) ⟦HAND⟧. A periodic leak (seam A §1,
h = sin) moves 2π along the fibre at cost 0.
Replace: "with a leak the cost is at most twice the size of the leak, and for a small displacement δk along the
fibre it is ε‖L^{1/2}δk‖ to first order."

**1j. §2, "going round a loop … along H does not return to the same point of the fibre". CONFIRMED** at one point by
integrating the lift (`s2b_holonomy.py`, item 2e).

**1k. §5 and §2, "the collapse as the canonical variation of a submersion metric". GAP** ⟦HAND, mine, one reader⟧. The
canonical variation of a fixed submersion metric keeps the horizontal field and scales the fibre form by t²: in
blocks (S + t²CᵀL⁻¹C, t²Cᵀ; t²C, t²L). The note's family (A, εCᵀ; εC, ε²L) has the same base form S and fibre form
ε²L, but its horizontal field dk = −ε⁻¹L⁻¹C dc turns with ε. The two agree only for C = 0. In the coordinate k′ = εk
the note's family is one fixed form (A, Cᵀ; C, L) on a fibre of extent ε: what shrinks is the fibre's room. With a
bounded fibre the limit distance between two reduced coefficients further apart than ε is then measured by A, not by
the base form S (a path cannot follow H, which needs room |L⁻¹Cδc| in k′). That is the paper's passage from
Proposition 4 (ii) to (i), and it is why the limits U → 0 and ε → 0 do not commute. Replace in §5: "The collapse: owned in kind as a
metric shrinking along the fibres of a submersion; it is the canonical variation of a fixed submersion metric only
when C = 0 (⟦HAND, one reader⟧; the definition of the canonical variation from memory of Besse ch. 9)".

## 2. `COLLAPSE` §3, §4 and §7 (1), (4)

**2a. Definitions and the formula for F. CONFIRMED** ⟦HAND⟧. With X_i = ∂_i − a_i∂_k: [X_κ, X_D] = −F ∂_k with F as
registered, so F is minus the vertical part of the bracket, F = dω(X_κ, X_D) for ω = dk + a·dc. F and |F|/s are not
chart-free: under c′(c), k′(c, k) that keep the fibration, F′ = F · (∂k′/∂k) · det(∂c/∂c′). b is a ratio of Frobenius
norms in the (κ, D_x) chart; only b = 0 is chart-free.

**2b. Do the scripts compute what the note says. CONFIRMED** by reading. `curvature_linear_pair.py` takes the
(κ, D_x, log γ) block of the 4 × 4 information of `sampled` (u known), forms a, S, and F by central differences with
step 10⁻⁶ in all three coordinates. One difference from §3's "Numerics": everything runs at 120 digits; there is no
separate 60-digit stage (the inner `mp.diff` loses about half the digits). `size_of_loop_shift.py` computes Ĩ_k, det S,
T_res = 1/Ĩ_k, T_F = F²Ĩ_k/det S as registered. `second_route_time_domain.py` and `curvature_identity_check.py` share
`acov` (λ_j, K_j, μ²) with each other but not the sampled-ARMA closed form.

**2c. The numbers of §4 and of the table of §7 (1). CONFIRMED by an independent route, all four points**
(`s2_whittle.py table`: from the stochastic differential equation, Lyapunov equation, matrix exponential, folded
spectrum, Whittle integral; 40 digits; no λ_j, K_j, μ, η). Every quoted digit agrees:

| γ | interval | a_κ | a_D | b | F | \|F\|/s | Ĩ_k | det S |
|---|---|---|---|---|---|---|---|---|
| 10 | 1 | 2.28621 | 8.51307 | 0.132111 | 15.8607 | 0.277 | 1.6406e−5 | 6.7211e−4 |
| 10 | 0.01 | −0.171662 | 1.58731 | 0.00147944 | 6.41818 | 1.00 | 5.516e−3 | 22.488 |
| 40 | 1 | 9.43569 | 30.9497 | 0.0399868 | 69.121 | 0.103 | 4.4777e−8 | 2.7133e−5 |
| 40 | 0.01 | −0.0488122 | 18.2542 | 0.0253228 | 9.7837 | 0.992 | 1.4751e−3 | 23.717 |

So "the other three points have one route" (§7 (4)) no longer holds: all four have two. Run once.

**2d. The rise of b at interval 0.01 (§4, "which I did not predict"). CONFIRMED (the numbers, 2c), and explained**
(`s2_whittle.py grid`). At a fixed
interval 0.01, γ × interval goes from 0.1 to 3.2 as γ goes from 10 to 320 and the record passes from fine to coarse:
b = 0.0015, 0.0040, 0.025, 0.13, 0.52, 1.5. With γ × interval held at 0.1, b = 0.0015, 0.00071, 0.00057, 0.00056,
0.00057, 0.00058: it levels off near 5.8e−4 and does not tend to 0. At interval 1 it falls like 1/γ.

**2e. The "size" argument of §7 (1).**
- *T_res, T_F, r and the scaling √(T_F/T).* CONFIRMED as algebra from the registered definitions; the table values
  and "between 0.06 % and 1 %" (√r = 1.0e−2, 7.5e−3, 5.9e−4, 3.0e−3) are right.
- *The cell's area.* 1/(T√det S) is the area of a parallelogram of one standard error a side. The one-standard-error
  ellipse {uᵀSu ≤ 1/T} has area π/(T√det S). With the ellipse T_F and r are π² ≈ 9.9 times larger. GAP (a constant).
- *First-order holonomy.* CONFIRMED by integrating the lift round that ellipse at (γ = 10, interval 1)
  (`s2b_holonomy.py`, float64, Runge–Kutta, 240 steps): the shift of log γ over |F| × π/(T√det S) is 1.050 at
  T = T_res, 0.982 at 10 T_res, 0.990 at 100 T_res, 0.996 at 1000 T_res. At T_res the cell is not small in the fibre
  coordinate: its semi-axes are 0.127 and 0.0050, and along the lift log γ runs from 1.11 to 2.34 (γ from 10 down
  to 3). The first-order value still holds to 5 % there. One point; one loop shape.
- *Which resolution.* **GAP, and it changes the size.** §4 posed the shift "in the units of the fibre's own
  resolution (ε²L)", that is M_kk. §7 registered Ĩ_k = ε²L⊥, the information for log γ with (κ, D_x) unknown. The two
  differ by M_kk/Ĩ_k = 100.1 and 2768 at the coarse points (1.0006 and 1.010 at the fine ones). The loop shift is a
  displacement inside one fibre, between two models with the same reduced coefficients, and their distance is
  √(T M_kk)|δk|. Under a change of fibre coordinate k′ = k + s·c, which keeps the fibration, the connection's
  curvature, the shift and M_kk, the number Ĩ_k changes, up to M_kk at s = a ⟦HAND⟧. So T_F = F²Ĩ_k/det S and r are
  properties of the coordinate log γ, and T_F′ = F² M_kk/det S is the chart-free one (also under a rescaling of k;
  r′ = T_F′ M_kk is not: it is per unit of the fibre coordinate, here log γ). Values:

  | γ | interval | T_F (note) | T_F′ = F²M_kk/det S | T_res = 1/Ĩ_k | T_F′/T_res | r′ = F²M_kk²/det S, per unit log γ |
  |---|---|---|---|---|---|---|
  | 10 | 1 | 6.1407 | 614.8 | 6.0952e4 | 1.009e−2 | 1.01 |
  | 10 | 0.01 | 1.0104e−2 | 1.011e−2 | 181.29 | 5.577e−5 | 5.58e−5 |
  | 40 | 1 | 7.8845 | 2.1825e4 | 2.2333e7 | 9.773e−4 | 2.71 |
  | 40 | 0.01 | 5.9534e−3 | 6.014e−3 | 677.91 | 8.871e−6 | 8.96e−6 |

  At T = T_res the first-order shift over the note's cell is √(T_F′/T_res) = 10 % and 3.1 % of the within-fibre
  standard error at the two coarse points, not 1 % and 0.06 %. Over the ellipse at (10, 1) the integrated shift is
  3.3 % of the marginal standard error of log γ and 33 % of the within-fibre one. At (γ = 10, interval 1)
  T_F′/T_res = 0.0101 is not below the registered line 0.01. r′ ≥ 1 at both coarse points, but at T = 1/M_kk the cell
  of (κ, D_x) has a semi-axis of 1.27 against values of 1, so first order says nothing there.
- *"Below resolution whenever the fibre is resolved at all in this system."* Follows from the numbers under the
  registered definitions (marginal standard error of log γ, cell of area 1/(T√det S), four points). It does not
  follow for the resolution §4 asked about. Replace the first bullet's second sentence by: "By the registered
  reading the loop shift is below the marginal standard error of log γ once that error is at most 1: at T_res the
  first-order shift over a cell of coordinate area 1/(T√det S) is √r of it, between 0.06 % and 1 % (π times that for
  the one-standard-error ellipse). Against the within-fibre standard error 1/√(T M_kk), which is what §4 asked and
  does not depend on the choice of fibre coordinate, the same shift is 10 % and 3 % at the two coarse points and
  unchanged at the two fine ones."

**2f. The "By hand" paragraph of §7 (1).** (`s2_whittle.py grid`, γ = 10 … 320.)
- Ĩ_k of order ε⁴ at interval 1: CONFIRMED on the longer grid (log-slopes in γ: −4.32, −4.20, −4.11, −4.06, −4.03).
  F like 1/ε: CONFIRMED (1.05, 1.07, 1.05, 1.03, 1.01).
- GAP: the count leaves out det S, which is not a constant: it falls like ε² (−2.41 … −2.03). With it
  r ∝ ε⁻² ε⁸ / ε² = ε⁴ (measured −4.11 … −4.00). The conclusion "a high power" stands; the count as written gives ε⁶.
- GAP: this is a fit to numbers, not hand mathematics. No derivation of ε⁴ or of 1/ε is given; the ⟦HAND⟧ mark
  should be "read off two values of γ" (now six).
- What the coarse scaling says against the within-fibre resolution: M_kk ∝ ε² (−1.80 … −1.99), so the chart-free
  length T_F′ = F²M_kk/det S ∝ ε⁻², against T_res ∝ ε⁻⁴. Per unit of log γ, r′ = F²M_kk²/det S ∝ ε⁰: it rises to 3.24,
  3.55, 3.71 at γ = 80, 160, 320 (log-slope 0.07 at the last step). The smallness of r at a coarse record is the
  factor (Ĩ_k/M_kk)² ∝ ε⁴: the score of the fibre coordinate is nearly a combination of the reduced scores. It is not
  a curvature that is small against the fibre's own form.
- Replace the "By hand" bullet by: "Read off six values of γ, 10 to 320 (`COLLAPSE_SECOND_READ`, 2f); not derived. At
  interval 1 with the slow noise level unknown: Ĩ_k ∝ ε⁴, F ∝ 1/ε, det S ∝ ε², M_kk ∝ ε², so r = F²Ĩ_k²/det S ∝ ε⁴. The
  smallness is the factor (Ĩ_k/M_kk)² ∝ ε⁴: the score of log γ is nearly a combination of the reduced scores. Against
  the within-fibre form the same count gives F²M_kk²/det S of order one per unit of log γ (3.71 at γ = 320). For the
  fine record S has an eigenvalue near 1/(2D_x²Δ), so r ≈ 2D_x²Δ F²Ĩ_k²/S_κκ: small through Δ and Ĩ_k²; with γΔ held
  fixed r ∝ ε³. Withdrawn as evidence beyond these scalings." 
- "For the fine record … the smallness comes from the constants and is not explained": a short count explains it
  ⟦HAND⟧. S has one eigenvalue near 1/(2D_x²Δ) = 50, the information on D_x from the quadratic variation (measured
  49.5 and 49.1), so det S ≈ S_κκ/(2D_x²Δ) and r ≈ 2D_x²Δ F² Ĩ_k²/S_κκ: a factor Δ = 0.01 and Ĩ_k² = (5.5e−3)².
  With γ × interval held at 0.1: F levels off near 8.7, Ĩ_k ∝ ε, det S ∝ 1/Δ ∝ γ, so r ∝ ε³ (measured −2.48 … −2.96).

**2g. §7 (4), the second route. CONFIRMED** as reported (not rerun): the deviations 0.0065, 0.0033, 0.0016 halve
with n. With 2c it is now one of three routes at that point.

**2h. §10, "In the one model computed F is below resolution." GAP: stronger than its support** (2e).
Replace: "In the one model computed, at four points, the first-order loop shift over a one-standard-error cell is
below the marginal standard error of the fibre coordinate once that is resolved (0.06 % to 1 % of it); against the
within-fibre standard error it is 3 % to 10 % at the coarse points, and at a coarse record F²M_kk²/det S, per unit
of log γ, is of order one at every ε."

## Registered before `s3_identity.py` and `s4_flat.py`

- Model for §8 that is not the note's: a law on five outcomes, p_j(θ) = w_j(θ)/Σw, w_j positive polynomials in
  θ = (c₁, c₂, k), rational point, exact rational arithmetic. It has a nonzero third moment of the score, random second
  derivatives, a_i varying along k. Refutes §8 if i_kk F ≠ Γ(k, h₁; h₂) − Γ(k, h₂; h₁) exactly, or if
  ∂_c i_ab ≠ Γ(a, c; b) + Γ(b, c; a) + T(a, b, c) for some triple. The same run evaluates the right side with h_i
  frozen and with h_i taken as fields: the note's "held fixed" is needed only if the two differ. A second model, a
  Gaussian mean in ℝ⁴ (T = 0), checks i_kk F = μ_{kh₁}·μ_{h₂} − μ_{kh₂}·μ_{h₁}.
- Exponential family on five outcomes: F must vanish with (c, k) canonical, and with (c, k) expectation parameters.
  With c a nonlinear function that changes the fibres (c₁ = θ₁ + θ₃², c₂ = θ₂ + θ₁θ₃, k = θ₃), F ≠ 0 would show that
  "canonical exponential family" needs the fibres to be affine.
- Observed information of one record (one outcome, and a sample of counts): F must be 0 exactly, for base and fibre
  of dimension 2 as well; and the horizontal direction off the leaf ∂_kℓ = 0 must change with the fibre chart while
  F stays 0.

## Registered before `s5_seamA.py` and `s6_area.py`

- `s5_seamA.py` (symbolic). Refutes §9 if a, the curvature or ∂_k S at θ* depends on α, or if the base form at θ* is
  not zero. Also counts parameters against record components: if DFᵀDF is singular at every point near θ*, the
  "regular" objects of §§1–8 that need M positive definite do not exist anywhere in seam A's family.
- `s6_area.py`. The area of {c : |N(c)| ≤ U, |c₁| ≤ 0.1} in closed form by the scaling c₁ = U^{1/4}t, c₂ = U^{1/2}s,
  against all ten rows of the note's table. Refutes "the same volume exponent" if the α = +1 area is not
  C₀U^{3/4} − C₁U + smaller terms with the same exponent ¾ and no logarithm. Tests the note's stated correction,
  area ∝ U(U^{−1/4} − 10), against the table's slopes, and each slope against the registered interval 0.73 to 0.76.

## 3. `COLLAPSE` §7 (3): the connection of the observed information is flat

**3a. CONFIRMED, with these hypotheses** ⟦HAND⟧ and `s4_flat.py` (exact rational arithmetic).
- *Statement.* Let ℓ be one function of class C³ on an open set, in one chart (c, k) adapted to the fibration, with
  G = −∇²ℓ taken in that chart at every point and G_kk invertible there. Put ω = dk + G_kk⁻¹G_kc dc. Then
  G_kk ω = −d(∂_kℓ). So ker ω is the tangent field of the level sets of the map θ ↦ ∂_kℓ(θ), which are submanifolds
  transversal to the fibres because G_kk is invertible. The horizontal field is integrable and F = 0.
- *What is not needed.* No sign condition on G or on G_kk (the script's case has G_kk < 0 and G indefinite: F ≡ 0); no
  restriction on the dimensions (base 2, fibre 2: both curvature components 0 at a rational point); ℓ need not be a
  log-likelihood.
- *What is needed and unsaid in the note.* (i) One function: one record, or any fixed ℓ. (ii) The Hessian field, not
  the Hessian at the fit only. (iii) G_kk invertible; where it is singular the connection is undefined and the level
  sets of ∂_kℓ fold. (iv) Local: flat means zero curvature; nothing is said about a loop round a hole or across a
  fold. (v) Chart-dependent off one leaf: with the fibre coordinate changed to k′ = k/(1 + x), the lift of ∂_x at a
  point where ∂_kℓ ≠ 0 changes (its ∂_k-coefficient is 57/28 in one chart and 3753/1120 in the other), and is the same
  where ∂_kℓ = 0; F ≡ 0 in both charts. Only the leaf ∂_kℓ = 0 is a property of ℓ and the fibration. The reader's
  note in `READS` says (v); `COLLAPSE` does not.
- *Control.* A symmetric form that is not a Hessian (one entry of G changed by xyk): F = 139/96.
- Replace, in the last bullet of "Result of §7 (3)", "the connection built from the observed information is always
  flat (its leaves are the level sets of the score of the fibre coordinate)" by: "the connection built from the
  observed information of one record, taken as the Hessian of that record's log-likelihood at every point in one
  chart (c, k), has zero curvature wherever its fibre block is invertible (its leaves are the level sets of the
  score of the fibre coordinate; off the leaf where that score is zero they depend on the chart)".

**3b. "The curvature belongs to the expected information." CONFIRMED** ⟦HAND⟧. The same argument covers any form that is
a Hessian in the (c, k) chart. The expected information i = E_θ[−∇²ℓ] is a Hessian in the chart iff ∂_c i_ab is
symmetric in all three indices, iff Γ(a, c; b) = Γ(a, b; c) for all a, b, c (from ∂_c i_ab = Γ(a,c;b) + Γ(b,c;a) + T).
It fails in general because the law under which the expectation is taken moves with θ. In the five-outcome model of
item 4, F = 0.553 for the expected information and 0 for each outcome's observed one.

**3c. §8, "the valley floor of one record is a leaf of that record's observed-information connection". CONFIRMED**
where the best fit on each fibre is an interior critical point with G_kk invertible: it is the leaf ∂_kℓ = 0. Seam A's
fibres have ends (k ∈ [−1, 1]); a best fit at an end is not on that leaf.

**3d. §8, "So the curvature F is about how the valley floors of different records fail to be the leaves of one
foliation." GAP** (a reading, not derived). What can be proved ⟦HAND⟧: E_{θ₀}[G(θ₀; Y)] = i(θ₀), so the horizontal
space of the expected information at θ₀ is the tangent at θ₀ of the surface {θ : E_{θ₀}[∂_kℓ(θ; Y)] = 0}, the
fibrewise best fit to the law at θ₀ (for a Gaussian mean model, the valley floor of the noise-free record
y = μ(θ₀)). If these surfaces, one for each θ₀, were the leaves of one foliation, H would be integrable. So F ≠ 0
implies they are not. The converse does not follow: each surface is tangent to H only at its own θ₀.
Replace: "So where F ≠ 0 the valley floors of the mean records, one through each point, are not the leaves of one
foliation: each is tangent to H at its own point only (⟦HAND, one reader⟧)." 

## 4. `COLLAPSE` §8: the identity

**4a. The identity. CONFIRMED**, three ways.
- *Re-derived* ⟦HAND⟧. ∂_c i_ab = ∫(ℓ_ac ℓ_b + ℓ_a ℓ_bc + ℓ_a ℓ_b ℓ_c)p. With X_i = ∂_i − a_i∂_k and the constant
  vectors h_i = e_i − a_i e_k at the point, X₁(i_k2) − a₂X₁(i_kk) = Γ(k, h₁; h₂) + Γ(h₂, h₁; k) + T(k, h₂, h₁), and the
  same with 1 and 2 exchanged. The difference is i_kk F = Γ(k, h₁; h₂) − Γ(k, h₂; h₁): T is symmetric, and
  Γ(h₂, h₁; k) = Γ(h₁, h₂; k).
- *A second derivation* ⟦HAND⟧. For a torsion-free connection ∇ with dual ∇* in the metric i, horizontal fields X₁, X₂
  and V = ∂_k: i([X₁, X₂], V) = i(∇_{X₁}X₂ − ∇_{X₂}X₁, V) = −i(X₂, ∇*_{X₁}V) + i(X₁, ∇*_{X₂}V). With [X₁, X₂] = −F∂_k this is
  i_kk F = Γ*(k, h₁; h₂) − Γ*(k, h₂; h₁). Every α-connection is torsion-free with dual the (−α)-connection, so the
  right side is the same for every α. This is the integrability tensor of a submersion written with an α-connection
  (O'Neill's tensor A; from memory, not read). It gives the note's last claim ("the same for every α-connection")
  without computation.
- *On a model that is not the note's* (`s3_identity.py`, exact rationals): a law on five outcomes with p_j = w_j/Σw,
  w_j positive polynomials, at θ = (1/3, −1/4, 1/5). ∂_c i_ab = Γ(a,c;b) + Γ(b,c;a) + T(a,b,c) for all 27 triples;
  F = 0.5533545698 from the information, and F − [Γ(k,h₁;h₂) − Γ(k,h₂;h₁)]/i_kk = 0 exactly. The model has
  T(k, h₁, h₂) = −0.637, random second derivatives (variance of ℓ_kk 1.90) and ∂_k a = (2.28, −0.64).
  Also a Gaussian mean in ℝ⁴ (T = 0): F = −0.462534437 both ways, exact difference 0.

**4b. Differentiation under the expectation. GAP** (hypotheses unsaid). The first display needs: a common support,
ℓ twice differentiable in θ, and ℓ_aℓ_b p with its θ-derivative dominated by an integrable function near the point
(so finite third moments of the score and E|ℓ_ac ℓ_b| < ∞). With finite support, as in 4a, nothing is needed.
Replace "Differentiating i_ab = E[ℓ_a ℓ_b] under the expectation," by: "Differentiating i_ab = E[ℓ_a ℓ_b] under the
expectation (common support, ℓ twice differentiable, ℓ_aℓ_b p and its derivative dominated near the point)," 

**4c. The two cancellations. CONFIRMED** (4a; in the five-outcome model Γ(h₂,h₁;k) − Γ(h₁,h₂;k) = 0 and the T terms
cancel with T ≠ 0).

**4d. "With the directions h_i held fixed." CONFIRMED; the proviso is not needed.** With s̃_i = ℓ_i − a_i(θ)ℓ_k as fields,
∂_k s̃_i = ℓ_ik − a_iℓ_kk − (∂_k a_i)ℓ_k, and the extra term contributes −(∂_k a_i) E[ℓ_k s̃_j] = 0, because the efficient
score is orthogonal to the score of the fibre coordinate ⟦HAND⟧. In the five-outcome model both readings give
0.5533545698 exactly, with ∂_k a ≠ 0 and E[ℓ_k s̃_j] = 0. The phrase is harmless; it can be replaced by "(the same
whether the directions h_i are held fixed or not, since E[ℓ_k s̃_j] = 0)".

**4e. The Gaussian form. CONFIRMED** ⟦HAND⟧. Cov(yᵀPy, yᵀQy) = 2 tr(PΣQΣ) gives
Γ(u, v; w) = ½tr(Σ⁻¹Σ_uvΣ⁻¹Σ_w) − tr(Σ⁻¹Σ_uΣ⁻¹Σ_vΣ⁻¹Σ_w); the triple trace is invariant under cyclic shifts and
reversal, so symmetric; the halves cancel against i_kk = ½tr(Σ⁻¹Σ_kΣ⁻¹Σ_k). `curvature_identity_check.py` computes
this (read, not rerun). Its two numbers are compared with six-digit values typed in from the other script, so
"−2.6e−6" is the rounding of those digits, as the note says.

**4f. "It vanishes … wherever the second derivatives of ℓ are not random (canonical coordinates of an exponential
family), which is the class Cox and Reid give." CONFIRMED, with its scope.** Exponential family on five outcomes,
(c, k) canonical: Γ = 0, F = 0 exactly. Cox and Reid's statement is for canonical against complementary expectation
parameters; that is the same fibration (c canonical, the orthogonal fibre coordinate λ = ∂ψ/∂k), so it is the same
class. Scope: the fibres of ρ must be affine in the canonical chart. With c₁ = θ₁ + θ₃², c₂ = θ₂ + θ₁θ₃, k = θ₃ in the
same family, F = 3745/1936 ≠ 0. And the class is wider than the note says ⟦HAND, one reader; not run⟧: F = 0 whenever (c, k) are affine
coordinates of any α-flat structure (Γ^(α) = 0 there, and the antisymmetric part does not depend on α): expectation
parameters of an exponential family, mixture coordinates of a mixture family.

**4g. "For the observed information there is no expectation and third derivatives are symmetric: flat." CONFIRMED**
(item 3).

**4h. "Γ(u, v; w) is a coefficient of the exponential connection … the same for every α-connection." CONFIRMED**:
Γ^(α)(u,v;w) = E[(ℓ_uv + ½(1−α)ℓ_uℓ_v)ℓ_w], and α = 1 is the note's Γ; in the five-outcome model the antisymmetric
parts for α = −1, 0, 1 are equal exactly. Amari 1985 unread here too.

**4i. §9 and §10, "tangential". CONFIRMED for a Gaussian mean model, with a wording gap.** There
Γ(u, v; w) = D²μ(u, v)·Dμ(w): only the part of D²μ tangent to the image enters F (replacing D²μ by its tangential
projection leaves F unchanged, exactly). But F is one antisymmetrised combination of the tangential second
derivatives. The symmetric tangential part (the rest of Γ) also shapes one record's admitted set at second order in
the regular regime. §10's "At second order there are a tangential quantity (the curvature F …) and a normal one" reads
as if F were the whole tangential part.
Replace: "At second order the tangential part of the second derivative is the array Γ; its part antisymmetric in the
two horizontal directions is the curvature F (§§3, 8; …). The normal part is the second derivative of the record map
across its image."

## 5. `COLLAPSE` §9: seam A

**5a. Dimensions. GAP in the framing.** The family has four parameters and three record components. So DFᵀDF is
singular at every point (det ≡ 0, `s5_seamA.py`), rank 3 at a generic point and 2 at θ*, and the base form has
det S ≡ 0. No point of this family is in the regular regime of §§1–8 and §10 (M positive definite). Through a generic
point near θ* the fibre of the record map is a curve. θ* at α = −1 is an isolated point of identification among
unidentified points. The connection and its curvature exist (they need only M_kk invertible, and M_kk = ε²·identity at
θ*). Replace, in §9 after the family is written: add "The family has four parameters and three record components, so
DFᵀDF is singular at every point: no point of it is regular, and at α = −1 θ* is an isolated identified point." The
wording for §10 is in 6g.

**5b. Jets. CONFIRMED** (`s5_seamA.py`). Among the derivatives of the record map at θ* up to order four, only ∂⁴/∂c₁⁴ of
the third component depends on α. a, the curvature and ∂S are built from DF and D²F. At θ*: a = 10·identity, S = 0,
both curvature components 0, ∂_k S = 0, ∂_c S = 0, for every α. So the comparison at θ* is between equal values that are
all zero or free of α.

**5c. "The base form is zero at θ*." CONFIRMED**: DF(θ*) h_i = 0 for h_i = e_{c_i} − ε⁻¹e_{k_i}, and S = 0.

**5d. "No, and nothing of that order can be." CONFIRMED for values at θ***: any quantity computed from the derivatives
of the record map at θ* up to third order agrees on α = ±1. Two scope points.
- It is a statement about values at the point. As fields near θ* the two members differ already at first order: on
  the valley floor ker DF is spanned by the lift of (c₂, αc₁³), whose integral curve through a point is the fibre of
  the record map. The base form on the valley floor has trace 16(α²c₁⁶ + c₂²)/(1 + 4c₁² + 36c₂²), the same for α = ±1;
  the curvature differs away from θ* (−0.0980463 against −0.0980021 at c = (0.05, 0.00125)).
- "Seam A's open case": R2.7 calls open the case β² + 8α = 0 and the proof outside the exact family. The pair α = ±1
  (β = 0) is decided there, by the sign of β² + 8α, proved by the second reader in the exact family. So §9 shows that
  the curvature is not what decides a case seam A already decides by N. The same jet argument covers the open case
  (seam A says of it: "no bound built from the derivatives … up to that order can").
  Replace the title's "seam A's open case" by "seam A's open question", and "(R2.7) left open" by "(R2.7) asks".

**5e. Tangential and normal parts. CONFIRMED** in the sense of 4i; at θ* the part of D²F(h, h) normal to the range of
DF is −4u₂², seam A's relative second form diag(0, −4) (`s5_seamA.py`). Bates and Watts unread here too.

**5f. The area of the shadow, by hand. CONFIRMED, with constants** ⟦HAND⟧ and `s6_area.py`. With c₁ = U^{1/4}t:
- α = −1: area = √2 U^{3/4} ∫₋₁¹ √(1 − t⁴) dt = 2.4721 U^{3/4}, exactly, for U^{1/4} ≤ 0.1.
- α = +1: area = √2 U^{3/4} Φ(0.1/U^{1/4}), Φ(R) = ∫₋R^R [√(t⁴ + 1) − √(max(t⁴ − 1, 0))] dt = Φ(∞) − 2/R + O(R⁻⁵),
  Φ(∞) = 4.2201. So area = 5.9682 U^{3/4} − 20√2 U + O(U²). The band's integrand falls like t⁻², so there is no
  logarithm and the exponent is exactly ¾ for both signs.
- The volume: the set of δ = c + εk admitted over a given c is, to leading order, the ellipse
  {|δ|² + (N + v·δ)² ≤ U²}, v = (2c₁, 6c₂), of area π(U² − N²/(1+|v|²))/√(1+|v|²). The same scaling gives volume of
  order ε⁻²U^{2+3/4} for both signs: 2λ = 11/4, multiplicity one.
- Against the note's ten rows: the table is within 0.3 % of the closed form at nine rows and 0.6 % high at
  (α = +1, U = 1e−10). The true shadow {min_k‖F‖ ≤ U}, by bisection on a Newton-minimised profile, differs from
  {|N| ≤ U} by at most 0.3 %: the profile is |N|/√(1 + 4c₁² + 36c₂²) to 1.3e−5.

**5g. The script. CONFIRMED that it cannot miss part of the shadow; one bias found.** Admitted forces
|c_i + εk_i| ≤ U, so |N| ≤ U(1 + 2|c₁| + 6|c₂| + 4U) (seam A's closure), and every such c₂ lies inside the scanned
windows of half-width 4√U ⟦HAND⟧. Gauss–Newton from −c/ε can only overstate the profile. The bias: each window is
centred on the band and has 4001 points, so the centre point is always inside the band. At U = 1e−10 the spacing is
2.0e−8 and the band is 7.1e−9 wide at |c₁| = 0.1; for |c₁| > 0.042 the band is narrower than two spacings and is
counted as one spacing. That overstates the area there, and accounts for the table's +0.6 % at that row and for its
last slope (0.742 where the closed form gives 0.745). It does not touch the conclusion. Checked by rerunning
the note's own `shadow` at that row and changing only the number of c₂ points (`s6b_gridbias.py`): 4001 points give
1.8706e−7 (the table; +0.59 % against the true shadow), 4000 points 1.8475e−7 (−0.65 %; the centre is then off the
grid), 16001 points 1.8593e−7 (−0.02 %), 64001 points 1.8599e−7 (+0.02 %).

**5h. "The same volume exponent", and "As predicted". The exponent: CONFIRMED** (5f, a proof, better than the slope).
**Two statements must change.**
- The stated correction "area ∝ U(U^{−1/4} − 10)" is wrong: it is the bands alone with the approximation
  U/(√2c₁²) carried down to c₁ = U^{1/4}, and it leaves out the central piece. It gives slopes 0.670, 0.711, 0.729, 0.739. The table has
  0.718, 0.733, 0.742, 0.742. The right form, 5.968 U^{3/4} − 28.28 U, that is area ∝ U(U^{−1/4} − 4.74), gives
  0.718, 0.733, 0.741, 0.745.
- "As predicted": the registered interval for α = +1 was 0.73 to 0.76. The first slope, 0.718, is outside it. The
  registered defeat condition (slopes differing by more than 0.1 at U ≤ 1e−8) is not met.
  Replace the first sentence of the result by: "The area of the coefficient shadow falls as U^{0.75} for α = −1. For
  α = +1 the slopes are 0.718, 0.733, 0.742, 0.742; the first is below the registered interval 0.73 to 0.76. The
  closed form 5.968 U^{3/4} − 20√2 U gives 0.718, 0.733, 0.741, 0.745, so the exponent is ¾ and the shortfall is the
  box (the last table slope is low by 0.003 from the c₂ grid). The registered correction U(U^{−1/4} − 10) was wrong:
  the constant is 4.74."

**5i. §10, "two models with the same exponent can differ in p for the same claim". GAP (wording).** In the pair
computed, the claim c₁ has p = ¼ in one model and is not identified in the other (its spread does not tend to
zero): that is a difference of regime, not of p. Replace: "two models with the same volume exponent: in one the
claim c₁ has p = ¼, in the other it is not identified".

## 6. `COLLAPSE` §10, sentence by sentence

Scripts: `s7_regimes.py`, `s8_kappa_orders.py` (run after the items above; what each would refute is stated at its use).

**6a. "The exact structure … fibres of one map; claims fixed by the record are the functions constant on them; the
fibre-preserving bijections all leave the law unchanged; κ_g is finite or infinite." CONFIRMED** at ε = 0: H1, H2, H9
of the hub. Conditions: "them" is the fibres of Ψ; for the fibres of ρ the second clause needs Λ injective (Lean
`identified_iff_inIdentifiedAlgebra`). The third clause is not an item of the hub; it is immediate from Ψ = Λ∘ρ, and
Lean has it as cost zero (`LeakGeometry.cost_eq_zero_of_fibre_preserving`).

**6b. "The spread of the claim over what the record admits … anchored at the point (seam A's anchored modulus)".
GAP: the factor 2.** The definition is seam A's, with d(Ψ(θ), Ψ(θ*)) for ‖F(θ) − F(θ*)‖. But ω_g(U; θ*) is a radius
about θ* at exact data, not the spread over what a record admits. Seam A (R2.1, corrected by its second read, 6c): if
d(y, Ψ(θ*)) ≤ U then diam g(Θ_U(y)) ≤ 2 ω_g(2U; θ*). At y = Ψ(θ*): ω_g(U; θ*) ≤ diam g(Θ_U(y)) ≤ 2 ω_g(U; θ*) ⟦HAND⟧.
There is no lower bound at a given y (seam A's example, ratio unbounded). The exponent is unaffected; the constant is
not, and §10 says "with which exponent and constant".
Replace: "the anchored modulus (seam A) ω_g(U; θ*) = sup{…}, the largest change of the claim among the models within
U of θ*. The spread of the claim over what a record y within U of Ψ(θ*) admits is at most 2ω_g(2U; θ*); at exact data
it lies between ω_g(U; θ*) and 2ω_g(U; θ*)."

**6c. "Regular (the form M positive definite at θ*): ω_g ≈ κ_g U." FALSE as stated.** The sup in ω runs over all of Θ.
Counterexample from seam A itself (R2.1, the twin): F = (θ₁ + εθ₂, θ₁²) on ℝ × [−1, 1], ε = 0.1, θ* = (0.02, 0.3),
g = θ₂. M(θ*) is positive definite (eigenvalues 1.6e−5 and 1.01), κ_g = 250. The twin (−0.02, 0.7) has the same
record, so ω_g(U; θ*) ≥ 0.4 for every U: 0.574, 0.465, 0.424 at U = 1e−3, 3e−4, 1e−4 by brute force, against
κ_g U = 0.25, 0.075, 0.025 (`s7_regimes.py`).
Replace: "Regular (M positive definite at θ*, θ* the only point of its fibre Ψ⁻¹Ψ(θ*), and no other model
approaching that record: Θ compact, or the sup taken over a neighbourhood of θ*): ω_g = κ_g U (1 + o(1))."
κ_g = |dg| in M⁻¹: CONFIRMED (H10).

**6d. "With a leak κ_g is of order one on 𝒜_ρ and of order 1/ε off it." FALSE without Proposition 4 (ii)'s
hypotheses, and false in the note's own system.** It holds with the blocks A, C, L fixed and S, L⊥ positive definite
(1h; the paper says "for a statistic with the blocks fixed", and 1/√ε for a continuous record). In the system of §3
at interval 1 (D_x a reduced coefficient) the leak imitates a shift of the reduced coefficients at leading order:
the smallest eigenvalue of S falls like ε² and Ĩ_k like ε⁴. Then (`s8_kappa_orders.py`, γ = 10 … 320, log-slopes in γ
at the last step): κ_g ∝ γ^{1.02} for g = κ and γ^{1.01} for g = D_x, both in 𝒜_ρ (21 and 23 at γ = 10; 1009 and 1012
at γ = 320); κ_g ∝ γ^{2.01} for g = log γ. With D_x known the sentence holds there: κ_g = 1.67 to 1.62 for g = κ over that range,
and ∝ γ^{1.00} for g = log γ. The paper already records the ε⁴ (§4.2, "that level a free reduced coefficient") and the
case in Limits item 2, so nothing in the paper changes.
Replace: "With a leak, the blocks fixed and S and L⊥ positive definite (Proposition 4 (ii)), κ_g is of order one for
a claim with d_k g = 0 and of order 1/ε otherwise (1/√ε for a continuous record). Where the leak imitates a shift of
the reduced coefficients this fails: in the system of §3 at interval 1, κ_g is of order 1/ε for the reduced
coefficients themselves and 1/ε² for log γ."

**6e. "The first-order geometry is §1 …: owned (…), and machine-checked here." Stronger than its support in two
places.** Machine-checked are the pointwise matrix identities. The readings (efficient informations, d·M⁻¹d = κ_g²
in `LeakGeometry`, the connection as a field) are not in Lean (the card says so). Of the two splits, the second for a
general dg was found in no source read (`READS`, N3). Replace "owned (…), and machine-checked here" by "owned for a
claim with d_k = 0 (de Sá; Cox and Reid; semiparametric theory); the pointwise identities are machine-checked here".

**6f. "At second order there are a tangential quantity (the curvature F …) and a normal one": GAP**, wording in 4i.
"Zero for one record's own likelihood": CONFIRMED with the hypotheses of 3a. "Cox and Reid's compatibility
condition": CONFIRMED ⟦HAND⟧: with ∂φ/∂ψ_i = −a_i(ψ, φ), ∂²φ/∂ψ₁∂ψ₂ − ∂²φ/∂ψ₂∂ψ₁ = −F. "In the one model computed F
is below resolution": 2h.

**6g. "Singular (M degenerate along a direction the claim moves in, the fibre of the record map through θ* still a
point): ω_g of order U^p with 0 < p < 1 (½ and ¼ in seam A's family), decided by higher derivatives through a Newton
polygon; owned by singularity theory, and as regimes by weak identification (Andrews and Cheng, in the paper)."**
- *A power law.* Stronger than its support. Seam A's second read (5c) gives a C^∞ record map with spread
  (log 1/U)^{−1/2}, no power. A power needs real-analyticity or finite determinacy. GAP.
- *The range of p.* Can be sharpened ⟦HAND⟧: if the record map is C² and Dg·v ≠ 0 for some v with DΨ(θ*)v = 0, then
  d(Ψ(θ* + tv), Ψ(θ*)) ≤ Ct², so ω_g(U; θ*) ≥ |Dg·v| (U/C)^{1/2}(1 + o(1)): p ≤ ½.
- *"½ and ¼ in seam A's family".* CONFIRMED at θ* (seam A check 9 and its hand closure; R2.1), with 5a: in that
  family M is singular at every point, so θ* is not a singular point among regular ones.
- *"Through a Newton polygon".* Stronger than its support: in seam A it is a conjecture, proved by the second
  reader in one exact family and sketched in general (⟦HAND, unverified⟧), with a third-order counterexample to its
  first wording; Kouchnirenko and Kuo are unread.
- *"As regimes by weak identification (Andrews and Cheng, in the paper)".* Misattributed. The paper attaches Andrews
  and Cheng to the regimes in ε√T and √(εT), the strength of the leak against the length of the record (§4.2, last
  sentence; Limits item 1). That is the last bullet of this list (the limits that do not commute), not a point where
  M is degenerate. The paper's sentences for a degenerate direction are "It may at a higher order or never" (§4.2)
  and Limits item 2, which is first order only (κ_g finite or not). A source for rates slower than root-n at
  singular information is in seam A's list (Rotnitzky, Cox, Bottai and Robins 2000; snippets only).
  Replace the bullet's first sentence by: "**Singular** (M degenerate along a direction v with Dg·v ≠ 0, the fibre of
  the record map through θ* still a point): for a twice differentiable record map ω_g ≥ cU^{1/2}; for an analytic one
  ω_g is of order U^p with 0 < p ≤ ½ (½ and ¼ in seam A's family, at a point where every neighbour is unidentified).
  Which p is decided by higher derivatives; in seam A's exact family by a Newton polygon (proved there only). Owner
  to read: singularity theory (Kouchnirenko, Kuo); in statistics, estimation at singular information (Rotnitzky et
  al. 2000). The paper has this only as 'It may at a higher order or never' and, at first order, Limits item 2."
  And in "For the paper": "The singular regime is its Limits item 2 and the sentence 'It may at a higher order or
  never'; the sentence on weak identification belongs to the limits that do not commute."
- *"No quantity of the regular geometry decides it (§9)".* Stronger than its support (5d). Replace: "No quantity
  computed from the derivatives of the record map at θ* up to third order decides it: in particular not the values
  at θ* of the form, the connection, its curvature or the derivative of the base form (§9)."
- *The volume exponent*: 5i.

**6h. "Not identified (the claim moves along an exact fibre): ω_g does not tend to zero." CONFIRMED** ⟦HAND⟧, with the
wording "the claim takes more than one value on the fibre Ψ⁻¹Ψ(θ*)": then ω_g(U; θ*) ≥ sup over that fibre of
|g − g(θ*)| > 0 for every U. The fibre need not be connected (the twin of 6c is this regime with M positive definite).

**6i. "As ε → 0 the regular regime with κ_g of order 1/ε tends to the third: the limits U → 0 and ε → 0 do not
commute (the paper's Limits, item 1)." CONFIRMED** against the paper's text.

**6j. "The three regimes".** Not exhaustive as defined: the regular one is stated by a local condition and the other
two by the whole fibre (6c, 6h). With 6c's wording they are: fibre a point and M positive definite; fibre a point
and M degenerate; claim not constant on the fibre.

**6k. "The fibre-preserving bijections remain a group." CONFIRMED** ⟦HAND⟧: the set {φ bijective, ρ∘φ = ρ} is closed
under composition and inverse and does not depend on the leak. Not in Lean (the card: "No group is built").

**6l. "Each has a cost, subadditive under composition (Lean)." CONFIRMED**: `cost_comp_le`, for all maps; the cost is
in [0, ∞] and may be ∞.

**6m. "|g∘φ − g| is at most the claim's spread at that cost." GAP: the anchor.** Not in Lean. The exact inequality
⟦HAND⟧: for every θ,

    |g(φ(θ)) − g(θ)| ≤ ω_g( d(Ψ(θ), Ψ(φ(θ))); θ ) ≤ ω_g( cost(φ); θ ),

with the anchor at the same θ, because φ(θ) is one of the models within cost(φ) of θ. So at the anchor θ* the
anchored modulus is enough. Uniformly in θ it is the global modulus that is needed:
sup_θ |g∘φ − g| ≤ sup_θ ω_g(cost(φ); θ) = sup{|g(θ) − g(θ′)| : d(Ψθ, Ψθ′) ≤ cost(φ)}, which seam A showed can be
floored away from zero (twins). With a fixed anchor it is false: Θ = ℝ, Ψ the identity, g = θ², φ(θ) = θ + 0.1: cost
0.1, ω_g(0.1; 0) = 0.01, and |g(φ(1)) − g(1)| = 0.21 (`s7_regimes.py`). It also needs the same distance in cost and
in ω, and a finite cost.
Replace: "at each θ, |g(φ(θ)) − g(θ)| is at most ω_g(cost(φ); θ), the claim's anchored modulus at that θ and that
cost; uniformly in θ the bound is the global modulus at that cost".

**6n. "The exact symmetries are the elements of cost zero." CONFIRMED** for a distance that separates laws (Lean
`cost_eq_zero_iff`; §6 already notes the pseudo-distance case).

**6o. "Not found owned; neighbours …" and "What is and is not ours".** Matches `SCOUT_COST` and `READS`, with their
open reads (Torgersen, Le Cam; Cox and Reid pp. 19–39; Amari 1985). Two additions from this read: the identity of §8
is the integrability tensor of a submersion written with an α-connection (4a, second derivation), so "the
curvature … given by the identity of §8" is likely owned in kind (O'Neill; Amari's dual connections; from memory,
unread). And "Owned: … the regimes" rests on unread sources for the singular one (6g).

**6p. "For the paper. Nothing here changes a statement in it." CONFIRMED** for the statements checked here
(Proposition 4, §4.2's two cases, Limits items 1 and 2). The attribution of the singular regime: 6g.

**6q. "For one record there is no loop …; a loop can arise only between records." Stronger than its support.** What
is proved (3a): for one record, in one chart, where G_kk is invertible, the observed-information connection has zero
curvature, so a small loop of reduced coefficients lifted along it closes. Not proved: (i) anything round a hole in
the base or across a fold where G_kk is singular (a flat connection can have monodromy); (ii) that the lift is a
property of the record: off the valley floor it depends on the chart (3a (v)); (iii) "only between records": the
expected-information curvature F ≠ 0 is a property of the model of a single record, and is realised by the mean
records of nearby parameters (3d), not by two given records. "The grading is the whole story" is not a statement
that the notes prove.
Replace: "For one record's own likelihood the efficient directions are tangent to the level sets of the fibre
score, so a small lifted loop closes (locally, where G_kk is invertible; off the valley floor the lift depends on
the chart). The curvature F belongs to the expected information: it compares the valley floors of the mean records
at neighbouring parameters."

## 6′. Other hand statements of `COLLAPSE` not covered above

- **§6, the four corrections from Lean. CONFIRMED** against the card. The card's hand counterexample for "the second
  split needs L symmetric" (A = 2, C = (1; 0), L = (1, 1; 0, 1), ε = 1, d = (0; 0, 1)) recomputed by hand: S = 1, h = 1,
  d·M⁻¹d = 1 (cofactor of M = (2,1,0; 1,1,1; 0,0,1), det 1), right side 2. Correct.
- **§7 (2), "the cost in total variation is that upper bound for the experiment and its re-indexing" (the scout's
  hand). CONFIRMED** as an application of the quoted Property 3.1 (same sample space, same parameter set); the source
  was not opened here.
- **§7 (2), "the sets {cost ≤ ε} … are symmetric and closed under composition only up to 2ε". CONFIRMED** (`cost_symm`,
  `cost_comp_le`).
- **§7 (2), "its zero set is a subgroup not shown to be normal". Can be settled** ⟦HAND⟧: it is not normal in general,
  in the group of all bijections or in the fibre-preserving ones. One fibre {1, 2, 3} with Ψ(1) = Ψ(2) ≠ Ψ(3):
  φ = (1 2) has cost 0; χ = (2 3) preserves the fibre; χφχ⁻¹ = (1 3) has positive cost.
- **§4 "Checks on the computation"** (two integrable fields give 0, a field of curl 2 gives 2): not rerun; superseded
  by 2c.

## 7. `HUB`: each item against the Lean statement it cites

Read against the cards `LEAN_HUB`, `LEAN_LOCAL_FIBRES`, `LEAN_LEAK_GEOMETRY` and, for the older names, the Lean source
(statements only; nothing compiled here). The hub was edited after the cards: its root-namespace notes and its H5
are current, and the cards' "does not resolve" and "not edited" remarks no longer apply. "Says it" means the Lean
statement says what the item says.

- **Setting. GAP (unmarked hand statement).** "ker I ⊆ ker J" is not in Lean and carries no ⟦HAND⟧. It needs the
  statistic to be differentiable along the model in the L² sense (for b = E_θ[t(Y)] with t square-integrable:
  Db·v = 2∫ t √p ∂_v√p, zero when ∂_v√p = 0) ⟦HAND⟧. "ker Dρ ⊆ ker J, equality when Dφ′ is injective" is the paper's.
- **H1. Says it, in one direction.** `obsEquiv_of_same_fibre` is ρ(θ′) = ρ(θ) ⟹ Λ(ρθ′) = Λ(ρθ). The "⟺ with Λ
  injective" is not under the cited name (immediate by hand). In Lean "~" is equality of Λ∘ρ: the model at ε = 0.
- **H2. GAP: a hypothesis dropped.** The first clause is the Lean definition `Identified`, not a theorem. The second
  is `identified_iff_inIdentifiedAlgebra` (Λ injective, G nonempty): says it. The third,
  `identifiedOn_iff_factorsOn`, needs every Λ_k injective; the hub's sentence for conditions k does not say so, and
  without it "factors ⟹ identified" fails (Λ_k constant).
  Replace: "… and, with every Λₖ injective, g is identified on A ⟺ g factors on A through θ ↦ (ρₖ(θ))ₖ."
- **H3. Says it.** `law_of_invariant_statistic_const_on_orbit`, `orbit_subset_fibre_of_law`, with T measurable and
  each y ↦ a·y measurable, as the hub now states. Ψ takes values in measures, not necessarily of mass one. Not in
  Lean: maximal invariants, and the remark on the converse (the hub does not claim them).
- **H4. Says it for curves.** Unsaid hypothesis: b differentiable (everywhere, or at the points of the curve in the
  `_Ioo` form). The sentence on flows is by hand (the hub says so).
- **H5. Says it, with five gaps in the wording.**
  1. g differentiable near θ is a hypothesis of every sorting theorem (`hg`); the hub does not state it.
  2. In the germ forms the neighbourhood where Dg vanishes on N and the one where g is constant on fibres need not
     be the same; `…_local_fibres` gives one V for both.
  3. "Connected slices": `constantRank_local_fibres` gives preconnected fibres {x ∈ V : f x = c} (possibly empty),
     sorting, factorisation and curves. The slice chart is in `constantRank_reduction` and
     `constantFiniteRank_reduction`, which the hub does not cite. "Curves": a curve with a derivative at 0 that
     stays in the fibre for t near 0; the path between two points is `…_fibre_path`.
  4. Scope sentence "the target any normed space": true of the sorting, fibre and factor theorems;
     `constantFiniteRank_normal_form` needs the target complete (the card: "needed here and only here").
  5. The `information_…` theorems need a finite-dimensional domain (`[FiniteDimensional ℝ E]` from D2 on, or a
     finite basis); the hub's scope sentence says "the domain may be any Banach space" just before them. Harmless
     for Θ ⊆ ℝⁿ, but it should be said.
  The two hand examples for a dropping rank (f = x³, g = x at 0; f = (x, y²), g = y³) recomputed by hand: both
  correct, so "⟦HAND, unverified⟧" can become "checked by a second reader". The earlier names
  (`identifiedOn_iff_const_on_slices`, `const_on_fibre_iff_fderiv_comp_zero`, `eventually_ker_of_rank_const`) say
  what the hub says of them (chart as a hypothesis).
- **H6. Says it, in another form.** `ker_stack_eq_iInf` is for a family of linear maps and their product map, not a
  matrix with stacked rows; Dh is one more member of the family; nothing ties the maps to derivatives.
  `ker_le_iff_mem_rowspan` is the row-span statement for a real matrix: says it.
- **H7. Says it.** The inclusion ker Dρ ⊆ ker I is `ker_le_ker_pullback_information`, which the hub does not list
  among its names. The chain rule is not formalised (said).
- **H8. Says it at a point.** Unsaid hypothesis: V and W differentiable at θ. "Form a Lie algebra" is by hand (said).
  Regularity differs from H5: C² here, C¹ there.
- **H9. Says it** for a scalar claim: `bddAbove_iff_ker` states boundedness of {|ℓv| : ‖Jv‖ ≤ 1}; its hypothesis is a
  finite-dimensional target, not range (stronger than the hub's parenthesis; the domain is an inner product space).
- **H10. Says it** for a scalar claim and the Euclidean norm (said). No Lean statement links it to the κ_g of
  `DualStructure`.
- **H11. Says it, with two gaps.** (i) The middle identity Dg E⁻ᵀ = (D_𝒞g, w) is a step in a proof, not a named
  theorem; the hub's display reads as if all three were cited. (ii) `leaky_condition_number` is an identity for
  ε²·d M⁻¹d with 1 × 1 blocks; it is neither the displayed split nor a statement about a supremum. "Checked
  numerically on 200 random blocks" is superseded by the proofs.
- **H12. Not formalised (said).** Against the paper the hub's wording omits "Dg vanishes on ker J near θ" and "κ_g
  its supremum on that neighbourhood".
- **"With a leak … κ_g is of order 1/ε where w does not vanish on it."** Not in Lean. True with the blocks fixed
  and L⊥ positive definite; see 6d for where it fails.
- **The propositions as corollaries. Five gaps.**
  - Proposition 3 = H2 for a family and H6: the local step also needs H5, for the stacked map (the hub's own count
    "invoked in three proofs" includes it).
  - Lemma 1 = H9 and H12: the lemma's first two displays are for the condition number of the fit κ, a vector-valued
    π with tuning coordinates; no hub item covers a vector-valued claim (H10 is scalar).
  - Proposition 4 = H10, H11, H12: (i) also needs H9 for the infinite case; (ii)'s lines for D_ker g = 0 (the other
    Schur complement, "at least (i), with equality iff") and the limit εκ_g → c_g are not hub items. The first is
    `LeakGeometry.cond_sq_basic`; `LeakGeometry.base_form_le` and `base_form_eq_iff` are the dual statement
    (S ≤ A, equality iff Cu = 0), not the paper's.
  - "Limits item 2 is H11 with L⊥ singular": H11 assumes L⊥ positive definite, so this is a case H11 does not state
    (the hub says "Not in Lean" of it).
  - "Footnote to Proposition 1 (Lehmann) = H3": H3 needs an action on the data. The footnote speaks of the group
    generated by maps of Θ along the fibres, which need not come from one; the hub says this itself under H3.
- **Against the examples ⟦HAND⟧. CONFIRMED by hand, with the Lean statements weaker than the sentences.**
  - A: ker Dρ for ρ = (ε₀, ab) is span{a∂ₐ − b∂_b, ∂_γ}: correct. The rescaling is of (a, b, z), with z(0) when the
    record is not stationary (the paper). `exampleA_hidden_rescaling` is an identity between two vector fields (and
    scales an input u as well). It is not the statement of H3 about laws.
  - B: correct. `landau_marginal` is a Gaussian integral (with a field h the paper's example does not have);
    `exampleB_hidden_rescaling` an algebraic identity.
  - C: `exampleC_scaling_invariants` says the four coefficients are unchanged by the scaling; not a statement about
    the law. "The Markov reduction's further directions are near-null" is by hand only.
- **Counts in the hub's text**: "24 theorems" (`ReductionHub`) and "41 theorems" (`LocalFibres`) match the cards.

- **The hub's "Reading" paragraph. GAP (unmarked).** "Their orbits are the local fibres (H5)" joins two Lean
  statements by hand: a curve with null velocity stays in the fibre (H4), and two points of a local fibre are joined
  by such a curve (`…_fibre_path`). The card says the join "is ⟦HAND⟧ and not a Lean theorem"; the hub does not mark it.

## 8. Asides

- **§3, "B ≠ 0 so that D_x is not a pure scale, which would force structure".** At B = 0 (`s9_B0.py`, γ = 10): what is
  forced is M_DD = 1/(2D_x² × interval), exactly. Neither (B) nor (F) is forced: b = 0.169 and 0.0020, F = 3.53 and
  3.04 at intervals 1 and 0.01. So the choice B = 1 was not needed for the question asked.
- **The coarse points of §3 are near a singular L⊥.** With D_x a reduced coefficient and a coarse record, L⊥/L = Ĩ_k/M_kk
  is 1.0e−2 at γ = 10 and 3.6e−4 at γ = 40, and S has an eigenvalue of 1.0e−3 and 3.7e−5. This is the paper's Limits
  item 2 at leading order. The curvature there is measured in a nearly degenerate geometry; the two fine points are
  not (L⊥/L = 0.999, 0.990).

## Must change

1. **§1, "What is forced"** (1e): a Riemannian submersion needs (B) only; (F) is a separate property. Wording in 1e.
2. **§1 (B), "At ε = 0 it is"** (1f): value at ε = 0 against the limit; the base form does not tend to I_𝒞∘ρ. Wording
   in 1f. With it §3's "the limit is basic" as a reason.
3. **§2, "of order ε times the displacement"** (1i): first order only; bounded by twice the leak. Wording in 1i.
4. **§5, "the collapse as the canonical variation"** (1k): only for C = 0.
5. **§7 (1), result and "By hand"** (2e, 2f): say which resolution (marginal, ε²L⊥) and which cell (area
   1/(T√det S), not the ellipse); give the within-fibre values (10 % and 3 % at the coarse points; r′ of order one);
   put det S ∝ ε² into the count; call the orders a fit, not hand mathematics. Wording in 2e. "The other three points
   have one route" (§7 (4)) can now read "all four points have a second route (`COLLAPSE_SECOND_READ`, 2c)".
6. **§7 (3) and §8**: add the hypotheses of flatness (3a: one function, the Hessian field in one adapted chart, G_kk
   invertible, local, chart-dependent off the valley floor) and of the differentiation under the expectation (4b).
7. **§8, "how the valley floors of different records fail to be the leaves of one foliation"** (3d). Wording in 3d.
8. **§9, the box correction and "As predicted"** (5h): the constant is 4.74, not 10; the first slope is outside
   the registered interval. Wording in 5h.
9. **§9, framing** (5a, 5d): four parameters against three record components, so M is singular at every point of
   the family; "open case" → "open question"; "nothing of that order" is about values at θ*.
10. **§10, the regular regime** (6c): add "θ* the only point of its fibre" and compactness or a neighbourhood.
11. **§10, "order one on 𝒜_ρ and 1/ε off it"** (6d): add Proposition 4 (ii)'s hypotheses; false in the note's own
    system at interval 1. Wording in 6d.
12. **§10, the singular regime** (6g): p ≤ ½; a power needs analyticity; the Newton polygon is proved in one family;
    Andrews and Cheng belong to the limits that do not commute; "no quantity of the regular geometry" → values at
    θ*. Wording in 6g. With it "two models … differ in p" (5i) and "For the paper" (6g).
13. **§10, the anchored modulus as "the spread"** (6b): the factors 2. Wording in 6b.
14. **§10, "|g∘φ − g| is at most the claim's spread at that cost"** (6m): the anchor moves with θ; uniformly it is
    the global modulus. Wording in 6m.
15. **§10, "tangential quantity (the curvature F)"** (4i), **"below resolution"** (2h), **"machine-checked"** (6e),
    **"For one record there is no loop"** (6q). Wording at each.
16. **Hub H2**: "with every Λₖ injective" (item 7).
17. **Hub H5**: g differentiable near θ; the normal form needs a complete target; the information theorems need a
    finite-dimensional domain; cite `constantRank_reduction` for the slices.
18. **Hub H11**: the middle identity is not a named theorem; `leaky_condition_number` is not the displayed split.
19. **Hub, "The propositions as corollaries"**: the five gaps of item 7. **Hub, Setting and Reading**: mark
    "ker I ⊆ ker J" and "their orbits are the local fibres" ⟦HAND⟧.

## Could not check

- **Sources, unread here:** Cox and Reid 1987 and de Sá 2026 (the reader's account in `READS` was used); Amari 1985;
  Bates and Watts 1980; O'Neill 1966 (my attribution in 4a and 6o is from memory); Kouchnirenko, Kuo; Rotnitzky et
  al. 2000; Watanabe 2009 (the convention "volume of order U^{2λ}"); Andrews and Cheng (only the paper's footnote);
  Mariucci, Property 3.1; Lehmann's theorem; Besse ch. 9 (the definition of the canonical variation in 1k is from
  memory).
- **Lean:** nothing was compiled. The cards' compile and axiom reports are taken as written. `LeakGeometry.lean`,
  `ReductionHub.lean` and `LocalFibres.lean` were read through their cards; the older names through the source,
  statements only.
- **The note's scripts not rerun:** `curvature_linear_pair.py`, `size_of_loop_shift.py` (their numbers were reproduced
  by another route), `second_route_time_domain.py`, `curvature_identity_check.py`. `volume_against_spread.py` was
  rerun at one row only.
- **Holonomy:** integrated at one point (γ = 10, interval 1) and one loop shape. The other three points rest on the
  first-order formula.
- **My own hand statements with no second reader:** 1k (the limit distance is measured by A); 2e (Ĩ_k under a change
  of fibre coordinate); 2f (the count for the fine record); 3d; the second derivation in 4a; 4f (α-flat structures;
  expectation coordinates not run); 6g (p ≤ ½; the analytic case is from memory of Łojasiewicz's inequality); 6c's
  corrected statement (ω_g = κ_g U(1 + o(1)) under uniqueness and compactness) was not proved here.
- **Seam A:** its statements (A0)–(A5) were used as written, with its second read; the Newton-polygon condition
  outside the exact family remains unverified.
- **The paper's proofs** were not checked; the paper was used as text for §10 and the hub.
- **Hub:** "ker I ⊆ ker J" in general; "the Markov reduction's further directions are near-null" (example C).

## Count by verdict

Counted over the lettered entries of items 1 to 6′ and the bullets of item 7 (an entry with several parts is counted
once, by its worst part).

- **FALSE: 4 entries, 5 statements.** 1e; 5h (two statements: the correction formula and "As predicted"); 6c; 6d.
- **GAP: 27.** 1f, 1i, 1k; 2e, 2f, 2h; 3d; 4b, 4i; 5a, 5d (title), 5i; 6b, 6e, 6f, 6g, 6j, 6m, 6q; hub: Setting, H2,
  H5, H11, H12 with the leak sentence, corollaries, examples (Lean weaker than the sentences), Reading.
- **CONFIRMED: 44.** 1a, 1b, 1c, 1d, 1g, 1h, 1j; 2a, 2b, 2c, 2g; 3a, 3b, 3c; 4a, 4c, 4d, 4e, 4f, 4g, 4h; 5b, 5c, 5e,
  5f, 5g; 6a, 6h, 6i, 6k, 6l, 6n, 6p; 6′ (three entries); hub: H1, H3, H4, H6, H7, H8, H9, H10.

Not counted: 2d, 6o, 6′'s normal-subgroup entry, the asides.
