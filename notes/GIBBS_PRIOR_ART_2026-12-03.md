reviewed: false

# Prior art for the 1/(1 − c) bound (CORE seam 1, R3)

Date 2026-12-03. Source read: Qin, arXiv:2201.12500v4 (7 Mar 2024), full PDF text, searched and read at the cited places. Everything marked [READ] was read in the source.

## Verdict: OWNED IN SUBSTANCE

The bound is a one-line corollary of an owned statement: the random-scan two-block Gibbs rate ρ_R(1/2) = (1 + c)/2, i.e. spectral gap (1 − c)/2 on the complement of the meet. Qin states the rate as Corollary 4.3 (p. 30), credited to Qin and Jones (2022), Thm 4.1. The variance form (Poincaré inequality with the Dirichlet form ½(d₁² + d₂²)) is not stated in Qin or in any source I read. NOT FOUND as an explicit inequality; the constant is not new.

## 1. What Qin says [READ]

Setting: H = L²₀(π), H₁, H₂ the functions of X₁, of X₂; P₁, P₂ the conditional-expectation projections; DG = deterministic scan, RG = random scan with selection probability r. Qin assumes M₀₀ = H₁ ∩ H₂ = {0} (no common part) throughout Sections 3–4.

- p. 14: "It is well-known that ‖C‖ is the cosine of the Friedrichs angle between H₁ and H₂ ... For (X₁, X₂) ~ π, this is the maximal correlation between X₁ and X₂." (cites Böttcher–Spitkovsky, Example 3.10)
- p. 30, proof before Cor. 4.3: R_t = [(1−r)P₁ + rP₂]^t and ρ_R(r) = ‖(1−r)P₁ + rP₂‖. Corollary 4.3: "ρ_D = ‖C‖, ρ_R(r) = (1 + √((1−2r)² + 4r(1−r)‖C‖²))/2." At r = 1/2 this is (1 + c)/2.
- Remark 4.4: ρ_D = ‖C‖ "can be viewed as a special case of well-known results concerning the convergence rates of alternating projections (Kayalar and Weinert, 1988; Badea et al., 2012)."

Origins Qin cites:
- Halmos 1969 (two-projection theory) and Nishio 1985 (Lemma 2.4, the (1−r)P₁ + rP₂ block form): the method.
- Qin and Jones 2022, Thm 4.1: ρ_R(r) formula (Qin gives an alternative proof).
- Liu–Wong–Kong 1994, Thm 3.2 (p. 14): geometric ergodicity only if ‖C‖ < 1 (with Qin–Jones lemmas). Not the gap formula.
- Amit 1991, Lemma 3 (p. 15): Gaussian case, squared maximal correlation = bᵀA⁻¹b. Not general.
- Diaconis–Khare–Saloff-Coste 2010: DG viewed as alternating projections.
- Kayalar–Weinert 1988, Badea et al. 2012: ρ_D = ‖C‖.
- Duncan–Taylor 1975/76: not cited by Qin. The ‖P + Q‖ = 1 + ‖PQ‖ attribution rests on the note, not on Qin. Qin derives the same norm via Nishio (Cor. 4.3 proof).
- Liu–Wong–Kong 1995 (JRSS B): not cited by Qin.

## 2. Translation [HAND, unverified until the user or Lean checks it]

Setting: H = L²(μ), P₁, P₂ projections onto M, N; W = M ∩ N; c = ‖P₁P₂ − P_W‖; K = ½(P₁ + P₂); g ∈ H.

- Dirichlet form: ⟨(I − K)g, g⟩ = ½[(‖g‖² − ‖P₁g‖²) + (‖g‖² − ‖P₂g‖²)] = ½(d₁² + d₂²), because E Var(g|ρᵢ) = ‖g‖² − ‖Pᵢg‖² for a conditional expectation Pᵢ.
- Gap: K ≥ 0, P_W commutes with K, and on W^⊥ the norm is ‖K|_{W^⊥}‖ = (1 + c)/2 (Qin Cor. 4.3 at r = ½, or Duncan–Taylor ‖P + Q‖ = 1 + ‖PQ‖ applied to the compressions to W^⊥, where ‖P₁P₂ − P_W‖ = ‖P₁P₂|_{W^⊥}‖). Since K ≥ 0, spectrum on W^⊥ ⊂ [0, (1+c)/2].
- One line: for g ⊥ W, ½(d₁² + d₂²) = ‖g‖² − ⟨Kg, g⟩ ≥ (1 − (1+c)/2)‖g‖² = ((1−c)/2)‖g‖², so ‖g‖² ≤ (d₁² + d₂²)/(1 − c). For general g apply this to g − P_W g: Pᵢ P_W = P_W, so dᵢ(g − P_W g) = dᵢ(g), and ‖g − P_W g‖² = d_meet² when W = L²(σ(ρ₁∧ρ₂)).
- Constant: the random-scan gap is (1−c)/2 and the Dirichlet form carries ½. The two factors of 2 cancel; C = 1/(1−c) exactly. No factor 2 against the deterministic scan enters: DG has rate ρ_D = c (squared-norm c² per round), a different quantity; the inequality is the random-scan one.
- Scope gaps between Qin and the note: (a) Qin assumes M₀₀ = {0} and works in the centred space; the note's W is handled by compressing to W^⊥, which is the step above and is not in Qin. (b) Qin takes H₁, H₂ = functions of the coordinates X₁, X₂ on a product space. For two σ-algebras on Θ take X₁ = ρ₁, X₂ = ρ₂ and the joint law; the g with a component outside σ(ρ₁, ρ₂) only needs the Dirichlet-form line above, done on L²(Θ) directly. (c) R2-L² (W = L²(σ(ρ₁∧ρ₂)) needs full support) is untouched.
- Sharpness: the two-lines-in-the-plane case in the note is also the extremal case of the spectral bound (g an eigenvector at (1+c)/2), consistent with an exact gap.

## 3. Web searches (4 of 5 used) 

- Query "variance decomposition two sigma-algebras maximal correlation ..." : no explicit statement. Peyré, Tensorizing maximal correlations, arXiv:1004.1602 [SNIPPET]; arXiv:2411.17109 [SNIPPET]. Neither states the inequality.
- Query "Poincaré inequality Gibbs sampler two-component maximal correlation ..." : a 2026 paper reports Gap(P) = 1 − ρ_max(X₀, X_T)² for the two-step (data-augmentation) kernel and calls it classical [SNIPPET, not identified or read]. That is the deterministic-scan/marginal-chain gap (c² version), not the random-scan one. Chlebicka–Łatuszyński–Miasojedow, Solidarity of Gibbs samplers: the spectral gap (cited by Qin) [SNIPPET, relates DG and RG gaps in general; worth reading].
- Query "Efron–Stein two blocks correlated ..." : nothing for two blocks; only independent-coordinate Efron–Stein [SNIPPET].
- Query "law of total variance angle between subspaces ..." : Friedrichs angle definitions only (arXiv:2112.03822, 0705.1023) [SNIPPET]. No total-variance link found.
- One search unused. Not found does not mean absent: the book-level literature (Deutsch ch. 9, Bauschke–Borwein, Badea–Grivaux–Müller 2012) may state the equivalent "inclination" bound; BGM Prop. 3.9 was already read in the note with the weaker constant (1−c)/4.

## 4. What the user should still read to cite the origin

Paywalled, in this order:
1. Liu, Wong, Kong 1994 (Biometrika 81:27–40). Thm 3.2 is Qin's source for the maximal-correlation / geometric-ergodicity link; it also treats the covariance structure of the Gibbs sampler (the operator ½(P₁+P₂) / P₁P₂ framework). Most likely origin of the two-block spectral framework in statistics.
2. Liu, Wong, Kong 1995 (JRSS B 57:157–169). Not cited by Qin; likely has the random-scan comparison. Read to check whether the Poincaré form or gap (1−c)/2 appears.
3. Amit 1991 (J. Multivariate Anal. 38:82–99). Qin cites only Lemma 3 (Gaussian). Read for a general max-correlation rate statement; lower priority.
Free and worth reading before calling the constant new: Qin and Jones 2022 Thm 4.1 (the ρ_R formula), and Chlebicka et al. on solidarity of Gibbs spectral gaps.

Bearing on the why: the note's "nearly settled by each, not by both" quantification is the Gibbs Poincaré inequality read on partitions; the constant is borrowed, the reading (detail distances of a claim through two reductions) is the note's.

## Origin papers (2026-12-03)

Read with pdftotext (text layer good): `literature/pdf/liu_wong_kong_1994.pdf`, `liu_wong_kong_1995.pdf`, `amit_1991.pdf`. [READ] throughout. Page numbers are the journal's.

### Liu, Wong, Kong 1994 (Biometrika 81:27–40)
- (a) YES. Forward operator F of the chain; maximal correlation γ(W,V) = sup corr{f(W),g(V)} = sup (var E[f(W)|V])^{1/2}, eq. (6), p. 30. Two-block data augmentation (x, y).
- Thm 3.2, p. 33: "γ(X₀,X₁) = γ_s(x,y) and γ(x₀,x₁) = {γ_s(x,y)}² ... the spectral radii of F, F_x and F_y are all the same and equal to {γ_s(x,y)}²." This is the deterministic (systematic) two-block scan: rate c², not (1+c)/2.
- (b) NO. Random scan is defined (p. 28) but its rate is not given. (c) NO.

### Liu, Wong, Kong 1995 (JRSS B 57:157–169)
- (a) YES, d blocks. Random-scan forward operator F_r = Σ αᵢ E{·|X[−i]}, eq. (11), p. 164. Remark 3, p. 163: γ_n = ‖Fⁿ‖, maximal correlation tied to the operator norm.
- Lemma 3, p. 164 (statement): cov{t(X₀),t(X₁)} = E[Σ αᵢ E²{t(X)|X[−i]}] ≥ 0, so F_r is self-adjoint and positive. In the text after it: this quantity "is also equal to var{t(X)} − E[var{t(X)|X[−i]}]". So the Dirichlet-form identity ⟨(I−F_r)t,t⟩ = Σ αᵢ E var(t|X[−i]) is implicit there, with F_r ≥ 0.
- Thm 3, p. 165: ‖F_r‖ < 1 under conditions (b),(c), by mixing the operators. No explicit value, no maximal correlation, no (1+c)/2.
- (b) NO (qualitative only). (c) NO.

### Amit 1991 (J. Multivariate Anal. 38:82–99)
- (a) PARTLY. The Gibbs ("stochastic relaxation") operator is a product of orthogonal projections Pⱼ on L²(q), eq. (3), p. 84–85. Defines the angle between closed subspaces: "cos(a) = sup{⟨s₁,s₂⟩ : s₁ ∈ S₁∩(S₁∩S₂)^⊥, s₂ ∈ S₂∩(S₁∩S₂)^⊥}", p. 85; Lemma 1, p. 86: cos²(S₁,S₂) = spectral radius of P₁P₂ off the common part. Uses Smith–Solomon–Wagner 1977 for products of projections. This is the Friedrichs cosine, defined for Gibbs, 1991.
- (b) NO. Random updating is mentioned only as an earlier bound (Amit–Grenander) via the smallest eigenvalue of the Gaussian precision matrix. (c) NO.

### Earliest owner of (b)
None of the three states the random-scan rate (1+c)/2 or gap (1−c)/2. Earliest owner I can name is Qin–Jones 2022 Thm 4.1 (via Qin Cor. 4.3, p. 30; Qin–Jones itself not read). Ingredients are all older: Friedrichs cosine for Gibbs (Amit 1991, p. 85); maximal correlation = ‖F‖ and the two-block rate c² (LWK 1994, eq. (6), Thm 3.2); F_r positive self-adjoint with the Dirichlet-form identity (LWK 1995, Lemma 3, p. 164); the norm of ½(P+Q) is (1+c)/2 (Duncan–Taylor 1975/76; Nishio 1985 in Qin). (c) is stated nowhere I read.

### Updated verdict
OWNED IN SUBSTANCE, unchanged. The gap (b) is owned by Qin–Jones 2022 (Thm 4.1); (c) is not found stated and is the note's one-line corollary: Dirichlet-form identity (LWK 1995, p. 164) + the gap. Neither LWK paper nor Amit contains (b), so the origin of the constant is Qin–Jones 2022 plus the projection-norm formula; read Qin–Jones before writing "Qin–Jones" as the owner.

### Proposed credit line for the core note
"The bound is the Poincaré inequality of the random-scan two-block Gibbs sampler: the gap (1−c)/2 of ½(P_M+P_N) is Qin–Jones 2022 (Thm 4.1; Qin arXiv:2201.12500, Cor. 4.3), from the norm formula for a sum of projections (Duncan–Taylor 1975/76; Nishio 1985); the Dirichlet form ½(d₁²+d₂²) is Liu–Wong–Kong 1995, Lemma 3; c is the maximal correlation (Liu–Wong–Kong 1994, Thm 3.2) and the Friedrichs cosine (Amit 1991, p. 85). The variance form was not found stated."

## Qin–Jones 2022 (2026-12-03)

Source [READ]: arXiv:2006.14801v3 (9 May 2021), "Convergence Rates of Two-Component MCMC Samplers", Qian Qin and Galin Jones. Identity confirmed from the PDF title page. The journal is Bernoulli (the reference list of this PDF does not show its own venue; the Bernoulli 2022 attribution is Qin's citation, not checked here).

### Statement
- Setting: Π on X × Y; P_DG = deterministic-scan two-component Gibbs, P_RG = random scan with selection probability r; operators on L²₀(Π); ρ(P) = L² convergence rate. γ̄ = sup{ ∫g(x)h(y)Π(dx,dy) : g ∈ L²₀(Π_X), h ∈ L²₀(Π_Y), unit norms } is the maximal correlation. (p. 11)
- Lemma 3.4 (p. 11, credited to Liu et al. 1994 Thm 3.2, also Liu et al. 1995 and Vidav 1977): γ̄² = ‖P_X^DG‖ = ‖P_Y^DG‖; with Lemma 3.2, ρ(P_DG) = γ̄².
- **Theorem 4.1 (p. 12):** "ρ(P_RG) = (1 + √(1 − 4r(1−r)[1 − ρ(P_DG)])) / 2." With ρ(P_DG) = γ̄² this is (1 + √((1−2r)² + 4r(1−r)γ̄²))/2, the same as Qin Cor. 4.3. At r = ½ it is (1 + γ̄)/2. Also ρ(P_RG) = ‖P_RG‖_Π because P_RG is self-adjoint (p. 11), and non-negative definite (Liu et al. 1995, Lemma 3; Rudolf–Ullrich 2013).
- Confirmed: it is the exact random-scan norm ‖(1−r)P₁ + rP₂‖ in terms of the maximal correlation. Not stated in Friedrichs-cosine language; γ̄ is defined as a supremum over centred functions.

### Hypotheses
- No trivial-common-part assumption is stated. The case γ̄ = 1 is handled separately in the proof (p. 15: "When γ̄ = 1, the theorem follows from Lemma 4.6 ..."). Qin 2024 adds M₀₀ = {0} only to get the block matrix form.
- Consequence for the note: because γ̄ is the sup over all centred g, h, it equals 1 whenever the blocks share a non-constant common function. Then Thm 4.1 gives ρ(P_RG) = 1 and no gap. The note's c = ‖P_M P_N − P_W‖ is the maximal correlation after the common part is removed, so Thm 4.1 yields the note's bound only after the compression to W^⊥ (Duncan–Taylor on the compressions, or Qin 2024's M₀₀ = {0} case). That step is the note's, not stated here.
- Two-component only (they note the extension to more components fails, p. 14).

### Attribution further back
- Remark 4.5, p. 14: "the result of Theorem 4.1 is related to the theory of two projections (Böttcher and Spitkovsky, 2010). When r = 1/2, an alternative proof of Theorem 4.1 is available if we apply results on the norm of the sum of two projections (e.g., Duncan and Taylor, 1976, Theorem 7) along with Lemma 3.2."
- p. 11: the exponent 1/(n − ½) in Lemma 3.2 "has also appeared in related results on alternating projections (Kayalar and Weinert, 1988, Theorem 2)."
- Halmos and Nishio are not cited by Qin–Jones; they enter in Qin 2024. Qin–Jones present Thm 4.1 as their own result for general r (their proof is direct, Lemmas 4.6–4.9), so the general-r formula is theirs; the r = ½ case is owned by Duncan–Taylor 1976 Thm 7 (norm of a sum of two projections) combined with the DG rate.
- So for r = ½ the earliest owner is Duncan–Taylor 1976 (Thm 7) plus LWK 1994 (γ̄² = ‖P^DG‖). The precise Duncan–Taylor statement has not been read by us; Qin–Jones cite it.

### Verdict (unchanged)
OWNED IN SUBSTANCE. Gap (1−c)/2 at r = ½: Qin–Jones 2022, Thm 4.1 and Remark 4.5. Variance (Poincaré) form: not found stated; Dirichlet-form identity from Liu–Wong–Kong 1995 Lemma 3.

### Final credit line
"The bound is the Poincaré inequality of the random-scan two-block Gibbs sampler. Its spectral gap (1−c)/2 at r = ½ is Qin and Jones 2022 (Thm 4.1 and Remark 4.5; arXiv:2006.14801, p. 12–14), which for r = ½ follows from the norm of a sum of two projections (Duncan and Taylor 1976, Thm 7), with c the maximal correlation (Liu–Wong–Kong 1994, Thm 3.2) once the common part is removed. The Dirichlet form ½(d₁²+d₂²) is Liu–Wong–Kong 1995, Lemma 3. The variance form and the compression to the complement of the meet were not found stated."
