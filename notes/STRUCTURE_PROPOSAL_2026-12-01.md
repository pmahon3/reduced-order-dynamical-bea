# Structure after records first (2026-12-01)

reviewed: false. A proposal from one read of the whole body (Opening to Conclusion, figures' captions included). No
edit made.

## The spine

record y, statistic φ → the disc of radius U about φ(y) → its inverse image Θ_U(y) = (φ∘Ψ)⁻¹(B_U(φ(y))), the
models the record admits → a claim g is fixed to within its spread over that set, at most 2κ_g·U → through a
reduction the set is a tube of whole fibres → several conditions intersect tubes → a leak closes the tube to a
finite length along the fibres.

The section order §1–§5 already follows this spine. Nothing moves between sections.

## Moves

**M1. Opening ¶2, a true-model sentence.** "Its backward error is the distance to the true full model" →
"Its backward error is the distance to another model the record admits". This is the only true-model wording left
outside §2.2's numerical analysis, where an intended model θ₀ is legitimately given.

**M2. §2: the record before the model; the inverse image before its measures.**
- §2.1: U goes with the record, after "a statistic", since it belongs to the record. Its full definition (Type A
  and Type B, coverage factor) moves there from §2.3.
- §2.2 stays where it is. The user decided on 2026-11-29 that the errors on the state come first. Add one clause to
  its noise paragraph: for a record of a system "no intended model is given".
- §2.3 opens with what is now §2.4, in this order:
  1. the level set Θ₀(y);
  2. the data uncertainty;
  3. Definition 1, with the inverse-image form added: Θ_U(y) = (φ∘Ψ)⁻¹(B_U(φ(y)));
  4. forward error as the distance of a prediction from the data, backward error as a move inside the set;
  5. "every backward error, not the smallest": the record fixes g to within diam g(Θ_U(y)).

  The diameter (eq:diam) is defined here once; it is now defined in §3.7. Then Definition 2 (κ, κ_g) and Lemma 1
  follow, as the size of that set per unit U. §2.4 dissolves into §2.3.
- Definition 1 changes only by gaining an equivalent second form. No statement changes meaning.

**M3. §3.2: the tube, stated.** After (eq:flowobs), one display at ε = 0:
Θ_U(y) = ρ⁻¹(φ′⁻¹(B_U(φ(y)))), a union of whole fibres.
- Its two steps are the "bounded if φ′ is well conditioned" and the "free along a fibre" of Figure 2.
- Proposition 1's last clause is this display at one point. Figure 3's band is its picture. One sentence points
  there.

**M4. §4: conditions intersect inverse images.** With one record per condition, the set admitted is
Θ_adm ∩ ⋂_k Θ_{U_k}(y_k). At ε = 0 its tube cross-section through θ is the joint fibre 𝓕(θ) of (eq:jointfibre).
- One display and one sentence.
- An empty intersection says that no model in the class is adequate to all the records at once.

**M5. §5: the leak closes the tube.**
- The reach now in Limits, item 1 (ε‖L_⊥^{1/2}Δk‖ ≤ 2U, to first order), is the shape of Θ_U(y) with a leak.
  Along the fibres the set has length of order 2U/ε. It moves into §5.2 as that statement.
- Limits keeps the consequence: the limits U → 0 and ε → 0 do not commute.

**M6. §3.5, residue.** "reparametrise the class and the same system has a different θ" → "… the same regularity
has a different θ".

## Not changed

- Section order.
- Every proposition, the lemma and the conjecture.
- §1.
- The appendix.
- The Conclusion. Its grid already reads records-first; one optional sentence could state the spine.

## Bearing on the question (for the author; not for the paper)

M4 is the question in its own terms. Each condition's record is a local view with its own admitted set. The views
add up to one world within the model class exactly when the sets intersect. When they don't, the empty intersection
is what they say.
