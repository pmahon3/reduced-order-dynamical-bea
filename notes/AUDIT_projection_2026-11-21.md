reviewed: false

# Audit: Proposition `prop:projection` ("projection criterion"), `paper/core.tex` ll. 528–553, with the claims at ll. 52, 553, 567, 644–652, 722 (mode: pure)

Skill: `/audit` v2.1 (tracked copy `notes/programme/audit_benchmark/AUDIT_SKILL_tracked_copy.md`), run by an independent agent on 2026-11-21. I did not open `SCOUT_projection*` or `projection_criterion_prior_art*`.

What was audited: the proposition, its proof, and the claims made for it:
- (C1) "The record fixes the response to d exactly to the extent that it fixes the projection of d's score onto the recorded path" (l. 553; repeated at ll. 52 and 722).
- (C2) "In each of the three regimes below that projection has a name" (l. 553). Together with "each proved case specialises it with no slack" (l. 652), this is tested only as far as it says the later cases instantiate eq. (projection).
- (C3) "Proposition~\ref{prop:projection} is as detailed as a class-free statement gets" (l. 652).

Everything else in the paper is out of scope.

Labels: ⟦HAND⟧ marks hand derivations; "checked" means a numerical check was run in this session. The scripts were inline and no files were written, so they are reproduced in §5.

---

## Audit: prop:projection (mode: pure)

### Declared contribution type(s): none declared

No seed or status note declares a type for this proposition. The paper presents it as the "one statement" that answers the interventional question (l. 52). The conclusion's "assembled from known pieces" (l. 720) covers §2–3 only, so it does not disclaim novelty for this proposition. Under the skill, an item without declared types is not ready for a Phase-2 gate. It was audited as Type 1 (new theorem), with Types 3 and 4 noted briefly.

### 1. Stripped statement

Take a stationary Markov process W = (X, Z) with generator L and stationary law π. Perturb the generator to L + hK. Set B = K*π/π and μ = Π_x π. Then, for recorded A,

  d/dh E_{π_h}[A(X)] = ∫_0^∞ E_π[A(X_t) B(W_0)] dt = ∫_0^∞ E_π[A(X_t) B̂] dt,  B̂ = E[B(W_0) | σ(X_s, s ≥ 0)].

Step 1 is the stationary linear-response (Green–Kubo / Agarwal) formula. Step 2 is the tower property, applied once for each t. The "criterion" says: if the law of the X path and the functional B̂ do not change along the fibre, then the response does not change. The hidden-coordinate clause says a change of coordinates on Z that commutes with K leaves the pair unchanged.

### 2. Correctness

**2a. The formula: correct, but the hypotheses are under-stated.** ⟦HAND⟧, checked numerically on a random 6-state chain with x ∈ {0,1}: ⟨A, P d⟩ = 0.0735993 and the Agarwal integral = 0.0735993.
- "π_θ mixing" does not give convergence of ∫_0^∞ E[A(X_t)B]dt. Nor does it give that (−L)⁻¹(A − πA) exists. Mixing without a rate gives only that the correlations tend to 0.
- What is needed:
  - a solvable Poisson equation for A, or integrable decay of correlations;
  - B ∈ L¹ or L²(π), that is, K*π ≪ π with an integrable density;
  - differentiability of h ↦ π_h together with P d = Π_x(−L*)⁻¹K*π.
- The last item is what the first equality of the proof uses. It is the content of Hairer–Majda 2010, Thm 2.3 and eqs (2.4)–(2.5), which I read at equation level. Their sufficient conditions are a weighted spectral gap (Assumption 1), differentiability of the semigroup in a, and integrability (Assumptions 2–3). Their Remark 2.4 says the spectral gap can be replaced by weak continuity plus solvability of the Poisson equation for the test function.
- The paper's own footnote (l. 649) lists Hairer–Majda and Agarwal as read at abstract level only.
- Fix: replace "mixing" with "the Poisson equation (−L)ψ = A − πA has a solution and B ∈ L²(π)", or cite HM Thm 2.3 and its hypotheses.

**2b. Conditioning on the infinite future recorded path: valid.**
- For each fixed t, A(X_t) is σ(X_{[0,∞)})-measurable. So E[A(X_t)B] = E[A(X_t)B̂] by the tower property, given B ∈ L¹ and A bounded.
- No interchange of the t-integral with the conditional expectation is used, and none would be licit, since ∫_0^∞ A(X_t)dt diverges pathwise.
- The σ-algebra is not forced. The same step works with σ(X_t) alone, giving E[B(W_0) | X_t]. That version needs only the one-time marginal μ, not the path law. This matters for 2c and 2e.

**2c. The hypothesis is stronger than the record that the definition uses.**
- The reduced effect (eq. reducedeffect) is defined on the record's *stationary one-time marginal* μ.
- The criterion asks that the *law of the recorded path* be constant on the fibre. When the record is static (Example B, whose record is the stationary law of m), the record as defined does not imply that the path law is constant on the fibre.
  - Example B specifies no dynamics. ⟦HAND — unverified⟧: under overdamped Langevin with unit mobilities, the hidden stiffness k sets the memory time of m, so the m-path law varies with k.
- So in the paper's own Corollary `cor:recorded` (V = m², equilibrium), the response β Cov(A, m²) is identified, but the hypothesis of `prop:projection` is not implied by the record. ⟦HAND⟧: for overdamped Langevin, the dynamical score is B = −βLV = 2βm(am + bm³) − 4βkc·m²(y − cm²) − 2. It depends on the hidden coordinate y and on (c, k). ⟦HAND — unverified⟧: its projection onto the m path depends on (c, k).

**2d. (C1) "exactly to the extent": false as written. The proof gives sufficiency only, and necessity fails.** ⟦HAND⟧, checked.

The counterexample is in Example C's own fibre, along the α–δ trade, which the paper calls content (Prop. `prop:kinds`):
- Base point (α, δ, κ, κ′, σ_x, σ_y) = (1, 2, 1, 0.5, 1, 1). Mate = (1.5, 1.5, 1, 0.75, 1, √2.75).
- The x-autocovariances agree to 6 decimals at t = 0, 0.5, …, 5. The two Gaussian x-path laws are therefore identical.
- The intervention d is a drift-rate change A → A + hE with E = diag(1, 5/8). This is diagonal, so it commutes with the hidden rescaling y ↦ λy: it is *covariant* in the paper's sense.
- The record is a centred Gaussian with variance P₁₁(h), so P_θ d is determined by dP₁₁/dh. That value is −1.0856481 at both points, so the reduced effect is identical.
- **It is constant along the whole trade, not just at the two points.** Checked at δ ∈ {2.0, 1.9, 1.75, 1.6, 1.5, 1.3}, with κ = 1, α = 3 − δ, κ′ = αδ − 1.5 and σ_y² = 5 − δ²: dP₁₁/dh = −1.0856481 and P₁₁ = 0.722222 at every point.
- The projected score differs, and varies continuously along the trade:
  - B = tr E − wᵀEᵀP⁻¹w is quadratic, so B̂ lies in the second chaos of the x path.
  - B̂ is determined by k(s,u) = c_sᵀ M_sym c_u, where c_s = P e^{−Aᵀs} e₁. With this sign of B, E[B̂ X_s X_u] = −2k(s,u).
  - Along the six points, k(0.5, 0) = 0.50561, 0.50231, 0.49736, 0.49241, 0.48911, 0.48251. At (1, 1): 0.19071 at the base against 0.19296 at the mate.
- Same law of the recorded path, same reduced effect, different projected score. The pair is not constant on the fibre while the response is.
- Non-uniqueness of the "conjugate variable" in nonequilibrium FDTs is itself noted in print. Seifert & Speck, EPL 89, 10007 (2010), read at abstract level, say that "the a priori surprising freedom apparently involved in different forms of the FDT in a NESS is clarified". The local shelf (`prior_art_targets.md` row 55) records their eqs (38) and (40) as an Agarwal form and a velocity form of the same response.
- Sanity check: the hidden rescaling y ↦ 2y leaves both the response and k unchanged, as the proposition's last clause says.

The structural reason: the response pairs B̂ only with the "time-integrated" directions A ↦ ∫_0^∞ E[A(X_t)·]dt, and that pairing has a large kernel among functionals of the path. A correct one-line replacement for C1 is: "the record fixes the response *if* it fixes the law of the recorded path and the projected score; the converse fails."

**2e. (C3) "as detailed as a class-free statement gets": not supported.** A sharper class-free statement, an exact iff that needs only the record of the definition, follows in two lines. ⟦HAND⟧, checked on the finite chain: μ·E[s|X₀] = P d to 7 digits.
- Let s_d = ∂_h log π_{θ,h}|₀ = (−L*)⁻¹(K*π)/π be the *static* score.
- Fisher's identity (marginal score = conditional expectation of the joint score) gives
  P_θ d = μ_θ · E_θ[s_d | X₀ = ·] = μ_θ · ∫_0^∞ E_θ[B_d(W₀) | X_t = ·] dt.
- Hence, on a fibre where μ_θ is fixed, P_θ d ∈ 𝒜_ρ **iff** x ↦ E_θ[s_d | X₀ = x] is constant on the fibre. This needs only the one-time marginal, not the path law.
- The iff is close to a restatement of the definition. That is the point: the class-free content is a *representation*. The only exact class-free criterion is near-tautological, and the paper's version is a strictly stronger sufficient condition.

**2f. (C2) "has a name": two of the three named projections are not E[B_d | X_{[0,∞)}] as the proposition defines it.**
- *Equilibrium (l. 567).* The paper writes "the score is β(V−EV)" and "B̂_d = β(E[V|X₀] − EV)". Under the proposition's definition B_d = K_d*π/π, a potential tilt has B_d = −βLV, both for overdamped Langevin and for Glauber jump rates. ⟦HAND⟧, checked numerically for Glauber on a 6-state chain: K*π/π = −βLV entrywise, and this differs from β(V − EV). For example, at the first state the values are 2.3652 and 0.3491.
  - β(V − EV) is the *static* score ∂_h log π_h, which was checked to equal it numerically. Its projection onto X₀ is the conditional mean.
  - So the equilibrium case is reached through the static/Fisher route of 2e, not by instantiating eq. (projection). Projecting −βLV onto the recorded path gives a different random variable: it carries the smoothed hidden force.
- *Recorded push (l. 644).* B̂_d = D₁⁻¹(ẋ₁ − E[ν_{s,1} | X_{[0,∞)}]) is not a random variable, since ẋ₁ is distributional. It is not E[−∂₁log p_s(W₀) | X_{[0,∞)}] either. The literal b₁ part does not integrate to Cov(A, x₁). ⟦HAND⟧, checked on Example C's base point: −∫⟨x₁(t) b₁(0)⟩dt = 0.6111 = Cov − 2∫⟨x₁ν₁⟩, whereas Cov = 0.7222.
  - The final χ of eq. (velocitysplit) is right (owned: Chetrite–Falkovich–Gawędzki, Speck–Seifert, Baiesi–Maes–Wynants). But its "ẋ₁" is a time-symmetric (Stratonovich-type) object that has the same integrated correlations as B̂, not B̂ itself.
- *Time-scale separation (l. 611).* ⟦HAND — unverified⟧: "the conditional covariance under ν_x" comes from differentiating the averaged drift, a static quotient (eq. avgeffect). It is therefore a static-score object, not E[B_d | path]. This was not checked numerically.
- Net: three different objects carry the name "projected score". "Specialises it with no slack" (l. 652) is not literally true. The cases share the response *value*, not the projected object, and this is 2d's non-uniqueness again.

**2g. The hidden-coordinate clause: correct, but the formula is not needed for it.**
- If ψ commutes with K, then B transforms as a scalar under ψ, and conditioning on an unchanged X path gives an unchanged B̂.
- More simply, the intervened full system at θ^ψ is the ψ-image of the one at θ, so its x-marginal derivative is identical. The proposition's formula plays no role.
- Confirmed in the C check above.

### Pure Verdict: KNOWN (trivial consequence of standard techniques). Task vocabulary: PARTLY OWNED, with a residual that has no mathematical substance.

- Every ingredient is owned in print.
- The composed statement, "the response is fixed if the path-projected score is fixed on the fibre", was not found stated anywhere.
- That composition is the residual. It is two lines long, its "exactly" form is false (2d), and its correct iff form is Fisher's identity (2e).

This is a two-step consequence of standard results, each ingredient read at equation level except where marked.

| Step | Owner | Read level |
|---|---|---|
| Response of the stationary law to a generator perturbation, as ∫_0^∞ correlation of A(X_t) with K*π/π, or as ⟨∂L L⁻¹φ, μ⟩ | Hairer & Majda, *Nonlinearity* 23 (2010), Thm 2.3, eqs (2.4)–(2.5), Remarks 2.4–2.5 (Green–Kubo form); Agarwal, *Z. Phys.* 252 (1972) | HM: equation level (full theorem and remarks, this session). Agarwal: not read (the paper cites it; it is equivalent to HM (2.5)). |
| Same representation in discrete time, as the limit of a correlation between centred time-averaged cost and the score martingale, under geometric ergodicity | Glynn & Olvera-Cravioto, *Stochastic Systems* (2019), arXiv:1707.02659, eqs (1.2)–(1.5), Thm 2.10, Lemma 2.9 (Poisson equation); earlier Glynn 1986/1990 (likelihood-ratio or "efficient score" method for steady-state sensitivity) | equation level (2019); 1986/1990 at title/abstract |
| Conditioning the score on the observed σ-algebra | Fisher's identity / missing-information principle: observed-data score = E[complete-data score given observed data] (Fisher 1925; Louis, JRSS-B 1982; textbook form Cappé–Moulines–Rydén 2005, ch. 10, used for HMM smoothing scores) | statement level via secondary sources; primary not re-read. Standard. |
| Physics form of the conditioning: linear (and second-order) response of a coarse-grained observable via the micro path-action derivative conditioned on coarse data, S′_ij = (1/P^eq_ij)∫_{ij} dω p^eq(ω) s′(ω) (expectation given X₀ = i, X_t = j), with ⟨O(X_t)⟩ = ⟨O⟩_eq + ε Σ S′_ij P^eq_ij O(j) | Basu, Helden & Krüger, PRL 120, 180604 (2018), eqs (2)–(4), (6) | full text read (arXiv:1707.00932v2). Already shelved at `notes/literature/basu2018`, but the paper cites it at abstract level only (l. 649). |

Why KNOWN rather than NOVEL or UNCLEAR:
- The formula is step 1 followed by one application of the tower property.
- The criterion is "if everything the response depends on is fixed, the response is fixed".
- The exact form is Fisher's identity applied to h ↦ π_h.
- An expert would call each step routine. The skill's "trivial consequence of standard techniques" applies.

The read-depth cap binds only on a NOVEL verdict. It is not triggered here: every ingredient is at equation level except Fisher's identity, which is textbook.

What is *not* owned, and why it is not a residual:
- I found no source that states the identifiability *use*: "the record identifies the interventional response if the path-projected score is fibre-constant".
- But that use is a direct reading of the representation. Its "exactly" form is false (2d), and its correct iff form is Fisher's identity (2e). So no non-trivial residual remains.

Neighbours, not owners:
- Abramov & Kjerland, arXiv:1305.0862 (2013), read at summary level. The response of slow observables is written as a correlation with the slow-marginal score, ∂b̄/∂x. This is approximate and needs the reduced model's slow density and autocorrelations to match.
- Lucarini, J. Stat. Phys. 173 (2018), abstract level. Response from a subset of observables, "predictors and predictands".
- Baldovin, Cecconi & Vulpiani, PRR 2 043436 (2020), abstract level. Hidden variables obstruct inferring causation from response.
- Hansen & Sokol, EJP (2014), abstract level. Post-intervention SDE laws are identifiable from the generator, not from partial records.
- Zweig et al. (2025), arXiv:2505.15987, abstract level. Interventional SDE identifiability from stationary laws.

Neighbours in filtering:
- Heng, Houssineau & Jasra, arXiv:2105.04912 (2021), read at summary level. The score of a partially observed diffusion's path law is written as a smoothing expectation of the Girsanov complete-data score. This is Fisher's identity on the path, the same projection as B̂, applied to parameter estimation rather than to the response of the stationary law.

Fields swept: physics response theory, sensitivity analysis or simulation, statistics (missing data, HMM), filtering (one targeted search), climate FDT, causal inference (SDE interventions, response-based causation).

Econometrics got one targeted search, on identification of policy counterfactuals from reduced forms. It returned only abstract-level neighbours, for example Kasy on the identification of policy effects, and none states the criterion. That field is **thinly swept**.

`owned_by` entries for the seam map:
- Hairer–Majda 2010 Thm 2.3, (2.5): region = stationary response representation; verified at equation level.
- Glynn–Olvera-Cravioto 2019 (1.5) and Thm 2.10: region = discrete-time steady-state score-correlation gradient; equation level.
- Fisher / Louis identity: region = projection of the score onto observed data, exact iff form; textbook, secondary read.
- Basu–Helden–Krüger 2018 eqs (3)–(4): region = response of coarse-grained observables via conditional micro-action; full text read.

### Applied Verdict: not evaluated

### Contribution Type Verdicts: not evaluated (mode = pure)

If this were treated as a theory item:
- **Type 3 FAIL.** There is no method transfer beyond what Fisher's identity already gives.
- **Type 4 FAIL.** "Projected score" names at least three different objects (2f). It enables no statement that is unavailable in standard vocabulary: "conditional expectation of the static score given the recorded state".

### Recommendation

Do not claim this as a result. Restate it as a lemma with credit.
1. State the hypotheses properly: Poisson solvability and B ∈ L², or HM Thm 2.3. Drop "mixing".
2. Either keep the sufficient condition and replace "exactly to the extent" (ll. 52, 553, 722) with "if; the converse fails", or state the iff via the static score and Fisher's identity (2e) and cite it.
3. Withdraw "as detailed as a class-free statement gets" (l. 652).
4. Fix l. 567: the equilibrium B̂ is a projection of the static score, not of K*π/π. Fix l. 644: ẋ₁ is not E[B_d | path].
5. Cite Basu–Helden–Krüger 2018 eqs (3)–(4) at the read level (now equation level), and Glynn–Olvera-Cravioto 2019.

Only (2) and (3) change claims. Per programme rules the paper text is the author's to edit; these are recommendations.

WHY.md bearing (one line): the response to acting on the system is a question the record's context cannot ask. The proposition says which hidden piece, the score's conditional expectation, would have to be glued in to answer it. But that is the standard conditional-score identity, and the 2d example shows the glued piece is not unique: different local completions give the same answer. That is a composition, not a circle.

### Referee estimate: REJECT-LIKELY

- **Venue class:** none.
- **Value carried by:** none of factors 1–2. At most factor 4: it organises the three regimes under one response representation, but 2f shows they are not literally one object.
- **Main risk a referee would raise:** "The central claim (C1, 'exactly to the extent') is false: Example C's own fibre gives a covariant counterexample to necessity. What remains is Agarwal/Green–Kubo plus the tower property, and its exact version is Fisher's identity. No new statement." Reworded as 'if' and credited, it would pass as a lemma inside the host paper.
- **Basis:** a wrong central claim, plus no new statement beyond a two-step composition of owned results. It is not based on the "owner in print, not credited" cap, because the composed statement itself was not found in print. The UNCLEAR cap does not apply.

---

## 5. Numerical checks (inline, reproduced)

1. **Random 6-state chain** (x ∈ {0,1}, z ∈ {0,1,2}), random rates Q and a random rate perturbation K.
   - P d from a finite difference of the stationary law: ⟨1{x=1}, P d⟩ = 0.07359930.
   - Agarwal integral ∫_0^200 π(B · e^{Qt}Ā) dt = 0.07359930.
   - Fisher identity: μ·E[s|x] = (−0.0735993, 0.0735993), equal to P d.
2. **Reversible Glauber chain**, β = 1.3, random U and V, tilt U → U − hV.
   - K*π/π = −βLV entrywise.
   - It differs from β(V − EV). For example, the first two states give (2.3652, 2.1602) against (0.3491, 0.4254).
   - The numerical ∂_h log π_h equals β(V − EV).
3. **Example C fibre** (the base and mate of 2d).
   - The x-autocovariances are equal at 11 lags.
   - Covariant E = diag(1, 0.625): dP₁₁/dh = −1.0856481 at both points.
   - B̂ kernel k(0.5, 0) = 0.50561 against 0.48911, and k(1, 1) = 0.19071 against 0.19296.
   - Hidden rescaling y ↦ 2y: response and k unchanged.
   - A non-covariant variant, E with an off-diagonal entry, gives the same pattern: responses 0.94701 at both points, k(0, 0) = −0.6957 against −0.8765.
4. **Example C, recorded push.**
   - Response (A⁻¹)₁₁ = 1.3333 and Cov/D₁ = 1.4444.
   - −∫⟨x₁ b₁⟩/D₁ = 1.2222 = (Cov − 2∫⟨x₁ν₁⟩)/D₁.
   - So the literal b₁ part is not Cov(A, x₁).

Tools: numpy and scipy (`expm`, `null_space`, `solve_continuous_lyapunov`, `quad`). No files were written.
5. Fibre-wide check of 2d: δ ∈ {2.0, 1.9, 1.75, 1.6, 1.5, 1.3} gives dP₁₁/dh = −1.0856481 throughout, P₁₁ = 0.722222 throughout, and k(0.5, 0) = 0.50561 → 0.48251.

All numbers are from this agent's own scripts. They have not been verified independently.

### Scripts (as run; condensed)

```python
# common: import numpy as np; from scipy.linalg import expm, null_space, solve_continuous_lyapunov as lyap; from scipy.integrate import quad
# (1) finite chain: response formula + Fisher identity
rng=np.random.default_rng(1); S=[(x,z) for x in range(2) for z in range(3)]; n=6
def stat(Q): w=null_space(Q.T)[:,0]; return w/w.sum()
Q=rng.random((n,n)); np.fill_diagonal(Q,0); np.fill_diagonal(Q,-Q.sum(1))
K=rng.random((n,n))-0.3; np.fill_diagonal(K,0); np.fill_diagonal(K,-K.sum(1))
pi=stat(Q); h=1e-6; dpi=(stat(Q+h*K)-stat(Q-h*K))/(2*h)
A=np.array([1.0*(s[0]==1) for s in S]); B=(K.T@pi)/pi; Ac=A-pi@A
agarwal=quad(lambda t: pi@(B*(expm(Q*t)@Ac)),0,200,limit=400)[0]   # vs sum(dpi[x=1])
s=dpi/pi  # static score; mu(x)*E[s|x] = marginal of dpi
# (2) Glauber tilt: rates G_ij = exp(-beta*((U_j-hV_j)-(U_i-hV_i))/2); K = dG/dh
#     compare (K.T@pi)/pi with -beta*G@V and with beta*(V-pi@V) and with (dpi/dh)/pi
# (3)+(5) Example C fibre, intervention A -> A + hE, E = diag(1, 0.625)
def statc(A,Sig): return lyap(-A,-Sig)
for d in [2.0,1.9,1.75,1.6,1.5,1.3]:
    a=3-d; kp=a*d-1.5; A=np.array([[a,1],[kp,d]]); Sg=np.diag([1,5-d*d])
    r=(statc(A+h*E,Sg)[0,0]-statc(A-h*E,Sg)[0,0])/(2*h); P=statc(A,Sg)
    M=E.T@np.linalg.inv(P); Ms=(M+M.T)/2; c=lambda s_: P@expm(-A.T*s_)[:,0]
    print(d, r, c(0.5)@Ms@c(0))
# equal-response E found by null_space of (r_base - r_mate) over the 4 elementary E's (non-covariant case)
# (4) base point: Ai=inv(A); Qm=A@P-P@A.T; -int<x1 b1> = (Ai@P@A.T)[0,0]; int<x1 nu1> = 0.5*(Ai@Qm)[0,0]
```
