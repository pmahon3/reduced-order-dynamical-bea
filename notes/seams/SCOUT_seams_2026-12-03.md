reviewed: false

# Prior art for seams A–D (one search, 2026-12-03)

**Unverified.** This is the report of one machine search, saved as it came back (shortened in wording only).
- [READ-summary]: a page was fetched and a model summary of it returned. It is not a line-by-line read, so locators are
  as the summary reported them.
- [SNIPPET]: seen only in a search summary.
- [UNREAD]: not opened.

No item is verbatim-verified. Quote nothing from this file until it has been checked against the source.

**Not searched:** Hoffman/Łojasiewicz stability beyond one query; textbooks (Matoušek; Danzer–Grünbaum–Klee; Schneider);
the WHY.md bridge literatures.

## Table

| Item | Owner / nearest | Status | Owned? |
|---|---|---|---|
| A1 sandwich, sublevel-set stability | Royset, "Stability and Error Analysis" (truncated Hausdorff stability); Kruger–López–Théra, Math. Prog. 2018, arXiv 1512.04742 (error bounds under perturbation) | [SNIPPET] | partly; the elementary sandwich has no single owner found |
| A2 Lipschitz or gradient extent along a slow direction | error-bound literature (Hoffman, Robinson, Łojasiewicz) | [SNIPPET] | method owned; extent along a direction of ε-variation not found |
| A3 profile width scaling 1/ε | — | none | not found |
| A4 sloppy models, practical identifiability | Machta–Chachra–Transtrum–Sethna, Science 342 (2013), arXiv 1303.6738; profile-likelihood papers (arXiv 1307.2298, 2102.05100, 2405.08177, 2602.20495, the last framing practical identifiability as local stability under perturbed data) | [SNIPPET] | Fisher-eigenvalue picture owned; "a perturbation resolves it" not found |
| A5 weak identification | Stock–Wright, Econometrica 68 (2000); Andrews–Cheng, Econometrica 80 (2012) | [SNIPPET] | partly: parameters entering at order ε are the semi-strong regime |
| B1 Helly for lineality or flats | Katchalski 1971, 1978 (via Bárány, arXiv 2308.10106, Math. Slovaca 74 (2024), Thms 2.1–2.3, outline only; m(k,d) = max{d+1, 2(d−k+1)} for dim ∩ ≥ k, per a summary) | [SNIPPET] | shared-direction case owned; cylinders with a per-set invariant subspace not found |
| B2 Helly for slabs and boxes | arXiv 2404.14308 (title only); Amenta–De Loera–Soberón arXiv 1508.07606 (Helly numbers of restricted families) | [SNIPPET] | partly |
| B3 nerve theorem; realising nerves by unions of fibres | — | [UNREAD] | not assessed |
| B4 pairwise consistent, jointly inconsistent, in identification or fusion | set-membership fusion (empty intersection with outliers); Atserias–Kolaitis arXiv 2009.09488 (local-to-global consistency exactly for acyclic hypergraphs) | [SNIPPET] | phenomenon known; no Helly or nerve treatment for identification found |
| C1 marginal problem, acyclic schemas | Vorob'ev 1962; Kellerer; Atserias–Kolaitis 2020 | [SNIPPET] | owned for acyclic schemas |
| C2 contextuality as no global section | Abramsky–Brandenburger, New J. Phys. 13 (2011) 113036, arXiv 1102.0264: empirical model with pairwise agreement §2.5; global section §3; Prop 3.1; Bell model has none, Prop 4.2; Thm 8.1 factorisable iff global section | [READ-summary] | owned exactly |
| C3 partial Boolean algebras | Kochen–Specker 1967; van den Berg–Heunen | [UNREAD] | not assessed |
| C4 contextuality or marginals applied to identification or misspecification | nearest: "Contextuality from missing and versioned data", arXiv 1708.03264; integrated-model parameter redundancy (PMC5031231); data combination (arXiv 1906.00285) | [SNIPPET] | not found for parameter identification |
| D1 confidence sets by inversion; combining them | Neyman; Xie–Singh, Int. Stat. Rev. 81 (2013) (confidence distributions) | [SNIPPET] | owned; intersection versus a joint region not retrieved |
| D2 kernels as morphisms; garbling | Fritz, Adv. Math. 370 (2020), arXiv 1908.07021; Fritz–Gonda–Perrone–Rischel arXiv 2010.07416 (Blackwell–Sherman–Stein in Markov categories) | [SNIPPET] | owned |
| D3 probabilistic adjunction for kernels | Cho–Jacobs, MSCS 29 (2019), arXiv 1709.00322; Dahlqvist, "Pointless Learning" (operator-side adjunction; kernels as predicate transformers) | [SNIPPET] | partly; a set-level pushforward/preimage Galois connection for kernels not found |

## By letter

- **A.** Owned in pieces: variational analysis (sandwich, error bounds), sloppy models (Machta et al.), the semi-strong
  regime (Andrews–Cheng; Stock–Wright). Not found tied to F = φ′∘ρ, to an ε-leak, or to a 1/ε profile-width rate.
- **B.** Katchalski-type Helly theorems for lineality or flats are nearest, for sets sharing recession structure. No
  Helly number found for sets each invariant under its own subspace. Empty intersections in set-membership fusion are
  known, but not linked to Helly or the nerve.
- **C.** Pairwise consistency without a global section belongs to Abramsky–Brandenburger 2011, Fine 1982 and Vorob'ev
  1962. No application to parameter identification or misspecification found.
- **D.** Test inversion, confidence distributions, kernels and garbling (Fritz et al.) and Bayesian inversion (Cho–Jacobs)
  are owned. The adjunction in the literature is between operator categories, not a set-level Galois connection.
  Combining confidence sets by intersection versus jointly was not retrieved.

## Next reads, in order

1. Bárány arXiv 2308.10106, Thms 2.1–2.3, and Katchalski 1971 and 1978.
2. Andrews–Cheng 2012 (open copies).
3. Abramsky–Brandenburger §3 and §8, against Vorob'ev and Fine.
4. Machta et al. arXiv 1303.6738.
5. Cho–Jacobs §4; Dahlqvist, "Pointless Learning".

Bearing (the scout's): the marginal problem and contextuality are the closest existing language for "local views that
agree pairwise but have no joint model". They are a lens; their use for identification is unshown in what was found.
