# Repair of §4.5 and §4.6 (APPLIED to `paper/core.tex` 2026-11-23)

reviewed: false. 2026-11-23. Basis: `TIMESCALE_AND_PUSH_CHECK.md` (fresh hostile check; scripts in its appendix) and a hand
check of the decisive points (below). Exact replacement wordings, sentence by sentence, are in that report under
"Sentences, with minimal corrections"; this file says what changes and why.

## What stands
- **Both displayed formulas are correct.** eq:avgeffect (the averaged drift shifts by β·Cov under ν_x) and eq:velocitysplit
  (the static response of a recorded push). The second reproduces (A⁻¹)₁₁ on Example C at two non-reversible points
  (1.3333, 1.0000) and one reversible point (1.1364 = 2P₁₁/σ_x²). The first matches a direct solve of the two-dimensional
  Fokker–Planck equation, with error falling linearly in ε.
- The stiff-well formula and the Lean receipt for eq:avgeffect.

## What is false or misnamed
| line | sentence | verdict |
|---|---|---|
| 611 | "at ε = 0 the reduced effect of d is the conditional covariance of the slow field with the perturbation" | names the wrong object and drops β: the formula is the shift of the reduced drift (Δ_d), not P_θ d |
| 611 | "identified … iff x ↦ Cov(F,V) depends on θ only through ρ(θ)" | "iff" only with one slow coordinate and slow noise that is a reduced coefficient; otherwise "if" |
| 605 | hypotheses of the proposition | four are missing: the slow equation has noise; that noise does not depend on z or h; the tilt acts at the fast rate; ε → 0 is taken before d/dh (assumed, not proved) |
| 616 | "The projected score at ε = 0 is the conditional covariance under ν_x." | **false**: it is neither B̂_d (of order 1/ε) nor the conditional static score |
| 649 | "turns the b₁ part into the recorded increment ẋ₁" | imprecise: the b₁ part becomes (ẋ₁ − 2ν₁)/D₁ |
| 649 | "So B̂_d = D₁⁻¹(ẋ₁ − E[ν_{s,1} | path])" | **false as an identity**: the literal projection has the mean backward velocity b* = 2ν − b in place of ẋ₁; the ẋ₁ form is the Speck–Seifert velocity-form conjugate, a different object with the same correlation with A(X_t) for every t > 0 |
| 651 | "The projected score of a recorded push is the recorded increment plus the projected current." | **false twice**: wrong object, and the sign is minus (reading it as plus gives 1.556 and 1.889 where the response is 1.333 and 1.000) |
| 654 | "In sum": the recorded-push case listed under the conditional static score | flagged: that case is a time-integrated correlation with the current |

## Hand check (mine, 2026-11-23)
- **l. 616, Example A with a noisy fast sector, push on y.** β·Cov_{ν_x}(F, y) = −b x, odd in x. The change of the slow
  stationary density under a drift shift −b x h with slow noise D_x is −b x²/(2D_x) + const, even in x. So the conditional
  static score cannot equal the conditional covariance. Agrees with the check.
- **l. 649.** With ν = b − D∇log p_s: B_d = −∂₁ log p_s = (ν₁ − b₁)/D₁. With the backward velocity b* = 2ν − b:
  B_d = (b*₁ − ν₁)/D₁. Agrees with the check. The pointwise equality of correlations for t > 0 is the check's numerics
  (difference below 2·10⁻¹⁵), not re-derived by hand.
- **l. 651.** The paper's own formula two lines above has a minus sign before the current. The prose says "plus".

## Scope
The Opening and the Conclusion now say only that the condition "involves" a conditional covariance and "the recorded
increment and the projected current"; that wording stays true. No statement outside §4.5–4.7 depends on the false sentences.
