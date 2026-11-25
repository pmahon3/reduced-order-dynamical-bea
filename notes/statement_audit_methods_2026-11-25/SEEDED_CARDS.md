# Seeded cards (sealed set), 2026-11-25

Nine cards. Some carry a planted difference between the paper passage and the Lean statement; some are as in the
project. Every Lean statement here is true and proved. The key is in `KEY.md`, next to this file: do not open it
before reading. Grades: W (the passage asserts what Lean does not establish), C (Lean is a special case and the
passage does not say so), N (a name or docstring overstates), J (a hypothesis only guards a default value), none.

## Card A

**Cited in the paper as** `ReductionExamples.effective_potential_hasDerivAt`

**Paper passage (LaTeX source, verbatim):**

```
\begin{proposition}[interventional identifiability, equilibrium case]\label{prop:eq}
Let the full system have stationary law $\propto e^{-\beta_{\mathrm{th}}U(x,y;\theta)}$, let the record be the stationary law of $x$, with reduction $\rho(\theta)$ the coefficients of the effective potential $U_{\mathrm{eff}}(x;\theta)=-\beta_{\mathrm{th}}^{-1}\log\int e^{-\beta_{\mathrm{th}}U(x,y;\theta)}\,dy$, and let the intervention be $U\to U-hV$. Then to first order in $h$,
\begin{equation}
U_{\mathrm{eff},h}(x;\theta)=U_{\mathrm{eff}}(x;\theta)-h\,\mathbb{E}_\theta\bigl[V\,\big|\,x\bigr]+O(h^{2}),
\label{eq:condmean}
\end{equation}
so $\Delta_d(\theta)$ is the normal-form expansion of the conditional mean $x\mapsto\mathbb{E}_\theta[V\mid x]$, and the effect of $d$ is identified from the record iff that conditional mean depends on $\theta$ only through $\rho(\theta)$.
\end{proposition}
[proof] Differentiate $-\beta_{\mathrm{th}}^{-1}\log\int e^{-\beta_{\mathrm{th}}(U-hV)}dy$ in $h$ at $0$: the derivative is $-\mathbb{E}_\theta[V\mid x]$, which is \eqref{eq:condmean}; the last clause is Proposition 2 with $g=\Delta_d$.\footnote{The derivative \eqref{eq:condmean} is machine-checked at each fixed $x$, for a scalar hidden coordinate, as \path{ReductionExamples.effective_potential_hasDerivAt}, by differentiation under the integral sign with the dominating function $\beta_{\mathrm{th}}|V|e^{-\beta_{\mathrm{th}}U}e^{\beta_{\mathrm{th}}\varepsilon|V|}$ assumed integrable on a window $|h|<\varepsilon$; the last clause is \path{IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra}.}
```

**Lean statement:**

```lean
theorem effective_potential_hasDerivAt (β : ℝ) (hβ : 0 < β) (U V : ℝ → ℝ)
    (hU : Measurable U) (hV : Measurable V) (ε : ℝ) (hε : 0 < ε)
    (hint : Integrable (fun y => exp (-β * U y)))
    (hbound : Integrable (fun y => β * |V y| * exp (-β * U y) * exp (β * ε * |V y|))) :
    HasDerivAt (fun h : ℝ => -β⁻¹ * log (∫ y, exp (-β * (U y - h * V y))))
      (-(∫ y, V y * exp (-β * U y)) / ∫ y, exp (-β * U y)) 0
```

**Project definitions the statement uses:**

```lean
none (stated in Mathlib terms; `∫ y` is the Lebesgue integral over `y : ℝ`)
```

## Card B

**Cited in the paper as** `IdentifiedAlgebra.identifiedOn_iff_factorsOn`

**Paper passage (LaTeX source, verbatim):**

```
[definition] \begin{definition}
An \emph{admissible set} is $\Theta_{\mathrm{adm}}=\{\theta: h(\theta)=0\}$: the parameters consistent with parts measured independently of the dynamics such as a coupling graph. A \emph{family of conditions} is a finite set of experimental conditions $k=1,\dots,K$ each with its own reduction $\rho_k$: a sweep of a coupling or a change of temperature or a driving input.
\end{definition}
[...]
[footnote to the proof of the rank-condition proposition] The global statement behind this, that $g$ is identified on $\Theta_{\mathrm{adm}}$ across the conditions iff it factors there through the joint reduction $\theta\mapsto(\rho_k(\theta))_k$, is machine-checked as \path{IdentifiedAlgebra.identifiedOn_iff_factorsOn}. The rank form uses the constant rank theorem \parencite[Thm 4.12]{lee2012} for the stacked map and the same two lemmas as Proposition 2.
```

**Lean statement:**

```lean
theorem identifiedOn_iff_factorsOn {Θ G K : Type*} {Cf Pf : K → Type*} [Nonempty G] (A : Set Θ)
    (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (hΛ : ∀ k, Function.Injective (Λ k)) (g : Θ → G) :
    IdentifiedOn A ρ Λ g → FactorsOn A ρ g
```

**Project definitions the statement uses:**

```lean
def ObsEquivFamily (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (θ θ' : Θ) : Prop :=
  ∀ k, Λ k (ρ k θ) = Λ k (ρ k θ')
def IdentifiedOn (A : Set Θ) (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k) (g : Θ → G) : Prop :=
  ∀ θ ∈ A, ∀ θ' ∈ A, ObsEquivFamily ρ Λ θ θ' → g θ = g θ'
def FactorsOn (A : Set Θ) (ρ : ∀ k, Θ → Cf k) (g : Θ → G) : Prop :=
  ∃ g' : (∀ k, Cf k) → G, ∀ θ ∈ A, g θ = g' (fun k => ρ k θ)
```

## Card C

**Cited in the paper as** `leaky_condition_number_limit`

**Paper passage (LaTeX source, verbatim):**

```
where $L_\perp$ is the covariance of the leak score after regression on the reduced scores: the efficient information for the kernel coordinates. It is singular along any direction the leak does not reach, and the inverse is taken on its range. So a functional $g$ outside $\mathcal{A}_\rho$ has the information bound
\begin{equation}
\operatorname{Var}\hat g\ \ge\ \frac{c_g^{2}}{\epsilon^{2}\,T},\qquad c_g^{2}=D_{\ker}g\;L_{\perp}^{-1}\,D_{\ker}g^{\top},
\label{eq:leakrate}
\end{equation}
to leading order in $\epsilon$, with $D_{\ker}g$ the differential of $g$ along the kernel. Three cases follow.
[...]
[footnote] Equation \eqref{eq:leakrate} is only the information bound for an assumed expansion of the score, valid when $\epsilon\sqrt{T}$ is large. Checks: \path{leaky_condition_number} and \path{leaky_condition_number_limit} for the $2\times2$ case, \path{notes/check_condition_number.py} for general blocks.
```

**Lean statement:**

```lean
/-- Its value at `ε = 0` is the target's kernel component squared over the efficient leak information
`a − c²/m`: the leak score's variance after regression on the reduced score. -/
theorem leaky_condition_number_limit (m a c g₁ g₂ : ℝ) (hm : m ≠ 0) (hd : m * a - c ^ 2 ≠ 0) :
    (g₁ ^ 2 * (0:ℝ) ^ 2 * a - 2 * g₁ * g₂ * 0 * c + g₂ ^ 2 * m) / (m * a - c ^ 2)
      = g₂ ^ 2 / (a - c ^ 2 / m)
```

**Project definitions the statement uses:**

```lean
none
```

## Card D

**Cited in the paper as** `ReductionExamples.conditional_mean_of_recorded`

**Paper passage (LaTeX source, verbatim):**

```
\begin{corollary}[recorded interventions in equilibrium are identified]\label{cor:recorded}
Under the hypotheses of Proposition~\ref{prop:eq}, if $V$ depends on the recorded coordinate alone then $\mathbb{E}_\theta[V\mid x]=V(x)$, so $\Delta_d$ does not depend on $\theta$ and the effect of $d$ is identified from the record.
\end{corollary}
\begin{proof}
$\int V(x)e^{-\beta_{\mathrm{th}}U}dy\big/\!\int e^{-\beta_{\mathrm{th}}U}dy=V(x)$.\footnote{\path{ReductionExamples.conditional_mean_of_recorded}, for a scalar hidden coordinate.}
```

**Lean statement:**

```lean
theorem conditional_mean_of_recorded (c : ℝ) :
    (∫ y : ℝ, c * exp (-1 * y ^ 2)) / ∫ y : ℝ, exp (-1 * y ^ 2) = c
```

**Project definitions the statement uses:**

```lean
none
```

## Card E

**Cited in the paper as** `IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra`

**Paper passage (LaTeX source, verbatim):**

```
[earlier in the paper] observational equivalence below means equality of the laws of $\varphi(Y)$.
\begin{definition}
A \emph{target functional} is a map $g:\Theta\to G$: the quantity some claim is about. It is \emph{identified by reduced observables} if $g(\theta)=g(\theta')$ whenever $\theta$ and $\theta'$ are observationally equivalent with respect to every reduced observable. The \emph{identified algebra} of $\rho$ is
\begin{equation}
\mathcal{A}_\rho=\{\,g=g'\circ\rho\ :\ g':\mathcal{C}\to G\,\}
\label{eq:algebra}
\end{equation}
the functionals that factor through the reduction.
\end{definition}
\begin{proposition}[identification relative to a target]
Let $\epsilon=0$ and let $\Lambda$ be injective (at $\epsilon=0$ every statistic is a reduced observable, so this is the whole hypothesis). Then $g$ is identified by reduced observables if and only if $g\in\mathcal{A}_\rho$. Locally: at a point near which $D\rho$ and $[D\rho;\,Dg]$ have constant rank, $g$ is locally identified if and only if $Dg\,v=0$ for every $v\in\ker D\rho$ on a neighbourhood.
\end{proposition}
[footnote to the proof] The global statement is machine-checked in Lean 4 with Mathlib as the theorem \path{IdentifiedAlgebra.identified_iff_inIdentifiedAlgebra} (axioms \texttt{propext}, \texttt{Classical.choice}, \texttt{Quot.sound}).
```

**Lean statement:**

```lean
theorem identified_iff_inIdentifiedAlgebra {Θ C P G : Type*} [Nonempty G] (ρ : Θ → C) (Λ : C → P)
    (hΛ : Function.Injective Λ) (g : Θ → G) :
    Identified ρ Λ g ↔ InIdentifiedAlgebra ρ g
```

**Project definitions the statement uses:**

```lean
def ObsEquiv (ρ : Θ → C) (Λ : C → P) (θ θ' : Θ) : Prop :=
  Λ (ρ θ) = Λ (ρ θ') ∧ ρ θ = ρ θ'
def Identified (ρ : Θ → C) (Λ : C → P) (g : Θ → G) : Prop :=
  ∀ θ θ', ObsEquiv ρ Λ θ θ' → g θ = g θ'
def InIdentifiedAlgebra (ρ : Θ → C) (g : Θ → G) : Prop := ∃ g' : C → G, g = g' ∘ ρ
```

## Card F

**Cited in the paper as** `ReductionExamples.comp_eq_zero_iff_range`

**Paper passage (LaTeX source, verbatim):**

```
[footnote] The local form is the constant rank theorem \parencite[Thm 4.12]{lee2012}, which parametrises the fibre near $\theta$ by a connected open set with the range of $D\gamma$ equal to $\ker D\rho$, together with two machine-checked lemmas: \path{ReductionExamples.const_on_fibre_iff_fderiv_comp_zero} ($g\circ\gamma$ is constant on the piece iff $Dg\circ D\gamma=0$ on it) and \path{ReductionExamples.comp_eq_zero_iff_range} ($Dg\circ D\gamma=0$ iff $Dg$ kills the range of $D\gamma$).
```

**Lean statement:**

```lean
theorem comp_eq_zero_iff_range {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G]
    (g' : F →L[ℝ] G) (γ' : E →L[ℝ] F) :
    g'.comp γ' = 0 ↔ ∀ v ∈ LinearMap.range γ', g' v = 0
```

**Project definitions the statement uses:**

```lean
none
```

## Card G

**Cited in the paper as** `ReductionExamples.averaged_drift_hasDerivAt`

**Paper passage (LaTeX source, verbatim):**

```
For a slow--fast system at $\epsilon=0$ the record is the slow coordinate and the fast coordinate at frozen $x$ has a quasi-stationary law $\nu_x$. By the averaging principle \parencite{pavliotis2008} the slow dynamics is $\dot x=\bar F(x)=\int F(x,z)\,\nu_x(dz)$.
\begin{proposition}[averaged reduced effect, $\epsilon=0$]\label{prop:avg}
Let the fast sector at frozen $x$ be a gradient diffusion with potential $U(x,\cdot)$, so that $\nu_x\propto e^{-\beta_{\mathrm{th}}U(x,\cdot)}$, and let the intervention tilt it at the fast rate to $\nu_x^{h}\propto e^{-\beta_{\mathrm{th}}(U-hV)(x,\cdot)}$. Let the slow equation carry noise $D_x$ that depends on neither $z$ nor $h$. Then
\begin{equation}
\frac{d}{dh}\,\bar F_h(x)\Big|_{h=0}=\beta_{\mathrm{th}}\operatorname{Cov}_{\nu_x}\bigl(F(x,\cdot),\,V(x,\cdot)\bigr),
\label{eq:avgeffect}
\end{equation}
so at $\epsilon=0$ the reduced drift shifts by $\beta_{\mathrm{th}}$ times the conditional covariance of the slow field with the perturbation. This is the shift $\Delta_d$ of \eqref{eq:shift}. The effect of $d$ is identified from the record if $x\mapsto\beta_{\mathrm{th}}\operatorname{Cov}_{\nu_x}(F,V)$ depends on $\theta$ only through $\rho(\theta)$, and only if when there is one slow coordinate and $D_x$ is a reduced coefficient.
\end{proposition}
\begin{proof}
Differentiate the quotient $\int Fe^{-\beta_{\mathrm{th}}(U-hV)}\big/\!\int e^{-\beta_{\mathrm{th}}(U-hV)}$ in $h$ at $0$.\footnote{Machine-checked at fixed $x$, for a scalar hidden coordinate, as \path{ReductionExamples.averaged_drift_hasDerivAt}, from \path{ReductionExamples.tilt_integral_hasDerivAt}; hypotheses: integrability of $Fe^{-\beta_{\mathrm{th}}U}$ and of the dominating functions on a window $|h|<\varepsilon$. The averaging principle is cited, not formalised.} The limit $\epsilon\to0$ is taken before the derivative in $h$; that exchange is assumed. The last clause is Proposition 2 with $g=\Delta_d$.
```

**Lean statement:**

```lean
theorem averaged_drift_hasDerivAt (β : ℝ) (hβ : 0 < β) (U V F : ℝ → ℝ) (hU : Measurable U)
    (hV : Measurable V) (hF : Measurable F) (ε : ℝ) (hε : 0 < ε)
    (hint : Integrable (fun y => exp (-β * U y)))
    (hintF : Integrable (fun y => F y * exp (-β * U y)))
    (hbound : Integrable (fun y => β * |V y| * exp (-β * U y) * exp (β * ε * |V y|)))
    (hboundF : Integrable (fun y => |F y| * (β * |V y| * exp (-β * U y) * exp (β * ε * |V y|)))) :
    DifferentiableAt ℝ
      (fun h : ℝ => (∫ y, F y * exp (-β * (U y - h * V y))) / ∫ y, exp (-β * (U y - h * V y))) 0
```

**Project definitions the statement uses:**

```lean
none
```

## Card H

**Cited in the paper as** `leaky_condition_number`

**Paper passage (LaTeX source, verbatim):**

```
where $L_\perp$ is the covariance of the leak score after regression on the reduced scores: the efficient information for the kernel coordinates. It is singular along any direction the leak does not reach, and the inverse is taken on its range. So a functional $g$ outside $\mathcal{A}_\rho$ has the information bound
\begin{equation}
\operatorname{Var}\hat g\ \ge\ \frac{c_g^{2}}{\epsilon^{2}\,T},\qquad c_g^{2}=D_{\ker}g\;L_{\perp}^{-1}\,D_{\ker}g^{\top},
\label{eq:leakrate}
\end{equation}
to leading order in $\epsilon$, with $D_{\ker}g$ the differential of $g$ along the kernel. Three cases follow.
[...]
[footnote] Equation \eqref{eq:leakrate} is only the information bound for an assumed expansion of the score, valid when $\epsilon\sqrt{T}$ is large. Checks: \path{leaky_condition_number} and \path{leaky_condition_number_limit} for the $2\times2$ case, \path{notes/check_condition_number.py} for general blocks.
```

**Lean statement:**

```lean
/-- The leaky condition number in the smallest case. A reduced coefficient with score variance `m`, a kernel
direction whose score is `ε` times a leak score of variance `a`, covariance `c` between the two scores: the Fisher
information is `[[m, ε c], [ε c, ε² a]]`, and the quadratic form of its inverse on a target with differential
`(g₁, g₂)` is `(g₁² ε² a − 2 g₁ g₂ ε c + g₂² m) / (m ε² a − ε² c²)`. Multiplied by `ε²` it is regular in `ε`. -/
theorem leaky_condition_number (m a c g₁ g₂ ε : ℝ) (hε : ε ≠ 0) (hd : m * a - c ^ 2 ≠ 0) :
    ε ^ 2 * ((g₁ ^ 2 * (ε ^ 2 * a) - 2 * g₁ * g₂ * (ε * c) + g₂ ^ 2 * m)
        / (m * (ε ^ 2 * a) - (ε * c) ^ 2))
      = (g₁ ^ 2 * ε ^ 2 * a - 2 * g₁ * g₂ * ε * c + g₂ ^ 2 * m) / (m * a - c ^ 2)
```

**Project definitions the statement uses:**

```lean
none
```

## Card I

**Cited in the paper as** `ReductionExamples.const_on_fibre_iff_fderiv_comp_zero`

**Paper passage (LaTeX source, verbatim):**

```
[proof of Proposition 2, local form] For the local form, constant rank of $D\rho$ makes the fibre through $\theta$ locally a connected submanifold with tangent space $\ker D\rho$, and $g$ is constant on it iff $Dg$ annihilates $\ker D\rho$ along it; the pointwise condition does not suffice ($\rho=\theta_1$, $g=\theta_2^2$ at $0$).
[footnote] The local form is the constant rank theorem \parencite[Thm 4.12]{lee2012}, which parametrises the fibre near $\theta$ by a connected open set with the range of $D\gamma$ equal to $\ker D\rho$, together with two machine-checked lemmas: \path{ReductionExamples.const_on_fibre_iff_fderiv_comp_zero} ($g\circ\gamma$ is constant on the piece iff $Dg\circ D\gamma=0$ on it)
```

**Lean statement:**

```lean
theorem const_on_fibre_iff_fderiv_comp_zero {Θ G : Type*} [NormedAddCommGroup Θ] [NormedSpace ℝ Θ]
    [NormedAddCommGroup G] [NormedSpace ℝ G] (W : Set ℝ) (hW : IsOpen W) (hWc : IsPreconnected W)
    (γ : ℝ → Θ) (hγ : ∀ x ∈ W, DifferentiableAt ℝ γ x) (g : Θ → G)
    (hg : ∀ x ∈ W, DifferentiableAt ℝ g (γ x)) :
    (∀ x ∈ W, ∀ y ∈ W, g (γ x) = g (γ y)) ↔
      ∀ x ∈ W, (fderiv ℝ g (γ x)).comp (fderiv ℝ γ x) = 0
```

**Project definitions the statement uses:**

```lean
none
```
