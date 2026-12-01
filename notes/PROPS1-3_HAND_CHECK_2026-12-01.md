reviewed: false

# Hostile hand check of Propositions 1–3 (core.tex), 2026-12-01

Read: core.tex §2.1 (lines 66–70), §2.3 Def. errors (150–157), §3 (234–504). Nothing under `notes/` was read.
Scripts (not in the project): `/tmp/props_check/{check,brute,froots}.py`. Everything below marked ⟦HAND⟧ is the
checker's own argument, unverified by Lean.

Brute-force tester used throughout (`brute.py`): grid a cube about θ (41 points per axis; half-widths 0.2, 0.02, 0.002),
optionally keep only points with h = 0, group points by the parameter tuple that fixes the law (Gaussian means, injective
in the law), and report whether g is constant on every group. This is an independent route from the Dg·ker criterion.
One artefact: for ρ = t³ at half-width 0.002 the rounding to 9 decimals merges distinct values of t³ ≈ 1e-8, so the
"False" in that one cell is a rounding artefact, not a finding.

---

## Proposition 1 (prop:kernel): WRONG in the Fisher clause; the other three clauses are proved

### Counterexample to the clause "vᵀI(θ)v = 0 for every v ∈ ker Dρ(θ)"
Θ = ℝ², ρ(θ) = θ₁³, 𝒞 = ℝ, Λ(c) = N(c^{1/3}, 1), ε = 0, θ = 0.
- Ψ(θ) = Λ(ρ(θ)) = N(θ₁, 1). Λ is injective. ρ is smooth (C^∞).
- Fibre of 0 is the line {θ₁ = 0}; 0 is not isolated in it. All hypotheses as stated hold.
- Dρ(0) = 0, so e₁ ∈ ker Dρ(0).
- I(0)₁₁ = 1 (computed by sympy: ∫ (∂ log p)² p dy = 1). So e₁ᵀI(0)e₁ = 1 ≠ 0.
- Cause: I_𝒞(c) = 1/(9 c^{4/3}) (sympy) is infinite at c = 0, so the chain rule (eq:fisher at ε = 0) fails.
The proof's step "At ε = 0, (eq:fisher) is … the chain rule" uses a hypothesis the statement does not make: ρ
differentiable at θ and Λ regular at ρ(θ) (for instance c ↦ √p_c differentiable in L², which makes I_𝒞(ρ(θ)) finite).
The paper asserts eq:fisher with no regularity anywhere.

### The other clauses
- *Equivalence.* Correct. It shows more than stated: equivalence for every statistic, not only reduced observables.
  Needs no regularity. The parenthetical "the reduced observables among them" is fine.
- *Non-identification, local and global.* Correct under Def. def:local with A = the fibre: for every U the fibre ∩ U holds
  θ and some θ′ ≠ θ that are equivalent, so the identity is identified on no fibre ∩ U, hence not locally identified at θ;
  and not on the fibre. "Locally identified" is read as in def:local. The point θ′ named in the hypothesis is not used
  in this step (harmless). Non-isolation is needed only for the local part; the global part needs only a fibre with two
  points.
  - Instance (brute.py): ρ = θ₁+θ₂, Λ = N(c,1), identity within the fibre {θ₁+θ₂ = 0}: not identified on any of the
    three cubes. e₁−e₂ gives vᵀIv = 0 with I = [[1,1],[1,1]].
  - Just outside (isolated point): ρ(t) = t² on ℝ at t = 1, fibre {1, −1}. Identified on all three cubes about 1;
    not identified on a cube about 0 of half-width 1.2. So non-isolation is needed for the local claim, not the global.
- *Compatible set.* Correct: Ψ(θ′) = Ψ(θ) gives Δφ(θ′) = Δφ(θ) for the fixed φ of eq:beta. No regularity needed.

### Repair
1. Old (once):
   `and let $\theta$ not be an isolated point of its fibre. Then`
   New:
   `and let $\theta$ not be an isolated point of its fibre. For the third claim let $\rho$ be differentiable at $\theta$ and $c\mapsto\sqrt{p_c}$, the root density of $\Lambda(c)$, be differentiable in $L^{2}$ at $\rho(\theta)$. Then`
2. Old (once):
   `the chain rule for the Fisher information of $\Lambda\circ\rho$. For`
   New:
   `the chain rule for the Fisher information of $\Lambda\circ\rho$, which holds under that hypothesis. Without it the clause fails: $\rho=\theta_1^{3}$, $\Lambda(c)=N(c^{1/3},1)$ give $I(0)_{11}=1$. For`

---

## Proposition 2 (prop:target): CORRECT WITH GAP

Gaps: (a) regularity unstated (Θ, 𝒞 open in Euclidean space; ρ C¹ at least; g differentiable near the point; Lee Thm 4.12
is for smooth maps); (b) the hypothesis "[Dρ; Dg] has constant rank" is idle for the equivalence as worded ("on a
neighbourhood"); it feeds only the "condition at the point suffices" sentence, which sits in the proof, not the
statement.

### Global part
- *If.* Correct. "Equivalent for every reduced observable" gives equal laws of the record because at ε = 0 every
  statistic, indicator statistics 1_A included, is a reduced observable (φ′ = functional∘Λ); this is implicit but right.
  Λ injective then gives ρ(θ) = ρ(θ′).
- *Only if.* Correct; does not use injectivity of Λ.
- Just outside (Λ not injective): Λ(c) = N(c², 1), ρ = θ₁, g = θ₁ ∈ 𝒜_ρ, but (t,0) and (−t,0) are equivalent with g
  differing. brute.py: not identified on any cube. So injectivity is needed for "If".

### Local part
- *Each fibre meets U in one slice.* Correct, and it does need injectivity of the map on the 𝒞 side: the rank theorem
  gives charts φ at θ and ψ at ρ(θ) with ψ∘ρ∘φ⁻¹(x, z) = (x, 0); ψ is a chart, hence injective, so ρ(θ′) = ρ(θ″) iff the
  x-coordinates agree. The text says "coordinates near θ in which ρ is a linear projection", which hides that a chart on
  𝒞 is used and that its injectivity carries the step. A cube in φ-coordinates makes each slice {x}×(cube) connected.
- *Equivalence = same ρ on U.* Needs Λ injective only on ρ(U) (the global hypothesis is more than needed; not an error).
- *Constant on slices ⟺ Dg annihilates ker Dρ on U.* Correct for g differentiable (mean value on a connected open set).
- *Quantifiers.* Locally identified at θ ⟹ identified on some U₀ ⟹ on a cube U ⊂ U₀ ⟹ annihilation on U. Converse: a cube
  inside the neighbourhood where annihilation holds. Both right; "A neighbourhood on which either holds contains such a
  cube" carries it. "Locally identified" is read as in def:local with A = Θ.
- *Last sentence.* Correct: with both ranks constant near θ and equal at θ (Dg(θ) ∈ rowspan Dρ(θ)), they are equal near
  θ, so Dg ∈ rowspan Dρ near θ. The example ρ = θ₁, g = θ₂² at 0 is right: Dg(0) kills ker Dρ(0) = span e₂, rank[Dρ;Dg]
  is 1 at 0 and 2 at (0,1) (sympy), and g is not identified on any cube (brute.py).

### Instances (brute.py, sympy ranks)
| case | criterion | brute force on cubes 0.2/0.02/0.002 |
|---|---|---|
| ρ=θ₁, g=sin θ₁ | Dg·e₂ = 0; ranks (1,1) | identified, all three |
| ρ=θ₁, g=θ₁+θ₂ | Dg·e₂ = 1; ranks (1,2) | not identified, all three |
| ρ=θ₁, g=θ₂² (rank[Dρ;Dg] not constant) | holds at 0 only | not identified |
| ρ=t³ in 1-D (Dρ rank not constant), g=t | fails at 0 | identified (0.2, 0.02); 0.002 is a rounding artefact |
| ρ=t² in 1-D (Dρ rank not constant), g=t³ | holds on a neighbourhood | not identified |
The last two show both directions of the local equivalence fail without constant rank of Dρ.

### Regularity actually needed
Θ open in ℝⁿ; 𝒞 a manifold (open in ℝᵐ) near ρ(θ); ρ C¹ near θ; g differentiable near θ. Lee Thm 4.12 is stated for
smooth maps. A C¹ rank theorem exists (recalled: Rudin, *Principles*, 3rd ed., Thm 9.32; not checked against the
source). The paper states no smoothness for ρ or g in §3 (grep for smooth / differentiable / C^1 / open finds only §2 and
Prop. forward).

### Repair
1. Old (once):
   `Locally: at a point near which $D\rho$ and $[D\rho;\,Dg]$ have constant rank, $g$ is locally identified if and only if $Dg\,v=0$ for every $v\in\ker D\rho$ on a neighbourhood.`
   New:
   `Locally, with $\Theta$ and $\mathcal{C}$ open in Euclidean spaces, $\rho$ continuously differentiable and $g$ differentiable near the point: at a point near which $D\rho$ has constant rank, $g$ is locally identified if and only if $Dg\,v=0$ for every $v\in\ker D\rho$ on a neighbourhood; if $[D\rho;\,Dg]$ has constant rank there too, the condition at the point suffices.`
2. Old (once):
   `By the constant rank theorem \parencite[Thm 4.12]{lee2012} there are coordinates near $\theta$ in which $\rho$ is a linear projection.`
   New:
   `By the constant rank theorem \parencite[Thm 4.12]{lee2012} \CHECK{stated there for smooth maps; the $C^{1}$ case is the rank theorem, Rudin, Thm 9.32, recalled} there are charts near $\theta$ and near $\rho(\theta)$ in which $\rho$ is a linear projection. The chart on $\mathcal{C}$ is injective, so two points have the same image under $\rho$ exactly when their projections agree.`

---

## Proposition 3 (prop:rank): CORRECT WITH GAP

Gaps: (a) the hypothesis "I_{𝒞,k} nonsingular" is unused for the stated equivalence; the third paragraph of the proof
("Joint equivalence") proves a null-space claim that the statement does not make; (b) regularity unstated (ρ_k, h C¹;
g differentiable; Θ open); (c) quantifier order in the converse: U is fixed before the neighbourhood of (eq:rank) is
known, so U must be shrunk into it (harmless once said); (d) the converse of step 1 (one slice ⟹ jointly equivalent)
is used but not stated; (e) "nonsingular there" is ambiguous between at and near ρ_k(θ).

### Step by step
- *Jointly equivalent points of U∩Θ_adm lie on one slice.* Correct. Λ_k injective on V_k ∋ ρ_k(θ), U ⊂ ⋂ ρ_k⁻¹(V_k)
  (continuity of ρ_k, which C¹ gives but the statement does not state). Equal laws give equal ρ_k; h = 0 at both. So
  both lie on one level set of F = (ρ₁,…,ρ_K,h). In rank-theorem charts for F (ψ injective, as in Prop. 2) a cube meets
  each level set in one connected slice. The slices through points of U∩Θ_adm have h = 0 and lie in Θ_adm, and they
  cover U∩Θ_adm. The converse (one slice ⟹ equal ρ_k ⟹ equal Λ_k ⟹ jointly equivalent) is trivial and needed for
  "identified ⟹ constant on slices"; the proof says only "as in the proof of Proposition 2".
- *Propagation to a neighbourhood in Θ.* Correct: Dg(θ) ∈ rowspan R(θ) gives rank[R;Dg](θ) = rank R(θ); both constant
  near θ, so equal near θ, which is (eq:rank) on a neighbourhood of θ in Θ (off Θ_adm too). This is exactly where
  constant rank of [R;Dg] is used.
- *Converse.* Correct after shrinking U into the neighbourhood where (eq:rank) holds.
- *"Joint equivalence" paragraph.* The algebra is right (PSD sum, each I_{𝒞,k} positive definite ⟹ zero iff all
  Dρ_k v = 0; a symmetric PSD matrix's row span is the complement of its null space). The null space is
  ⋂ker Dρ_k, not ker R: Dh does not enter the metric. The paragraph establishes nothing the statement asserts, so the
  nonsingularity hypothesis is idle. The N(c³,1) remark is right: injective, I_𝒞(0) = (3·0²)² = 0.
- "Locally identified … given the constraints" is def:local with A = Θ_adm. Consistent with Props 1 and 2.

### Instances (brute.py, sympy ranks)
| case | ranks (R, [R;Dg]) | brute force |
|---|---|---|
| ρ₁=θ₁, ρ₂=θ₂, h=θ₃−θ₁, g=θ₃ | (3,3) | identified on Θ_adm, all cubes |
| same, no h, g=θ₃ | (2,3) | not identified |
| same, no h, g=θ₁+θ₂ | (2,2) | identified |
| Θ=ℝ², no ρ, h=θ₂, g=θ₁θ₂ at (0.5,0) | (1,1) at (0.5,0); (1,2) at (0.5,0.1) | identified on Θ_adm, all cubes |
| law N(θ₁²,1) at 0 (Λ not injective near), g=θ₁ | Dg·ker = 0 | not identified |
Row 4 is just outside "[R;Dg] constant rank": g is locally identified given the constraint but (eq:rank) fails at
every point off Θ_adm. So that hypothesis is needed for the "on a neighbourhood of θ" form. Note the more natural
condition "Dg ∈ rowspan R at points of Θ_adm near θ" needs only constant rank of R. Row 5 shows local injectivity
of Λ_k is needed.

### After-proof paragraph
- f(c) = c + c² sin(1/c) needs f(0) = 0 stated. f′(0) = lim f(c)/c = 1 (sympy limit; mpmath values 1.0008, 0.99999965,
  1.0000000005 at c = 1e-3, 1e-6, 1e-9). For N(f(c),1) the score at 0 is y·f′(0), so I_𝒞(0) = 1. Correct.
- Not injective near 0: f′(c) = 1 − cos(1/c) + 2c sin(1/c). ⟦HAND⟧ At 1/c = 2πn − δ, f′ ≈ δ²/2 − 2cδ, negative for
  0 < δ < 4c, minimum ≈ −2c². Numerically f′ ≈ −5.07e-4, −5.07e-6, −5.07e-8 at n = 10, 100, 1000. Explicit equal values
  (mpmath, 40 digits), three points each:
  - n=10: f(0.0159095855054911) = f(0.0159235687863883) = f(0.0159375643592285) = 0.0159154915794170164
  - n=100: f(0.00159154352841495) = f(0.0015915574939183) = f(0.00159157145954419)
  - n=1000: f(0.000159154937189454) = f(0.00015915495115478) = f(0.000159154965120107)
  Correct.
- Also I_𝒞(c) = f′(c)² vanishes at c = 1/(2πn), so I_𝒞 is singular at points arbitrarily near 0. The example therefore
  refutes "nonsingular at ρ_k(θ) ⟹ Λ_k injective near", which is what the paragraph says. It does not refute "nonsingular
  near" (gap e).
- *C¹ into L² claim.* ⟦HAND⟧ Correct. Let s(c) = √p_c be C¹ from an open set of ℝᵐ into L², with Ds(c₀) injective.
  Then ‖Ds(c₀)v‖ ≥ m‖v‖ for some m > 0 (finite dimension). Pick r with ‖Ds(c) − Ds(c₀)‖ < m/2 on B(c₀,r). For a, b in
  the ball, the mean value inequality gives ‖s(a) − s(b) − Ds(c₀)(a−b)‖ ≤ (m/2)‖a−b‖, so ‖s(a) − s(b)‖ ≥ (m/2)‖a−b‖ > 0.
  So s is injective, hence c ↦ p_c, hence Λ, on the ball. I_𝒞 = 4 Ds^⊤Ds is the Gram matrix of the columns of Ds,
  nonsingular iff Ds is injective. Gaussian location: 4∫(∂_c√p)² dy = 1 (sympy); ‖s_a − s_b‖² = 2 − 2e^{−(a−b)²/8} > 0
  for a ≠ b; ‖Ds_0 − Ds_{0.001}‖² ≈ 1.9e-7, consistent with continuity. In the f-family ‖Ds_c‖² = f′(c)²/4 jumps between
  0 (at 1/c = 2πn) and 1/4 (at c = 0), so it fails exactly the C¹ hypothesis.

### Repair
1. Old (once):
   `let $\theta\in\Theta_{\mathrm{adm}}$ be a point near which the stacked matrix`
   New:
   `let $\rho_1,\dots,\rho_K$ and $h$ be continuously differentiable and $g$ differentiable near $\theta$, let $\theta\in\Theta_{\mathrm{adm}}$ be a point near which the stacked matrix`
2. Old (once):
   `and let each reduced information matrix $I_{\mathcal{C},k}$ be nonsingular there. Then`
   New (option A, keep the metric claim and say it):
   `and let each reduced information matrix $I_{\mathcal{C},k}$ be nonsingular at $\rho_k(\theta)$. Then the data metric \eqref{eq:jointmetric} at $\theta$ has null space $\bigcap_k\ker D\rho_k$, and`
   The sentence then continues "… and $g$ is locally identified …". The user may prefer option B:
   drop the clause from the statement and move the "Joint equivalence" paragraph after the proof as a remark.
3. Old (once):
   `Each level set meets $U$ in one connected slice with tangent space $\ker R$.`
   New:
   `Each level set meets $U$ in one connected slice with tangent space $\ker R$. Conversely two points of one slice have equal $\rho_k$, so they are jointly equivalent.`
4. Old (once):
   `Conversely \eqref{eq:rank} gives the annihilation on $U\cap\Theta_{\mathrm{adm}}$.`
   New:
   `Conversely, with $U$ shrunk into the neighbourhood of \eqref{eq:rank}, \eqref{eq:rank} gives the annihilation on $U\cap\Theta_{\mathrm{adm}}$.`
5. Old (once):
   `with $f(c)=c+c^{2}\sin(1/c)$ has`
   New:
   `with $f(c)=c+c^{2}\sin(1/c)$ and $f(0)=0$ has`

Every old string above was checked with Python `text.count(old) == 1` against core.tex as read on 2026-12-01.
With option A, the "Joint equivalence" paragraph opener (`\emph{Joint equivalence.} Observational equivalence here is
joint: …`, also once) can stay as the proof of the new clause.

---

## Regularity summary
| result | needs | stated? |
|---|---|---|
| Prop 1 equivalence, non-identification, compatible set | Θ a topological space; nothing else | yes (nothing needed) |
| Prop 1 Fisher clause | ρ differentiable at θ; √p_c L²-differentiable at ρ(θ) | no; counterexample above |
| Prop 2 global | none | — |
| Prop 2 local | Θ, 𝒞 open Euclidean; ρ C¹; g differentiable | no |
| Prop 3 | ρ_k, h C¹ (continuity of ρ_k used explicitly); g differentiable; Θ open | no |
| Lee Thm 4.12 as cited | smooth maps | the citation covers smooth only |
