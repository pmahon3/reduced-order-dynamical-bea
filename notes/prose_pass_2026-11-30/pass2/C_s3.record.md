# C_s3 (§3 "A reduction"): pass 2 record

Output: `C_s3.out.tex`. Made by copying the input and applying seven targeted edits plus the Notes paragraph.
The diff touches only those spots.
Before editing, `C_s3.in.tex` was checked byte-identical to `core.tex` lines 228–441.

Checks run on the output, printed to stdout only:
- The label list is identical and in the same order (20 labels).
- The sorted list of `\parencite`/`\textcite` commands with locators is identical.
- The sorted list of `\CHECK{}` marks is identical.
- All `definition`, `proposition`, `proof` and `figure` environments hash equal to the input.
- Braces balance (277/277) and `\begin`/`\end` balance (20/20).
- Not compiled: the brief allows no other files.

## 1. Word counts
Convention as in `notes/prose_pass_2026-11-30/C_s3.cuts.md`:
- Counted: running prose outside displays, figures, Definitions, Propositions and proofs.
- Inline math, each citation and each ref count as one word.
- `\CHECK` text counts as words.

The counting script differs from the last pass's, so the absolute numbers do not match its 999. The before/after difference is what matters.

- Running prose: before 1109, after 920.
- Notes paragraph: 209.

## 2. Citations moved (body → note entry, in order of first appearance)
| Citation | From | To note entry |
|---|---|---|
| `\parencite{haken1980}` | §3.1, "eliminating fast variables \parencite{haken1980}" | "Eliminating fast variables: \parencite{haken1980}." |
| `\parencite{pillai2017}` | §3.1, "symmetry breaking \parencite{pillai2017}" | "Symmetry breaking: \parencite{pillai2017}." |
| `\textcite{machta2013}` | §3.3, two sentences after eq:fisher ("…observed that the sloppy directions…"; "Equation \eqref{eq:fisher} is that observation for a general reduction") | "Sloppy directions \eqref{eq:fisher}: …". The two sentences are joined. |
| `\textcite{transtrum2016}` | §3.3, the last sentence | Same entry, verbatim. |
| `\parencite[ch.~6]{lehmann2005}` | after Prop. 1, "None of this is new. It is the invariant statistic…" | "Proposition~\ref{prop:kernel} is not new. It is the invariant statistic…" (moved whole, with Koopmans–Reiersøl and Rothenberg, and with the next sentence, "What is particular to reductions is that the reduction supplies the fibres (Figure~\ref{fig:reduction}).") |
| `\textcite{fillion2018}` + `\CHECK{from the abstract}` | after Prop. 1, its own paragraph | "Equally good models: by \textcite{fillion2018}, …'' \CHECK{from the abstract}. Here that class is the entire fibre." (moved whole; the order is as before; the mark stays after the quotation it flags) |
| `\parencite{fillion2021}` | same paragraph | "Identified algebra \eqref{eq:algebra}: in Fillion's terms it is the semantic layer…" |
| `\parencite{watanabe2009}` | §3.5 ¶1, last sentence | "Parametrisations with fibres (\S\ref{sub:ex3}): Watanabe's singular learning theory treats them \parencite{watanabe2009}." (moved whole) |
| `\parencite{haken1980,jirsa2020}` | §3.7, "regards the many-to-one as a virtue \parencite{…}" | "Many-to-one as virtue: \parencite{haken1980,jirsa2020}." |
| `\parencite{molinari2020}` + `\CHECK{stated there for parameters; …}` | §3.7, "the identification region of the claim \parencite{…} \CHECK{…}" | "Identification region: \parencite{molinari2020} \CHECK{…}." |

Citations left in place, as the brief requires:
- Figure 1 caption: corless2016, higham2002.
- Proof of Prop. 2: `\parencite[Thm 4.12]{lee2012}`, which supports the constant-rank step.

Body sentences that kept their mathematical content:
- §3.1: "Only \eqref{eq:factor} is used, however the coefficients arise: eliminating fast variables, symmetry breaking, a renormalisation flow, truncating a spectrum."
- §3.3: "In exact form \eqref{eq:fisher} is the chain rule for Fisher information." This is the non-credit clause of the machta sentence.

Placement choice:
- "What is particular to reductions is that the reduction supplies the fibres (Figure~\ref{fig:reduction})." moved verbatim into the Notes, directly after the Lehmann entry.
- `HOSTILE_CHECK.md` item 14 restored it to mark the line between the owners' part and the note's. It belongs with the credit passage, which moves whole.
- fig:reduction is now referenced only from the Notes. See F6.

Citation commands are kept verbatim. So `\parencite` after a colon renders "Symmetry breaking: (Pillai … 2017)". See F7.

## 3. Standing assumptions written: none
Candidates checked:
| Unit | Candidate | Why not written |
|---|---|---|
| §3.3 | ε = 0 | The unit is not uniformly at ε = 0. eq:kernel and eq:fisher carry +O(ε), and the small-eigenvalue clause is about ε > 0. |
| §3.4 | ε = 0 | Prop. 1 states ε = 0. The proof's "At ε=0, \eqref{eq:factor} is Ψ=Λ∘ρ" is a proof step, not a scope sentence. Nothing in the body would be deleted. |
| §3.5 | ε = 0 (and Λ injective) | eq:algebra and eq:sort are used at ε > 0 in §5 (prop:forward, Limits), and the Dρ itemize covers Example A, which has a leak. A unit-wide ε = 0 would scope A_ρ to ε = 0. The ε=0 occurrences ("At ε=0, Dρ also fixes…", "at ε=0, J = …") are local. |
| §3.6 | ε = 0, Λ injective | The claims need these, but writing them would close a gap. Recorded as Gap 7. **This is the caller's/author's decision.** |
| §3.7 | ε = 0 | Mixed: eq:kernelprediction carries O(ε), and the diameter chain is "first step at ε=0, second to first order". |

## 4. Order-notation changes: none
| Words | Why unchanged |
|---|---|
| §3.3 "So up to the leak ker Dρ ⊆ ker J" | It is an inclusion of kernels, not a display. eq:kernel already carries +O(ε). |
| §3.3 "which by \eqref{eq:kernel} the reduced observables do not see, up to the leak" | eq:kernel already carries +O(ε). Dropping the words would leave "do not see", which is too strong. |
| §3.7 "the second to first order" (the diameter chain) | The variable is not stated: lem:bound is first order in Δθ, prop:forward first order in tol. Writing +o(tol) would invent the order's variable. |

## 5. Gaps
Kinds:
- **[H-missing]**: a hypothesis the proof or claim uses is absent from the statement and from any standing assumption.
- **[H-unused]**: a hypothesis is stated but not used.
- **[P-step]**: the hypothesis is present but the proof omits the step.

All of these are hand checks by the LLM: ⟦HAND, unverified⟧. Gaps 3, 4, 5 and 15 have no counterexample, because their statements are true once the omitted step or regularity is supplied. The others each carry a smallest example.

**Gap 1. Prop. 1, "not identified within its fibre …, locally or globally" [H-missing]. Known gap: present.**
- Used: the Non-identification step, "every point of the fibre, near or far, is equivalent to θ".
  - The global clause needs a point of the fibre other than θ.
  - The local clause needs such points in every neighbourhood of θ.
- Missing: nothing in the statement makes the fibre non-trivial at θ.
- Examples:
  - ρ = id: the fibre is {θ}, and the identity map is identified on it.
  - ρ(θ) = θ² on ℝ at θ = 1: the fibre is {1, −1}. θ is globally not identified but locally identified, since θ is isolated in its fibre.
- Repair (in the statement):
  ```latex
  Let $\epsilon=0$, let $\theta$ not be an isolated point of its fibre, and let $\theta'$ lie in the fibre of $\theta$, $\rho(\theta')=\rho(\theta)$.
  ```
  Alternative: "…near which $D\rho$ has constant rank with $\ker D\rho(\theta)\neq0$" (this implies non-isolation by the constant rank theorem).

**Gap 2. Prop. 2, local part: constant rank of [Dρ; Dg] [H-unused]. Known gap: present.**
- The proof never uses it. Only constant rank of Dρ enters, through Lee Thm 4.12.
- The proof's own counterexample, ρ = θ₁ and g = θ₂² at 0, gives [Dρ; Dg] = [[1,0],[0,2θ₂]]. Its rank is 1 at θ₂ = 0 and 2 elsewhere. So the counterexample violates the stated hypothesis, and the closing remark "The condition at the one point does not suffice" is about a case the statement excludes.
- With both ranks constant, the one-point condition already gives the neighbourhood condition:
  - Dg(θ) kills ker Dρ(θ) ⇔ rank[Dρ;Dg](θ) = rank Dρ(θ).
  - Both ranks are constant, so this equality holds near θ.
  - So Dg ∈ rowspan Dρ near θ.
- The hypothesis therefore makes "on a neighbourhood" redundant. The statement is true, but weaker than its hypotheses allow.
- Repairs (author's choice):
  - (a) Drop it: `at a point near which $D\rho$ has constant rank, $g$ is locally identified if and only if $Dg\,v=0$ for every $v\in\ker D\rho$ on a neighbourhood.`
  - (b) Keep it and state the one-point form: `at a point $\theta$ near which $D\rho$ and $[D\rho;\,Dg]$ have constant rank, $g$ is locally identified if and only if $Dg(\theta)\,v=0$ for every $v\in\ker D\rho(\theta)$.` Then move the counterexample remark out of the proof, as the reason the augmented rank is needed.
- prop:rank's proof has the same pattern ("The 'only if' needs constant rank of $R$ alone").

**Gap 3. Prop. 2, local part: the proof treats only the fibre through θ [P-step]. Known gap: present, but the statement itself survives as written.**
- Def. 3: locally identified means identified on U, that is, for **every** pair of equivalent points of U.
- The proof parametrises one piece of the fibre through θ.
- Two things are missing:
  - (i) Every fibre meeting U must be treated.
  - (ii) Equivalent points of U must lie on one connected piece.
- Both follow from choosing U as the domain of the constant-rank chart, with a cube image. Then ρ(θ₁) = ρ(θ₂) for θ₁, θ₂ ∈ U holds exactly when they share the x-coordinate, so each fibre meets U in one connected slice.
- The "if" direction also uses Λ injective (equivalent ⇒ same ρ value). Λ injective is in the statement; the Locally step does not say it uses it.
- With these steps the statement holds as worded, given Gap 4.
- Repair (proof, Locally step; replaces "Parametrise a piece … along the piece."):
  ```latex
  \emph{Locally.} By the constant rank theorem \parencite[Thm 4.12]{lee2012} there are charts $\phi$ on a neighbourhood $U$ of $\theta$, with $\phi(U)$ a cube, and $\psi$ near $\rho(\theta)$, with $\psi\circ\rho\circ\phi^{-1}(x,z)=(x,0)$. Two points of $U$ have the same image under $\rho$ exactly when they have the same $x$, so each fibre meets $U$ in one connected slice with tangent space $\ker D\rho$. With $\Lambda$ injective, two points of $U$ are observationally equivalent exactly when they lie on one slice. A differentiable function on a connected open set is constant exactly when its differential vanishes, so
  \[
  g\ \text{is identified on }U\iff g\circ\phi^{-1}(x,\cdot)\ \text{is constant for every }x\iff Dg\,v=0\ \text{for every }v\in\ker D\rho\ \text{on }U .
  \]
  In both directions take $U$ inside the neighbourhood the hypothesis gives.
  ```

**Gap 4. Prop. 2, local part (and prop:rank): smoothness [H-missing].**
- Used: Lee 2012 Thm 4.12, which is for smooth maps between smooth manifolds.
- Missing: nowhere in §3 (or §2) are Θ and 𝒞 manifolds or open sets of ℝⁿ, or ρ smooth (C¹ with a C¹ rank theorem would do).
  - g being differentiable is presupposed by "Dg".
  - "a finite set of coefficients" (§3.1) does not say that 𝒞 is a manifold (see F2).
- Repair (statement):
  ```latex
  Locally: at a point near which $\rho$ and $g$ are smooth and $D\rho$ and $[D\rho;\,Dg]$ have constant rank, …
  ```
  Or one sentence in §3.1, which the author must authorise because it changes the statements' meaning: `$\Theta$ and $\mathcal{C}$ are open subsets of Euclidean spaces and $\rho$ is smooth.`

**Gap 5. Prop. 2, "If" step: "so the regularities of the record are equal" [P-step, minor]. Known gap: no hypothesis is missing.**
- The definition that settles it is §2.1, "A *statistic* is a measurable $\varphi:Y\to\mathbb{R}^k$", read together with "observationally equivalent with respect to φ if the regularities of φ(Y) under them are equal".
- Each indicator 1_B (B measurable, k = 1) is a statistic. At ε = 0 it is a reduced observable: the mean of 1_B(Y) is Λ(ρ(θ))(B).
- Equivalence with respect to every 1_B gives P(B) = P′(B) for all B, which is equal regularities.
- So statistics do separate regularities by definition. The proof omits this one line.
- Repair (proof):
  ```latex
  At $\epsilon=0$ every statistic is a reduced observable, the indicator of each measurable set among them, so the regularities of the record are equal: $\Lambda(\rho(\theta))=\Lambda(\rho(\theta'))$.
  ```

**Gap 6. eq:kernel, eq:fisher, first half of eq:kernelprediction: the leak's derivative [H-missing].**
- Used: differentiating eq:flowobs, $\varphi\circ\Psi=\varphi'\circ\rho+O(\epsilon)$, to get $D(\varphi\circ\Psi)=D\varphi'\,D\rho+O(\epsilon)$. eq:fisher needs the same for the score.
- Missing: an O(ε) function need not have an O(ε) derivative.
- Example: ρ = θ₁, φ∘Ψ = θ₁ + ε sin(θ₂/ε). The remainder is at most ε, but D(φ∘Ψ)e₂ = cos(θ₂/ε) = O(1) along e₂ ∈ ker Dρ.
- Prop. 1 and Prop. 2 are unaffected: they are at ε = 0.
- Repair (§3.1, after "The $O(\epsilon)$ term is the \emph{leak}, …"):
  ```latex
  The $O(\epsilon)$ terms in \eqref{eq:factor} and \eqref{eq:flowobs} are taken with their first derivatives in $\theta$ of order $\epsilon$.
  ```

**Gap 7. §3.6, "A discrete functional $g$ … is identified if $g\in\mathcal{A}_\rho$" and the Chernoff sentence [H-missing].**
- (a) "Identified if g ∈ A_ρ" is the "if" of Prop. 2, which uses ε = 0 and Λ injective. Neither appears in §3.6.
  - Example without injectivity: Λ(c) independent of c₂. Then g = c₂∘ρ ∈ A_ρ, but g is not identified.
- (b) "error exponent is the Chernoff information between Λ(c₀) and Λ(c₁)" holds for the simple hypotheses c = c₀ against c = c₁. The test as displayed is composite, g(θ) = g₀ against g(θ) = g₁, and each side is a set of c.
- Repair (author's call; this is the standing assumption withheld in §3):
  ```latex
  \emph{Standing assumptions.} $\epsilon=0$ and $\Lambda$ is injective.
  ```
  At the head of §3.6. And in the Chernoff sentence: `For $T$ independent blocks and simple hypotheses $c=c_0$ against $c=c_1$, its error exponent is the Chernoff information between $\Lambda(c_0)$ and $\Lambda(c_1)$.`

**Gap 8. eq:sort [H-missing].**
- "a reduced-model claim if $Dg\,(\ker D\rho)=0$" is read at a point.
- Prop. 2 needs the condition on a neighbourhood with Dρ of constant rank, plus ε = 0 and Λ injective to identify it with A_ρ.
- Example: ρ = θ₁, g = θ₂² at 0. It satisfies the display at 0, but g ∉ A_ρ.
- Repair:
  ```latex
  \text{a reduced-model claim if } Dg\,(\ker D\rho)=0\ \text{near }\theta,\qquad\text{a full-model claim otherwise},
  ```
  with "near which $D\rho$ has constant rank" in the lead-in sentence.

**Gap 9. §3.3, "and $\cond=\infty$ along $\ker D\rho$ at $\epsilon=0$" [H-missing].**
- By def:cond, κ = 1/σ_min(J_π) is one number, not a number per direction.
- κ is infinite exactly when ker J has a vector with Δπ ≠ 0.
- Example: π = θ₁, tuning t = θ₂, ρ = θ₁, J = (a, 0) with a ≠ 0. Then ker Dρ = span e₂ lies in the tuning coordinates, J_π = a, and κ = 1/|a| < ∞.
- Repair:
  ```latex
  and $\cond=\infty$ at $\epsilon=0$ when some $v\in\ker D\rho$ moves $\pi$.
  ```

**Gap 10. §3.3, "so its null space contains $\ker D\rho$" after eq:fisher [H-missing].**
- eq:fisher carries +O(ε). Example: I = Dρᵀ I_𝒞 Dρ + εM with M positive definite has a trivial null space for ε > 0.
- The clause holds at ε = 0.
- Repair:
  ```latex
  so at $\epsilon=0$ its null space contains $\ker D\rho$ and …
  ```

**Gap 11. eq:datametric lead-in, "$D\rho$ also fixes the rank of the metric" [H-missing].**
- rank I₀ = rank Dρ needs I_𝒞 nonsingular. Without that, only rank I₀ ≤ rank Dρ holds.
- Example: Λ(c) = N(c³, 1) at c = 0. Then I_𝒞(0) = 0 and rank I₀ = 0 < rank Dρ = 1.
- prop:rank states nonsingular I_𝒞,k. Here it is absent.
- Repair:
  ```latex
  At $\epsilon=0$, with $I_{\mathcal{C}}$ nonsingular, $D\rho$ also fixes the rank of the metric the data induce on $\Theta$, by \eqref{eq:fisher}:
  ```

**Gap 12. eq:kernelprediction, second half, "v ∉ ker Dρ ⇒ … ≠ 0" [H-missing].**
- For a single reduced observable this fails when Dφ′ kills Dρ v.
- Example: 𝒞 = ℝ², φ′(c) = c₁, Dρ v = e₂ gives derivative 0.
- It holds for the reduced observables in use, jointly, when their Dφ′ is injective and ε is small.
- Repair (in the lead-in): `For reduced observables $\varphi$ with $D\varphi'$ injective it predicts`

**Gap 13. §3.7 diameter chain, second step [H-missing].**
- diam g(Θ_tol(y)) ≤ 2κ_g tol is cited to eq:forwardg. That is a first-order bound for one pair (θ, θ′), not for the diameter of a set.
- The set version is eq:forwardrho, which needs three things:
  - J of constant rank;
  - Dg vanishing on ker J;
  - Θ_tol(y) inside one constant-rank neighbourhood.
- None of these is stated here. At ε = 0, the first step puts the whole fibre inside Θ_tol(y). Limits item 1 says this is the regime where Θ_tol(y) "runs the length of the fibre", which is where eq:forwardrho's neighbourhood hypothesis fails.
- The chain fails where Dg vanishes on ker J only at the point.
  - Example: ρ = θ₁, g = θ₂², θ = 0, φ′ = id, ε = 0, Λ injective. Θ_tol(y) is the strip |θ₁ − φ(y)| ≤ tol, the fibre is {θ₁ = 0}, and diam g over the fibre is ∞.
  - Read at θ, Dg(0) = 0, so κ_g = 0. The chain reads ∞ ≤ ∞ ≤ 0.
  - The text does not say at which point κ_g is taken.
- Repair:
  ```latex
  the first step at $\epsilon=0$, the second by \eqref{eq:forwardrho} where $\Theta_{\tol}(y)$ lies in a neighbourhood of the kind Proposition~\ref{prop:forward} names.
  ```

**Gap 14. §3.5, "along a fibre the posterior equals the prior" [H-missing].**
- True for the posterior conditioned on the fibre at ε = 0: the likelihood is constant on the fibre.
- False for the marginal of a fibre coordinate when the prior correlates it with ρ.
- Example: Θ = ℝ², ρ = θ₁, a correlated Gaussian prior. Data on θ₁ move the posterior marginal of θ₂.
- So "a posterior statement about a functional outside the identified algebra is a prior statement" holds only conditionally on ρ(θ).
- Repair:
  ```latex
  at $\epsilon=0$, conditioned on a fibre the posterior equals the prior, so a posterior statement about a functional outside the identified algebra is, given $\rho(\theta)$, a prior statement.
  ```

**Gap 15. Prop. 1, Fisher clause [H-missing, minor].**
- Used: the chain rule for the Fisher information of Λ∘ρ.
- Missing: the existence of I_𝒞 at ρ(θ) (Λ differentiable in quadratic mean there) and differentiability of ρ at θ.
- Repair (statement): `…; if $\rho$ is differentiable at $\theta$ and $\Lambda$ has Fisher information $I_{\mathcal{C}}$ at $\rho(\theta)$, $v^{\top}I(\theta)v=0$ for every $v\in\ker D\rho(\theta)$; …`

## 6. Flagged
- **F1. Input against the cuts record.** The input has sentences that `C_s3.cuts.md` lists as cut:
  - "An exact marginalisation has none, …";
  - "Whatever depends on the leak is not a reduced observable.";
  - "What is particular to reductions is that…".

  `HOSTILE_CHECK.md` restored all three: item 13 the second, item 14 the third, and lines 121–125 the first. The input was taken as canonical.
- **F2. §3.1 wording.** "a map $\rho:\Theta\to\mathcal{C}$ to a finite set of coefficients" can be read as 𝒞 being a finite set. Dρ and the rank arguments need 𝒞 to be a manifold or an open set of ℝᵐ.
- **F3. Def. 4 against Def. 3.** "Identified by reduced observables" in Def. 4 restates Def. 3 with A = Θ and the family taken as the reduced observables. That gives two homes for one definition.
- **F4. Prop. 2, "locally identified".** It does not name the family. It reads as "by reduced observables".
- **F5. §3.5 end.** "With equality the local condition of Proposition 2 says that κ_g is finite on a neighbourhood" needs ker J = ker Dρ on the neighbourhood (Dφ′ injective there), not only at θ.
- **F6. Figure 2 is referenced only from the Notes.** This is because "What is particular to reductions…" moved there with the Lehmann credit.
  - Author's option: add `(Figure~\ref{fig:reduction})` to the body sentence "The statement concerns the whole fibre…" so that the body points at the figure. Not done.
- **F7. Rendering of `\parencite` after a colon.** It gives "Eliminating fast variables: (Haken 1980)." The commands are kept verbatim per the brief; the author may prefer `\textcite` in the Notes.
- **F8. §3.6 Chernoff and "seldom reported".** The error-exponent claim has no citation, and "seldom reported" is unsupported. Carried over from the last pass (its item 9), not re-derived.
- **F9. Unreferenced labels.** Grep of core.tex: fig:bf, def:local, eq:sort, eq:datametric and sec:content have no `\ref`. fig:reduction has one.
- **F10. Forward use fixed by the move.** The fillion2021 entry used "the identified algebra" before Def. 4. In the Notes it now comes after Def. 4.
- **F11. Proof of Prop. 1, Non-identification.** It follows the statement, so it inherits Gap 1. No separate change is needed.
