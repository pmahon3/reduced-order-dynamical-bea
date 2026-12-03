reviewed: false

# Conjecture 1 against Khasminskii–Yin 2004 and Bakhtin–Kifer 2004, 2026-12-03

The paper is not edited. Both sources were read in full from the shelf PDFs (`notes/literature/pdf/`) with `pdftotext -layout`. The cited pages were checked against rendered page images: KY pp. 1544–1546, BK pp. 157 and 173.
Scripts are in `notes/conj1/`:
- `ky_recipe_linear.py`
- `ky_general_1d.py`
- `linear_finite_T.py`
- `linear_offnu.py`

Hand mathematics by the LLM is flagged ⟦HAND⟧. Source text is quoted as data, at most two sentences per passage.

This note supersedes the [SNIPPET] entries for both papers in `STEP2_ASSUMED_ITEMS_2026-12-03.md`, item 2.

## Outcome

**OWNED UNDER OTHER HYPOTHESES, by Khasminskii–Yin (KY), Theorem 4.3 with n = 1.**
- KY prove an expansion of the backward Kolmogorov equation with error O(ε²), uniform on [0,T] × K.
- Its first-order outer term, for an observable of the slow variable and a fast start drawn from ν, is the O(ε) part of eq:leff. That identification is mine ⟦HAND⟧. It was checked symbolically and on the linear pair.
- The gap:
  - both state spaces are compact manifolds;
  - the fast diffusion is nondegenerate;
  - the coefficients are C^∞;
  - the noises are independent;
  - the horizon is finite, and the result covers one-time marginals only.
- Example A lies outside: it has x ∈ ℝ, a deterministic fast sector, and its check is on the stationary density.
- KY never write a corrected generator. They give u₀ + εu₁ + initial layers.

**Bakhtin–Kifer (BK): does not own it.** BK prove a pathwise (L²) diffusion approximation. Its diffusion matrix matches ⟨F⊗Φ⟩^sym + D when the slow noise is O(√ε) and the noises are independent. Its error, E sup d² ≤ Cε^{1+δ} with δ < (18+8n)⁻¹, cannot fix an O(ε) drift. BK say their operator is not unique.

## 1. Khasminskii, Yin, SIAM J. Math. Anal. 35(6):1534–1560 (2004)

### Setting (§2, pp. 1536–1537)
Swap of letters: KY's fast variable is X ∈ K_r and their slow variable is Y ∈ K_d. Below, "fast" and "slow" refer to roles, not letters.
- **System (1.1), p. 1534:** dX = ε⁻¹b₁dt + ε^{-1/2}σ₁dw₁ (fast), dY = b₂dt + σ₂dw₂ (slow), with w₁ and w₂ independent. This is the **averaging scaling**, with O(1) slow noise. The generator (2.1) is ε⁻¹L₁ + L₂, where L_ℓ = a_ℓ:∇² + b_ℓ·∇ and a_ℓ = σ_ℓσ_ℓᵀ/2 (2.5), p. 1537.
- **Slow noise:** allowed, may be degenerate, a₂ ≥ 0 (2.6), and **may depend on the fast variable**.
- **Coefficients:** all may depend on both variables. The fast generator must be nondegenerate, a₁ > 0 (2.6). There is no cross-diffusion term. §5.3(b), p. 1558, mentions one at order ε^{-1/2} as an extension without proof.
- **Spaces:** both are compact connected C^∞ Riemannian manifolds (p. 1536). "we assume that these manifolds are connected and compact throughout the paper." Remark 2.1 says compactness of the slow space gives bounds uniform in y. KY say that whole-space versions need extra ergodicity conditions they do not impose (p. 1537).
- **Smoothness:** condition (A): c, f, φ, a_ℓ and b_ℓ are C^∞ on K (p. 1537).
- **Horizon:** finite, [0, T]. Nothing is said about stationarity.

### Statement
- **Theorem 3.9 (p. 1550):** the terms uᵢ and vᵢ of (2.8), i = 0, …, n+1, can be constructed. Each uᵢ is C¹ in t and C² in (x, y), and |vᵢ(τ,x,y)| ≤ c₁e^{−c₂τ}.
- **Theorem 4.3 (p. 1553):** "Assume (A) holds. Then for the asymptotic expansions constructed in Theorem 3.9, sup_{(t,x,y)∈[0,T]×K} |e_{ε,n}(t,x,y)| = O(ε^{n+1})."
  - e_{ε,n} = u₀ + Σ_{i≤n} εⁱuᵢ + Σ_{i≤n} εⁱvᵢ(t/ε) − u^ε, by (2.9), p. 1537.
  - u^ε solves the backward equation (2.4) for E_{x,y}φ(X_t,Y_t), with c = f = 0.
- **Error order:** O(ε²) at n = 1, uniform in (t, fast start, slow start) on [0,T] × K.
- **First-order term (§3.4, pp. 1544–1546):**
  - (3.34): L₁u₁ = Ψ₀ = (L̄₂ − L₂)u₀ when c = f = 0.
  - (3.35)–(3.36): u₁ = U₁(t,y) + ũ₁, with ⟨ũ₁⟩_µ = 0.
  - (3.40): ∂ₜU₁ = L̄₂U₁ + Ψ̃₁.
  - (3.41): Ψ̃₁ = ∫ L₂ũ₁ µ dx.
  - (3.42): U₁(0,y) = ∫₀^∞ds ∫ L₂v₀(s) µ dx.
  - (3.37): v₁ solves ∂_τv₁ = L₁v₁ + L₂v₀, with v₁(0) = −u₁(0).
- **What KY do not state:** a corrected generator, a corrected transition density, or any explicit formula for Ψ̃₁ in terms of the coefficients. §5 (pp. 1554–1557) gives only O(1) consequences (5.1)–(5.2) and Proposition 5.1. Example 5.4 and Proposition 5.6 treat only the case φ̄ = 0, where U₁ is the leading term.

### Translation into the conjecture's notation ⟦HAND⟧
Map: KY Y → x (slow), KY X → z (fast), L₁ → L₀ (fast generator at frozen x), L₂ → F·∇ + DΔ, µ(·|y) → ν_x. Take φ = f(x), an observable of the slow variable only. Then:
1. φ has no fast part, so Φ₀ = φ − φ̄ = 0. Hence v₀ ≡ 0 by (3.19), and U₁(0) = 0 by (3.42).
2. If D does not depend on z, (L₂ − L̄₂)u₀ = (F − F̄)·∇u₀. Then (3.34) gives ũ₁ = Φ·∇u₀ with Φ = (−L₀)⁻¹(F − F̄), centred as (3.36) requires.
3. By (3.41), Ψ̃₁ = A u₀, where A g := ⟨(F·∇ + DΔ)(Φ·∇g)⟩. The product rule gives
   A = [⟨F·∇ₓΦ⟩ + D⟨ΔₓΦ⟩]·∇ + [⟨F⊗Φ⟩ + 2D⟨∇ₓΦ⟩]:∇² + D⟨Φ⟩·∇Δ.
   The last term is zero because ⟨Φ⟩ = 0. Only the symmetric parts act on ∇². So A is exactly the O(ε) part of eq:leff.
4. Suppose the fast start is drawn from ν_{x₀}. Then ⟨ũ₁(0)⟩ = 0. Also ⟨v₁(τ)⟩ = ⟨v₁(0)⟩ = −⟨ũ₁(0)⟩ = 0, because v₀ = 0 and L₀ preserves the ν-average. So:
   E f(x_t) = u₀ + εU₁ + O(ε²), where u₀ = e^{tL̄}f, ∂ₜU₁ = L̄U₁ + Au₀ and U₁(0) = 0, uniformly in t ≤ T.
   - This is the first-order Duhamel term of e^{t(L̄+εA)} = e^{tL_eff}.
   - Replacing it by e^{tL_eff}f with an O(ε²) error needs L_eff to generate a smooth semigroup. That holds, for example, when D ≥ c > 0. KY allow a₂ ≥ 0, so the cited form is the Duhamel form.
5. For a fixed fast start z₀, the formula gains ε Φ(x₀,z₀)·∇u₀(t) plus a layer term that is O(e^{−t/ε}). This confirms the ⟦HAND, unverified⟧ candidate in STEP2 item 2, now with KY's bound on compact spaces.
6. **The missing hypothesis is confirmed.** If D = D(x,z), then ũ₁ gains Ψ∂²u₀ with Ψ = (−L₀)⁻¹(D − D̄), and A gains ⟨FΨ⟩∂³ + ⟨DΨ⟩∂⁴. KY's theorem still holds, but the O(ε) operator is not a diffusion generator. A further implicit hypothesis: with a matrix D(x) the terms become ⟨D:∇²Φ⟩ and 2(D∇ₓΦ)^sym. The conjecture's D⟨ΔₓΦ⟩ form needs D to be a scalar multiple of the identity.

`ky_general_1d.py` (sympy, generic F, Φ and D) checks the coefficients in step 3, and the ∂³ and ∂⁴ terms in step 6.

### Term by term

| Conjecture term | KY first-order term (via (3.41)) | Status |
|---|---|---|
| ε⟨F·∇ₓΦ⟩·∇ | ⟨F·∇(Φ·∇u₀)⟩, first-derivative part | agrees |
| εD⟨ΔₓΦ⟩·∇ | ⟨DΔ(Φ·∇u₀)⟩, first-derivative part | agrees (D independent of z, scalar) |
| ε⟨F⊗Φ⟩^sym:∇² | ⟨F·∇(Φ·∇u₀)⟩, second-derivative part | agrees |
| 2εD⟨∇ₓΦ⟩^sym:∇² | ⟨DΔ(Φ·∇u₀)⟩, cross term | agrees |
| (none) | D⟨Φ⟩·∇Δu₀ | zero, since ⟨Φ⟩ = 0 |
| (none, by hypothesis) | ⟨FΨ⟩∂³, ⟨DΨ⟩∂⁴ when D depends on z | absent from the conjecture; needs D independent of z |
| (none) | εΦ(x₀,z₀)·∇u₀ and the layer εv₁(t/ε) | average to zero for z₀ ~ ν_{x₀} |

### Linear pair ⟦HAND⟧ plus exact computation
The pair is dx = (−κx + bz)dt + √(2D)dW, dz = −ε⁻¹(z − ax)dt + √(s/ε)dW′.
- Fast generator at frozen x: L₀ = −(z − ax)∂_z + (s/2)∂_z². Invariant law: ν_x = N(ax, s/2).
- F̄ = −(κ − ab)x, Φ = b(z − ax), ∇ₓΦ = −ab, ΔₓΦ = 0.
- From (3.41): ⟨F·∇ₓΦ⟩ = ab(κ − ab)x, and ⟨F⊗Φ⟩ + 2D⟨∇ₓΦ⟩ = b²s/2 − 2abD.
- So L_eff = −(κ − ab)(1 − εab)x∂ + [D + ε(b²s/2 − 2abD)]∂².
- Stationary variance to O(ε): (2D − 2Dabε + b²sε)/(2(κ − ab)). This equals the exact value found in STEP2 item 2.

The linear pair is not compact, so these checks test the formula, not KY's theorem. D⟨ΔₓΦ⟩ is zero on this pair.

`ky_recipe_linear.py` uses generic κ = 2.3, a = 0.7, b = 1.3, D = 0.6, s = 0.9, with T = 1.3 and x₀ = 0.8.
- It solves (3.34) symbolically: the residual is 0 and ⟨ũ₁⟩ = 0.
- Ψ̃₁ − A_conj u₀ = 0 for a generic cubic u₀.
- It integrates u₀ and U₁ for φ = x². It compares with the exact Gaussian E x_T², with z₀ ~ ν_{x₀}.

| ε | error of averaging | error of KY, n = 1 |
|---|---|---|
| 0.02 | −3.24e−3 | +1.32e−4 |
| 0.01 | −1.65e−3 | +3.38e−5 |
| 0.005 | −8.35e−4 | +8.54e−6 |
| 0.0025 | −4.19e−4 | +2.15e−6 |

The KY error falls by a factor of 4 per halving of ε, so it is O(ε²). The averaging error is O(ε).

Off-ν start (z₀ = ax₀ + 0.37), φ = x: u₀ + εU₁ alone has error O(ε). Adding εũ₁ = εΦ(x₀,z₀)∂u₀ gives an O(ε²) error: 1.10e−4, 2.79e−5, 7.03e−6 and 1.76e−6.

`linear_finite_T.py` uses κ = 2, a = b = 1, D = 0.5, s = 1 and t = 1.
- e^{tL_eff} has an O(ε²) error in both mean and variance (6.3e−4 down to 2.3e−6 for the mean).
- Averaging has an O(ε) error.
- A direct transcription of Pavliotis–Stuart Result 11.1 also has an O(ε) error. That transcription has diffusion D + ε⟨(F−F̄)⊗Φ⟩ and none of the F̄⟨∇Φ⟩ or D terms.

An earlier `linear_offnu.py` run showed ε³-like decay at a = b = d = x₀ = 1. With generic values the decay is ε², so the faster decay was a special cancellation. Do not quote the ε³ rate.

## 2. Bakhtin, Kifer, PTRF 129:157–181 (2004)

### Setting (§1–2, pp. 157–159)
- **System (1.1), p. 157, in fast time:** dx = εv dt + ε Σuᵢ∘dwⁱ, dy = b dt + Σaᵢ∘dwⁱ, both driven by one Brownian motion w.
  - In slow time z_ε(t) = x_ε(t/ε), this is the **averaging scaling** with slow noise of amplitude √ε, so D = O(ε).
  - Slow and fast noise may be correlated.
- **Coefficients:** v, uᵢ, b and aᵢ depend on (x, y, ε).
- **Spaces:** Y compact. The aᵢ(x, y, 0) span T_yY, which makes the fast motion nondegenerate.
  - X is a Riemannian manifold.
  - v and uᵢ vanish outside a compact X₀. BK say this relaxes to linear growth (p. 159, start of §4).
- **Smoothness:** C^{N+1} with N ≥ 6 (p. 159).
- **Horizon:** finite, [0, T].

### Statement
- **Theorem 2.1 (pp. 159–160):** on a richer probability space there is a diffusion r_ε solving (1.6), dr = B̄dt + εη dt + √ε σ dw̃, with E sup_{t≤T} d²(z_ε(t), r_ε(t)) ≤ Cε^{1+δ} (1.7). BK state the range of δ as "(1.7) holds true with any δ < (18 + 8n)^{-1}" (p. 159).
  - σσ* = a(x), from Proposition 3.13 (p. 172).
  - Proposition 3.14, (3.42), p. 173: a = Ā[Σuᵢ⊗uᵢ + B̃⊗Ṽ + Ṽ⊗B̃ + cross terms in uᵢ and ∇_yṼ aᵢ], with Ṽ = ∫₀^∞ A₀ᵗ B̃ dt. Here Ṽ = (−L₀)⁻¹B̃ = Φ.
  - B in (1.3) includes the Stratonovich term ½Σ(duᵢ/dy)aᵢ.
- **Corollary 2.2 (p. 160):** a Gaussian fluctuation result at order √ε, with E sup|z_ε − z̄ − √ε g|² ≤ Cε^{1+δ}.
- **Error order:** pathwise distance of order ε^{(1+δ)/2} with (1+δ)/2 < 1. This is coarser than O(ε).

### Term by term
The generator of r_ε is B̄·∇ + εL, where L = ½∂(a∂) in divergence form (2.2). Its second-order coefficient is εa/2. For independent noises the cross terms of (3.42) vanish, and:

| Conjecture term | BK | Status |
|---|---|---|
| D + ε⟨F⊗Φ⟩^sym | εa/2 = εΣ⟨uuᵀ⟩/2 + ε⟨B̃⊗Φ⟩^sym | agrees, with D = εΣuuᵀ/2 |
| ε⟨F·∇ₓΦ⟩·∇ | absent | the εη drift (4.2) is the divergence-form convention of the chosen L |
| εD⟨ΔₓΦ⟩·∇ | absent | O(ε²) in BK's scaling |
| 2εD⟨∇ₓΦ⟩^sym | absent | O(ε²) in BK's scaling |

- BK on the operator: "there exists a (not unique) second order elliptic differential operator L on the manifold X with a prescribed symbol" (p. 160).
- In the proof, the η contribution R̃^ε is bounded by Cε and treated as error, (4.9), p. 176.
- So BK own the O(√ε) fluctuation structure and the diffusion matrix. They do not own the O(ε) drift.

## 3. Verdict
**OWNED UNDER OTHER HYPOTHESES.**
- **Owner:** Khasminskii–Yin 2004, Theorem 4.3 (p. 1553) with n = 1. The first-order term is given by (3.34)–(3.36) and (3.40)–(3.42) (pp. 1544–1546).
- **Their hypotheses:**
  - both state spaces are compact connected C^∞ manifolds;
  - the fast generator is nondegenerate;
  - the coefficients are C^∞;
  - the noises are independent, with no cross-diffusion;
  - the horizon is finite and only one-time marginals of E φ are covered.
- **What I add:** the identification of their first-order term with eq:leff ⟦HAND⟧. It needs:
  - an observable of x alone;
  - z₀ ~ ν_{x₀};
  - D independent of z and isotropic (a scalar).
  
  The switch from the Duhamel form to e^{tL_eff} needs D bounded below.
- **Gap to the paper's uses:**
  - Example A has x ∈ ℝ, which is not compact.
  - Its fast sector is deterministic, which breaks a₁ > 0.
  - Its check is on the stationary density, which is not a finite-horizon claim.
  - The linear pair is Gaussian on ℝ².
- **Status in the paper:** the conjecture cannot become a cited statement for Example A. It can cite KY for the compact case and name the gap.
- **Bakhtin–Kifer:** not an owner. They own the O(ε) diffusion term only, in a coarser pathwise sense and with small slow noise.

## 4. Proposed repair of core.tex (not applied)
I keep the `conjecture` environment and the label `conj:leaky`, so lines 539, 645 and 703 stay true. Each old string has `count == 1` in core.tex. The counts were re-checked at the end of this session.

**Edit 1 (hypotheses in the conjecture).**
Old:
```
Let the slow equation carry noise $D$ and let $\Phi=(-L_0)^{-1}(F-\bar F)$ be the centred solution of the Poisson equation of the fast generator at frozen $x$.
```
New:
```
Let the slow equation carry noise $D$, a scalar function of $x$ alone, independent of the fast noise, and let $\Phi=(-L_0)^{-1}(F-\bar F)$ be the centred solution of the Poisson equation of the fast generator at frozen $x$.
```

**Edit 2 (the paragraph after it).**
Old:
```
The method is that of \textcite[Ch.~10--11]{pavliotis2008}: Result~10.1 and the cell problem (11.3.1), one order up. The error bound at this order is not reproduced, which is why it stays a conjecture.
```
New:
```
The method is that of \textcite[Ch.~10--11]{pavliotis2008}: Result~10.1 and the cell problem (11.3.1), one order up. On compact state spaces the error bound exists in another form. \textcite[Thm~4.3, with (3.34) and (3.40)--(3.42)]{khasminskii2004} expand the backward equation of the full system in powers of $\epsilon$, with error $O(\epsilon^{n+1})$ uniform on $[0,T]$. Take $n=1$, an observable $f$ of $x$ alone and $z(0)\sim\nu_{x(0)}$. Then $\mathbb{E}f(x_t)=u_0+\epsilon U_1+O(\epsilon^2)$, with $u_0=e^{t\bar L}f$, $\bar L=\bar F\cdot\nabla+D\Delta$ and $\partial_tU_1=\bar LU_1+Au_0$, $U_1(0)=0$, where $Ag=\langle(F\cdot\nabla+D\Delta)(\Phi\cdot\nabla g)\rangle$. By the product rule and $\langle\Phi\rangle=0$, $A$ is the part of \eqref{eq:leff} of order $\epsilon$; with $D$ bounded below this is $e^{tL_{\mathrm{eff}}}f$ to $O(\epsilon^2)$. Their hypotheses are compact manifolds for $x$ and for $z$, a nondegenerate fast diffusion, smooth coefficients and a finite horizon. Example A has $x$ on the line and a deterministic fast sector, and its check is on the stationary density. That is why it stays a conjecture. If $D$ depends on $z$ the same expansion gives terms of third and fourth order, and the slow law is not a diffusion at this order. \textcite[Thm~2.1, Prop.~3.14]{bakhtin2004} find the diffusion $D+\epsilon\langle F\otimes\Phi\rangle^{\mathrm{sym}}$ in a pathwise approximation with slow noise of amplitude $\sqrt\epsilon$; their error, $\epsilon^{1+\delta}$ in mean square, leaves the drift at this order open.
```

**Bib entries needed in refs.bib** (neither key exists):
```
@article{khasminskii2004,
  author  = {Khasminskii, R. Z. and Yin, G.},
  title   = {On Averaging Principles: An Asymptotic Expansion Approach},
  journal = {SIAM Journal on Mathematical Analysis},
  volume  = {35},
  number  = {6},
  pages   = {1534--1560},
  year    = {2004},
  doi     = {10.1137/S0036141002403973}
}
@article{bakhtin2004,
  author  = {Bakhtin, Victor and Kifer, Yuri},
  title   = {Diffusion approximation for slow motion in fully coupled averaging},
  journal = {Probability Theory and Related Fields},
  volume  = {129},
  pages   = {157--181},
  year    = {2004},
  doi     = {10.1007/s00440-003-0326-7}
}
```

**Optional:** the next sentence of the paper ("It passes three checks…") can stay as it is. To place the checks, add one clause: the linear pair and Example A both lie outside KY's compact setting.

## Smallest case still open
- The noisy Example A on ℝ with a nondegenerate fast sector: for example an OU fast variable, either confined or periodised in z, with x on a circle. On the torus, KY plus the ⟦HAND⟧ identification already cover it.
- The step from KY to the line needs a non-compact version of KY with ergodicity conditions. Pardoux–Veretennikov 2001 is KY's ref. [23], on the Poisson equation in ℝⁿ. It is a lead, not read.
- The stationary version (O(ε) invariant density) is not covered by either source.

## Bearing on the why
A local view, the averaged slow law, is correct to leading order. Its first correction is now owned as a statement about one-time marginals on compact spaces. Which slow-noise terms appear depends on whether the slow noise depends on the hidden coordinate. If it does, the corrected local view is no longer a diffusion at all.
