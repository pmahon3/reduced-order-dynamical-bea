# Literature search: notation for parameters, states, observations and reductions (2026-11-27)

One search agent (sonnet), 39 tool calls. Registered beforehand in `doc/LOG.md`, entry of 2026-11-27 (12:20).
Part 1 is the agent's report, verbatim. Part 2 is what was then checked at the page in the main session.
A source listed in Part 1 only is "reported by a search", not read.

## Part 1. The agent's report (verbatim)

## Notation survey (Q1-Q7). Many primary sources could not be opened; see section 3.

### 1. Sources opened
| Source | URL | What I read | Notation / sentence as printed | Q |
|---|---|---|---|---|
| Higham, "What is backward error?" (nhigham.com, 2020) | https://nhigham.com/2020/03/25/what-is-backward-error/ | full page (via fetch tool) | η(y) = min{ε : y = f(x+Δx), ‖Δx‖ ≤ ε‖x‖}. Forward error ≲ cond(f,x) η(y). The page has no E,f formula and no ODE formula. It names "defect control" and "shadowing" in prose only. | Q1 |
| Corless, "Numerical Methods for Chaotic ODE" (2025, not the 1992/1994 papers) | https://arxiv.org/html/2501.06123v1 | full text (fetch summary) | Perturbed problem: Ẏ(t) = F(Y(t)) + εv(t). Residual r(t) = Ẏ − F(Y) = εv(t). Modified equation: Ẏ = F(Y) + hJ_F(Y)F(Y) + O(h²). Definition 1: ẏ₁ = f(y₁) + ε₁v₁(t) and ẏ₂ = f(y₂) + ε₂v₂(t) with y₁(0) = y₂(0). Shadowing keeps Ẏ = F(Y) and the exact trajectory "starts at a slightly different set of initial conditions". | Q1 |
| Dashti & Stuart, "The Bayesian Approach to Inverse Problems" | https://arxiv.org/pdf/1302.6989 | pp. 1-3 | "finding u ∈ ℝⁿ from y ∈ ℝᴶ where u and y are related by y = G(u). We refer to y as observed data and to u as the unknown." y = G(u) + η, "η represents the observational noise". G: ℝⁿ→ℝᴶ. | Q2 |
| Stuart, Acta Numerica 19 (2010), "Inverse problems: a Bayesian perspective" | https://authors.library.caltech.edu/71949 (open PDF) | pp. 454-457 | "to find u, an input to a mathematical model, given y an observation of (some components of, or functions of) the solution of the model. We have an equation of the form y = 𝒢(u)". "We will refer to 𝒢 as the observation operator." Footnote: "often denoted with the letter ℋ in the atmospheric sciences community". Least squares: argmin_{u∈X} ½‖y − 𝒢(u)‖²_Y. Noise is η. | Q2 |
| Kantas, Doucet, Singh, Maciejowski, Chopin, Stat. Sci. 30 (2015) | https://arxiv.org/pdf/1412.8695 | pp. 1-6, plus ar5iv text | X₀ ~ μ_θ(x₀), Xₙ \| (X₀:ₙ₋₁ = x₀:ₙ₋₁) ~ f_θ(xₙ \| xₙ₋₁); Yₙ \| (…) ~ g_θ(yₙ \| xₙ); "θ ∈ Θ the parameter of the model". Likelihood p_θ(y₀:ₙ). "Although it is possible to define an extended state that includes the original state Xₙ and the parameter θ and then apply standard particle methods…". Naive extended process "does not possess any forgetting property". Fix: "artificial dynamics", "the static parameter is transformed to a slowly time-varying one". | Q3 |
| Rubenstein et al. 2017, "Causal consistency of structural equation models" | https://ar5iv.labs.arxiv.org/html/1707.00819 | Definition 3 (fetch summary) | "ℳ_Y is an exact τ-transformation of ℳ_X if there exists a surjective order-preserving map ω: ℐ_X → ℐ_Y such that ℙ^{i}_{τ(X)} = ℙ_Y^{do(ω(i))}". τ: 𝒳→𝒴 acts on states. ω acts on interventions. Parameters are not mapped. | Q6 |
| Pavliotis & Stuart, MLE drift for multiscale diffusions | https://ar5iv.arxiv.org/html/0806.3248 | first ~100k characters | "We assume that y(t) is fast, relative to x(t)". Fast variable has dy/dt = (1/ε)g₀ + …. "y will traverse its invariant measure with density ρ(y;x)" when x is frozen. F(x) := ∫ f₁(x,y)ρ(y;x)dy. "Here ξ∈𝒳 is a fixed parameter"; "the dynamics for y with x viewed as frozen". | Q5 |
| E & Engquist, "The Heterogeneous Multi-Scale Method" (2003 preprint) | https://ar5iv.labs.arxiv.org/html/physics/0205048 | fetch summary | "We will denote the macroscopic and microscopic state variables as U and u". "connected by a compression operator Q, and a reconstruction operator R" with Qu = U, RU = u, QR = I. "Typically there is a natural way to define Q. But R is certainly not unique." Data estimation: solve the micro model locally subject to the constraint Q̃u = U. Error (Thm 1): ‖U − Qu^ε‖ ≤ C(H + ε/H). Dynamic case: ‖Uⁿ − Qu^ε‖ ≤ ‖Uⁿ − Ūⁿ‖ + ‖Ūⁿ − Qu^ε‖, where Ū is the "Generalized Godunov Scheme" solution. Accuracy depends on consistency of GGS, its stability, and the compression error ‖F̄(U) − F(U)‖. | Q5 |
| Kevrekidis et al., "Equation-free multiscale computation" (2003) | https://ar5iv.labs.arxiv.org/html/physics/0209043 | first 100k of 186k characters | Macro description u, micro description U. "restriction operator, ℳ, from the microscopic-level description U, to the macroscopic description": u = ℳU. "lifting operator, μ" with consistency ℳμ = I. Coarse time-stepper 𝒯_c = ℳ𝒯_f μ. The phrase is "closure on demand". | Q5 |
| Kuehn-type search snippets | https://arxiv.org/pdf/1101.2899 and https://ar5iv.labs.arxiv.org/html/1808.10334 | search snippets only | "x′ = f(x,y,ε), which is system of ODEs parametrized by the slow variables y". Layer problem: "parametrized differential equation, the layer problem (or fast subsystem)". Critical manifold {f(x,y,0)=0}. Here x is fast and y is slow, the opposite of Pavliotis-Stuart. | Q5 |
| Pardoux & Zeitouni, quenched large deviations in filtering | https://arxiv.org/abs/math/0306020 | pp. 1-2 | "We call our result 'quenched' (borrowing that terminology from the theory of random media), meaning that the randomness of the observation process is frozen." Annealed is the expectation over that randomness. This is a usage, not a textbook definition. | Q5 |
| Machta et al. 2013; Beckers & Halpern 2019 | https://arxiv.org/abs/1303.6738 ; https://arxiv.org/pdf/1812.03789 | bibliographic search snippets only | See section 3. | Q6 |

### 2. Answers by question
**Q1.**
- Higham prints one scalar tolerance on the data: η(y) = min{ε: y = f(x+Δx), ‖Δx‖ ≤ ε‖x‖}.
- Corless puts the equation perturbation as + εv(t) on the vector field (residual, modified equation).
- Corless treats shadowing as an initial-condition shift with the equation unchanged.
- Not verified: the E,f normwise and componentwise formulas, and Corless & Fillion. I found no source that splits inputs into "parameters" versus "initial condition" in one backward-error formula. Corless's contrast (perturb the equation versus perturb the start) comes closest.
- Surprise: Corless's Definition 1 compares two perturbed equations that share the same initial condition.

**Q2.**
- Convention: unknown u, forward map G (Stuart's 𝒢, "observation operator"), data y, noise η, y = G(u) + η.
- Settled: near-universal in the Stuart school. ℋ is the data-assimilation variant.
- Stuart's "unknown" is explicitly "u, an input to a mathematical model". That sentence lumps initial conditions and parameters; the wording is generic.
- Not checked: Engl–Hanke–Neubauer (y^δ, ‖y−y^δ‖ ≤ δ, τδ), Kaipio–Somersalo. The discrepancy principle was not read.

**Q3.**
- Kantas et al. use static θ, hidden state Xₙ, observation Yₙ, f_θ and g_θ.
- They describe the extended state in a single sentence.
- The static/state distinction is "unknown static parameters" versus the latent Markov process.
- The extended state is described as problematic because it has no forgetting. Artificial dynamics make θ "slowly time-varying".
- Not checked: Law–Stuart–Zygalakis, Cappé et al., FISPO/Villaverde, Hermann–Krener. Notation for LSZ and FISPO is unverified.

**Q4.** Not found from any opened source. Recalled only; see section 4.

**Q5.**
- Pavliotis–Stuart: slow x, fast y, ρ(y;x), F(x), with "fixed parameter" wording.
- Kuehn-type papers: x fast, y slow, "parametrized by the slow variables".
- Slow/fast letters conflict across sources.
- HMM: U/u, Q/R. Equation-free: ℳ restriction, μ lifting. The same pair of operators has different letters in the two schools.
- Haken, from search snippets only: order parameters "enslave all other modes". Circular causality was not confirmed.
- Haken's "Haken–Zwanzig" example from the snippet: one order parameter u, enslaved amplitude s ≈ u²/γ.

**Q6.**
- Causal abstraction maps states (τ) and interventions (ω), not parameters. This is the closest to "a pair of maps".
- Beckers–Halpern build on the same (τ, ω) pair, per snippets.
- Lumping, factor map, bisimulation and parameter-space compression (Machta et al., Fisher information eigenvalues, from snippets) were not opened.
- I found no standard name for a (map on parameters, map on states) pair commuting with the dynamics up to small error.

**Q7.**
- Only a snippet of a hierarchy-of-averaging paper for quasi-periodic systems (arXiv 1501.03132, not opened) reports a "well defined and completely known bound on the numerical error" at each averaging step.
- A posteriori work on multiple time scales splits error into averaging, slow-scale and fast-scale parts (arXiv 2006.05420, snippet).
- I found nothing that explicitly calls one variable a state at one level and a parameter at the next faster level with level-to-level error propagation. The search was shallow.
- Not searched: Palmer 1982 broken ergodicity, Freidlin–Wentzell cycles, reiterated homogenization.

### 3. Not read / paywalled / could not verify
- Higham's book (E,f normwise and componentwise formulas); Corless 1992/1994 papers; Corless & Fillion book.
- Engl–Hanke–Neubauer; Kaipio–Somersalo.
- Law–Stuart–Zygalakis (PDF unreadable by my tools); Cappé–Moulines–Rydén; Villaverde FISPO papers; Hermann–Krener 1977.
- Revuz–Yor; Kutoyants.
- Pavliotis–Stuart book; Givon–Kupferman–Stuart (copies would not open).
- Kuehn's book; Fenichel; Jones notes; Haken's primary text (Haken's wording was not seen).
- HMM 2007 review (link 404). Kevrekidis–Samaey 2009. The 2003 Kevrekidis paper was read only through the first 100k characters.
- Kemeny–Snell; Li–Rabitz; Girard–Pappas; Machta 2013 full text; Beckers–Halpern definitions (Section 3).
- Several PDFs returned compressed binary to the fetch tool; I read those through the page-image reader.

### 4. Claims from memory, not from an opened page
- Higham's book (Thm 7.1) gives η_{E,f}(y) = min{ε : (A+ΔA)y = b+Δb, ‖ΔA‖ ≤ ε‖E‖, ‖Δb‖ ≤ ε‖f‖}, and componentwise η_{|E|,|f|} with |ΔA| ≤ ε|E|. Unverified.
- Q4 notation: P_x for the law of a Markov process started at x (Revuz–Yor), and P_θ^{(x)} or P_{θ,x} in statistics of diffusions. Unverified.
- Law–Stuart–Zygalakis write v_{j+1} = Ψ(v_j) and y_{j+1} = h(v_{j+1}) + noise. Unverified.

## Part 2. Checked at the page in the main session (2026-11-27)

PDFs are in `notes/literature/` (kept locally, not in the repository).

- **Higham and Higham 1992**, "Backward error and condition of structured linear systems", SIAM J. Matrix Anal.
  Appl. 13(1), 162–175, author-hosted copy, page 1 read as an image. Equation (1.1), as printed:
  η(y) = min{ε : (A + ΔA)y = b + Δb, ‖ΔA‖ ≤ ε‖E‖, ‖Δb‖ ≤ ε‖f‖}, "the matrix E and the vector f are arbitrary".
  (1.2), credited to Rigal and Gaches: η(y) = ‖r‖ / (‖E‖‖y‖ + ‖f‖), r = b − Ay. Also: "Backward error has two
  distinct uses. First, it can be compared with the size of any uncertainty in the data A and b to ascertain whether
  y solves a problem sufficiently close to the original one. Second, by invoking perturbation results a bound can be
  obtained on the forward error y − x in terms of the backward error and an appropriate condition number."
  This settles the agent's "unverified" formula, for the normwise case, from a paper and not from the book.
- **Kantas, Doucet, Singh, Maciejowski and Chopin 2015** (arXiv:1412.8695v2), text extracted from the PDF.
  Section 1: the model "depends on an unknown parameter vector θ"; "unknown static parameters"; state process
  {Xₙ}, observations {Yₙ}. Section 3.2.2: "Many state-space models possess the so-called exponential forgetting
  property", stated for the filter: for any x₀, x′₀ in the state space the two filters started from them approach
  each other geometrically (their (3.11)). Section 6.2.1, "Augmenting the state with the parameter": "introducing
  the extended state Zₙ = (Xₙ, θₙ) … that is, θₙ = θₙ₋₁. However, this extended process Zₙ clearly does not possess
  any forgetting property". Then "artificial dynamics for the parameter θ", θₙ₊₁ = θₙ + εₙ₊₁, by which "the static
  parameter is transformed to a slowly time-varying one".
- **Dashti and Stuart** (arXiv:1302.6989), first pages extracted from the PDF: "y = G(u)"; "We refer to y as
  observed data and to u as the unknown"; "y = G(u) + η, where η ∈ ℝᴶ represents the observational noise". The
  second fetch reported, from the same text, the unknown as an initial condition in one example (v(0) = u) and as a
  coefficient in another (u = κ or u = log κ); those two lines were not re-read in the PDF.
- **Corless 2025**, "Numerical Methods for Chaotic ODE" (arXiv:2501.06123v1), text extracted from the PDF. Abstract:
  "Three approaches are examined: residual assessment, the method of modified equations, and shadowing"; and "an
  open problem, namely to explain why the statistics of long orbits are usually correct, even though we do not have
  a theoretical guarantee why this should be so". Section 2: the code gives "the exact solution, not to Ẏ = F(Y) …
  but rather Ẏ = F(Y) + εv(t)"; "the numerical solution is the exact solution to a persistently disturbed Lorenz
  system". Shadowing section: "One place where people will (sometimes grudgingly) accept less-than-perfect knowledge
  of the data is in the initial conditions"; "find some exact reference trajectory that starts at a slightly
  different set of initial conditions but matches our computed trajectory for all time".
- **Pavliotis and Stuart 2007**, "Parameter estimation for multiscale diffusions" (held; first pages extracted):
  equations (1.1a,b) with x slow and y fast; "Averaging f and ααᵀ over the invariant measure of the y^ε equation,
  with x^ε viewed as fixed, gives an averaged SDE for x. The fast process y, with timescale ε, is eliminated."

**Still reported only by the search, not read here:** Stuart 2010; the multiscale-methods operators (compression
and reconstruction; restriction and lifting); the geometric singular perturbation letters (x fast, y slow); Haken;
the causal-abstraction maps; everything under Q7.
