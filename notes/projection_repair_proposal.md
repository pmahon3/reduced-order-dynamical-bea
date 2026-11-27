# Proposed repair of the projection criterion (APPLIED 2026-11-21 on the user's word "repair"; items 1–7 as below, wording tightened in the paper)

reviewed: false. Basis: `AUDIT_projection_2026-11-21.md` and `PROJECTION_REVERSAL_CHECK.md` (CONFIRMED on (a)–(c)).

## What is false in the paper now
- l. 52 (Opening) and l. 722 (Conclusion): "the record fixes the response exactly as far as it fixes that projection" and
  "In equilibrium the projection is a conditional mean".
- l. 553: "exactly to the extent that it fixes the projection of d's score onto the recorded path".
- l. 567: "the score is β(V − EV) … B̂_d = β(E[V | X₀] − EV)": that is the static score; the proposition's score is −βLV.
- ll. 649–652: "as detailed as a class-free statement gets, and each proved case specialises it with no slack".
- Not checked by anyone: the time-scale-separation clause ("a conditional covariance").

## Counterexample (reversal check, own scripts)
Example C, α–δ trade, covariant E = diag(1, 5/8): ρ = (3, 1.5, 1, 5) and P₁₁ = 0.722222 fixed; response dP₁₁/dh =
−1.085648148 at 7 trade points; projected-score kernel k(0.5, 0) = 0.505608 at the base, 0.489112 at the mate.

## Proposed text (for the user to accept, change or reject)
1. **Proposition (keep, true as stated).** The "if" direction stands. Add hypotheses: solvable Poisson equation / B ∈ L²,
   stationary law differentiable in h (Hairer–Majda 2010, Thm 2.3). Credit: Basu–Helden–Krüger 2018 (equilibrium form),
   Glynn–Olvera-Cravioto 2019.
2. **New remark after the proof (the exact statement).** "The converse fails: on C's trade with E = diag(1, 5/8) the
   response is constant while the projected score is not. The exact condition is on the static score
   s_d = ∂_h log π_{θ,h}|_{h=0}: by Fisher's identity P_θ d = π_x · E_θ[s_d | X = x], so the effect of d is identified from
   the record iff π_x · E_θ[s_d | X = x] depends on θ only through ρ(θ). This is close to a restatement of the definition."
3. **l. 553 →** "The record fixes the response to d if it fixes that projection. The exact condition is the static one of
   the remark. In each regime below the static score has a name."
4. **l. 567 →** "In equilibrium the static score is β(V − EV), so the condition is on the conditional mean E_θ[V | x]. The
   proposition's dynamic score is −βLV; it gives the same response after time integration."
5. **ll. 649–652 →** drop "as detailed as a class-free statement gets … with no slack"; keep "Beyond it two things depend
   on the class: the content of the fibre and whether the conditional static score is constant on it."
6. **ll. 52 and 722 →** "… projected onto the recorded path. The record fixes the response if and only if it fixes the
   static score's conditional mean given the recorded coordinates (Fisher's identity). In equilibrium that is a
   conditional mean of V; …" (time-scale clause left as is until checked).
7. Bib: add basu2018, hairer2010, glynn2019, louis1982 (verify each at the primary page).
