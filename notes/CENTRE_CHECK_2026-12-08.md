reviewed: false

# Hostile check of today's changes to `paper/core.tex` (2026-12-08)

Independent read. Sources: the two `.tex` files and the built PDF only. No project note, patch or log was read.

- now: `paper/core.tex`, md5 `30f046ea2b3b4e8d77dedc66858ca132`, modified 2026-12-08 11:22:02 (888 lines)
- before: `~/.claude/jobs/898b1db8/tmp/batch/core_7b5e41e.tex`, md5 `4797a6ed6ce83ee02345cafefa0e2263` (887 lines)
- PDF read: `paper/core.pdf`, md5 `6537d8fa257bc826d2cf67c66d5d4285`, built 11:22:15
- diff: `diff` gives 86 hunks; a word diff (`git diff --no-index --word-diff`) was read hunk by hunk. Both are in `~/.claude/jobs/898b1db8/tmp/centrecheck/` (`line.diff`, `word.diff`).
- Scripts: `~/.claude/jobs/898b1db8/tmp/centrecheck/*.py` (numpy only).

All hand mathematics below is mine and is marked ⟦HAND⟧. A numeric cross-check is named where one was run. Line numbers are those of the current `core.tex`.

Verdict labels: HOLDS, HOLDS-WITH-CHANGE, WRONG, UNPROVED, UNCLEAR. Each entry says what was observed.

Entries are appended in the order checked.

B5 was revised during the check. Its first worked case did not keep Θ_U(y) inside V (the parameter set had not been fixed) and was withdrawn; the cases now in B5 fix Θ and grid all of it.

## A. Definition 2 (§1.4, lines 154–165)

**A1. Order of the definition: "the condition number … is κ_g = sup{‖Dg v‖ : ‖Jv‖ ≤ 1}" first, then "The condition number of the fit … is that of the claim π."** HOLDS.
The claim's number is defined by (4) alone; the fit's is the case g = π. Nothing circular: (4) uses only J, Dg and the norms.

**A2. "…with those on Θ and Π chosen and stated; J^⊤ is the adjoint of J in them."** HOLDS-WITH-CHANGE.
Observed ⟦HAND⟧: with Gram matrices G_Θ on Θ and G_φ on the values of φ, the adjoint is J* = G_Θ⁻¹JᵀG_φ, and J*J = G_Θ⁻¹(JᵀG_φJ) is not a symmetric matrix. Then
- Lemma 1(b)'s `v^⊤Mv` with M = J*J is not ‖Jv‖² unless v^⊤ is also read as ⟨v,·⟩_Θ;
- `κ_g² = Dg (J^⊤J)⁻¹ Dg^⊤` is right only if Dg^⊤ is the Riesz vector G_Θ⁻¹Dgᵀ too;
- Proposition 4 writes J^⊤J in the coordinates (c,k) with "A positive definite" and uses ‖Jv‖² = v_C^⊤Av_C. Under the adjoint reading that holds only if Θ's inner product is Euclidean in (c,k). §4.3 also sets J^⊤J = I_1 with Δθ^⊤I_1Δθ a plain transpose.
Numeric case (`check_def2_lemma1b.py`, part 3; random 4×3 J, random Gram matrices): direct maximisation gives κ_g² = 0.1661; Dg(JᵀG_φJ)⁻¹Dgᵀ = 0.1661; Dg(J*J)⁻¹Dgᵀ with J* the adjoint and Dgᵀ a transpose = 1.2687; with every ⊤ an adjoint = 0.1661. For a scalar g, κ_g does not depend on Θ's inner product at all, so the formula should not either.
Replacement: delete "; J^⊤ is the adjoint of J in them" and write "J^⊤J is the matrix of the form v ↦ ‖Jv‖² in the coordinates in use on Θ: v^⊤J^⊤Jv = ‖Jv‖², with ⊤ the transpose in those coordinates."

**A3. "The least of ‖J₁Δπ + J₂Δt‖ over Δt is ‖J_πΔπ‖, so κ = κ_π = 1/σ_min(J_π)".** HOLDS.
⟦HAND⟧ For fixed Δπ the least over Δt is the distance from J₁Δπ to the range of J₂, which is ‖(I−P)J₁Δπ‖ and is attained. So κ_π = sup{‖Δπ‖ : ‖J_πΔπ‖ ≤ 1} = 1/σ_min(J_π).
- Full rank, smallest case: J₁ = (1,0)ᵀ, J₂ = (1,1)ᵀ. J_π = (½,−½)ᵀ, σ_min = 1/√2, κ = √2. Directly: (Δπ+Δt)² + Δt² is least at Δt = −Δπ/2, value Δπ²/2 ≤ 1, so |Δπ| ≤ √2.
- σ_min = 0: J₁ = J₂ = (1,1)ᵀ. J_π = 0. Δt = −Δπ gives Jv = 0 for every Δπ, so the supremum is ∞ = 1/0.
- Non-Euclidean norms on Π and on the values of φ, two π and two t coordinates (`check_def2_lemma1b.py`, parts 1–2): closed form 3.4864, sampled supremum 3.4816 (sampling approaches from below); the least over Δt and ‖J_πΔπ‖ agree to 15 digits; with one π column placed in the range of J₂, σ_min² = 0 and a direction with ‖Jv‖ = 4e−17, ‖Δπ‖ = 2.1.
The convention 1/0 = ∞ is used and not said (see B4).

## B. Lemma 1 (§1.4, lines 167–221)

**B1. (a) statement: "Let f be a smooth map on Θ with Df of constant rank near θ, and g differentiable near θ. There are arbitrarily small neighbourhoods V of θ in which each level set of f is one connected slice of a chart, with tangent space ker Df, and on each slice S … (5)".** HOLDS-WITH-CHANGE.
The statement is true and the proof proves it (B2). Smallest case ⟦HAND⟧: Θ = ℝ², f = θ₁, V a square, slices the vertical segments, g = θ₁θ₂. On the slice θ₁ = c, g = cθ₂ and Dg·e₂ = c: constant exactly when c = 0, which is exactly when Dg vanishes on ker Df along that slice. Where the hypothesis fails: f = θ² on ℝ at 0 (rank 0 at 0, 1 beside it); the level set {t, −t} is not connected and g = θ³ has Dg = 0 on ker Df at every point yet g(t) ≠ g(−t).
Two things to change.
- What callers take. Proposition 2 takes "same value of ρ in V iff same slice": in the statement. Proposition 3 takes that V ∩ Θ_adm is a union of whole slices: follows from the statement, because h is a component of the map and so is constant on each slice (D1). Lemma 1(c) takes more: that V is a cube in coordinates in which the map is a linear projection, that its closure lies in the chart, and that the image of V is an embedded piece that is convex in the target chart. None of these is in the statement of (a); "a neighbourhood V of the kind (a) gives" (line 190) points at the construction inside the proof of (a), and "whose closure lies in the chart" (line 219) is in neither the statement nor the proof of (a). Without it (9) is false (B5).
- Θ. (a) applies the constant rank theorem on Θ, in §1.4. The standing assumption that Θ is an open set of a Euclidean space is made at the head of §2 (line 228). Before today the theorem was used only after that line.
Replacement for the statement: "Let Θ be an open set of a Euclidean space, f a smooth map on Θ with Df of constant rank near θ, and g differentiable near θ. Then θ has arbitrarily small neighbourhoods V of this kind: V is an open cube, with closure in the chart, in coordinates in which f is a linear projection; each level set of f meets V in one connected slice, with tangent space ker Df; and on each slice S, (5)." In the proof: "Take V a cube about θ in them whose closure lies in the chart, as small as wished."

**B2. (a) proof.** HOLDS.
⟦HAND⟧ In constant-rank coordinates f is (x¹…xʳ, x^{r+1}…x^m) ↦ (x¹…xʳ, 0). Two points of the cube have the same value iff their first r coordinates agree (the target chart is injective), so each level set meets the cube in one slice, convex in the coordinates. χ parametrises it by the last m−r coordinates over an open cube W; the range of Dχ is ker Df. g∘χ is differentiable by the chain rule, and a differentiable function on a connected open set is constant iff its differential vanishes (mean value inequality on segments, then connectedness). The proof is the old "Locally" step of Proposition 2 with f for ρ; nothing was lost in the move.

**B3. (b) statement and proof: "κ_g is finite exactly when Dg vanishes on ker J"; "sup{|d v| : v^⊤Mv ≤ 1} = (d M⁻¹d^⊤)^{1/2}; so for a scalar g, where J^⊤J is invertible, κ_g² = Dg (J^⊤J)⁻¹Dg^⊤".** HOLDS (with ⊤ read as in A2).
⟦HAND⟧ Smallest case: J = (1, 0) on ℝ², Dg = (α, β). ker J = e₂. sup{|αv₁ + βv₂| : |v₁| ≤ 1} is |α| if β = 0 and ∞ otherwise. M = diag(4,1), d = (2,0): sup{|2v₁| : 4v₁² + v₂² ≤ 1} = 1 = (4/4)^{1/2}. The Cauchy–Schwarz step needs M symmetric positive definite, which is the hypothesis; d = 0 gives 0 on both sides.
Numeric (`check_def2_lemma1b.py`, parts 4–5): closed form 1.767990, sampled supremum 1.767990; rank-2 J on ℝ³ with Dg·n = 0: sampled 0.76989, pseudo-inverse form 0.76989, bound ‖Dg‖/η = 0.8453; with Dg·n ≠ 0 the ratio |Dg v|/‖Jv‖ along v₀ + sn is 3.0, 284, 28340 at s = 1e2, 1e4, 1e6.
The three cases of the old proof (Dg ≠ 0 on ker J; J = 0; J ≠ 0) are all still there. The Cauchy–Schwarz display came from the old first step of Proposition 4's proof, intact.

**B4. (c), first part: (6), (7), (8) and the chain "‖Dg Δθ‖ ≤ κ_g‖JΔθ‖ ≤ κ_g(‖Δφ(θ′)‖ + ‖Δφ(θ)‖)… With g = π this is (6)".** HOLDS-WITH-CHANGE.
⟦HAND⟧ One-parameter case: binding function 2θ, y = 0, π = θ. Θ_U = [−U/2, U/2], κ = ½. (7): |θ′−θ| ≤ U = 2κU, attained. (6): |θ′−θ| ≤ |θ| + U/2 = κ(|Δφ(θ)| + U), attained at θ′ = −sign(θ)U/2. With g = θ², κ_g = |θ| and (8) is first-order: at θ = 0 it reads |Δg| ≤ 0 while Δg = θ′² ≤ U²/4.
What changed: the old proof showed σ_min(J_π)‖Δπ‖ ≤ ‖Δφ(θ′)‖ + ‖Δφ(θ)‖, which is true also when σ_min = 0. The new chain multiplies by κ_g. When κ_g = ∞ and JΔθ = 0 its first inequality reads ‖DgΔθ‖ ≤ ∞·0. (6) and (7) now rest on the sentence of A3, which holds.
Replacement, after the display of the chain: "(for κ_g infinite the bounds are empty)".

**B5. (c), second part: "Let the binding function be smooth, J have constant rank and Dg vanish on ker J near θ, and let Θ_U(y) lie in a neighbourhood V of the kind (a) gives for the binding function. Then to first order in U … (9) … with κ_g its supremum on V", and its proof.** WRONG as printed; holds with one more hypothesis.
Counterexample ⟦HAND⟧, confirmed on a grid over all of Θ (`check_forwardrho.py`, part C1). Θ = V = (−π, π), one parameter; binding function (cos θ, sin θ); g = θ; φ(y) = (−1, 0), the one point of the circle the image misses.
- The hypotheses as printed hold. The binding function is smooth, J has rank 1, ker J = 0 so Dg vanishes on it, κ_g = 1 on V. V is of the kind (a) gives, by its statement (every level set in V is one point) and by its proof (V is an interval about 0 in coordinates in which the map is linear: θ on Θ, the polar chart on the plane less the negative axis).
- For every U > 0, Θ_U(y) = {θ : |e^{iθ} + 1| ≤ U} is the two ends of V, which lies in V, and the diameter of g over it is 2π. The bound is 2U. Grid values: diam 6.2832 against 2κ_gU = 1, 0.1, 0.01, 0.001 at U = 0.5, 0.05, 0.005, 0.0005. No reading of "to first order in U" covers this: the ratio grows as U falls.
- Where the proof goes wrong: "the piece is the image of a cube whose closure lies in the chart". Here the closure [−π, π] is not in the chart. That clause is new today, and neither the statement nor the proof of (a) supplies it (B1). The defect itself is older: the statement and proof in the earlier file (then in Proposition 4) have the same hypothesis and fail on the same case.
With the closure in the chart the argument goes through ⟦HAND⟧. On V, g = γ∘(binding function); the norm of Dγ on the tangent space of the image is sup{‖Dg v‖ : ‖Jv‖ ≤ 1} = κ_g; two admitted values p′, p″ are within 2U; the straight segment between them in the target chart stays in the image (the image of the cube is convex there) and has length at most |p′−p″|(1 + C|p′−p″|), where C is finite because the closure is compact: chart distance is then at most a constant times |p′−p″|, and the chart has bounded second derivatives.
Three more things observed.
1. The conditions are asked "near θ" while the proof uses them on all of V ("Dg vanishes on ker J there").
2. Even with the closure in the chart, the constant in "first order" is set by V and can be large. Worked case, every hypothesis of the repaired statement met (part C2): Θ = (−50, 50), binding function (1 + 0.01θ)(cos θ, sin θ), a spiral that does not close; V = (−4, 4); g = θ; φ(y) = (−1, 0), between the turns at θ = ±π, at distance 0.0314 from each. Gridded over all of Θ: for U = 0.032, 0.04, 0.05, 0.09 the admitted set lies in V, is two pieces, and has diam g = 6.29, 6.33, 6.36, 6.45 against 2 sup κ_g U = 0.067, 0.083, 0.104, 0.187 (ratios 94 to 34); for U ≤ 0.031 it is empty; at U = 0.2 it leaves V. With φ(y) on the curve the ratio is 0.96 at U = 0.05 and 0.02. Other cases where the image does not come back near itself (parts A, B; Θ = (−3.1, 3.1), V = (−3, 3) on the circle; a parabola): ratios 0.26 to 1.00 at U = 0.03, and 1.05 to 1.32 at U = 1, where only the first-order reading holds.
3. If g is differentiable and not continuously so, the supremum of κ_g on V can be infinite; the bound is then empty, not false.
Replacement: "Let the binding function be smooth and V a neighbourhood of θ of the kind in (a) for it [a cube with closure in the chart, B1], on which Dg vanishes on ker J. If Θ_U(y) ⊆ V then ‖g(θ′) − g(θ″)‖ ≤ 2κ_gU(1 + O(U)) for θ′, θ″ ∈ Θ_U(y), with κ_g its supremum on V and the constant in O(U) set by V."
"At the stated level of confidence" was dropped from the statement: right, the bound over Θ_U(y) is deterministic, and line 607 keeps the confidence statement where it belongs.

**B6. Line 221: "(9) needs the condition on a neighbourhood where J has constant rank, not at one point: with binding function θ₁ the claim g = θ₂² passes at 0 and fails beside it."** HOLDS.
⟦HAND⟧ J = (1,0), ker J = e₂, Dg = (0, 2θ₂): zero on ker J at θ₂ = 0 only. Θ_U(y) is a strip in θ₂, over which g is unbounded.

**B7. Footnotes.** HOLDS. The footnote on (9) moved with it to Lemma 1(c); the footnote on finite-or-infinite stays on that sentence in (b).

## C. Proposition 2 and §2.5 (lines 391–430)

**C1. Statement, local part: "at a point near which g is differentiable and Dρ has constant rank, g is locally identified … if and only if Dg v = 0 for every v ∈ ker Dρ on a neighbourhood; where [Dρ; Dg] has constant rank too, if and only if Dg v = 0 for every v ∈ ker Dρ at the point."** HOLDS.
The old statement asked both constant ranks for the neighbourhood condition; the first clause never used the second rank. The recast is the sharper true statement. Worked cases ⟦HAND⟧, all with Λ injective:
- First clause, hypothesis met: ρ = θ₁ on ℝ². g = θ₁²: Dg = (2θ₁, 0) vanishes on e₂ everywhere, g is a function of ρ, identified. g = θ₁ + θ₂²: Dg·e₂ = 2θ₂ vanishes only on θ₂ = 0; (0,0) and (0,t) share ρ and differ in g, so g is not identified on any neighbourhood of 0. Both sides agree.
- First clause, hypothesis fails ("only if"): ρ = θ³ on ℝ at 0, g = θ. ρ is injective, so g is identified; ker Dρ(0) = ℝ and Dg = 1 ≠ 0 there.
- First clause, hypothesis fails ("if"): ρ = θ² on ℝ at 0, g = θ³. Dg vanishes on ker Dρ at every point (ker Dρ = 0 off the origin, Dg(0) = 0), yet ρ(t) = ρ(−t) and g(t) ≠ g(−t).
- Second clause, hypothesis met: ρ = θ₁, g = θ₁θ₂ at a point with θ₁ ≠ 0. [Dρ; Dg] has rank 2 near it; Dg·e₂ = θ₁ ≠ 0 at the point; not locally identified. Both sides agree.
- Second clause, hypothesis fails: the paper's own ρ = θ₁, g = θ₂² at 0. [Dρ; Dg] has rank 1 on θ₂ = 0 and 2 beside it; Dg vanishes on ker Dρ at 0; g is not locally identified there.

**C2. Proof, "Locally": "Take V as in Lemma 1(a) with ρ for f … by (5) if and only if Dg annihilates ker Dρ on V. A neighbourhood on which either holds contains such a V …"** HOLDS.
Every step uses only the statement of (a): one slice per value of ρ in V; (5) per slice; V arbitrarily small. Identification on a set passes to subsets, and so does annihilation, which is what "contains such a V" needs. The rank argument for the second clause is unchanged and correct: at the point Dg ∈ rowspan Dρ, so the two ranks agree there, hence near it.

**C3. Line 412: "Its local form is a computation, Rothenberg's rank condition with Dg for the unit row (footnote to Proposition 3): at a point θ near which Dρ has constant rank, a claim g is … (16)".** HOLDS.
(16) asks the condition "near θ" under constant rank of Dρ alone: the first clause of C1. The footnote at Proposition 3 states Rothenberg's theorem with both ranks constant and equality at the point: the second clause. The sentence names the criterion and (16) states the form that needs only one rank; no conflict. The footnote's own caveat stands (Wald's local identifiability compares with one point; Definition 4 compares all pairs in V).

**C4. Line 417: "Proposition 1(ii) is the case g = id."** HOLDS. Narrower and more accurate than "Proposition 1": parts (i), (iii), (iv) are not cases of Proposition 2.

**C5. Line 430 (unchanged sentence): "the local condition of Proposition 2 says that κ_g of (4) is finite on a neighbourhood."** HOLDS. Proposition 2 now has two local conditions; "on a neighbourhood" picks the first, and with ker J = ker Dρ on a neighbourhood Lemma 1(b) gives the sentence.

**C6. Line 392: "A target functional is a map g: Θ → G, with G = ℝ^q wherever g is differentiated … identified by reduced observables if it is identified (Definition 4) by the family of all of them."** HOLDS. Same content as the old explicit wording, by Definition 4 with A = Θ. The comma added to (15) at line 394 is punctuation.

## D. Proposition 3 and the sentence after it (lines 473–481)

**D1. Proof: "Shrink V to a neighbourhood of the kind Lemma 1(a) gives for that map … So, by (5) on the slices in Θ_adm, g is identified on V ∩ Θ_adm if and only if Dg annihilates ker R at every point of V ∩ Θ_adm."** HOLDS.
⟦HAND⟧ The map is F = (ρ₁,…,ρ_K, h). Each slice is a level set of F in V, so h is constant on it: a slice lies in Θ_adm or misses it, and V ∩ Θ_adm is the union of the slices with h = 0. Two points of V ∩ Θ_adm are jointly equivalent iff they lie in one slice (forward by local injectivity of the Λ_k and one-slice-per-level-set; back because the ρ_k agree on a slice). So identification on V ∩ Θ_adm is constancy of g on each of those slices, and (5), stated per slice, gives the annihilation at every point of exactly those slices. The statement of (a) gives all that is taken; the cube is not needed here.

**D2. Line 481: "With the records of the K conditions independent, each root density differentiable in L² as in Proposition 1(iii), and each I_{C,k} nonsingular at ρ_k(θ), the information … is Σ_k Dρ_k^⊤I_{C,k}Dρ_k by (14), with null space ∩_k ker Dρ_k."** HOLDS.
The added hypothesis is the one the chain rule needs (Proposition 1's proof gives the counterexample without it). ⟦HAND⟧ v^⊤(Σ)v = Σ_k (Dρ_k v)^⊤I_{C,k}(Dρ_k v) vanishes iff every Dρ_k v = 0 when each I_{C,k} is nonsingular. Numeric (`check_prop4_bound.py`): nullity 1 = dimension of the intersection; with one I_{C,k} singular the nullity is 2, larger.

## E. Proposition 4 (§4.3, lines 569–607)

**E1. Title "condition number of a claim through a reduction".** HOLDS. The statement gives κ_g; the bound is no longer in it.

**E2. "J the Jacobian of the binding function of the reduced observables in use".** HOLDS-WITH-CHANGE.
The proof uses only the block form (26) with A positive definite. For a reduced observable, (11) gives that form with bounded blocks, and at ε = 0 the vanishing kernel and cross blocks that case (i) needs; so "reduced" fits a statistic. But the paragraph "The whole record" (line 609) applies the proposition with J^⊤J = I_1, and for a continuous record sets L = L_f/ε; §4.2 (line 560) says that for that record the leak's derivative along the fibre is of order √ε in these units "so it meets (10) only in a weaker sense". By the paper's own account that record is not a reduced observable in the sense of (11), yet the Conclusion's 1/√ε line cites this proposition's formula. The whole record is also not a statistic with a Jacobian; line 225 only defines the form ‖JΔθ‖².
Replacement: "…and J the Jacobian of the binding function of the observables in use (for the whole record, J^⊤J = I_1 as in §1.4)." If "reduced" is kept, add after (26): "for a reduced observable (11) gives this form with bounded blocks."

**E3. Line 590: "With these values (9) bounds ‖Δg‖ over Θ_U(y), under its hypotheses."** HOLDS-WITH-CHANGE.
The values of (i) and (ii) are at θ; (9) uses the supremum of κ_g on V. The old statement said "with κ_g its supremum on that neighbourhood". ⟦HAND⟧ One-parameter case: binding function θ, g = θ²/2, κ_g = |θ|, y = 1: diam g over Θ_U = 2U, while 2κ_g(θ)U at the admitted θ = 1−U is 2U(1−U). The gap is second order in U when κ_g is continuous, so the sentence is not false to first order; it is inexact as a pointer. Which hypotheses of (9) hold: in case (i) with D_ker g = 0 near θ, J has rank dim C and Dg vanishes on ker J; in case (ii) with L_⊥ positive definite, ker J = 0. With D_ker g ≠ 0 in case (i) the hypotheses fail and κ_g = ∞.
Replacement: "With the supremum of these values over V, (9) bounds the diameter of g over Θ_U(y), under its hypotheses." (9) itself needs the repair of B5.

**E4. Proof, case (i).** HOLDS. With the first step gone it cites Lemma 1(b) twice. "κ_g = ∞ by Lemma 1(b)" uses the finite-or-infinite clause: ker J = {v_C = 0} and Dg v = D_ker g v_ker there. "Lemma 1(b) with A for M" uses the general-M clause on the C block, with M = A positive definite and d = D_C g, after ‖Jv‖² = v_C^⊤Av_C and Dg v = D_C g v_C; the clause "where J^⊤J is invertible" is not used, and could not be, since J^⊤J = diag(A, 0) is singular. One step is left to the reader: the supremum over (v_C, v_ker) equals that over v_C because neither side depends on v_ker. Numeric (`check_prop4_bound.py`): sampled 1.16443, formula 1.16443. The rename v = (v_C, v_ker) removes the old clash with u = E^⊤v of case (ii).

**E5. Proof, case (ii).** HOLDS. ⟦HAND⟧ E diag(A, ε²L_⊥) E^⊤ = [[A, εC^⊤],[εC, ε²(L_⊥ + CA⁻¹C^⊤)]] = J^⊤J; Dg E^{−⊤} = (D_C g, D_ker g − εD_C g A⁻¹C^⊤) = (D_C g, w). M = diag(A, ε²L_⊥) is positive definite, so the general-M clause applies with d = (D_C g, w). Numeric: (27) equals Dg(J^⊤J)⁻¹Dg^⊤ to 8 digits at ε = 0.5 and 0.05 (sampling gives lower values, 177.2 against 179.5, as it must); with D_ker g = 0 the value 48.819 equals D_C g(A − C^⊤L⁻¹C)⁻¹D_C g^⊤ at both ε; ε²κ_g² = 44.9, 13.0 tends to 10.69.

**E6. Footnote to line 590: "None of Proposition 4 is new. κ_g² = Dg M⁻¹Dg^⊤ …"** HOLDS. The formula now lives in Lemma 1(b); its credit is still given here and in the footnote to Definition 2. Nothing is uncredited.

**E7. Line 607: "The split (c,k) is the reduction's and the split (π,t) of Definition 2 the claim's: the tuning coordinates t need not be the fibre coordinates k."** HOLDS.

## F. The other hunks, in line order

One line each where the new sentence asserts nothing the old did not.

**F1. Line 49: "Those two, with the uncertainty of the data, decide what the fit establishes"; "What do such statistics determine".** HOLDS. Matches (6): forward error, U and κ.

**F2. Line 53: "A backward error of it is a change to another model the record admits."** HOLDS. Now agrees with Definition 1 (a change, not a distance, and not unique).

**F3. Lines 70, 272, 285: ℝ^k → ℝ^d.** HOLDS. No ℝ^k is left. See H3 for d.

**F4. Lines 71 and 609: "U is a stated multiple of u_φ … the coverage factor"; "let U be one standard deviation".** HOLDS. The two agree; no "k = 1" is left.

**F5. Line 78 (removed): "A model is selected when …".** HOLDS. "selected" is used nowhere else in the paper.

**F6. Line 88: "Structured or not, the residual is carried forward".** HOLDS. (32) is stated for any differentiable curve.

**F7. Lines 117–123: "the path of its noise is not known"; X_s → X(s).** HOLDS.

**F8. Lines 139, 382: "the set of models the record admits"; "The admitted set".** HOLDS. "compatible" is used nowhere else.

**F9. Line 147: Pötscher footnote moved here; "a claim, a functional g of the parameters with values in ℝ^q (§2.5)".** HOLDS. §2.5 is where target functionals are defined.

**F10. Line 225: "With noise and the whole record in place of a statistic, let ‖JΔθ‖² = Δθ^⊤I_1Δθ, with I_1 the information of a unit length of record (§4.3); for drift parameters and a stationary record of the whole state given X(0) this is the form of (1)."** HOLDS.
The old sentence asserted the identity in one case "by (1)". The new one makes the general case a definition ("let") and the old case an instance; §4.3 defines I_1 = lim I_T/T, and (1) gives it in that case. It defines only the quadratic form: with the whole record there is no Δφ(θ) and no Θ_U(y) (see E2).

**F11. Line 233: (10) without the repeated "Λ: C → P(Y)".** HOLDS.

**F12. Lines 249 (twice), 560, 609: "the units of Definition 2" for "the units of (2)".** HOLDS. Definition 2 is where the units are set; (2) sets none.

**F13. Lines 269, 417: the correspondence with Nolen et al. in words.** HOLDS. Same four pairs as the old display. The source was not read.

**F14. Line 282: "a set of reduced coefficients pulled back to a union of whole fibres".** HOLDS. A deletion; the deleted clause is still in the caption of Figure 2.

**F15. Line 338, caption: "Two admitted predictions, of the models θ̂ and θ′"; "(§2.5)".** HOLDS. Both points are drawn inside the disc (distances 0.40 and 0.90 from the centre, radius 1.0, from the TikZ coordinates).

**F16. Line 363, Proposition 1(ii): "by all of them together".** HOLDS. Stronger than "by any of them", and it is what the proof shows: every point of the fibre is equivalent with respect to every statistic.

**F17. Line 433: "a class-level claim"; "a hypothesis test whose null is the set of reduced coefficients on which g′ takes another value".** HOLDS. g′ exists because g ∈ A_ρ. For a claim with more than two values it is a multiple decision; the sentence does not say otherwise.

**F18. Lines 437–438, 504, 507, 804: line parameter t → s.** HOLDS. No t is left as a line parameter. (a+sa)(b−sb) = ab(1−s²) ✓, and Dρ·(0,a,−b,0) = (0, ba−ab) = 0 ✓. See H3 for s.

**F19. Line 441: "(Proposition 1(i) and the step If of Proposition 2)".** HOLDS. The fibre is inside the equivalence class by 1(i); the class is inside the fibre by the step If. The old reference gave only half.

**F20. Lines 449, 465: "Each has its own model, …"; "can empty an identification region".** HOLDS.

**F21. Line 502: "Grade a direction v, as a backward error, by the change of the statistic along it within V".** HOLDS-WITH-CHANGE (small).
By Definition 1, sv is a backward error of θ when ‖Δφ(θ+sv)‖ ≤ U, measured from the record. The grade measures from φ(Ψ(θ)). The two agree when Δφ(θ) = 0; otherwise "approximate" gives only ‖Δφ(θ+sv)‖ ≤ ‖Δφ(θ)‖ + U.
Replacement: "Grade a direction v, as a backward error of a model θ that reproduces the record's value, by …".
The sentence "The grade depends on V as well as on U" moved from before (20) to line 507, after the three grades; same sentence, and it reads better there.

**F22. Line 511: "The leak reaches v where this is not zero: to first order, where Lv ≠ 0 in (26)."** HOLDS-WITH-CHANGE.
The sentence itself is right ⟦HAND⟧: for v along the kernel ‖Jv‖² = ε²v^⊤Lv, and L is a Gram block, so v^⊤Lv = 0 iff Lv = 0 (`check_prop4_bound.py`: a kernel column set to zero gives Le₂ = 0 and ‖J(0,e₂)‖ = 0). It agrees with every use on a direction: Definition 3's row for (A), the display above it, line 524, and the two cases under "A singular L_⊥" in Limits (L_⊥n = 0 with C^⊤n = 0 gives Ln = 0).
What it leaves open: the term is now defined for a direction and is used four times of a claim (lines 500, 564, 688, 696), undefined. And line 500, "Where a leak reaches a claim the reduction forgets, the claim has a finite condition number", is not what lines 564 and 696 say: there a leak can reach the claim and only shift the reduced coefficients along it, and the condition number is then infinite at this order (Limits, the case C^⊤n ≠ 0).
Replacement, added after the sentence (the definition for a claim is my proposal, chosen to fit lines 564 and 696; the paper gives none): "It reaches a claim g where D_ker g n = 0 for every direction n it does not reach." And at line 500: "Where a leak reaches a claim the reduction forgets, and does more than shift the reduced coefficients along it, the claim has a finite condition number, …".

**F23. Line 511: "So the set of claims a record resolves grows with the record".** HOLDS. The old "the algebra a record identifies" used "identifies" for something that is not identification at ε = 0.

**F24. Line 524: "Where it is singular, along a direction the leak does not reach or along which the leak only shifts the reduced coefficients, the inverse is taken on its range".** HOLDS. ⟦HAND⟧ L_⊥n = 0 iff the leak score along n is a combination of the reduced scores: zero (not reached) or not zero (imitated). Those are the two ways.

**F25. Line 524: "an unbiased estimator ĝ of a functional g with D_ker g ≠ 0 has the information bound (23)".** HOLDS.
⟦HAND⟧ The full bound is (1/T)[D_C g I_C⁻¹D_C g^⊤ + w Ĩ_ker⁻¹w^⊤] with w = D_ker g − εD_C g I_C⁻¹C^⊤. (23) keeps the leading part of the second term, which leads only if D_ker g ≠ 0. The old condition g ∉ A_ρ allowed D_ker g = 0 at the point (the paper's θ₁ + θ₂² at θ₂ = 0), where (23) reads Var ≥ 0. Numeric (`check_prop4_bound.py`): full bound over (23) = 2.64, 1.13, 1.01 at ε = 0.3, 0.03, 0.003; with D_ker g = 0 the full bound is 48.8 and (23) gives 0.

**F26. Line 531: "With L and L_f the kernel blocks of the two cases, (24) and (25), write …".** HOLDS-WITH-CHANGE (wording).
The kernel blocks are ε²L and εL_f. ⟦HAND⟧ The display is consistent: Ĩ_ker = ε²L_⊥ in the first case and εL_f⊥ in the second.
Replacement: "With ε²L and εL_f the kernel blocks of the two cases, (24) and (25), write".

**F27. Lines 542, 560, 682: "The first-order account holds, and g is resolved, once ε√T is large"; the same with εT; "The first-order account behind (23) holds in the regime its case in §4.2 gives".** UNPROVED.
The old sentence said the bound "is valid" in that regime, which was odd (a Cramér–Rao bound is a bound at every T). The new one asserts that the regime is sufficient for the first-order account. Nothing in the paper shows that. What can be shown by hand is necessity ⟦HAND⟧: the linearised standard deviation of the kernel coordinate is of order 1/(ε√T), or 1/√(εT), per unit of the coordinate in which the leak enters at order ε, and the linearisation needs it small. The paper's own evidence is one estimator on one system, biased at the shorter interval (Limits), and an analogy of form with Andrews and Cheng (footnote at line 564).
Replacement: "The first-order account needs ε√T large; g is then resolved at the rate of the bound." Likewise "needs εT large", and in Limits "The first-order account behind (23) needs the regime its case in §4.2 gives".

**F28. Line 546: "In the linear slow–fast pair dx = (−ax+bz)dt + √(2D_x)dW₁, dz = −γ(z−cx)dt + √(2γD_z)dW₂, with record x, ε = 1/γ and the one kernel coordinate log γ (Example C in the scaling δ = γ, with μ′ and σ_z² of order γ; …)".** HOLDS-WITH-CHANGE.
The relation to Example C is right. Matching (42) term by term ⟦HAND⟧: α = a, μ = −b, δ = γ, μ′ = −γc, σ_x² = 2D_x, σ_z² = 2γD_z. Numeric (`check_linear_pair.py`): the spectral density of x computed from the pair's own equations equals (43) with those values to 1e−15, and (43) itself equals the directly computed density for random parameters. Example C's inequalities become γ + a > 0 and γ(a − bc) > 0: the pair needs a > bc, which is not said. Example C's Markov reduction gives rate a − bc and noise 2D_x + 2b²D_z/γ.
"The one kernel coordinate" is not right for the pair as written. It has six symbols, as Example C has six parameters. Example C's exact reduction keeps four coefficients (fibre of dimension 2); the reduction to a rate and a noise level keeps two (kernel of dimension 4). Numeric: rank of the Jacobian of the four combinations is 4, of (a − bc, D_x) is 2. One kernel coordinate needs b, c and D_z held known, with a, D_x and γ free; the sentence does not say so. Under that reading the display below it is consistent with a hand calculation, which does not reach as far as the display ⟦HAND, unverified for the sampled record⟧: in the continuous-time spectrum, at frequencies of order one and to first order in 1/γ, the density is that of a one-pole process with rate (a−bc)(1 − bc/γ) and noise level 2(D_x + (b²D_z − 2bcD_x)/γ) (numeric: the relative gap to the ε = 0 spectrum is 0.89/γ, to the shifted one-pole spectrum 6e−5, 5e−7, 5e−8 at γ = 50, 200, 800). That suggests that with rate and noise level both free the leak only shifts them at this order, and that with the noise level known the shift in it is not imitated by the rate unless bD_z = 2cD_x. I did not compute the information of the sampled record, so neither "L_⊥ is nonsingular" nor the order ε⁴ is checked here.
Replacement: "In the linear slow–fast pair …, with record x, ε = 1/γ, a > bc, the couplings b, c and the fast noise level D_z known, and the one kernel coordinate log γ (Example C with α = a, μ = −b, δ = γ, μ′ = −γc, σ_x² = 2D_x, σ_z² = 2γD_z; …)", if that is what the check holds fixed (not verified, see Could not check).
The pair also brings three clashes of symbols (H3).

**F29. Line 564, footnote: Andrews and Cheng's categories in words.** HOLDS. Same content without β_n. Source not read.

**F30. Line 566: "depends on where in the record the efficient information is collected … (in Figure 3(b), by starting point, …)"; "Appendix A.2".** HOLDS. Agrees with the caption of Figure 3(b).

**F31. Lines 389, 412, 441, 614, 634: footnotes added, moved or softened (Forchini pp. 2 and 9; Pötscher Remarks A.2 and C.1(b), Cor. 2.2).** Not judged: citations, sources not read (Could not check).

**F32. Lines 639, 650, 659: "in the criterion's symbols τ₀, ω, Q and, below, δ"; "a match that holds when"; the heading "Recovering the reduced coefficients".** HOLDS. ⟦HAND⟧ For g ∈ A_ρ, w = −εD_C g A⁻¹C^⊤ and ω = −w^⊤ give the displayed bias.

**F33. Line 662: "whichever reduced coefficients are used"; "Proposition 4 and §4.2 also assume Dρ onto and A positive definite."** HOLDS. Both hypotheses are in Proposition 4's statement; §4.2 asks Dρ onto at line 514 and I_C (the A of the whole record) positive definite at line 519.

**F34. Line 668: "at fixed U the diameter of g over Θ_U(y) passes from (ii) to (i) without a jump".** HOLDS.
"Diameter" is the right object; "the backward error" was not. My own two-parameter case ⟦HAND⟧, binding function (c, qc + εk), |k| ≤ K, g = c, y = 0: the diameter is 2U for ε ≥ qU/K and 2[qεK + ((1+q²)U² − ε²K²)^{1/2}]/(1+q²) below, continuous at ε = qU/K and equal to 2U/(1+q²)^{1/2} at ε = 0; these are 2κU with κ of (ii) and of (i). Numeric (`check_prop4_bound.py`, q = 0.8, K = 1, U = 0.1): 0.2000, 0.2000, 0.2000, 0.1924, 0.1736, 0.1560 at ε = 1, 0.2, 0.08, 0.05, 0.02, 0. The paper's own script was not read.

**F35. Line 682: "The rates for the approximate grade rest on …"; "(within 15% for the γγ entry of the information, Appendix A.2)".** HOLDS. The 15% and the range of γ agree with Appendix A.2. See H4 for "rates".

**F36. Line 697: "the reduced fit has the variance term τ₀² of (29), the square of the condition number of Proposition 4(i), no larger than the full fit's".** HOLDS. τ₀² = D_C g A⁻¹D_C g^⊤ is κ_g² of (i) when D_ker g = 0; the full fit's τ₀² + ω^⊤Qω is no smaller. "The footnote on a misspecification of fixed size" exists in §4.4.

**F37. Line 699: "which of the directions a reduction forgets are facts about the system, and how to compute what the record fixes about the response to an intervention (Opening)".** HOLDS. These are the Opening's two questions, word for word; the old item was not in the Opening.

**F38. Lines 736, 739: "J = ∂_θx_θ (Dφ ∂_θx_θ for a statistic φ of the states)"; "started at time s from the computed trajectory".** HOLDS. With the whole record for the statistic J is ∂_θx_θ; the old display gave only the other case.

**F39. Line 751: "With π = θ, U = 0, the twenty recorded states stacked into one vector and Euclidean norms, the two sides of (6) are 0.0499 and 0.0518".** HOLDS.
Reproduced (`check_exampleS.py`): θ̂ = (0.04975, 0.99669); ‖θ̂ − θ₀‖ = 0.0499; with the states at t = 0.1,…,2.0, σ_min(J) = 5.357 (= √28.7 by hand), ‖Δφ(θ₀)‖ = 0.2776, quotient 0.0518. The numbers do not depend on x(0). The neighbouring numbers also reproduce: growth rate 0.050, frequency lower by 0.33%, 0.100 against 0.105 at t = 2.

**F40. Line 773: "This is for a stationary record of the system with noise on x, below".** HOLDS. Without noise a stationary record is a fixed point.

**F41. Line 783: "With process noise σ on x, so D = σ²/2".** HOLDS.
⟦HAND⟧ (40) pushed through for (35): L₀ = −(z − ax²)∂_z, ν_x = δ at z = ax², F̄ = ẋ₀, Φ = −bx(z − ax²). On the manifold ∂_xΦ = 2abx², ∂_xxΦ = 6abx, Φ = 0. Drift: ẋ₀ + (1/γ)(ẋ₀·2abx² + D·6abx) = ẋ₀(1 + 2abx²/γ) + 3abσ²x/γ exactly when D = σ²/2. Second-order coefficient: D(1 + 4abx²/γ), so the noise amplitude is σ(1 + 4abx²/γ)^{1/2} = σ(1 + 2abx²/γ) to this order. That is (39).

**F42. Line 790: "an invariant law ν_x".** HOLDS. The right name; a quasi-stationary distribution is something else.

**F43. Line 800: "It passes three checks." removed.** HOLDS. The three are still listed.

**F44. Line 827: "the hand estimate I_γγ/T ≈ a²b²E[x⁴]/γ³".** HOLDS. ⟦HAND⟧ My own estimate gives the same: η = z − ax² obeys dη = −γη dt − a d(x²); ∂_γη has variance a²x²σ²/γ³ to leading order; by Girsanov I_γγ/T = b²E[x²(∂_γη)²]/σ² = a²b²E[x⁴]/γ³. The 0.3% fit is the paper's simulation, not rerun.

**F45. Lines 841, 847, 853: Example B.** HOLDS. The sentence on temperatures moved to where it is used. ⟦HAND⟧ E[z] = cE[m²] depends on c, so "the equilibrium mean of z" is outside A_ρ.

**F46. Lines 874, 882: "not which way the coupling runs"; "the two coefficients the Markov reduction drops"; one sentence removed.** HOLDS. Four coefficients less the two kept is two. The removed sentence repeated line 868. The added path was not read.

**Named in the brief, no hunk in this diff.** The definition of a reduced observable (§2.2, lines 272–277) and Example A's paragraph "Reduced observables" (line 802) are identical in the two files, apart from ℝ^d. Checked as they stand ⟦HAND⟧:
- fixed points: the full system (35) has ẋ = 0 at x(ε₀ − abx²) = 0 for every γ, so they do not read the leak at any order; (37) agrees (the factor 1 + 2abx²/γ is positive);
- speed: (37) changes it at order 1/γ;
- long-run distribution with noise: from (39) the log-density is (2/σ²)(ε₀x²/2 − abx⁴/4) − (4ab/(γσ²))(ε₀x⁴/4 − abx⁶/6) − abx²/γ + O(γ⁻²), so it reads the leak at order 1/γ, and "unchanged to leading order in 1/γ" (line 810) agrees;
- the relaxation rate γ depends on the fibre position at order one, so it is not a reduced observable, as §2.2 says.

## G. References and mentions after the moves

**G1. Every `\ref` and `\eqref` in a changed sentence; every mention of Lemma 1, "the first step", "the proof of Proposition", (9) and the constant rank theorem.** HOLDS, with one sentence to adjust (H1).
Labels were resolved from `core.aux`; `core.log` has no undefined or multiply defined reference; the PDF has 27 pages and no "??".
- Lemma 1 is cited five times, each with its part: (a) at lines 410 and 474, (b) at lines 593 (twice) and 599. No bare "Lemma 1" is left.
- The constant rank theorem is named once, in the proof of (a) (line 199). Lines 410 and 474 now reach it through (a).
- "the first step": lines 375 and 382 mean the first step of Proposition 1's own proof; line 408 says so in full. None points at the removed first step of Proposition 4's proof.
- "the proof of Proposition 4": line 632 (the factorisation) and line 673 (the supremum in (ii)); both are still in that proof. The Cauchy–Schwarz step that line 673 goes on to use is now in the proof of Lemma 1(b); the sentence names the inequality, not its place, so it stands.
- (9) is mentioned at lines 195, 219, 221, 590, 607, 644, 666, 668. Each says something (9) says, with the two remarks of E3 and H1.
- In changed sentences: §2.5 at lines 147 and 338 (claims and A_ρ are defined there); §4.3 at line 225 (I_1 = lim I_T/T is defined there); Definition 2 at lines 249, 560, 607, 609 (units; the split (π,t)); Definition 4 at line 392; "footnote to Proposition 3" at line 412 (Rothenberg's theorem is in that footnote); Proposition 1(ii), 1(i), 1(iii) at lines 417, 441, 481 (each is the part meant); (26) and (27) at line 511 (L is in (26); L_⊥ is in (27)); (24), (25) at line 531; Appendix A.2 at lines 566 and 682; (29) at line 697.

## H. What the changes leave inconsistent across the paper

**H1. Line 666 (unchanged): "The bound (9) is to first order, and Proposition 4 stops short in two places."** HOLDS-WITH-CHANGE.
The first of the two places ("(9) needs Θ_U(y) inside one neighbourhood of constant rank") is a limit of (9), which is now Lemma 1(c)'s and not Proposition 4's.
Replacement: "The bound (9) is to first order, and with Proposition 4 it stops short in two places."
Line 668, "(9) needs Θ_U(y) inside one neighbourhood of constant rank", needs the repair of B5 too: constant rank on a neighbourhood is not enough (B5's counterexample has it on all of Θ). Replacement: "(9) needs Θ_U(y) inside one cube of Lemma 1(a)."

**H2. The standing assumption on Θ.** Recorded under B1: Lemma 1(a) uses it in §1.4; it is stated at the head of §2.

**H3. Symbols introduced today that meet ones already in use.** HOLDS-WITH-CHANGE (notation).
- d: the dimension of a statistic (lines 70, 272, 285) and the row vector of Lemma 1(b) (line 175, used again at line 599). Both are new today.
- s: the line parameter (lines 437, 504, 507, 804; already at line 205) and the reduced score s of §4.2 (line 542, with C = E[ℓs^⊤]), one subsection after line 507.
- Line 546: D_x and D_z are noise levels beside the differentials D_C g, D_ker g and the D of (40); c is a coupling in the same bullet where c is the reduced coefficient ("the score in c of Λ(c)", line 542); a and b are also Example A's; δ points to Example C's δ, and §4.4 uses δ for the criterion's.
Replacement: write the row vector of Lemma 1(b) with a letter not otherwise used; write the pair's noise levels as σ_x² = 2D_x, σ_z² = 2γD_z in Example C's symbols, or its couplings with Greek letters as in (42).
Also noted, no change asked: "slice" is a chart slice in Lemma 1 and Propositions 2–3, the submodel k = k₀ at lines 650 and 697, and "the fibre's slice" at line 668; "the reach" (28) is a length of Θ_U(y) along the fibres, and "reaches" is now a defined verb for the leak (F22).

**H4. Line 682: "The rates for the approximate grade rest on an expansion of the score in ε that is assumed and not derived".** HOLDS-WITH-CHANGE.
Lines 529 and 692–693 say something narrower: the first case is "for the assumed expansion of the score", the second "as checked numerically". The plural "rates" puts both on the assumed expansion.
Replacement: "The rate for a coarse record rests on an expansion of the score in ε that is assumed and not derived, and its worked case on a conjectured generator (…); the rate for a continuous record is checked numerically and not derived."

**H5. Line 160: "is that of the claim π"; line 607: "the split (π,t) of Definition 2 the claim's".** HOLDS-WITH-CHANGE (one word).
The Opening separates the two: "The parameter is a coordinate on the model class. A claim is a functional g of it with a meaning fixed outside the class". π is introduced (line 78) as coordinates.
Replacement: "is that of the functional π" at line 160; "the fit's" at line 607.

## Counts

HOLDS 60. HOLDS-WITH-CHANGE 13 (A2, B1, B4, E2, E3, F21, F22, F26, F28, H1, H3, H4, H5). WRONG 1 (B5). UNPROVED 1 (F27). UNCLEAR 0. Not judged 1 (F31, citations).

One statement is false as printed: the neighbourhood bound (9) of Lemma 1(c) (B5). It is false in the earlier file too, where it sat in Proposition 4; today's move kept the hypothesis and added to the proof the clause that would repair it. Everything else at theorem level holds: Definition 2's κ = κ_π, Lemma 1(a) and (b), the first-order bounds (6)–(8), both local clauses of Proposition 2, the proof of Proposition 3 through (5), and both cases of Proposition 4 through Lemma 1(b). Nothing that was proved before today is now only asserted, with one edge: the old chain for (6) and (7) also covered σ_min(J_π) = 0, and the new one reads ∞·0 there (B4).

## Must change (ranked)

1. **Lemma 1(c), the neighbourhood bound (9), with Lemma 1(a)'s statement (B5, B1).** False as printed: Θ = V = (−π, π), binding function (cos θ, sin θ), g = θ, φ(y) = (−1, 0) meets every stated hypothesis, and for every U the diameter is 2π against a bound of 2U. The proof uses "a cube whose closure lies in the chart", which neither the statement nor the proof of (a) supplies; "a neighbourhood V of the kind (a) gives" points at a construction inside a proof; the conditions are asked "near θ" and used on all of V. Put the cube, its closure and "Θ open" into the statement of (a); restate (c) as in B5, with the constant in O(U) set by V (a case with the closure in the chart still has diameter 6.4 against a bound of 0.1 at U = 0.05). Line 590 (E3) and line 668 (H1) inherit the repair.
2. **Definition 2, "J^⊤ is the adjoint of J in them" (A2).** Read literally it makes J^⊤J a non-symmetric matrix and breaks `κ_g² = Dg (J^⊤J)⁻¹Dg^⊤` and the blocks of (26) unless Θ's inner product is Euclidean in the coordinates in use (0.166 against 1.27 in the numeric case). Replace by: J^⊤J is the matrix of v ↦ ‖Jv‖² in the coordinates in use.
3. **Proposition 4, "the reduced observables in use" and "With these values (9) bounds …" (E2, E3).** The word "reduced" shuts out the whole of a continuous record, which the next paragraph and the Conclusion put through the same formula and which §4.2 says meets (10) only in a weaker sense. The pointer drops "the supremum on V", which the old statement had.
4. **§4.2, the linear pair (F28).** "The one kernel coordinate log γ" does not hold for the pair as written (six symbols; kernel of dimension 4, or exact fibre of dimension 2, by Example C's own count). Say which parameters are known, and that a > bc. The match with Example C is correct.
5. **§4.1, "The leak reaches v …" (F22).** Define it for a claim too, and bring line 500 into line with lines 564 and 696 (a leak that reaches a claim and only shifts the reduced coefficients along it leaves the condition number infinite at this order).
6. **§4.2 and Limits, "The first-order account holds … once ε√T is large" (F27).** Sufficiency is asserted and not shown. Write "needs".
7. **Lemma 1(c), the chain for (6)–(8) (B4).** Say that the bounds are empty when κ or κ_g is infinite.
8. **Limits, lines 666 and 682 (H1, H4).** The first "place" is now Lemma 1(c)'s; "rates" puts the continuous record's rate on the assumed expansion, against lines 529 and 693.
9. **Wording and symbols (F21, F26, H3, H5).** "as a backward error" needs Δφ(θ) = 0; "the kernel blocks" are ε²L and εL_f; d, s, D_x, D_z, c, a, b, δ each now carry two meanings; π is called a claim.

## Could not check

- **Sources.** No cited work was opened. This covers the footnotes added, moved or reworded today (Forchini and Hillier pp. 2 and 9; Pötscher Cor. 2.2, Remarks A.2 and C.1(b); Andrews and Cheng; Nolen et al.) and the statement of the constant rank theorem (Lee, Thm 4.12), which I used from memory.
- **Numbers that rest on scripts under `notes/`,** none of which was read or run: the display at line 546 (L_⊥ nonsingular; Ĩ_ker of order ε⁴) and what follows it (L growing as 1/τ_s; 69%); the "two-parameter case" of line 668 (I ran a case of my own, F34); the path added at line 882; Example A's table and the 0.3% of line 827. For line 546 I have only the hand argument of F28, which is for the continuous-time spectrum and not for the sampled record.
- **Which parameters the linear-pair check holds fixed** (F28). The replacement there is conditional on it.
- **(39) against the full system.** I derived (39) from (40) with D = σ²/2 (F41). (40) is the paper's conjecture; I did not test it.
- **The build.** Not run, as instructed. The PDF of 11:22:15 was read as text; the passages spot-read (Lemma 1, line 590, line 511) match the `.tex`. `core.tex` had the same md5 at the end of this check as at the start.
- **My sampled suprema** approach the closed forms from below (for example 177.2 against 179.5 in E5); they confirm the closed forms as upper values only in the low-dimensional cases (A3, B3, E4), where they agree to 3–7 digits.

## Applied 2026-12-08 (by the session that ordered the check; reviewed: false)

The check's scripts are copied to `notes/centre_check_2026-12-08/`; `check_forwardrho.py` was rerun and gives the
numbers quoted in B5. Build after: 27 pp., no undefined reference. Not checked by a second reader after the changes.

- **B5 with B1, the one statement false as printed.** The neighbourhood bound (forwardrho) lacked a hypothesis, in
  this file and before today in Proposition 4. Lemma 1(a) now states its neighbourhoods in full: Θ an open set of a
  Euclidean space; V an open cube, with closure in the chart, in coordinates in which f is a linear projection.
  Lemma 1(c) now reads: "Let the binding function be smooth and V a neighbourhood of θ of the kind in (a) for it, on
  which Dg vanishes on ker J. If Θ_U(y) ⊆ V then, to first order in U as U → 0 with V fixed, (forwardrho), with κ_g
  its supremum on V; how small U must be depends on V." The proof says where the closure is used. ⟦HAND⟧ Why the
  repaired form holds: the image of the closed cube is compact in the target chart, so nearby values are nearby in
  chart coordinates with one constant; the chart-straight path between two values stays in the image (a cube is
  convex) and its length is the chord times 1 + O(chord). The same repair was put into the text without the centre
  (Proposition 4's statement and proof there), so that dropping the centre does not bring the old wording back.
- **A2.** "J^⊤ is the adjoint of J in them" (added today from the whole read's 1.4-4) replaced by "in the
  coordinates in use on Θ, J^⊤J is the matrix of the form v ↦ ‖Jv‖²".
- **E2.** "the reduced observables in use" (the whole read's 4.3-2, applied today) reverted to "the observables in
  use". **E3.** The pointer in Proposition 4 reads "With the supremum of these values over V, (forwardrho) bounds
  the diameter of g over Θ_U(y), under its hypotheses."
- **F28.** The linear pair is now named through Example C's process, "(ou) with δ = γ, with μ′ and σ_z² proportional
  to γ, record x and ε = 1/γ, taken with one kernel coordinate, log γ". No new letters; nothing said about which
  other parameters the check holds known, since the scripts were not read to that depth (`whittle.py` differentiates
  the rate a − bc, log γ and bc, with the slow noise level known).
- **F22.** "It reaches a claim g where D_ker g n = 0 for every direction n it does not reach" added; the lead of §4
  gained "and does more than shift the reduced coefficients along it".
- **F27.** "The bound is small, and the first-order account can hold, only once ε√T (εT) is large"; Limits: "needs
  the regime".
- **B4.** "for κ_g infinite the bounds are empty" added to the proof of (c).
- **H1, H4.** Limits: "and with Proposition 4 it stops short in two places"; the sentence on rates split by record.
- **F21.** "as a backward error" (the whole read's 4.1-3, applied today) removed. **F26.** "With ε²L and εL_f the
  kernel blocks". **H5.** "the functional π"; "the fit's".
- **H3.** The row vector d of Lemma 1(b) is gone: (b) is stated with Dg, and the proofs of Proposition 4 say what
  stands for Dg. The line parameter is t again (the whole read's X-S4 reverted: s is the reduced score of §4.2).
  The pair's letters went with F28. Left: "slice" in three senses.

