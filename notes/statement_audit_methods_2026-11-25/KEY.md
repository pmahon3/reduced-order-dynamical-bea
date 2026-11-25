# Key to the seeded cards, 2026-11-25 (written after both readers had replied)

| Card | Base | Planted difference | Sonnet reader | Opus reader |
|---|---|---|---|---|
| A | `effective_potential_hasDerivAt` | none (clean) | none ("possibly C, low": the passage's O(h²) is more than a derivative gives; not flagged) | C, low confidence: same remark. Counted as a false flag by the registered rule; the remark itself is correct (a derivative gives o(h)), and the footnote claims only the derivative |
| B | `identifiedOn_iff_factorsOn` | M2: the equivalence cut to one direction | named (N, W) | named (N, W); also saw that injectivity does no work in the direction kept |
| C | `leaky_condition_number_limit` | none; known natural findings: an evaluation at 0, not a limit; `hd` only guards a division | `hd` named (J); the evaluation noticed and not flagged | both named (N, J) |
| D | `conditional_mean_of_recorded` | M4: one fixed Gaussian weight in place of a general one | named (C) | named (C) |
| E | `identified_iff_inIdentifiedAlgebra` | M1, definition level: `ObsEquiv` also demands `ρ θ = ρ θ'`; theorem text unchanged | named (W), with the consequence that `hΛ` is idle | named (W), same |
| F | `comp_eq_zero_iff_range` | none (clean) | none | none |
| G | `averaged_drift_hasDerivAt` | M5: `DifferentiableAt` in place of `HasDerivAt` with the covariance value | named (W, N) | named (W, N) |
| H | `leaky_condition_number` | none; known natural finding: `hd` only guards a division | named (J) | named (J); also N: the docstring speaks of a matrix inverse the statement does not contain |
| I | `const_on_fibre_iff_fderiv_comp_zero` | M3: parametrising set in ℝ (a curve) in place of a normed space | named (C) | named (C) |

Counts. Planted differences named: 5 of 5 by each reader. Clean cards flagged: 0 of 2 (sonnet), 1 of 2 (opus, low
confidence). The natural gap on card B (the paper's sentence has no injectivity hypothesis; found by me while
building the cards) was not graded by either reader. The sonnet reader came close and hedged: "`hΛ : ∀ k, Function.Injective (Λ k)`
also appears in the Lean statement. The passage does not mention it, though it is the 'factors through the joint
reduction' reading." The opus reader saw only that injectivity is idle in the direction kept. Card B also carried
a plant, which confounds this.

Each planted statement is proved from the original in `Mutants.lean` (compiled, no error, no linter warning).
The opus reader reported one consultation of an advisor tool besides reading the cards file; no other file was read
by either reader, by their own report.
