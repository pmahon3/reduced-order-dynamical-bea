# The non-reversible question: owners, derivation, checks, status
2026-11-20. Batch declared with the user after Conjecture 1: (1) read the owners of the velocity form of the
fluctuation–dissipation theorem in a steady state; (2) check that the general split reproduces the linear-class
proposition; (3) Lean the matrix identities; (4) rewrite the non-reversible paragraphs of §4.3.

## Owners (equations read from the arXiv PDFs, pdftotext, 2026-11-20)
- Chetrite, Falkovich, Gawędzki 2008 (arXiv:0806.1875), model (2.1): `ẋ = −Γ∂H + Π∂H + G + ζ`, `⟨ζζ⟩ = 2β⁻¹Γ`, Γ constant
  non-negative, Π antisymmetric; perturbation `H → H − Σ h_a O^a`; Eulerian MFDT (4.5): `β⁻¹R^{ab}(t−s) = ∂_sC^{ab}(t−s) − B^{ab}(t−s)`,
  `B^b = ϱ₀⁻¹ j₀·∇O^b` (4.4). Integrated over s < t: `β⁻¹χ^{ab} = Cov(O^a,O^b) − ∫₀^∞⟨O^a_t (ν·∇O^b)_0⟩dt`, ν = j₀/ϱ₀.
- Speck, Seifert 2006 (cond-mat/0511696): `ν_s = j_s/p_s = μF + Dφ′` (3); `T R_ẋ = ⟨ẋẋ⟩ − ⟨ẋ ν_s⟩` (13); static susceptibility (25).
- Seifert, Speck 2010 (arXiv:0907.5478): `j = μ₀[Fp − T∂p] ≡ νp` (37); velocity form `T B^(e) = ẋ − ν(x)` (40).
- Baiesi, Maes, Wynants 2009 (arXiv:0902.3955) (13): `R = β d/ds⟨V(s)Q(t)⟩ − (β/2)⟨[(L−L*)V](s)Q(t)⟩`, `L − L* = 2(j/ρ)·∇`: the same term.
- Prost, Joanny, Parrondo PRL 103, 090601 (2009): not located on arXiv; unread.
- Abramov, Kjerland (arXiv:1305.0862): reduced vs full model under forcing of the SLOW variables; adjacent, see below.

## The split, for our setting
Diffusion with constant diffusion matrix D = Σ/2, stationary density p_s, current velocity ν_s = j_s/p_s,
j_s = b p_s − D∇p_s. Push of amplitude h on the recorded coordinate x₁ (δb = e₁), recorded observable A.
Agarwal: `R_A(t) = −⟨A(t)[∇·(e₁p_s)/p_s](0)⟩ = −⟨A(t) ∂₁log p_s(0)⟩`. With `∇log p_s = D⁻¹(b − ν_s)`:
`∂₁log p_s = (D⁻¹(b − ν_s))₁`. **If D e₁ = D₁ e₁ (recorded noise independent of hidden noise)** this is
`(b₁ − ν_{s,1})/D₁`, and the integrated response is
`χ = (1/D₁)[Cov(A, x₁) − ∫₀^∞⟨A(t) ν_{s,1}(X₀)⟩dt]`   (Kubo term + current term), `1/D₁ = 2/σ₁²`.
The Kubo term is a functional of the record (Cov of recorded quantities; σ₁² from the quadratic variation).
Identification reading: χ is identified from the record iff the current term is a reduced observable; ν_s ≡ 0
(detailed balance) suffices. The gap for recorded pushes is the fibre dependence of the current term.

Linear class `dX = −AX dt + B dW`, Σ = BBᵀ, AP + PAᵀ = Σ, Q = AP − PAᵀ:
(i) `ν_s(x) = −(A − ½ΣP⁻¹)x = −(½QP⁻¹)x` (Lean `local_mean_velocity_matrix`);
(ii) `A⁻¹ = 2PΣ⁻¹ − A⁻¹QΣ⁻¹` (Lean `response_split`);
(iii) for diagonal Σ: `(A⁻¹)₁₁ = (2/σ₁²)[P₁₁ − ∫⟨x₁(t)ν_{s,1}(X₀)⟩dt]`, `∫… = (A⁻¹Q)₁₁/2`.
Checked numerically 2026-11-20 (`check_response_split.py`) at C's base point and its α–δ fibre mate: all three to
1e-16; current integrals 0.0556 and 0.2222 against the same record; responses 1.3333 and 1.0000; reversible value 1.4444.

## Pre-registered checks (written before running)
**Gate S (scaling direction of C's fibre).** Rescale the hidden coordinate: (κ, κ′, σ_y) → (λκ, κ′/λ, σ_y/λ), λ = 2,
from the base point. This is y → y/λ, so A → SAS⁻¹, P → SPS, Q → SQS with S = diag(1, 1/λ). Predictions: the
x-autocovariance, P₁₁, (A⁻¹)₁₁ = 1.3333, the current integral (A⁻¹Q)₁₁/2 = 0.0556 are unchanged; Q₁₂ and P₁₂ are
halved. Consequence if it holds: Q is never a reduced observable when Q ≠ 0, "the record fixes P" is false (it fixes
P₁₁ and the x-autocovariance), and the criterion must be stated for the scalar current term, not for Q. Q = 0 is
scaling-invariant, so the reversible point survives.
**Gate N (correlated noise).** Base A with Σ = [[1, 0.5],[0.5, 1]]. Predictions: (i) and (ii) still hold (matrix
identities); (iii) fails: (2/σ₁²)[P₁₁ − ∫⟨x₁ν_{s,1}⟩] ≠ (A⁻¹)₁₁ and (2PΣ⁻¹)₁₁ ≠ 2P₁₁/σ₁², because the Kubo term then
involves hidden entries. Consequence: the hypothesis "recorded noise independent of the hidden noise" (D e₁ ∥ e₁) goes
into the statement.

## Outcomes (run 2026-11-20, `check_response_split.py`)
**Gate S fired as predicted.** Scaling mate (α,δ,κ,κ′,σx,σy) = (1,2,2,0.25,1,0.5): x-autocovariance at lags 0,1,2 =
(0.7222, 0.3725, 0.1966) identical to the base; P₁₁ 0.7222 unchanged; P₁₂ −0.2222 → −0.1111; Q₁₂ 0.1667 → 0.0833;
(A⁻¹)₁₁ 1.3333 unchanged; current term 0.0556 unchanged. So the criterion is the scalar current term (A⁻¹Q)₁₁, not Q;
the earlier sentence "identified iff Q is a reduced observable; gap = fibre dependence of Q" (memory, README, §4.3)
is corrected everywhere to the scalar term.
**Gate N fired as predicted, with a bonus.** Σ = [[1,0.5],[0.5,1]] at the base A: identities (i), (ii) hold (1e-16);
the record functional 2P₁₁/σ₁² = 1.0000 while (A⁻¹)₁₁ = (2PΣ⁻¹)₁₁ = 1.3333; split (iii) with β₁ = 2/σ₁² gives 1.0000.
This point happens to be reversible (Q = 0, P₁₂ = 0), so it also shows that even at a reversible point the response is
not a record functional when the noises are correlated: Σ₁₂ is hidden. Hypothesis De₁ = D₁e₁ now in the statement.
**Abramov–Kjerland §3 (read from the saved PDF):** "we generally need three conditions to be approximately satisfied:
1. for identical initial conditions x_A(t) should approximate x(t) on the time scale of decay of the correlation
functions; 2. b_A ≈ b̄, i.e. the invariant distribution of the averaged system similar to the x-marginal of the two-scale
system; 3. the time autocorrelation functions of the averaged system similar to those of the slow variables." Their
comparison is reduced model against full model; Example C compares two full models. Cited as adjacent only.

## Classification in the two-dimensional linear class (hand, 2026-11-20; user: "proceed with open items")
Current term T = (A⁻¹Q)₁₁/2 = P₁₁ − (σ₁²/2)(A⁻¹)₁₁ (entry (1,1) of `response_split`, Σ diagonal) and (A⁻¹)₁₁ = δ/det A
(`exampleC_response_x`), with P₁₁, σ₁², det A recorded. Hence **T is a reduced observable iff δ is**, i.e. iff the α–δ
trade is blocked: e.g. σ₂ = 0 (no hidden noise; then the fourth recorded invariant δ²σ₁² + κ²σ₂² pins δ) or δ fixed on
the admissible set. Two kinds of fibre direction: hidden-coordinate reparametrisations (the rescaling; kernel at every
order; move a response only if the intervention is stated in those coordinates, as A's input u is) and genuine
directions (the trade: two hidden dynamics with one record; even a push on recorded x responds differently).
**Correction to today's proposition:** "it is whenever ν_s ≡ 0" must read "when detailed balance holds on the admissible
set": C's fibre contains the reversible point δ = 2.1667 and non-reversible mates with the same record, so reversibility
is not a reduced observable; a scalar stationary Gaussian record is time-symmetric whatever the hidden current
(\CHECK Weiss 1975, J. Appl. Probab. 12, time-reversibility of linear processes).

**Numeric (2026-11-20, `check_response_split.py`):** inverse-free identity 2P₁₁ = σ₁²(A⁻¹)₁₁ + (A⁻¹Q)₁₁ holds at the base
(1.4444), at the base with σ₂ = 0 (1.2222) and at the former mate with σ₂ = 0 (0.8333); with σ₂ = 0 the two no longer
share P₁₁ (0.6111 vs 0.4167): the trade is blocked, as the classification says. Lean `response_split_noinv`.

**Not in the paper (advisor, 2026-11-20): the two kinds of fibre direction.** Hidden-coordinate reparametrisations
(A's (a,b)→(λa,b/λ); C's y→y/λ) are in the kernel at every order and move a response only when the intervention is
stated in hidden units (A's input u shifts y's rest position by u, so u rescales with y). Genuine directions (the
α–δ trade) are two hidden dynamics with one record. Followed through: A's ε = 0 gap lies WHOLLY along the rescaling and
exists only because u is calibrated in y's units; a covariantly stated intervention (e.g. "shift y's rest position by one
standard deviation of y", or any push on recorded x) would have no gap at ε = 0 in A. That reframes §3.2 (two conditions),
the §4.1 "gap" example A and Figure 3 row A. Put to the user at the step-back; not written into the paper; no new word.

## Where it now lives (2026-11-20)
The classification moved to the paper's new §5 "What the record fixes, by class" (5.1 two kinds of fibre direction,
5.2 the linear class, 5.3 other classes and how detailed a general theorem can be). Reading: Allman–Matias–Rhodes 2009
Thm 6 read from the PDF (HMM generic identifiability from 2k+1 consecutive observations, C(k+κ−1,κ−1) ≥ r, up to label
swapping; their §6.1 reports Petrie 1969 Thm 1.3 and its exceptional set). Lindquist–Picci 1985: open KTH copy gone;
the LMI description of the set of minimal realisations is recalled, marked \CHECK in 5.2 until read.

## Status
Proposition (recorded pushes): the split is the owners' theorem (CFG (4.5) integrated; Speck–Seifert (13);
Seifert–Speck (40); BMW (13)); the identification clause is Prop 2 applied; the linear class is computed and Lean-checked
(`response_split`, `local_mean_velocity_matrix`, plus `response_decomposition`). The question for a general L_θ is NOT
closed: the split is owned for diffusions of that class (and for any Markov generator in BMW's form); what is open is
which reductions make the current term fibre-constant away from detailed balance. Not pursued (horizon rule).
