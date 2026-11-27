# The condition number of a target relative to the record (with a leak)
**Read the last section, "Status at the close of the batch", first.** This file is kept in the order the work happened.
The hand analysis below used a block form that Gate L exposed as wrong, and the reading it served was later narrowed.
2026-11-20. Batch declared with the user ("proceed with 1 and 2"): define it, prove the ε-scaling, exhibit it on
Example A with a noisy fast sector, put B and C in the same table, check ownership before writing into the paper.

## Hand analysis (before any run)
Setting: the record's Fisher information rate has the block form of §3.3, `I_ε = M + ε²L + o(ε²)`, `M = DρᵀI_𝒞Dρ ⪰ 0`,
`K = ker M = ker Dρ`. Directions along changes of hidden coordinates are null for every ε; work modulo them, with a
target `g` whose differential vanishes on them (a covariant target), and assume `L` is positive definite on the remaining
kernel directions `K_c` (the leak resolves the content directions).

Definition: `κ_g(ε)² = sup_v (Dg·v)² / (vᵀ I_ε v) = Dg I_ε⁻¹ Dgᵀ` on the quotient. This is the Cramér–Rao bound for the
functional `g` per unit record length, and it is the forward-error bound of §2.5 with the coordinates `π` replaced by the
target: a regular estimator of `g` from a record of length `T` has variance ≥ κ_g²/T.

Claim (Schur complement): `κ_g(ε)² = ε⁻² c_g² + O(1)` with `c_g² = (Dg|_{K_c}) (L|_{K_c})⁻¹ (Dg|_{K_c})ᵀ`.
So `κ_g = O(1)` iff `Dg` kills `ker Dρ` iff `g` is locally in the identified algebra; otherwise `κ_g ≈ c_g/ε` and resolving
`g` to tolerance `tol` needs `T ≳ c_g²/(ε² tol²)`: eq:samplecomplexity for a target, with its constant.
For an intervention take `g = Δ_d`: `c_d = ‖DΔ_d|_{ker Dρ}‖` in the leak metric: Corollary 2's gap, measured.
Caveat known in advance: the bound is the regular (strong-identification) regime `ε²T ≫ 1`; at `ε²T = O(1)` the normal
approximation fails (weak identification).

Expected owners (from memory, to be scouted before writing): Cramér–Rao for functionals (textbook); structural vs
practical non-identifiability (Raue et al. 2009); prediction profile likelihood (Kreutz et al. 2012); sloppy parameters
with constrained predictions (Gutenkunst et al. 2007); sloppiness vs identifiability (Chis et al. 2016); experimental design
that stiffens sloppy directions (Apgar et al. 2010; Transtrum–Qiu 2012); weak / semi-strong / strong identification with an
identification-strength parameter (Stock–Wright 2000; Andrews–Cheng 2012). If these hold, "exact gap vs leaky gap" must be
written as structural vs practical non-identifiability, and the ε-regimes in Andrews–Cheng's terms.

## Pre-registered gates
**Gate L (the linear algebra).** Random `M` of rank r in dimension n, random `L ≻ 0`, random `Dg`; compute `ε²κ_g²` at
ε = 1e-1, 1e-2, 1e-3 and compare with `c_g²`. Prediction: the error falls by about 100 per decade (it is O(ε²)); and with
`Dg` projected off `K`, `κ_g²` stays bounded as ε → 0.

**Gate A (Example A with a noisy fast sector).** Full system `dx = (ε₀x − bxy)dt + σ dW₁`, `dy = −γ(y − ax²)dt + s√(2γ) dW₂`
(stationary spread of y about ax² equal to s). The expansion of Conjecture 1 gives to O(1/γ)
`f = ẋ₀(1 + 2abx²/γ) + (3abσ² + b²s²)x/γ`, `D_eff = (σ²/2)(1 + 2abx²/γ)² + b²s²x²/γ`.
Monte Carlo of the full system at γ = 10 and 30 with ε₀ = a = b = 1, σ = 0.45, s = 0.5, against five candidates for the
stationary density of x: (i) the formula; (ii) the deterministic-fast formula (no s² terms); (iii) s² in the diffusion
only; (iv) s² in the drift only; (v) no correction. Prediction: (i) has the smallest L1 distance to the histogram at
both γ, and (ii) is clearly worse. If (i) does not win, the instance below is withdrawn.

**Gate K (the scaling).** In the invariants `(ε₀, p = ab, c = bs, γ, σ)` (the hidden rescaling y → λy leaves p and c
fixed) the covariant push "move y's rest position by h of its own spreads" has leading reduced effect `−c h x`, so the
target is `χ = −c`. Compute `κ_χ² = [I⁻¹]_cc` from the effective model (drift information `E[(∂f)(∂f)ᵀ/(2D_eff)]`, with
and without the diffusion information at a fixed sampling interval Δ = 0.5) at γ = 10, 20, 40, 80.
Prediction: `κ_χ/γ` tends to a constant in both versions (κ ∝ 1/ε); for the O(1/γ) coefficient of the response
(`−2pc/γ`) the condition number stays bounded.
Outcomes recorded below.

## Outcome of Gate L and a correction to the hand analysis (2026-11-20, before Gates A and K ran)
Gate L fired as predicted (error ratios 92–100 per decade; identified target bounded). **But it tested an assumed block
form that is wrong**, and so does eq:blocks of the paper. From `Ψ = Λ∘ρ + ε·(leak)`, the score along a kernel direction
is `ε ℓ_v`, the score along the reduced coefficients is `s_c = O(1)`, and therefore
`I_ε = Dρᵀ I_𝒞 Dρ + ε (Dρᵀ C + Cᵀ Dρ) + ε² L`, with `C = E[s_c ℓᵀ]` the covariance of the reduced score with the leak
score. The cross block is O(ε), not O(ε²). In coordinates (reduced coefficients, kernel) `I_ε = [[B, εCᵀ],[εC, ε²A]]`, and
the kernel block of the inverse is exactly `ε⁻² (A − C B⁻¹ Cᵀ)⁻¹`.
**Corrected claim.** `κ_g² = ε⁻² c_g² + O(ε⁻¹)`, `c_g² = Dg|_K (A − C B⁻¹ Cᵀ)⁻¹ Dg|_Kᵀ`: the constant is set by the
*efficient* leak information, the covariance of the leak score after regression on the scores of the reduced
coefficients. Where the leak only shifts a reduced coefficient, that matrix is singular and the direction is seen at the
next order: the part of the leak that renormalises the reduced model carries no information about the hidden sector.
How it was found: on Example A with a noisy fast sector the fast-noise drift term `c²x/γ` is a shift of ε₀.

## Re-registered gates
**Gate L′.** Random joint covariance of (s_c, ℓ) = [[B, Cᵀ],[C, A]] ≻ 0, `I_ε = [[B, εCᵀ],[εC, ε²A]]`, random `Dg`.
Prediction: `ε²κ_g² → Dg_K (A − CB⁻¹Cᵀ)⁻¹ Dg_Kᵀ` with error O(ε) (ratio ≈ 10 per decade), and this limit differs from
the naive `Dg_K A⁻¹ Dg_Kᵀ`; with ℓ an exact linear function of s_c the product `ε²κ_g²` diverges as ε → 0.
**Gate A.** Unchanged.
**Gate K (re-specified).** Effective model of Example A with a noisy fast sector, invariants (ε₀, p = ab, c = bs, γ, σ),
target χ = −c. (b) Drift plus diffusion information at a fixed sampling interval Δ = 0.5: prediction `κ_χ ∝ γ`, the
information about c coming from the state dependence of the noise, `c²x²/γ`. (a) Drift information only with σ known:
prediction `κ_χ` grows faster than γ, since the drift's c-dependence `c²x/γ` is a shift of ε₀ at this order (and what
remains is beyond the order of the expansion). Independent check of the correction: the cross entry `I_{c,ε₀}` scales as
1/γ and `I_{cc}` as 1/γ².

## Outcomes (run 2026-11-20)
**Gate L′ fired** (`check_condition_number.py`): `ε²κ_g²` converges to the efficient constant with error ratios ≈ 10 per
decade; efficient vs naive constants 0.57 vs 0.30, 6.42 vs 1.67, 0.089 vs 0.047; degenerate case `ε²κ² = 1/δ²`, diverging.
**Gate A fired** (`check_exampleA_noisyfast.py`, 3.2e6 samples each). L1 to the histogram, γ = 10: no correction 0.171;
deterministic-fast formula 0.086; s² in diffusion only 0.053; s² in drift only 0.102; formula 0.025. γ = 30: 0.066;
0.036; 0.016; 0.043; 0.0066. So the record of A with a noisy fast sector does carry `c = bs` at O(1/γ), through both
terms of the expansion.
**Gate K fired** (`check_kappa_scaling.py`; ε₀ = p = 1, c = 0.5, σ = 0.45, Δ = 0.5):

| γ | κ_χ | κ_χ/γ | κ of the O(1/γ) coefficient | I_cc·γ² | I_{c,ε₀}·γ |
|---|---|---|---|---|---|
| 10 | 11.2 | 1.12 | 1.20 | 30 | 2.9 |
| 20 | 18.0 | 0.90 | 0.85 | 51 | 3.5 |
| 40 | 31.9 | 0.80 | 0.69 | 69 | 3.8 |
| 80 | 60.1 | 0.75 | 0.61 | 82 | 4.0 |
| 160 | 116.6 | 0.73 | 0.58 | 90 | 4.2 |

κ ∝ γ for the leading response coefficient; bounded for its O(1/γ) coefficient; cross block O(1/γ) and kernel block
O(1/γ²), as the correction says. Drift information alone with σ known: the 4×4 information matrix is singular
(smallest eigenvalue 1e-17 to 1e-19), κ = ∞: three monomial coefficients of the drift for four parameters, the c-dependence
being a shift of ε₀. Reading in units: Var(ĉ) ≥ κ²/T, so at γ = 10 a 10% determination of c = 0.5 needs T ≈ 5·10⁴.
Lean: `leaky_condition_number`, `leaky_condition_number_limit` (the 2×2 identity and its ε = 0 value, the efficient
information `a − c²/m`). 31 theorems.
Status: the general claim is linear algebra given the score expansion; the instance rests on Conjecture 1's expansion,
now checked by Monte Carlo for a noisy fast sector as well. (Ownership: see the section below; status: see the end.)

## Ownership (2026-11-20): one scout pass, then the passages read here from the PDFs in `notes/literature/`
Verdict: **owned in every general part.** What follows is what each source states, read with pdftotext.

| piece | owner | where (as read) | read level |
|---|---|---|---|
| rate categories with an identification-strength parameter: `β = 0` unidentified; `√n β_n → b` weak; `β_n → 0, √n‖β_n‖ → ∞` semi-strong; `β_n → β₀ ≠ 0` strong | Andrews & Cheng 2012 | Table I, §2.3 | read (Cowles discussion paper 1773R; Greek letters lost in extraction, structure clear) |
| estimator form of the block statement: `J_n = B⁻¹(β_n) D²Q_n B⁻¹(β_n) → J` nonsingular (Assumption D2), `√n B(β_n)(θ̂ − θ_n) → N(0, J⁻¹VJ⁻¹)` (Thm 3.2(a)); in sum `√n‖β_n‖(π̂ − π_n)` normal under semi-strong; `π̂` inconsistent under weak; ARMA example `B(β) = Diag{1,1,β}` | Andrews & Cheng 2012 | Assumptions D1–D3, Thm 3.2 and the summary after it | read, same version |
| structural vs practical identifiability in Fisher terms: locally identifiable iff FIM nonsingular; "the null space of the FIM is precisely the linear subspace in which parameter values can be shifted without changing the model behavior"; practical: `Cov(θ̂) ≥ g⁻¹/n`, "if the FIM is not singular but approximately so, it may take an unreasonable sample size" | Transtrum, Hart & Qiu (arXiv:1409.6203v2, "Information topology identifies emergent model classes") | §II | read |
| "different models with the same parameter space but different metrics" for different experimental conditions; coarsened observations collapse the manifold (structural) or its boundaries (practical) | same | Fig. 2 caption; introduction | read |
| a reduction as a limit at a boundary of the model manifold where the FIM is singular; equilibrium and quasi-steady-state approximations as special cases; "the parameters k_f and k_r will be structurally unidentifiable in the model. Only the identifiable combination K_d = k_r/k_f can affect the dynamics" | Transtrum & Qiu 2016 (arXiv:1509.06278v2, "Bridging mechanistic and phenomenological models of complex biological systems") | Results, Michaelis–Menten subsection; Fig. 2 caption | read |
| reduction relative to the experiments one cares about ("Quantities of Interest"); "Model predictions that depend strongly on these parameters could not be constrained by the original data"; "Phenomenological models have limited predictive power for experiments that manipulate microscopic control knobs" | same | Results (coarsening the QoIs); Discussion | read |
| identifiability of a *prediction* `z = F(D_pred, θ)` under a prediction condition `D_pred = {t_pred, g_pred, u_pred}` with an externally controlled stimulation `u_pred`; non-identifiable parameters "yielding to some insufficiently specified model predictions that can be interpreted as non-observability"; "practical observability" | Kreutz, Raue & Timmer (arXiv:1107.0013v1; BMC Syst. Biol. 6:120, 2012) | abstract; §V.A; Discussion | read (arXiv v1) |
| "sloppiness is not equivalent to lack of structural or practical identifiability"; practical identifiability as confidence intervals from the inverse FIM | Chis, Banga & Balsa-Canto (arXiv:1403.1417v1; journal version with Villaverde, Math. Biosci. 2016, not seen) | abstract; §2.4; Discussion | read (arXiv v1) |
| well-constrained predictions with poorly constrained parameters, including "behavior under interventions" (Brown et al.'s model) | Gutenkunst et al. 2007 (arXiv:q-bio/0701039v3) | abstract; introduction | read at that level |
| profile-likelihood definitions of structural / practical non-identifiability | Raue et al. 2009 | — | NOT read (servers refused); known only through Kreutz et al. and Chis et al. |
| Cramér–Rao bound for a functional | textbook (Lehmann–Casella) | — | not opened here; \CHECK stays |

Not found (weak negative: one sonnet scout, standard-mode search, about four queries on the combination): the
identification-strength parameter of a time-scale-separated reduction written as its leak, with the bound for the response to
an intervention as `c_g/ε` and the constant from the leak score regressed on the reduced scores. Given Andrews–Cheng's Thm 3.2
this is their theorem with `β` read as the leak; it is a dictionary entry, not a result. Unsearched leads the scout named:
statistical inference for multiscale diffusions (Pavliotis–Stuart; Papavasiliou et al.; Azencott et al. on subsampling), which
is also the owner to check for the sampling-interval caveat below; Stock–Wright 2000; Transtrum–Qiu 2012; Apgar et al. 2010
(abstract level only).

Fit of Example A (noisy fast sector) to Andrews–Cheng's canonical form: `β = ε = 1/γ` (itself identified at O(1): the drift's
x⁵ coefficient is −2p²ε), `π = c` (identified iff ε ≠ 0), the rest `(ε₀, p, σ)`. Their rate `√n‖β_n‖` is `ε√T`.

## Caveat found by hand while checking (⟦HAND — unverified⟧): the order of the leak depends on the sampling of the record
The table above is the effective model sampled at a fixed interval Δ ≫ 1/γ. A record of x that resolves the fast time
scale sees the coloured multiplicative noise directly. Whittle estimate: spectrum of the noise on ẋ is
`σ² + x²·2c²γ/(γ²+ω²)`, so the information about c per unit time is `(1/4π)∫(∂_c log S)² dω ≈ 2c²E[x⁴]/(σ⁴γ)`: O(ε), not
O(ε²), i.e. κ ∝ ε^{-1/2}. Consistent with the effective-model formula at Δ ~ 1/γ. So "ε" in the block form is the size of
the leak in the record as sampled; the paper's §3.3 already says a record finer than 1/γ sees the fast fluctuations directly.
Scope for the paper: state Δ; do not state the fine-sampling rate (unverified).

## Second-opinion review (advisor, 2026-11-20) and what it changes
1. **The reading given to the user was too broad.** "In the nonlinear slow–fast class the leak resolves content directions,
   so the gap becomes a ratio of orders" is false as a class statement: the paper's own §4.5 Example C as a fast sector
   is nonlinear, slow–fast, off detailed balance and an exact gap at every order (the two parameter sets share the law of
   z₁, hence of the x-path). What the batch delivers is a *discriminating condition*: the efficient leak information is
   positive on the content direction (A with a noisy fast sector) or zero at every order (C as a fast sector). "Seen at the
   next order" above must read "at a higher order or never". §5.3's "open" stays open. Line 356 of the paper ("the leak
   makes every direction identified in principle") carries the same overstatement.
2. The eq:blocks correction has dependents: line 210 (§2.8), 356, 358–361, the I_γ display at 371–375, 383, the fig:leak
   caption (388) and panel (b) in `fig_instantiated.py` (the diagonal entry), the §4 table row (442), README line 24.
3. Gate K never touched the full system: its γ-scaling is forced by c entering only as c²/γ, and the "bounded" column by
   the 1/γ inside the target. The constants (0.73γ; T ≈ 5·10⁴) stay out of the paper.
4. C and B are owed.

## Gates registered after the review (before running)
**Gate E (efficient vs diagonal information about γ, Example A with deterministic fast sector, the paper's figure
parameters ε₀ = a = b = 1, σ = 0.45).** Drift information for (ε₀, p, γ), σ known: diagonal entry `I_γγ` (what §3.3 and
panel (b) of the leak figure use) against the efficient `1/[I⁻¹]_γγ`. Hand argument: `−γ²∂_γf = 3pσ²x + 2pε₀x³ − 2p²x⁵`
and the reduced scores are x and −x³ at leading order, so only the part of x⁵ off span{x, x³} counts; near the fixed
points that residual is ∝ x(x²−1)², which vanishes to second order there. Prior guess: the efficient information is
10–40% of the diagonal entry at γ = 10, and its density is displaced from the flanks of the fixed points to the
excursions. If the ratio is above 0.8 the correction is immaterial for A and §3.3 needs only the formula fixed.

**Gate C (forced; recorded as such).** Example C at the base point: Whittle information of S_xx in the six parameters on
|ω| ≤ 50, target g = δ/(αδ − κκ′) (static response to a push on x). Prediction: rank 4, two-dimensional null space;
Dg vanishes on the hidden rescaling and not on the α–δ trade; hence the bound for g is infinite at every record length.
Forced by hand: S_xx depends on θ through four combinations and g takes 1.333 and 1.000 on one fibre. C as a fast sector
is forced the same way at every separation (shared law of z₁). B is forced: the record's law of m does not depend on
(c, k) at all, and the covariant field's shift −2hc√(β_th k) varies with k.

**Gate V (the statistic that carries c, in the FULL system).** All information about c in Gate K sits in the state
dependence of the increment variance at lag Δ. Test it in the full system, cleanly, by a difference: simulate the full
system with s = 0.5 and with s = 0, and the effective equations (i) and (ii) of Gate A, all sampled at Δ = 0.2; bin by
|x| (10 bins on [0.3, 1.5]); regress `v_full(s=0.5) − v_full(s=0)` on `v_eff(i) − v_eff(ii)` through the origin, slope r.
Hand prediction: the fast noise is coloured with correlation time 1/γ, so its contribution to the lag-Δ variance is the
white-noise value times `1 − (1 − e^{−γΔ})/(γΔ)`: **r = 0.83 at γ = 30 and r = 0.92 at γ = 60** (γΔ = 6 and 12).
Fail if r < 0.5 or r > 1.3 at either γ (term absent, or present with another coefficient). A ranking of the five
candidates against the full system at this lag was considered and dropped before running: by the same hand estimate the
deterministic-fast term 4pσ²x²Δ/γ suffers the same shortfall, so (i) and (ii) would sit at comparable distances at γΔ = 6
and the ranking could not discriminate.


## Outcomes of Gates E, C and V (run 2026-11-20)
**Gate E fired, below the guessed range** (`check_efficient_information.py`). Drift information about γ in Example A,
ε₀ = p = 1, σ = 0.45, σ known:

| γ | diagonal I_γγ | efficient 1/[I⁻¹]_γγ | ratio | shares (diagonal, efficient): |x|<0.7 ; 0.7<|x|<1.3 ; |x|>1.3 |
|---|---|---|---|---|
| 10 | 4.96e-4 | 3.73e-5 | 0.075 | 0.06, 0.40 ; 0.30, 0.26 ; 0.65, 0.34 |
| 20 | 3.42e-5 | 3.61e-6 | 0.105 | 0.05, 0.36 ; 0.32, 0.26 ; 0.62, 0.38 |
| 40 | 2.24e-6 | 2.87e-7 | 0.128 | 0.05, 0.34 ; 0.34, 0.26 ; 0.61, 0.40 |
| 80 | 1.43e-7 | 2.03e-8 | 0.142 | 0.05, 0.33 ; 0.35, 0.26 ; 0.60, 0.41 |

Prior guess was 10–40%; at γ = 10 it is 7.5%. So the correction is material for A: the display in §3.3 and panel (b) of the
leak figure overstate the usable information about γ by a factor of about 13 at γ = 10 when ε₀ and ab are unknown.
The efficient density is the squared part of x⁵ off span{x, x³}: an odd quintic with nodes at 0, ±0.85 and ±1.3. Forty
per cent of it lies between the wells (|x| < 0.7) against 6% for the diagonal entry, whose mass is on the outer flanks.
**Correction to the first run of this gate (same day).** The first version reported "share within 0.15 of x = ±1: 0.71
diagonal, 0.18 efficient". Those two numbers were wrong: `np.trapz` over a masked, non-contiguous grid added a spurious
trapezoid across the gap between the two wells. Found by comparing with panel (b) of the leak figure, where the diagonal
density visibly has a zero at |x| = 1.115. The ratio column was never affected. The sentence built on the wrong shares
("most of what they show ... is a shift of ε₀") is withdrawn; the shares above replace it, in the paper too.
**Gate C fired as forced.** Eigenvalues of the Whittle information: two at 1e-16, then 4.7e-5, 0.037, 0.82, 31. The hidden
rescaling lies in the null space with Dg·v = 0; the null-space component of Dg (target δ/det A) has norm 0.324; the bound
is infinite at every record length. Parked observation, not pursued: the third eigenvalue is small because at this base
point the record's zero (ω² = −5) nearly cancels its second pole (ω² = −5.6), which is Andrews–Cheng's ARMA(1,1) case.
**Gate V: passed on the registered criterion; both registered point predictions failed** (`check_increment_variance.py`).
γ = 30: r = 0.951 ± 0.018 (predicted 0.834). γ = 60: r = 1.044 ± 0.033 (predicted 0.917). White-noise value 1; the
effect is 5.7% and 3.6% of the increment variance near |x| = 1. So the full system's lag-Δ increment variance carries
the c²x²/γ term at the size the effective equation gives, within about 5% at both γ. The finer hand prediction of a
finite-correlation shortfall was wrong, both times in the same direction.
Post-hoc explanation ⟦HAND — unverified⟧: the slaved coordinate's lag multiplies every contribution to the slow velocity
by (1 + 2px²/γ), the fast noise's included, so its variance gains (1 + 2px²/γ)² ≈ 1 + 4px²/γ, of the same relative order
as the shortfall and of opposite sign: 0.834 × 1.147 = 0.957 at γ = 30 and 0.917 × 1.073 = 0.984 at γ = 60.

**Gate V′ (registered before running; tests that explanation).** Same design at γ = 30 with Δ = 0.1 and Δ = 0.4.
Two-correction prediction r = [1 − (1 − e^{−γΔ})/(γΔ)]·1.147: **0.78 at Δ = 0.1 and 1.05 at Δ = 0.4**. Shortfall alone
would give 0.68 and 0.92; no Δ-dependence would give 0.95 at both. The explanation is rejected if r(0.1) is not below
r(0.4) by at least 0.15.

**Gate V′ fired as registered** (`check_increment_variance.py 30 0.002 11 Δ`). Δ = 0.1: r = 0.776 ± 0.012 (two-correction
prediction 0.78; shortfall alone 0.68). Δ = 0.4: r = 1.061 ± 0.027 (prediction 1.05; shortfall alone 0.92). The
difference is 0.285, above the 0.15 threshold. So at lag Δ the full system's increment variance carries the fast-noise
term at `[1 − (1 − e^{−γΔ})/(γΔ)]·(1 + 2px²/γ)²` times the effective equation's c²x²/γ: a record sampled near the fast
time scale sees less of it in this statistic, and the lag factor of the deterministic correction multiplies it too.
Both are of relative order 1/γ, beyond the order of Conjecture 1. Observation only, not derived: the data are consistent
with one common factor (1 + 2px²/γ)² on the whole diffusion coefficient at the next order.
What Gates V and V′ establish for the paper: the statistic that carries c is present in the full system at the size the
effective equation gives, for 1/γ ≪ Δ. What they do not establish: the constant of Gate K (a small-Δ information
formula used at Δ = 0.5) or any estimator-level rate on the full system. Those stay out of the paper.

## Status at the close of the batch (2026-11-20)
1. **Correction to the paper.** §3.3's block form lacked the O(ε) cross block. Corrected there with its dependents
   (README entry of the same date lists them). In Example A the usable drift information about γ is 7.5% of the display.
2. **Reading withdrawn.** "In the nonlinear slow–fast class the gap becomes a ratio of orders" was too broad. Both
   outcomes occur in that class: exact at every separation (C as a fast sector) and a rate (A with a noisy fast sector).
   The discriminating condition is whether `L_⊥ = L − C I_𝒞⁻¹ Cᵀ` is positive on the content direction.
3. **Owned.** Every general piece; the table above. Nothing here is claimed.
4. **Validated:** the block algebra (Lean 2×2; numeric general); the effective equation with a noisy fast sector at the
   level of the stationary density and of the lag-Δ increment variance in the full system; C's rank and null space.
   **Not validated:** an estimator-level rate on the full system; the constant of the bound; the fine-sampling rate.
5. **Proposals left with the user: both made on the user's word, later the same day.** The efficient density is
   overlaid in panel (b) of the leak figure; eq:samplecomplexity is cut (README, dated entry).
6. **Parked, not pursued:** C's base point as a near pole–zero cancellation (Andrews–Cheng's ARMA case); the common
   factor (1 + 2px²/γ)² on the diffusion coefficient at the next order; the sampling-interval caveat now has an owner, read at the level of
   abstract and headline theorems: Pavliotis–Stuart 2007 (arXiv:math/0603668), see `estimator_plan.md`; not yet cited in
   the paper.

## After the close: the estimator run (2026-11-20)
Plan, registered predictions and outcomes: `notes/estimator_plan.md`. The exact discrete-sampling information computed
there supersedes the constants of Gate K: the bound still grows as γ, with κ_u/γ about 0.9–1.3 at Δ = 0.2 where Gate K's
small-Δ formula gave 0.73 at Δ = 0.5.
