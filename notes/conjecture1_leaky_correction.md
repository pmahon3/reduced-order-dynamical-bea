# Conjecture 1 (the leaky correction): derivation, checks, status
2026-11-20. Batch declared with the user: Conjecture 1 before the non-reversible question.

## Setting
Slow `dx = F(x,z) dt + sqrt(2D) dW_x`, fast `dz = ε⁻¹ G(x,z) dt + ε^{-1/2} Σ^{1/2} dW_z`.
Generator `L = ε⁻¹ L₀ + L₁`, `L₁ = F·∇ₓ + D Δₓ`; `ν_x` invariant for `L₀` at frozen `x`; `F̄(x) = ⟨F(x,·)⟩_{ν_x}`;
`Φ = (−L₀)⁻¹(F − F̄)` the centred solution of the Poisson equation at frozen `x` (vector valued).

## Expansion ⟦HAND, formal⟧
`u = u₀ + ε u₁ + ε² u₂` in `∂ₜu = Lu`.
- O(ε⁻¹): `L₀u₀ = 0` ⇒ `u₀ = u₀(x,t)`.
- O(1): `L₀u₁ = ∂ₜu₀ − L₁u₀`; solvability `∂ₜu₀ = F̄·∇u₀ + DΔu₀`; `u₁ = Φ·∇u₀ + ũ₁(x,t)`.
- O(ε): `L₀u₂ = ∂ₜu₁ − L₁u₁`; solvability `∂ₜũ₁ = ⟨L₁(Φ·∇u₀)⟩ + L̄₁ũ₁` with
  `⟨L₁(Φ·∇u₀)⟩ = ⟨F·∇ₓΦ⟩·∇u₀ + ⟨F⊗Φ⟩:∇²u₀ + D⟨ΔₓΦ⟩·∇u₀ + 2D⟨∇ₓΦ⟩:∇²u₀`
  (the term `⟨Φ⟩·Δ∇u₀` vanishes; note `⟨∇ₓΦ⟩ ≠ ∇ₓ⟨Φ⟩ = 0` because `ν_x` depends on `x`).
Hence, to O(ε),
`L_eff = [F̄ + ε(⟨F·∇ₓΦ⟩ + D⟨ΔₓΦ⟩)]·∇ + [D + ε(⟨F⊗Φ⟩ˢʸᵐ + 2D⟨∇ₓΦ⟩ˢʸᵐ)]:∇²`.
Method: Pavliotis–Stuart, Multiscale Methods, Ch. 10–11 (their homogenised drift `⟨f₀·∇ₓΦ⟩` is the same
corrector term one order up); the rigorous error bound at this order is not reproduced here.

## Checks (all passed 2026-11-20)
1. **Linear slow–fast OU, exact (sympy, `check_averaging_correction.py`).** `dx = (−κx + bz)dt + √(2D)dW`,
   `dz = −γ(z − ax − u)dt + √σ² dW'`. Slow noise only: exact `P_xx = D(γ+κ−ab)/((κ−ab)(γ+κ)) = D/(κ−ab)·(1 − ab/γ + O(γ⁻²))`;
   formula: `D_eff/rate` with `D_eff = D(1 − 2ab/γ)` (cross term) and `rate = (κ−ab)(1 − ab/γ)`: equal through relative
   O(1/γ). Without the cross term `2D⟨∂ₓΦ⟩` the O(1/γ) correction has the wrong sign (`+ab/γ`). Fast noise only: leading
   `b²σ²/(2γ²(κ−ab))` = `M/rate` confirms `M = ⟨FΦ⟩`; the relative O(1/γ) term needs the O(ε²) diffusion and is not claimed.
2. **Example A, deterministic fast sector.** `Φ = −bx(z−h₀)/γ`, `⟨F∂ₓΦ⟩ = ẋ₀·2abx²/γ` = eq:correction of the paper.
3. **Example A with slow noise σ, Monte Carlo of the full system (`check_exampleA_density.py`; Euler–Maruyama, dt 2e-3,
   400 paths × 400 time units after burn-in, 3.2e6 samples).** Formula: `f = ẋ₀(1+2abx²/γ) + 3abσ²x/γ`,
   `D_eff = (σ²/2)(1+2abx²/γ)²`, `π ∝ (1/D_eff)exp(∫f/D_eff)`.
   γ=10: ⟨x²⟩ MC 0.8722±0.0018; π_gen 0.8614; π₀ (no correction) 0.8702; π_old 0.8751. L1 to histogram 0.019 / 0.083 / 0.168.
   γ=30: MC 0.8710±0.0017; π_gen 0.8691; L1 0.0087 / 0.031 / 0.061.
   The π_gen residual falls ≈ 1/γ² (next order). **π_old, the formula used until today in the leak figure and in §3.3
   (`+abσ²x/γ`, constant σ), is refuted: worse than no correction.**
4. **Itô-slaving route reproduces the drift:** `abσ²x/γ` from Itô's correction of `d(ax²)`, `2abσ²x/γ` from the Wong–Zakai
   correction of the filtered fast noise, which is correlated with the slow noise; noise amplitude `σ(1 + 2abx²/γ)`.

## Reduced effect at O(ε)
`Δ_d = ∂_h|₀` of the coefficient fields of `L_eff^h`. O(1): Proposition 5 (`β Cov_{ν_x}(F,V)` for a tilt). O(ε):
`∂_h[⟨F·∇ₓΦ_h⟩_h + D⟨ΔₓΦ_h⟩_h]` and `∂_h` of the diffusion fields; contains `∂_h(−L₀^h)⁻¹ = (−L₀)⁻¹L₀'(−L₀)⁻¹`
with `L₀' = ∇_zV·∇_z` for a tilt: the fast sector's time-integrated correlations and their response (its kinetics).

**Example A.** `Φ`, `∇ₓΦ`, `ΔₓΦ` do not depend on the input `u` (it enters only through the slaved position), so
`Δ_d = ∂_uF̄·(1 + 2abx²/γ) = −bx(1 + 2abx²/γ)` (Lean `ReductionExamples.exampleA_leaky_effect`), coefficients
`(−b, −2ab²/γ)` on `(x, x³)`. The record at O(1/γ) identifies `ε₀, ab, ab/γ` (coefficients of x, x³, x⁵; also `D_eff`),
so γ leaves the kernel of the reduction. The response's new coefficient is `(ab/γ)·b`: identified iff `b` is, and `b` is not.
**Two readings of the gap at O(ε) (advisor check 2026-11-20; NO reversal).** Relative to the ε = 0 reduction
ρ = (ε₀, ab), which is what eq:gapformula uses, ker Dρ still contains e_γ while ∂_γΔ_d ≠ 0 at O(1/γ): e_γ enters the
gap, so the conjecture's clause "the gap moves by O(ε) with it" is literally true in A. Relative to the leak-resolving
record (the O(ε) reduction, which identifies ab/γ), e_γ has left the kernel and the gap is the scaling direction at both
orders. The paper states both; the second presumes a record long enough to resolve the leak (§3.3). An earlier draft of
this note called the clause FALSE; that used the second reading only, and is withdrawn.

## Pre-registered gate: Monte Carlo term isolation (written before running)
The first Monte Carlo run above had no pre-registered gate and its two alternatives each differed from the formula in
both drift and diffusion. Candidates at γ=10 (and 30): π₀; (c=1, D const) [old]; (c=3, D const); (c=1, D_eff);
(c=2, D_eff); (c=3, D_eff) [formula], where c is the coefficient of abσ²x/γ in the drift.
Prediction: (c=3, D_eff) has the smallest L1 and the closest ⟨x⁴⟩; among the D_eff candidates the L1 ranking is
(3) < (2) < (1); (c=3, D const) is worse than (c=3, D_eff). Outcome recorded below after the run.

**Outcome (run 2026-11-20).** L1 to histogram, γ=10: π₀ 0.083; (1,const) 0.168; (3,const) 0.205; (1,eff) 0.077;
(2,eff) 0.048; (3,eff) 0.019. γ=30: 0.031; 0.061; 0.074; 0.026; 0.015; 0.0087. ⟨x²⟩ at γ=10 (MC 0.8722±0.0018):
(3,eff) 0.8614, (3,const) 0.9124, (1,eff) 0.8261. Fired as predicted on L1 (smallest for (3,eff); ranking
(3) < (2) < (1) among D_eff; (3,const) far worse, in fact the worst of all, so the diffusion cross term is essential).
The sub-clause "closest ⟨x⁴⟩" failed in letter: (3,const) matched ⟨x⁴⟩ marginally better (1.019 vs 0.987 against MC
1.008 at γ=10) while being wrong in ⟨x²⟩ and in shape; a single moment was a poor criterion and is withdrawn as one.

## Relocated question
Smallest case the hand argument does not reach: noisy fast sector, slow field nonlinear in `z`, tilt that changes the fast
stiffness rather than the slaved position. Then `∂_hΦ_h ≠ 0` and the O(ε) response involves the response of the fast
relaxation time, which the record sees only through `⟨F⊗Φ⟩`. Pre-register a gate before running anything.

## Relocated question, taken up 2026-11-20 (user: "proceed with open items"): C as a fast sector
Hand analysis before any computation. Two obvious constructions collapse: (a) a nonlinear slow field with a stiffness
tilt of a one-dimensional fast OU makes the O(ε) record identify every parameter (x, x⁵, x⁹ drift coefficients and x², x⁶
diffusion coefficients pin ε₀, a, b, γ), so the fibre is empty; (b) a push on a hidden coordinate of an autonomous fast
sector shifts only the fast mean, so Δ⁽¹⁾ = 0. The case that does not collapse: slow ẋ = ε₀x − b x z₁ (+ slow noise)
with the AUTONOMOUS two-dimensional fast OU dz = −ε⁻¹Γz dt + ε^{-1/2}B dW, Γ = [[α,κ],[κ′,δ]], Σ = diag(σ₁²,σ₂²) (C's
process, not driven by x). Then F̄ = ε₀x (⟨z₁⟩ = 0): the fast sector is invisible at ε = 0. At O(ε): F − F̄ = −bxz₁,
Φ = −bx(−L₀)⁻¹z₁, ⟨F∂ₓΦ⟩ = b²x τ₁, ⟨FΦ⟩ = b²x²τ₁, D-terms vanish, where τ₁ = ∫₀^∞⟨z₁(t)z₁(0)⟩dt = (Γ⁻¹P)₁₁ = S₁₁(0)/2.
So the O(ε) record identifies exactly ε₀ and b²τ₁. Interventions: push on z₁: Δ⁽⁰⁾ = −b(Γ⁻¹)₁₁x, Δ⁽¹⁾ = 0 (correlations
unchanged by a mean shift). Tilt of the hidden rate δ: Δ⁽⁰⁾ = 0 (the mean stays 0), Δ⁽¹⁾ = b²∂_δτ₁ on (x, x²).
Closed form: S₁₁(0) = (δ²σ₁² + κ²σ₂²)/(αδ − κκ′)², ∂_δS₁₁(0) = [2δσ₁²(αδ−κκ′) − 2α(δ²σ₁² + κ²σ₂²)]/(αδ−κκ′)³.
**Pre-registered gate (before running `check_leaky_gap.py`):** at C's base point (1,2,1,0.5,1,1) and its α–δ mate
(1.5,1.5,1,0.75,1,√2.75): τ₁ = 10/9 = 1.1111 at both (same O(ε) record for equal b); ∂_δτ₁ = −16/27 = −0.5926 at the base
and −14/9 = −1.5556 at the mate (finite differences must agree with the closed form). If so: the tilt's reduced effect is
0 ∈ 𝒜 at ε = 0 (gap empty) and b²∂_δτ₁ ∉ 𝒜_ε at O(ε) (gap contains the trade), under both readings; and the direction is
genuine (the trade changes the hidden dynamics), not a reparametrisation of the hidden coordinates.
**Outcome (run 2026-11-20, `check_leaky_gap.py`): fired exactly.** τ₁ = 1.1111 = S₁₁(0)/2 at both points; ∂_δτ₁ =
−0.5926 (base) and −1.5556 (mate), finite differences = closed form. So with C as the fast sector, a tilt of the hidden
rate δ has an identified (zero) reduced effect at ε = 0 and a non-identified one at O(ε): the gap moves at O(ε) along a
genuine direction, under both readings. Lean: `integrated_autocov_symmetric_part` (Γ⁻¹P + (Γ⁻¹P)ᵀ = Γ⁻¹ΣΓ⁻ᵀ) and the
two-point arithmetic `exampleC_fast_sector_points`.

## §3.3 consequence (information about γ)
With the corrected drift the γ-derivative is `−(2abx²ẋ₀ + 3abσ²x)/γ²` (Lean `drift_deriv_gamma_noise` with c = 3abσ²).
The drift's share of the Fisher information is `T·E_π[(∂_γf)²/(2D_eff)] = O(T/γ⁴)`; the effective diffusion also depends
on γ, and how much of that a record resolves depends on its time resolution (a record finer than 1/γ sees the filtered
fast fluctuations directly). The figure shows the drift's share.

## Owners (scout + fetch agent, 2026-11-20; HTML versions read, not PDFs; nothing claimed)
- Pavliotis–Stuart 2008: Ch. 10 averaging, Ch. 11 homogenisation (corrector drift), Ch. 17–18 rigorous. Chapter numbers
  from a table of contents, book not read.
- Wouters–Gottwald, Proc. R. Soc. A 2019 (arXiv:1708.06984): Edgeworth expansion of the transition density at finite ε,
  homogenisation scaling; eq. (17) drift `F = ⟨f₁⟩ − ⟨f₀L₀⊥⁻¹∂ₓf₀⟩ − ⟨(g₁∂_y)L₀⊥⁻¹f₀⟩`; no corrected SDE.
- Wouters–Lucarini, J. Stat. Mech. 2012 (arXiv:1110.6113): coupling expansion, not time-scale separation;
  `dX/dt = F_X + M1 (averaging) + M2 (fluctuation) + M3 (memory)` (eq. 32); response to the coupling itself.
- Abramov–Kjerland 2013 (arXiv:1305.0862): response of reduced models to forcing of the SLOW variables; eq. (3.16a)
  `R(t) = −∫h(φᵗ(x,y))ρ(y|x)∂ₓρ̄ dy dx`; three conditions after (3.19): pathwise agreement over the correlation time,
  density `b_A ≈ b̄`, autocorrelations. Bears on the non-reversible question: Example C's fibre satisfies the last two
  and not the first.
- Majda–Gershgorin PNAS 2010/2011: fidelity vs sensitivity (abstract level).
- Not found: the split "static covariance at O(1) + kinetic (time-integrated) correction at O(ε)" for a hidden tilt, or
  any identifiability reading.

## Status
Conjecture 1 → Proposition (formal expansion, cited method, four checks) + corrected Example A + relocated question.
Paper: §2.3 eq:leakynoise added; §3.3 γ-derivative, information density and resolution caveat corrected; §4.3 rewritten;
leak figure recomputed from the verified density. Lean: `exampleA_leaky_effect`, `drift_deriv_gamma_noise` (axioms
propext, Classical.choice, Quot.sound).
