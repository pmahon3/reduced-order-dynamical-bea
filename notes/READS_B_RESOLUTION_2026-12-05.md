reviewed: false

# Reads B: full reads behind the sampling-resolution scout (2026-12-05)

Follows `SCOUT_B_RESOLUTION_2026-12-05.md` §7. The results are in `BLOCKS_REVERSAL_CHECK.md` §4 and
`~/Research/Mathematics/Resolvent_Framework/notes/open_questions/delay_embedding/REDUCTION_MAPPING_C_2026-12-03.md`
(with `REDUCTION_MAPPING_SECOND_READ_2026-12-03.md` §4). Machine-drafted. Hand mathematics is flagged ⟦HAND⟧.

The checks in §§4–6 use scripts written here from the published formulas. They are independent of the notes' code,
and were compared with the numbers the notes record. Their core is in the Appendix, because the run directory
(`/tmp/readsB/scripts/`) does not persist.

Marks:
- [FULL] main text read in full.
- [TARGETED] the named line ranges of the pdftotext output read; the rest grepped.
- [GREP] abstract, conclusions and a full-text grep only.
- [SNIPPET] search result only.
- [NOT READ].

Equation numbers for Brockwell–Lindner are those of the preprint on Lindner's Ulm page.

"Second hidden coordinate" in the brief is, in the notes, the second kernel coordinate u = bc set free (BLOCKS §2).

## 0. The model in the literature's terms

Linear pair (BLOCKS §1): dx = (−a x + b z)dt + √(2D_x)dW₁, dz = −γ(z − c x)dt + √(2γD_z)dW₂, with b = 1,
a = κ + u, c = u, B = D_z, ε = 1/γ.

- **x is a Gaussian CARMA(2,1)** (Brockwell–Lindner 2019, eq. 1.3–1.7).
  - Poles λ₁, λ₂: the roots of z² + (κ + u + γ)z + γκ.
  - Moving-average zero: μ = −√(γ² + γB/D_x).
  - Driving variance: ν² = 2D_x.
  - These follow from the spectrum in BLOCKS §1. The scripts confirm them: c₀ = 1 and 0.916667 at γ = 10 for
    B = 1 and 0, as MAPPING_C records.
- **Expansions** ⟦HAND⟧: λ₁ = −κ + O(ε) and λ₂ = −γ − u − κu/γ + O(γ⁻²).
- **The fast scale is a near-cancelling pole–zero pair** ⟦HAND⟧. The gap is
  λ₂ − μ = −(2uD_x − B)/(2D_x) + O(ε). It stays O(1) while both members sit at O(1/ε).
- **In law, x is a slow OU plus an independent fast OU** whenever the fast weight is positive. Its autocovariance
  is R₁e^{λ₁|τ|} + R₂e^{λ₂|τ|}, with R_j = ν²K_j (BL eq. 1.7), and γ²R₂ → 2uD_x − B ⟦HAND⟧.
  - Checked: γ²R₂ = 1.9997, 1.0000 and 2.4997 at (κ, u, B, D_x) = (1, 1, 0, 1), (1, 1, 1, 1) and
    (0.5, 0.7, 0.3, 2), with γ = 10⁴.
  - So in Aït-Sahalia–Mykland §9's terms, the fast part is OU noise with mean reversion b ≈ γ + u and
    c² = 2bR₂ ≈ 2(2uD_x − B)/γ = O(ε) ⟦HAND⟧.

## 1. Aït-Sahalia–Mykland (NBER w9611, April 2003) [FULL main text, ll. 1–1160; appendices NOT READ]

The open copy is the two-author 2003 working paper. The RFS 2005 published version (with Zhang, 18:351–416) is
paywalled. No open copy was found (NBER page; two guessed author URLs; SSRN returned 403). It is **NOT READ**.

- **Setup (§1, eq. 1.1–1.3).** X = σW is observed with additive noise U. The target is σ². The noise is iid
  in §§1–8.
- **Fisher information against Δ is for (σ², a²) only.**
  - Prop. 2: AVAR_normal(σ̂²) = 8σ³a∆^{1/2} + 2σ²∆ + o(∆) (eq. 4.6). Hence "sample as often as possible".
  - §7, Lemma 1 (l. 808): conditional information under random spacing.
  - Nothing for a rate of the noise.
- **§9, serially correlated noise (ll. 978–1094): the mean-reverting case.** dU = −bU dt + c dZ.
  - (9.1): E[(U_{τi} − U_{τi−1})²] = c²(1 − e^{−b∆})/b = c²∆ + o(∆).
  - Prop. 3 (9.2) gives only the RMSE of the σ̂² that **ignores** the noise. Its bias starts at c² as Δ → 0 and
    falls as Δ grows.
  - The section ends (ll. 1091–1094): "the theorems in the previous sections do not apply to this new situation …
    Thus the analysis would have to be repeated for this new scenario."
  - b and c are fixed nuisances. There is no likelihood for b, no Fisher information for b, and no limit b → ∞ with
    c² ∝ 1/b.
- **What it does own: the mechanism.** By (9.1), the apparent diffusion of returns at interval Δ is
  σ² + c²(1 − e^{−b∆})/(b∆). It runs from σ² + c² (bare, Δ ≪ 1/b) to σ² (effective, Δ ≫ 1/b), bending at
  Δ ~ 1/b.
  - Under the §0 mapping ⟦HAND⟧, this is the same shape as MAPPING_C §3's D_app(τ) ("bare below ε, effective
    above"). Their slow part is Brownian motion; ours is OU.
  - There it appears as the bias of a misspecified estimator, not as information about b.
  - ⟦NOT READ⟧ The empirical name for this curve is the volatility signature plot (Andersen, Bollerslev, Diebold
    and Labys). It is known from memory only.
- **Is our split a special case?** Not of anything in the working paper. Nothing there gives information about the
  noise rate b, at any Δ.
  - Their noise amplitude is free. Ours is tied to the rate (c² ∝ 1/b) through the known slow noise level D_x. That
    tie produces the ε orders.
  - This is conditional on the RFS 2005 version, which may extend §9.

**Aït-Sahalia–Mykland–Zhang, "Ultra high frequency volatility estimation with dependent microstructure noise"**
(CMU tr819, May 2005) [TARGETED: ll. 1–150, 300–390].
- §3.2 fits a noise U + V, with V an AR(1) in tick time, by GMM (ρ ≈ −0.7).
- §4, Assumption 1 makes the noise an exponentially mixing nuisance for TSRV/MSRV estimators of integrated
  volatility.
- No Fisher information. No fast-component rate as target.

## 2. Sampled CARMA

**Brockwell–Lindner 2019, JTSA 40:163–181** (preprint) [FULL].
- **Thm 2.1, Example 2.4.** The Δ-sampled CARMA(2,1) is an ARMA(2,1). Its MA root η and innovation variance σ²
  (eq. 2.4) are in closed form.
- **Remark 2.3.** For complex poles with λ₁ − λ₂ = 2πi/Δ, the sampled CARMA(2,1) is an AR(1).
  - Their example: λ = −1 ± iπ, Δ = 1.
  - This is an owned blind interval, by aliasing of complex poles. Our poles are real.
- **§3, Thm 3.5 and Cor. 3.6.** For real distinct poles, θ = (λ, μ) ↦ ψ = (ξ, η) is a bijection on a strip.
- **§4.1, eqs. 4.23–4.28: the information matrix of the sampled sequence at fixed Δ, in closed form.**
  - (4.23) is a Box–Jenkins-type matrix in ψ. (4.24) is the Jacobian, (4.25) and (4.28) give the covariances.
  - The Gaussian ARMA coefficient block is orthogonal to the innovation variance (standard; ⟦HAND⟧ as applied here).
    So (4.25) is the information with ν² profiled.
- **Example 4.2: CARMA(2,1) information against Δ.** Poles −0.5, −1, zero −0.25, at Δ = 1, 0.1, 0.01
  (eqs. 4.30–4.32).
  - The variances fall from Δ = 1 to 0.1, then barely move.
  - The text: "there is little point in taking observations at time intervals less than 0.1 for this model".
- **§4.1.1, eqs. 4.33–4.37: the Δ → 0 limit.** ΔI(ψ) → M, and the limiting covariance equals Pham-Dinh-Tuan's
  (1977) continuous-record √T(θ̂ − θ) → N(0, R⁻¹).
  - R is a spectral integral, and R = M with M_ij = −(λ_i + λ_j)⁻¹ (pole–pole), (λ_i + μ_j)⁻¹ (pole–zero),
    −(μ_i + μ_j)⁻¹ (zero–zero).
  - Pham-Dinh-Tuan is read only as quoted here.

**Brockwell–Ferrazzano–Klüppelberg, arXiv 1104.0554 (JTSA 2012) and 1107.4468 (JTSA 2013)** [GREP].
- They give Δ → 0 asymptotics of the sampled ARMA's MA roots and white-noise variance, and kernel estimation for CMA
  processes.
- Greps for "Fisher", "information" and "efficien" find no information statement.

**Kirshner–Maggio–Unser, IEEE TSP 59 (2011) 4620–4633** [TARGETED: ll. 1–130, 380–470, 600–640]. Found in the
pole–zero search below.
- A CRB for continuous-domain ARMA parameters from samples at any Δ (§IV). It cites Larsson–Larsson for closed-form
  CRBs, and Larsson for Maclaurin series in Δ of the sampled variance and zeros (both NOT READ).
- The paper's focus is aliasing and local minima of the likelihood. No fast-pole asymptotics.

**Answer to item 2.**
- **Yes:** BL give the Fisher information matrix of a sampled CARMA(p, q), CARMA(2,1) included, against Δ
  (eqs. 4.23–4.28, Example 4.2), and its Δ → 0 limit (§4.1.1).
- **No:** none of the sources read gives asymptotics in a fast pole, or in a near pole–zero pair.
- §6 reproduces every numeric anchor of the notes from BL's closed form.

## 3. Partially observed OU, LAN

**Gloter–Gobet, arXiv 0707.0257 (AIHP 2008)** [TARGETED: ll. 1–260, intro and main theorem].
- A scalar diffusion observed through local means on a fixed horizon [0, 1], n → ∞.
- The parameter enters the diffusion coefficient only (eq. 1).
- LAMN with information 2∫(ȧ/a)², the same as for pointwise sampling (Thm 1, Remark 1).
- The partially observed d + d′ system is "left to further research" (end of §1.1).
- No ergodic regime, no drift or rate parameter, no hidden fast coordinate. **Does not cover our case.**

**Gaudlitz–Gökalp, arXiv 2606.30443 (June 2026)**
[TARGETED: ll. 1–330, 366–1000 (§§2.4, 3, Remark 3.7, §4), 1700–1800 (App. A.1, information ratio)].
- 2-d OU, X observed, Y hidden, fully coupled (eq. 1.1).
- The target is the coupling ϑ in X's drift. The rates a, b, c are **known** (eq. 1.1 and the following text).
- Continuous record, T → ∞. LAN and efficiency of the MLE (Thm 3.1, 3.3).
- Remark 3.7 allows only a known reparametrisation ϑ = f(θ) of the coupling.
- §4 (linear SPDE modes) keeps a − λ_k and c − λ_k known.
- Information rate I_X(ϑ) = vᵀΣv (Prop. 2.8); ratio R(ϑ) (eq. 2.13).
- **The nearest owned fast-hidden-rate asymptotics.** App. A.1(iii): as the hidden rate c → −∞, I_X(ϑ) = O(c⁻²)
  and R = O(1/|c|).
  - That is the coupling's information, with unit hidden noise (not averaging scaling), on a continuous record.
  - The hidden rate is never a target, and there is no sampling interval.

## 4. Whittle / Dzhaparidze: the continuous-record formula, and what follows

**Formula.** Chigansky–Kleptsyna, arXiv 2409.09377, §2.2.1 eq. (18) [TARGETED: ll. 300–360, 985–1000].
- The information in a stationary continuous sample is T·I(θ), with I(θ) = (1/4π)∫(∂_θ log f_θ)² dλ. They call it
  "the continuous time analog of Whittle's formula", citing Whittle 1953.
- They warn that validity is not automatic (absolute continuity; Dzhaparidze–Yaglom).
- For a Gaussian CARMA it is Pham-Dinh-Tuan's R (BL §4.1.1). R = (1/2π)∫|∂ log(a/b)(iω)|² dω and the Whittle form
  agree ⟦HAND⟧, because the cross term integrates to zero for a causal, invertible spectrum.
- BLOCKS route (a) computed this integral.
- Not cited for the formula: Ginovyan–Sahakyan (arXiv 2102.00343, §7). That passage is the weighted Whittle
  estimator with w ∈ L¹, not the information formula.

**Order ε inside M** ⟦HAND⟧, then checked. Configuration: D_x known (a continuous record fixes it), u known,
κ free, target log γ.
- The (λ₂, μ) block of M is (1/2γ)[[1, −1], [−1, 1]] + O(γ⁻²).
- Along ∂/∂log γ ≈ (−γ, −γ) the leading term cancels. The next order gives an information rate per log γ of
  (λ₂ − μ)²/(4γ) = (2uD_x − B)²/(16D_x²)·ε.
- κ's cross term is O(ε) relative, so L_⊥ = L(1 + O(ε)).
- With u free (BLOCKS K2) the efficient part is about half of this (3.87e−4 against 7.68e−4 at γ = 320, B = 0).
  The closed form above does not cover that case.

**Check** (`pdt_check.py`, `pdt_offpoint.py`).

| point (κ, u, B, D_x) | γ | from M | recorded (BLOCKS, Whittle) |
|---|---|---|---|
| (1, 1, 0, 1) | 10 | L 1.81159e−2, L_⊥ 1.52518e−2 | 1.8116e−2, 1.5252e−2 |
| (1, 1, 0, 1) | 320 | L 7.72775e−4, L_⊥ 7.67983e−4 | 7.7278e−4, 7.68e−4 |
| (1, 1, 1, 1) | 10 | L 5.52796e−3 | 5.53e−3 |

- γL_⊥ → 0.24957 (B = 0) and 0.062476 (B = 1) at γ = 3200, against 1/4 and 1/16.
- Off-point (0.5, 0.7, 0.3, 2): γL_⊥ = 0.094879, 0.097373 and 0.097628 at γ = 10², 10³ and 10⁴, against the
  predicted 0.097656.
- 4γL_⊥/(λ₂ − μ)² → 0.9996.
- **Degenerate case** (not in the notes). At 2uD_x = B the leading term vanishes, and R₂ is then O(ε³). The
  information falls to order ε³ per log γ (checked at (2, 0.5, 1, 1) and (1, 1, 2, 1)).

**Search for the constant.** Searched under slow–fast, OU-sum and sampled-CARMA names (scout and this pass), and
once under system-identification names ("pole-zero cancellation", "Fisher information", "Cramér-Rao",
"continuous-time ARMA").
- Klein–Spreij [SNIPPET]: the ARMA Fisher matrix is singular iff the AR and MA polynomials share a root.
- arXiv 2609.28419 [SNIPPET]: near cancellation as weak identifiability, qualitatively.
- Kirshner et al. [TARGETED], above.
- No variance asymptotics in the pole–zero gap found.

**Answer to item 4.** The formula is confirmed from an open secondary statement (Chigansky–Kleptsyna eq. 18) and
from BL's quotation of Pham-Dinh-Tuan. The order-ε result is a computation inside a known closed form, so it is a
consequence of known results.
- What is not found stated is its closed-form constant, and the reading "near pole–zero cancellation, resolved
  through the gap".

## 5. Information zero / "blind lag"

- **Sampled sequence.**
  - BL Remark 2.3 is a blind Δ by complex-pole aliasing, which does not apply to real poles.
  - BL Cor. 3.6 shows θ = (λ, μ) ↦ ψ is injective on a strip for real distinct poles. That excludes a fold of that
    map. It does not exclude a singular Jacobian, and it says nothing about singularities of the model's own map
    (κ, D_x, γ, u, B) ↦ (λ, μ, ν²). BLOCKS §1 records a structurally singular five-parameter case.
  - No zero at an isolated Δ was found or seen in the §6 scans.
- **Window-2 law.** The zero at τ₀ ≈ 4.5ε² (B = 0, κ = D_x = u = 1; MAPPING_C §2) is a fold of
  (κ, log γ) ↦ (c₀, c_τ), and a fold zeroes the information (inverse function theorem). Rerun here: §6.
  - Search terms: "Fisher information vanishes", "sampling interval", "Ornstein-Uhlenbeck", "sum of exponentials"
    and "optimal design".
  - Found only the OU optimal-design literature [SNIPPET]: Kiseľák–Stehlík 2008, Zagoraiou–Baldi Antognini 2009,
    Baran (arXiv 1312.0099, 1604.05489) and Lacko (1306.6222). There, two-point design information against distance
    is studied for a single OU, with a zero only at distance 0.
  - **NOT FOUND**, and nothing read beyond snippets.

## 6. BL's formula and the pair formula reproduce the notes' anchors

**Sampled sequence** (`bl_full.py`). I_θ = Jᵀ I(ψ) J + ½ ∂log σ² ∂log σ²ᵀ, divided by Δ.
- I(ψ) is BL eq. 4.23. η comes from Example 2.4 and σ² from eq. 2.4, with ν² = 2D_x.
- θ = (κ, D_x, log γ, u). 120 digits.
- The σ² term is added here. It restores the innovation-variance information, which matters when D_x is known.

| check | BL route | recorded |
|---|---|---|
| Δ = 1, B = 0, γ = 320: L; L_⊥ D_x known; L_⊥ D_x free | 9.7792e−6; 7.6653e−6; 3.7862e−11 | 9.7792e−6; 7.6653e−6; 3.7862e−11 |
| Δ = 1, B = 0, γ = 40 | 5.543e−4; 4.3643e−4; 1.6854e−7 | 5.54e−4; 4.36e−4; 1.69e−7 |
| γ = 320, B = 0, γΔ = 0.03 / 3 / 10 / 20: γL_⊥, D_x free | 0.2457 / 0.08556 / 0.003761 / 0.0004424 | 0.2457 / 0.0856 / 0.0038 / 0.0004 |
| same, D_x known | 0.2457 / 0.1985 / 0.1268 / 0.07604 | 0.2457 / 0.1985 / 0.1268 / 0.0760 |
| γ = 320, B = 1, γΔ = 3 / 10 / 20: D_x free; D_x known | 0.02161 / 0.000948 / 0.000112; 0.05035 / 0.03215 / 0.01926 | 0.0216 / 0.0009 / 0.0001; 0.0504 / 0.0321 / 0.0193 |
| γ = 320, D_x known, Δ = 0.25 / 0.5 / 1: γ²L_⊥, B = 0 | 5.942 / 2.425 / 0.7849 | 5.94 / 2.43 / 0.785 |
| same, B = 1 | 1.504 / 0.6139 / 0.1987 | 1.50 / 0.614 / 0.199 |
| L_⊥ with D_x and u free, Δ = 1, γ = 40 / 160 | 1.7e−40 / ~1e−124 (rounding) | ≤ 2e−12, then rounding |

- The B = 1 slope at Δ = 1 is a one-doubling comparison, not a reproduced number. Over γ = 160 → 320 it is −1.995
  (D_x known) and −4.029 (free). The notes fit −1.94 to −1.99 and −4.06 to −4.14 over other ranges.

**Pair law** (`pair_and_delta.py`). ½tr(Σ⁻¹∂Σ Σ⁻¹∂Σ) on the 2 × 2 covariance from R₁, R₂, λ₁, λ₂. D_x and u known,
κ free.

| check | here | recorded (MAPPING_C, second read) |
|---|---|---|
| γ²L_⊥ per pair, B = 0, γ = 40, s = 1 | 0.015466 | 0.01547 |
| B = 0, γ = 320, s = 1 / s = 10 | 0.020616 / 1.2304 | 0.02062 / 1.2304 |
| B = 0, γ = 2560, s = 0.1 | 4.8459e−6 | 4.85e−6 |
| B = 1, γ = 320, s = 0.1; γ = 40, s = 1 | 1.2573e−6; 5.3355e−3 | 1.2573e−6; 5.336e−3 |
| γ²τ₀ (sign change of the Jacobian determinant), B = 0, γ = 320 | 4.47552, with L_⊥/L = 1e−61 there | 4.4755 |

**Why the coarse orders come out** ⟦HAND⟧. Checked only at κ = D_x = u = 1, with off-point checks of the continuous
constant only.
- At γΔ ≫ 1, ξ₂ = e^{−γΔ} ≈ 0 and the sampled ARMA(2,1) is an ARMA(1,1) in (ξ₁, η, σ²): three numbers.
- With κ, D_x and u free, three reduced parameters are matched, and log γ is left only with e^{−γΔ} terms. This is
  the exponentially small case.
- With u known, γ moves (ξ₁, η, σ²) at O(ε). κ and D_x absorb (ξ₁, σ²), and what is left is O(ε²) in η: ε⁴.
- With D_x known, σ²'s O(ε) shift cannot be absorbed: ε².
- The ε² constant grows as Δ shrinks. The recorded local exponents are −1.3 to −1.6 over Δ ∈ [0.25, 1]
  (BLOCKS §2). It is roughly 1/Δ only for ε ≪ Δ ≪ 1/κ, by the hand argument.

## 7. Per-result verdicts

1. **Continuous record, or Δ ≲ ε: order ε per unit time per log γ.**
   **CONSEQUENCE OF** Pham-Dinh-Tuan 1977's continuous-record information R = M (BL 2019 eqs. 4.33, 4.37), which is
   the continuous Whittle formula (Chigansky–Kleptsyna 2024 eq. 18).
   - One line ⟦HAND⟧: the fast pole–zero block of M is (1/2γ)[[1, −1], [−1, 1]] + O(γ⁻²). Along ∂_{log γ} its leading
     term cancels, leaving (λ₂ − μ)²/(4γ) = (2uD_x − B)²/(16D_x²)·ε.
   - Configuration: u and D_x known, κ free.
   - Reproduced to all recorded digits, and at one off-point.
   - "Up to Δ ~ ε": the qualitative part is owned by BL §4.1.1 (ΔI → M) and Example 4.2 (saturation). The crossover
     numbers are a computation in BL eqs. 4.23–4.25 (reproduced).
   - **NOT FOUND** stated: the closed-form constant and its pole–zero reading (search scope in §4).
2. **Fixed Δ ≫ ε: ε² (D_x known); ε⁴ (D_x free); exponentially small (u free as well); constant growing as Δ
   shrinks.**
   **CONSEQUENCE OF** BL 2019 eqs. 2.4 and 4.23–4.25. The sampled-CARMA information is in closed form, and every
   recorded anchor is reproduced from it (§6).
   - The orders follow from ξ₂ = e^{−γΔ} → 0 and a parameter count ⟦HAND⟧.
   - **NOT FOUND** stated: the orders themselves, and the Δ-dependence of the ε² constant.
   - Aït-Sahalia–Mykland own the question "how often to sample when a fast component is present", for another
     target (σ²). Their §9 owns the bare-to-effective bend (eq. 9.1) as a bias. They own **no** information for the
     fast rate, and they say "the analysis would have to be repeated" (working paper; RFS unread).
3. **Per delay pair: ε² on both sides of τ ~ ε; (τ/ε)⁴ below about 2.7ε; exact zero at τ₀ ≈ 4.5ε².**
   **CONSEQUENCE OF** the Gaussian information ½tr(Σ⁻¹∂Σ Σ⁻¹∂Σ) for a 2 × 2 covariance, with the closed-form
   two-exponential covariance (BL eq. 1.6–1.7). The anchors are reproduced (§6). The zero is the inverse-function
   fact for a fold.
   - Conditions: D_x and u known, κ free. The zero is absent at B = 1. The (2uD_x − B)²/(72D_x²) form and τ₀'s
     location were checked only at κ = D_x = u = 1.
   - **NOT FOUND** stated: the specific law and the location of the zero.
   - Neighbour: OU two-point optimal design [SNIPPET].
4. **Blind lag / information zero for sampled OU or CARMA: NOT FOUND.**
   - Owned nearby: BL Remark 2.3, a blind Δ by complex-pole aliasing.
   - BL Cor. 3.6 excludes a fold of (λ, μ) ↦ ψ for real poles, not every singularity.

## 8. Overall verdict

**Plausibly new, stated with its conditions** (linear Gaussian slow–fast pair, x observed, u known unless said,
κ free). The fast rate γ = 1/ε enters the law of x as a pole–zero pair at O(1/ε), with gap
g = (2uD_x − B)/(2D_x). The information about log γ per unit time is:
- (2uD_x − B)²/(16D_x²)·ε on a continuous record or at Δ ≲ ε. This holds generally to leading order and was
  checked at two points.
- At Δ ≫ ε: order ε² with D_x known, with a constant growing as Δ shrinks, roughly as 1/Δ for ε ≪ Δ ≪ 1/κ;
  order ε⁴ with D_x free; exponentially small with u free as well. Checked at κ = D_x = u = 1 only.

A window-2 law at lag τ carries ε² per pair, suppressed as (τ/ε)⁴ below the bend, with a fold zero at τ₀ ∝ ε²
(D_x and u known, B < 1).

**How it would read.** To a referee in time series or econometrics this is a **routine exercise**, not a result.
- The continuous order is two lines from Pham-Dinh-Tuan's closed form.
- The coarse orders are an asymptotic expansion of Brockwell–Lindner's closed form plus a parameter count.
- The pair zero is a fold.
- Every numeric anchor of the notes is reproduced from those published formulas.
- What might be credited is framing. The multiscale-estimation literature (scout §1) treats ε as a nuisance, and
  these formulas show how a hidden fast scale becomes visible: through a pole–zero gap that coarse sampling hides.
  That fits a remark or worked example in a paper whose contribution lies elsewhere. Conditional on the library
  reads below.

**Bearing on the why.** A coarse local view cannot see the hidden coordinate while its effect is a shift of the
reduced coefficients. A fine view sees the gap between bare and effective noise. In linear Gaussian systems this
is the classical near pole–zero cancellation: a known structure, so a lens, not a new mechanism.

## 9. Still needing the library

1. **Aït-Sahalia–Mykland–Zhang, RFS 18 (2005) 351–416.** Does the published §9 (OU noise) go beyond "the analysis
   would have to be repeated", for example to information for b, or b → ∞? It decides the conditional on results
   1–2.
2. **Pham-Dinh-Tuan 1977, Biometrika 64:385–399.** The primary for R = M, read here only as quoted by BL.
3. **Larsson–Larsson (CRB for sampled continuous-time AR/ARMA) and Larsson (Maclaurin series in Δ)**, as cited by
   Kirshner et al. These are the nearest candidates for Δ-asymptotics of sampled-CARMA information.
4. **Klein–Spreij** (ARMA Fisher matrix singular at a common root). Check for near-cancellation asymptotics.
5. **Kiseľák–Stehlík 2008 (Stat. Prob. Letters); Zagoraiou–Baldi Antognini 2009; Baran 2013/2016.** OU two-point
   design information, and any zero at a nonzero distance.
6. **Dzhaparidze 1986, or Dzhaparidze–Yaglom 1983.** Validity conditions of the continuous Whittle formula.
7. **Andersen–Bollerslev–Diebold–Labys (volatility signature plot)**, if the D_app(τ) picture is to be credited.
8. **Not reread here:** the w9611 appendices (proofs); BFK 2012/2013 beyond grep; Kutoyants 2019 (hidden OU).

## Appendix: formulas and scripts

Maps (§0): λ₁,₂ = roots of z² + (κ + u + γ)z + γκ; μ = −√(γ² + γB/D_x); ν² = 2D_x.
K_j = (μ² − λ_j²)/(2λ_j(λ_j² − λ_k²)); c(τ) = ν²Σ_j K_j e^{λ_j|τ|}.

Continuous record (`pdt_check.py`, `pdt_offpoint.py`):

```python
import mpmath as mp; mp.mp.dps=60
def roots(k,g,u,B,Dx):
    s=k+u+g; d=mp.sqrt(s*s-4*g*k); return (-s+d)/2,(-s-d)/2,-mp.sqrt(g*g+g*B/Dx)
def M(t):  # Pham-Dinh-Tuan R = M, BL eq 4.33, order (l1,l2,mu)
    l=[t[0],t[1]]; mu=t[2]; m=mp.zeros(3,3)
    for i in range(2):
        for j in range(2): m[i,j]=-1/(l[i]+l[j])
        m[i,2]=m[2,i]=1/(l[i]+mu)
    m[2,2]=-1/(2*mu); return m
def Lperp(k,g,u,B,Dx):  # kappa free, log gamma target, per unit time
    f=[lambda h: roots(k+h,g,u,B,Dx), lambda h: roots(k,g*mp.e**h,u,B,Dx)]
    J=mp.matrix(3,2)
    for c in range(2):
        for i in range(3): J[i,c]=mp.diff(lambda h: f[c](h)[i],0)
    I=J.T*M(roots(k,g,u,B,Dx))*J; return I[1,1]-I[0,1]**2/I[0,0]
```

Sampled at Δ, per unit time (`bl_full.py`):

```python
mp.mp.dps=120
def psi_sig(th,B,D):  # th=(kappa,Dx,log g,u); BL Ex 2.4 and eq 2.4
    k,Dx,lg,u=th; l1,l2,mu=roots(k,mp.e**lg,u,B,Dx)
    K1=(mu**2-l1**2)/(2*l1*(l1**2-l2**2)); K2=(mu**2-l2**2)/(2*l2*(l2**2-l1**2))
    c1=K1*mp.sinh(l1*D)+K2*mp.sinh(l2*D)
    k1=(K1*mp.sinh(l1*D)*mp.cosh(l2*D)+K2*mp.sinh(l2*D)*mp.cosh(l1*D))/c1
    r=mp.sqrt(k1*k1-1); eta=k1-r if abs(k1-r)<1 else k1+r
    return [mp.e**(l1*D), mp.e**(l2*D), eta, mp.log(2*Dx*mp.e**((l1+l2)*D)/eta*(-2)*c1)]
def Ipsi(p):  # BL eq 4.23, real roots
    x=[p[0],p[1]]; e=p[2]; m=mp.zeros(3,3)
    for i in range(2):
        for j in range(2): m[i,j]=1/(1-x[i]*x[j])
        m[i,2]=m[2,i]=-1/(1-x[i]*e)
    m[2,2]=1/(1-e*e); return m
def info(k,Dx,g,u,B,D):
    th0=[mp.mpf(k),mp.mpf(Dx),mp.log(g),mp.mpf(u)]; J=mp.zeros(4,4)
    for c in range(4):
        for i in range(4):
            J[i,c]=mp.diff(lambda h: psi_sig([th0[j]+(h if j==c else 0) for j in range(4)],B,D)[i],0)
    Jp=J[0:3,:]; ls=J[3,:]
    return (Jp.T*Ipsi(psi_sig(th0,B,D))*Jp + ls.T*ls/2)/D
def eff(I,t,nuis):  # Schur complement of target t over free nuisances
    idx=[t]+nuis; A=mp.matrix([[I[i,j] for j in idx] for i in idx])
    if not nuis: return A[0,0]
    c=A[0,1:]; return A[0,0]-(c*mp.inverse(A[1:,1:])*c.T)[0,0]
# indices: kappa 0, Dx 1, log g 2, u 3. "Dx known": eff(I,2,[0]); "Dx free": eff(I,2,[0,1]).
```

Pair law (`pair_and_delta.py`): Σ = [[c₀, c_τ], [c_τ, c₀]] from c(τ) above;
F_ab = ½tr(Σ⁻¹∂_aΣ Σ⁻¹∂_bΣ) over (κ, log γ); L_⊥ = F_γγ − F_κγ²/F_κκ. τ₀ is the root of
det ∂(c₀, c_τ)/∂(κ, log γ).
