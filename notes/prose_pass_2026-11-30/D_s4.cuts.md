# D_s4 (§4 "Several conditions"): cuts record

## 1. Word counts
Method: words with a letter, after removing displays (`equation`, `\[...\]`), inline math (counted as one token), `\parencite`/`\eqref`/`\ref`/`\label`, other commands. `\CHECK{}` text is counted.

| | before | after |
|---|---|---|
| Running prose (outside definition, proposition, proof, displays) | 218 | 140 (-36%) |
| Proof prose | 165 | 154 |

The cut is short of half. What remains is the Molinari credit, the two `\CHECK` credit sentences (ODE literature, Transtrum), the scope sentence on coordinates no $\rho_k$ reaches, and what applying \eqref{eq:rank} needs.

## 2. Paragraphs

| Paragraph (first words) | What happened | Sentences removed: category |
|---|---|---|
| "In practice two things cut the fibre down." | cut | signpost |
| Definition (admissible set, family of conditions) | kept word for word | none |
| "The fibre that matters is then" + \eqref{eq:jointfibre} + diameter sentence | shortened; diameter claim converted to a display | "that matters": gloss. "The diameter … is at most its diameter over the fibre of any one $\rho_k$": argument moved to display. "a further condition or constraint can only shrink it": gloss of the new display. The Molinari comparison is kept and now ends the display sentence. |
| Proposition (rank condition) | kept word for word | none |
| Proof, *The fibre* | tightened: one sentence split in two. Every step kept. | none |
| Proof, *Joint equivalence* | "Each term is non-negative … vanishes only when $D\rho_k v=0$" converted to a display. "So … same null space, hence the same row span" became "Hence … same null space and the same row span". Every step kept. | argument moved to display |
| Proof, *Owner* | kept verbatim | none |
| "A family of conditions cuts the fibre in every direction…" through \eqref{eq:jointmetric} | shortened; first sentence converted to a display | "A family of conditions cuts the fibre in every direction that enters some reduced model and in no other": argument moved to display ($\ker R=\ker Dh\cap\bigcap_k\ker D\rho_k$). "So the parts can warrant the full model and \eqref{eq:rank} says which parts under which conditions warrant which functionals": summary (gloss of the proposition and the sentence before it). "That is experimental design for identifiability": merged into the sentence before it after a colon. "the nearest thing is" became "the nearest is". "and the rank condition says this metric is non-degenerate in the direction of $g$": gloss of the proof's *Joint equivalence* step. It is also imprecise; see Flagged 2. The labelled display \eqref{eq:jointmetric} is kept with one sentence. |

## 3. Conditions kept
- $\Theta_{\mathrm{adm}}=\{h=0\}$, the meaning of a family of conditions: in the Definition, unchanged.
- $\epsilon=0$, constant rank of $R$ and $[R;Dg]$, nonsingular $I_{\mathcal{C},k}$, $\theta\in\Theta_{\mathrm{adm}}$: in the Proposition, unchanged.
- "The identified algebra is the functionals constant on $\mathcal{F}$": kept in prose after \eqref{eq:jointfibre}.
- "The ``only if'' needs constant rank of $R$ alone": kept in the proof.
- "Observational equivalence here is joint …": kept in the proof.
- "Injectivity of $\Lambda_k$ does not give this ($c\mapsto c^3$)": kept in the proof.
- "A coordinate that enters none of the $\rho_k$ is reached only by an independent measurement, a row of $Dh$, or by a statistic that reads the leak": kept verbatim after the new $\ker R$ display.
- "Applying it needs the $\rho_k$, $Dh$ and a way to decide when a family of conditions spans the directions a claim requires": kept. "it" became \eqref{eq:rank}.

## 4. Credit kept
- `\parencite{molinari2020}`: kept, after the diameter display.
- `\parencite{rothenberg1971}` with `\CHECK{confirm whether Rothenberg 1971 states the functional form}`: kept verbatim.
- `\CHECK{structural identifiability, Chis et al.\ 2011; Villaverde}`: kept verbatim.
- `\parencite{transtrum2016}` with `\CHECK{the rest of that literature unread}`: kept verbatim.
- Labels `sub:ex4`, `eq:jointfibre`, `prop:rank`, `eq:rank`, `eq:jointmetric`: all present. The sets of labels, `\parencite` and `\CHECK` are the same in input and output (checked with diff). The Definition and the Proposition match the input byte for byte (checked with diff).

## 5. Flagged (reported, not fixed)
1. **Proof of Proposition 3: a missing link.** The proof shows two things. (a) $g$ is locally constant on $\mathcal{F}(\theta)$ iff $Dg\in\operatorname{rowspan}R$. (b) The joint metric and the stacked $D\rho_k$ have the same null space. It never says that points near $\theta$ that are jointly observationally equivalent lie in $\mathcal{F}(\theta)$. That would need each $\Lambda_k$ to be locally injective near $\rho_k(\theta)$. Nonsingular $I_{\mathcal{C},k}$ gives that only through a Rothenberg-type local identification theorem, at a regular point. The "if" direction needs this link. Step (b) never reaches the conclusion in words. Also, the hypothesis asks for $I_{\mathcal{C},k}$ to be nonsingular "there", at the point. The conclusion holds on a neighbourhood. Rothenberg's theorem needs a regular point (constant rank of the information nearby).
2. **The cut clause "the rank condition says this metric is non-degenerate in the direction of $g$" leaves out $Dh$.** \eqref{eq:rank} puts $Dg$ in the row span of $[D\rho_1;\dots;D\rho_K;Dh]$. \eqref{eq:jointmetric} has no $Dh$ term. The *Joint equivalence* step of the proof is also about the stacked $D\rho_k$ only. So the clause was false whenever a constraint row is needed. It was cut as a gloss. If the author restores it, it needs "with $Dh$" or "when there are no constraints".
3. **"The row-span form for a functional is the estimability criterion" has no citation and no named owner.** This is a credit gap.
4. **Forward reference.** The proof uses \eqref{eq:jointmetric}, which is displayed only after the proof. Moving that display above the Proposition would remove this. Not done, because it is a structural change.
5. **"The identified algebra is the functionals constant on $\mathcal{F}$" redefines a term.** \eqref{eq:algebra} defined it as the functionals that factor through $\rho$. The two agree only under injectivity, as in Proposition~\ref{prop:target}. That hypothesis is not stated for the joint case here. Only the local version (Proposition 3) is proved.
