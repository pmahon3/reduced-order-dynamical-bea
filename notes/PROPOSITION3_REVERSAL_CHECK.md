reviewed: false

**Verdict: CONFIRMED (false as worded).**

The "if" direction of Proposition 3 (`prop:rank`) fails with K = 1, no constraint, ρ = g = id. It fails under both readings of "nonsingular there": at the point, and on a neighbourhood.

Three readings save it. None is in the statement as worded.
1. **Pointwise local identification** (no nearby point equivalent *to θ*) in place of `def:local`, which is printed *pairwise*.
2. **Each Λ_k injective**, inherited from `prop:target` or from the Lean receipt. Prop 3 does not state it.
   - Evidence that §4 presupposes it: the sentence after eq:jointfibre, "the identified algebra is the functionals constant on 𝓕", holds only if each Λ_k is injective.
   - Why it is still not a hypothesis of Prop 3. The proof sets the information condition against injectivity: "Injectivity of Λ_k does not give this (c ↦ … c³)". So the authors meant the information condition to do the work, not injectivity.
3. **A standing C¹ assumption** on c ↦ Λ_k(c). None appears in the paper.

Line numbers below refer to `core.tex` as first read. The file was modified on disk at 21:04 during this check, and §4 has shifted by about +10 lines. The text of Prop 3 (now l.466–467) and l.488 is unchanged.

Caveat. Under "nonsingular on a neighbourhood" the caller's 1-D example is **not** an instance, because f' = 0 exactly at c = 1/(2πn). The verdict under that reading rests on a second example, the 2-D curve γ below. It is new in this check and has not been checked independently.

Hostile verifier, 2026-11-30. Paper read: `paper/core.tex` (28 Nov 2026 version), §2.1, §3 through `prop:target`, §4.

---

## 1. Is the counterexample an instance? Readings

**Text of the hypotheses** (`core.tex` l.457): "let θ ∈ Θ_adm be a point near which … R and [R;Dg] have constant rank, and let each reduced information matrix I_{C,k} be nonsingular there." The conclusion is "g is locally identified by reduced observables across the conditions … iff (eq:rank) on a neighbourhood of θ". `def:local` (l.291) reads: g is identified on A ∩ U if g(θ) = g(θ') *whenever θ, θ' ∈ A ∩ U* are observationally equivalent with respect to every statistic of the family. This is **pairwise**.

**Example 1 (the caller's).** Θ = C = ℝ, ρ = g = id, no h (or h ≡ 0, which adds a zero row and changes no rank or row span). Λ(c) = N(f(c), 1) with f(c) = c + c² sin(1/c), f(0) = 0. Then R = [1] and [R;Dg] = [1;1] have rank 1 everywhere, and Dg = 1 ∈ rowspan R everywhere. f'(0) = 1 (difference quotient (f(h) − f(0))/h = 1 + h sin(1/h) → 1), so I_C(0) = f'(0)² = 1.

**Example 2 (new; for the neighbourhood reading).** The same setup with a 2-D record, y ~ N(γ(c), I₂), where γ(t) = (t + 2t² sin(1/t), 2t² cos(1/t)) and γ(0) = 0.
- γ'(0) = (1, 0), since |γ(t) − (t,0)| = 2t².
- For t ≠ 0, γ'(t) = (1 + 4t sin(1/t) − 2cos(1/t), 4t cos(1/t) + 2 sin(1/t)).
- ⟦HAND⟧ I_C(t) = |γ'(t)|² = 5 + 16t² + 8t sin(1/t) − 4cos(1/t). Its minimum over the phase is 5 + 16t² − 4√(1+4t²) = (2√(1+4t²) − 1)² ≥ 1. So **I_C ≥ 1 at every t**, including t = 0. Two checks were run.
- The closed form was compared with |γ'|², using the hand formula for γ', at 4000 points: the largest deviation is 4e-50.
- The hand formula for γ' was compared componentwise with mpmath's numerical derivative of γ at 5 points: the largest deviation is 1e-47. See the addendum.
- Example 2 is not locally injective near 0 (§2 below). So with "nonsingular there" read as "on a neighbourhood", the "if" direction still fails under the printed pairwise definition.

| Reading | Example 1 an instance? | Example 2 an instance? | Rescues Prop 3? |
|---|---|---|---|
| "there" = at θ (literal: "there" refers to "a point") | yes | yes | no |
| "there" = on a neighbourhood of θ | **no**: I_C(1/(2πn)) = 0 exactly, n → ∞ | yes (I_C ≥ 1) | no |
| "reduced observables" at ε = 0 = every statistic (as stated in `prop:target`); equivalence = equal law of φ(Y) | yes: Λ(c) = Λ(c') exactly, so every statistic agrees | yes | no |
| I_C computed as E[score²] | yes: score (y − f(c)) f'(c) exists at every c, E = f'(c)² | yes: score (y − γ(c))·γ'(c), E = \|γ'\|² | no |
| I_C via differentiability in quadratic mean (c ↦ √p_c differentiable in L²) | yes: μ ↦ √N(μ,1) is smooth into L², composed with differentiable f | yes, at every t | no |
| Smoothness implied by "binding function … with Jacobian J" (§2.1) | this needs only differentiability of φ∘Ψ; f and γ are differentiable everywhere | same | no |
| Smoothness implied by the "constant rank theorem" | it is applied to (ρ_k, h), which here is id, C^∞; nothing is required of Λ | same | no |
| A standing C¹ assumption on c ↦ Λ_k(c) (√p_c C¹ in L², or a continuous I_C) | excluded: f' is discontinuous at 0 | excluded: I_C(t) oscillates in [1+…, 9+…] as t → 0 and is discontinuous at 0 | **yes**, see §5(b). But no such assumption appears in the paper: grep for smooth / C^1 / continuously differentiable finds only the ODE setting of §2.2 (l.71, l.92) |
| Λ_k injective, inherited from `prop:target` or from the Lean receipt | excluded | excluded | **yes**, see §5(a). Prop 3 does not state it; §4 has no standing injectivity assumption |
| **Pointwise** local identification: ∃U such that θ' ∈ U ∩ A equivalent to θ ⇒ g(θ') = g(θ) | not a counterexample: f(c) = c(1 + c sin(1/c)) = 0 forces c = 0 for \|c\| < 1 | not a counterexample: \|γ(t)\| ≥ \|t\| − 2t² > 0 | **yes**, given DQM at the point (⟦HAND⟧ below). But `def:local` is printed pairwise |

The pointwise reading, ⟦HAND, unverified⟧. Suppose Λ_k is differentiable in quadratic mean at c⁰ = ρ_k(θ) and I_{C,k}(c⁰) is nonsingular. Take c_n → c⁰ with c_n ≠ c⁰ and Λ_k(c_n) = Λ_k(c⁰). Then 0 = √p_{c_n} − √p_{c⁰} = D(c_n − c⁰) + o(|c_n − c⁰|). With u_n = (c_n − c⁰)/|c_n − c⁰| → u (along a subsequence), Du = 0, so uᵀIu = 4‖Du‖² = 0, a contradiction. So Λ_k is pointwise locally injective at c⁰. Then θ' near θ jointly equivalent to θ gives ρ_k(θ') = ρ_k(θ) for all k (by continuity of ρ_k) and h(θ') = 0. So θ' lies in the joint level set through θ, which meets a constant-rank chart in one connected slice, and g(θ') = g(θ).

So Prop 3, with its pointwise information hypothesis and a proof that treats only the fibre through θ, is correct for the pointwise notion. That notion is (recalled, **unread-primary**) Rothenberg's definition of local identifiability. The falsity comes from pairing a pointwise information hypothesis with the pairwise `def:local`.

Side observation, ⟦HAND⟧. Given constant rank of both R and [R;Dg] near θ, the row-span condition at θ alone implies it on a neighbourhood: rank[R;Dg](θ) = rank R(θ), and both ranks are locally constant. So "on a neighbourhood" in eq:rank is redundant there. The counterexample in `prop:target` (ρ = θ₁, g = θ₂²) is already excluded by constant rank of [Dρ;Dg].

## 2. Numerical verification of f (and γ)

The script and its full output are appended below (mpmath, 50 digits, under a 120 s alarm). Observations:

- **f'(c) = 1 − cos(1/c) + 2c sin(1/c)** agrees with mpmath's numerical derivative to 15 digits at c = 0.0371, −0.00213 and 0.000517. The difference quotient at 0 with h = ±1e-20 is 1.0.
- **f' < 0 arbitrarily near 0.** At c_n = 1/(2πn − 1/(πn)), f'(c_n) = −0.0547, −5.07e-4, −5.07e-6, …, −5.07e-18 for n = 1, 10, 100, …, 10⁸. By hand, f'(c_n) ≈ −2/(2πn)² < 0.
- **Pairs f(c) = f(c'), c ≠ c'**, with |f(c) − f(c')| below 1e-50 in every case:

| δ | c | c' | c' − c |
|---|---|---|---|
| 0.1 | 0.0788190843883 | 0.0806231582881 | 1.80e-3 |
| 0.01 | 0.00795700915090 | 0.00795875537687 | 1.75e-6 |
| 0.001 | 7.9577397765e-4 | 7.9577572332e-4 | 1.75e-9 |

  Further pairs were found at c ≈ 8e-5, 8e-6 and 8e-7.
- **Rigorous form**, ⟦HAND⟧. A continuous injective function on an interval is strictly monotone, so its derivative, where it exists, has one weak sign. On any (−δ, δ), f'(0) = 1 > 0 while f'(c_n) < 0. So f is not injective on any neighbourhood of 0. Hence Λ(c) = Λ(c') for some c ≠ c' in every neighbourhood: g = id is not locally identified at 0 under `def:local`.
- **I_C has zeros near 0.** f'(1/(2πn)) = 1 − 1 + 0 = 0 exactly. The numerical zeros found, 0.0795774715459 = 1/(4π), …, agree. So example 1 needs the "at θ" reading.
- **Example 2 self-intersections.** γ(t) = γ(t') with t ≠ t' in (0, δ):

| δ | t | t' | residual | crossing det γ'(t)×γ'(t') |
|---|---|---|---|---|
| 0.1 | 0.0682792892 | 0.0931871813 | 2e-52 | −6.36 |
| 0.01 | 0.00783883597 | 0.00807899320 | 9e-54 | −6.21 |
| 0.001 | 7.94575543e-4 | 7.96976223e-4 | 2e-54 | −6.21 |

  Further pairs were found at m = 2000, 20000 and 200000 (t ≈ 8e-5, 8e-6, 8e-7), each with det −6.2098.
- **All scales**, ⟦HAND⟧. Put t = 1/(2πm + ψ) and t₀ = 1/(2πm). Then (γ(t) − (t₀,0))/t₀² → T(ψ) = (−ψ + 2 sin ψ, 2 cos ψ) in C¹ on |ψ| ≤ 3, because dγ/dψ = −t²γ'(t) and t²/t₀² → 1. The limit T is a prolate trochoid. Since T(a) = T(−a) exactly when sin a = a/2 (a = 1.89549), it has a self-crossing at ψ = ±a. The crossing determinant there is 2(−1 + 2cos a)(2 sin a) = −6.2098 ≠ 0, so the crossing is transversal. Transversal crossings persist under C¹-small perturbation. So for every large m there are t ≠ t' near 1/(2πm ± a) with γ(t) = γ(t'). The numerical determinants converge to the limit value, as this argument predicts.

## 3. The Lean statement

`IdentifiedAlgebra.identifiedOn_iff_factorsOn` (IdentifiedAlgebra.lean l.80) has these hypotheses:

```
[Nonempty G] (A : Set Θ) (ρ : ∀ k, Θ → Cf k) (Λ : ∀ k, Cf k → Pf k)
(hΛ : ∀ k, Function.Injective (Λ k)) (g : Θ → G) :
IdentifiedOn A ρ Λ g ↔ FactorsOn A ρ g
```

- **It assumes every Λ_k injective (globally).** `hΛ` is used only in the ← direction (factoring ⇒ identified), at `exact hΛ k (h k)`. That is exactly the step the paper's proof of Prop 3 lacks: from joint equivalence to the same joint fibre.
- The file header (l.17–19) says the local constant-rank forms are not formalised.
- The paper's table (`core.tex` l.795) cites this theorem as "the global statement behind" Prop 3. Prop 3 does not carry the injectivity hypothesis, so the citing sentence and the Lean statement differ. The statement audit should catch this.

## 4. Proposition 2's local part

`prop:target` assumes Λ injective globally. For the "if" direction: θ, θ' near the point and equivalent give Λ(ρθ) = Λ(ρθ'), so ρθ = ρθ'. They then lie in one level set of ρ, and g is constant on it within a constant-rank chart. **The gap of Prop 3 does not arise.**

Remaining issue, expository and not a falsity. The proof treats only "the fibre through θ" and "a piece of it". Pairwise local identification needs g constant on *every* level set meeting U. That follows from taking U to be a constant-rank chart, where each level set meets U in one connected slice, and using the condition on the neighbourhood. The proof should say so. Prop 3's proof has the same elliptic step.

## 5. Minimal repair

- **(a) Each Λ_k injective on a neighbourhood of ρ_k(θ).** Sufficient, ⟦HAND, unverified⟧. Choose U to be a constant-rank chart for (ρ_1, …, ρ_K, h), inside ∩_k ρ_k⁻¹(V_k), with V_k the injectivity neighbourhoods. Jointly equivalent θ₁, θ₂ ∈ U ∩ Θ_adm then have ρ_k θ₁ = ρ_k θ₂ for all k, so they lie in one connected slice, and g(θ₁) = g(θ₂).
  - With (a), the information hypothesis is **idle** for the identification statement. It is also not necessary: the paper's own c³ example is injective with singular I.
  - The information hypothesis is then used only for the null-space claim about eq:jointmetric.
  - (a) is the smallest change, matches the Lean receipt's hΛ, and covers c³.
- **(b) C¹ regularity of c ↦ √p_c (into L²) for each Λ_k, plus I_{C,k}(ρ_k θ) nonsingular.** This implies (a), ⟦HAND, unverified⟧. Write D(c) for the derivative of c ↦ √p_c, so that I = 4DᵀD and ‖D(c⁰)v‖ ≥ m|v| with m > 0. By C¹ continuity, ‖D(c) − D(c⁰)‖ < m/2 near c⁰. The integral mean value form then gives ‖√p_c − √p_{c'}‖ ≥ (m/2)|c − c'|. Both examples violate this C¹ condition, and example 2 shows it is not decorative.
- **(c) Change `def:local` to pointwise local identification.** The statement as written then holds, given DQM at the point (§1).
  - The cost: `def:local` is also used in Prop 1 ("not identified … locally") and Prop 2. Prop 1's non-identification is unaffected, since fibre points are equivalent to θ itself.
  - The pointwise notion is weaker than what eq:rank "on a neighbourhood" suggests.

**Closest to the standard results: (b).** Rothenberg 1971, Theorem 1, as recalled (**unread-primary**):
- Assumptions: the density is continuously differentiable in the parameter, the support does not depend on it, and I is finite and continuous.
- Statement: at a regular point (I of constant rank near θ⁰), θ⁰ is locally identified iff I(θ⁰) is nonsingular.
- Notion of identification: pointwise, that is, no other θ near θ⁰ is equivalent to it.

Applied to each reduced model at ρ_k(θ), the "if" half gives pointwise local injectivity of Λ_k. Under the continuity assumption it extends to a neighbourhood by the argument in (b).

Recommendation: state (a) as the hypothesis, and remark that Rothenberg-type regularity together with nonsingular I_{C,k} at the point is a sufficient condition for it.

Which of Rothenberg's assumptions the examples violate is also recalled, not read: the continuity of I_C, which fails at 0 in both. The paper's own `\CHECK` on Rothenberg (l.480) stays open.

## Secondary observations (not part of the verdict)

- The proof's "Joint equivalence" paragraph (l.465–478) establishes that the null space of the data metric equals ∩ ker Dρ_k. That is a statement about eq:jointmetric. It does not connect observational equivalence to the joint fibre. Its closing line ("Injectivity of Λ_k does not give this") is true of the null-space claim. But for the identification claim the logic runs the other way: (local) injectivity is what is needed, and the information condition is neither necessary (c³) nor, without C¹, sufficient (examples 1 and 2).
- "Only if" needs no hypothesis on Λ_k: fibre points are jointly equivalent because Ψ_k = Λ_k ∘ ρ_k. ⟦HAND, unverified⟧
  - The worry: the constraint confines identification to Θ_adm, while eq:rank is required on a neighbourhood in Θ.
  - The argument. On Θ_adm ∩ U, g is constant on slices, so Dg annihilates ker R there and rank[R;Dg] = rank R. Constant rank of both matrices then carries Dg ∈ rowspan R to the whole neighbourhood.
  - A test case: ρ constant, h = θ₂, g = θ₁θ₂ at 0. Here g is identified on Θ_adm, but Dg leaves the row span off Θ_adm. The hypotheses exclude this case, because [R;Dg] has rank 1 on θ₁ = θ₂ = 0 and rank 2 where θ₁ ≠ 0 (or θ₂ ≠ 0).

---

## Appendix: script (`/tmp/prop3_check/check.py`, not kept elsewhere) and raw output

```python
import mpmath as mp
mp.mp.dps = 50

# ---- 1-D example: f(c) = c + c^2 sin(1/c), f(0)=0
def f(c):  return c + c**2*mp.sin(1/c) if c != 0 else mp.mpf(0)
def fp(c): return 1 - mp.cos(1/c) + 2*c*mp.sin(1/c)

print("== check 2a: closed form of f' against numerical derivative")
for c in [mp.mpf('0.0371'), mp.mpf('-0.00213'), mp.mpf('0.000517')]:
    print(f"c={mp.nstr(c,6)}  formula={mp.nstr(fp(c),15)}  numeric={mp.nstr(mp.diff(f,c),15)}")
h = mp.mpf('1e-20')
print("difference quotient at 0, h=1e-20:", mp.nstr((f(h)-f(0))/h, 15), " h=-1e-20:", mp.nstr((f(-h)-f(0))/(-h), 15))

print("== check 2b: c_n = 1/(2 pi n - 1/(pi n)) -> 0 with f'(c_n) < 0")
for n in [1, 10, 100, 1000, 10**5, 10**8]:
    c = 1/(2*mp.pi*n - 1/(mp.pi*n))
    print(f"n={n:>9}  c_n={mp.nstr(c,8)}  f'(c_n)={mp.nstr(fp(c),8)}")

print("== check 2c: pairs c != c' in (0, delta) with f(c) = f(c')")
def pair(n):
    u0 = 2*mp.pi*n
    # f' as a function of c has two zeros near c = 1/u0, bracketing the negative dip
    cneg = 1/(u0 - 1/(mp.pi*n))           # f' < 0 here
    # zeros of f': search left and right of cneg
    def zero_between(a, b): return mp.findroot(fp, (a, b), solver='anderson')
    lo = cneg*(1 - mp.mpf(3)/(n*n*40)); hi = cneg*(1 + mp.mpf(3)/(n*n*40))
    while fp(lo) <= 0: lo = cneg - 2*(cneg-lo)
    while fp(hi) <= 0: hi = cneg + 2*(hi-cneg)
    z1 = zero_between(lo, cneg); z2 = zero_between(cneg, hi)   # z1 local max, z2 local min of f
    assert z1 < z2 and f(z1) > f(z2)
    v = (f(z1)+f(z2))/2
    a = z1 - (z2-z1)
    while f(a) >= v: a = z1 - 2*(z1-a)
    c1 = mp.findroot(lambda c: f(c)-v, (a, z1), solver='anderson')
    c2 = mp.findroot(lambda c: f(c)-v, (z1, z2), solver='anderson')
    return c1, c2, z1, z2
for delta, n in [(mp.mpf('0.1'), 2), (mp.mpf('0.01'), 20), (mp.mpf('0.001'), 200)]:
    c1, c2, z1, z2 = pair(n)
    print(f"delta={mp.nstr(delta,3)}: c={mp.nstr(c1,20)}  c'={mp.nstr(c2,20)}  in (0,delta): {0<c1<delta and 0<c2<delta}"
          f"  c'-c={mp.nstr(c2-c1,6)}  |f(c)-f(c')|={mp.nstr(abs(f(c1)-f(c2)),3)}")

print("== zeros of I_C(c)=f'(c)^2 arbitrarily near 0 (so 'nonsingular on a neighbourhood' excludes the 1-D example)")
for n in [2, 20, 200]:
    c1, c2, z1, z2 = pair(n)
    print(f"n={n}: f' vanishes at {mp.nstr(z1,12)} and {mp.nstr(z2,12)}; f'(z)= {mp.nstr(fp(z1),3)}, {mp.nstr(fp(z2),3)}")

# ---- 2-D strengthening: gamma(t) = (t + 2 t^2 sin(1/t), 2 t^2 cos(1/t)), Lambda(c)=N(gamma(c), I_2)
def gam(t): return (t + 2*t**2*mp.sin(1/t), 2*t**2*mp.cos(1/t)) if t != 0 else (mp.mpf(0), mp.mpf(0))
def gamp(t):
    u = 1/t
    return (1 + 4*t*mp.sin(u) - 2*mp.cos(u), 4*t*mp.cos(u) + 2*mp.sin(u))
print("== 2-D example: min |gamma'(t)|^2 = I_C(t) on a grid in [-0.1,0.1] (hand bound: >= (1-4|t|)^2 >= 0.36)")
mn = mp.inf
N = 200000
for i in range(1, N+1):
    for s in (1, -1):
        t = s*mp.mpf('0.1')*i/N
        gx, gy = gamp(t); val = gx*gx+gy*gy
        if val < mn: mn, tmin = val, t
print("grid min I_C =", mp.nstr(mn, 8), "at t =", mp.nstr(tmin, 8))
for t in [mp.mpf('1e-6'), mp.mpf('1e-12')]:
    gx, gy = gam(t)
    print(f"difference quotient at 0, t={mp.nstr(t,2)}: ({mp.nstr(gx/t,15)}, {mp.nstr(gy/t,15)})")
a = mp.findroot(lambda a: mp.sin(a) - a/2, 1.9)
print("trochoid half-loop angle a (sin a = a/2):", mp.nstr(a, 12))
print("== self-intersections gamma(t)=gamma(t'), t != t', in (0, delta)")
for delta, m in [(mp.mpf('0.1'), 2), (mp.mpf('0.01'), 20), (mp.mpf('0.001'), 200)]:
    u0 = 2*mp.pi*m
    F = lambda t1, t2: [gam(t1)[0]-gam(t2)[0], gam(t1)[1]-gam(t2)[1]]
    t1, t2 = mp.findroot(F, (1/(u0+a), 1/(u0-a)))
    g1, g2 = gam(t1), gam(t2)
    p1, p2 = gamp(t1), gamp(t2)
    cross = p1[0]*p2[1]-p1[1]*p2[0]
    print(f"delta={mp.nstr(delta,3)}: t={mp.nstr(t1,20)} t'={mp.nstr(t2,20)} in (0,delta): {0<t1<delta and 0<t2<delta}"
          f"  t'-t={mp.nstr(t2-t1,6)}  |gamma(t)-gamma(t')|={mp.nstr(mp.sqrt((g1[0]-g2[0])**2+(g1[1]-g2[1])**2),3)}"
          f"  crossing det={mp.nstr(cross,6)}")

print("== closed form I_C(t) = 5 + 16t^2 + 8t sin(1/t) - 4cos(1/t) against |gamma'(t)|^2; and lower bound (2 sqrt(1+4t^2)-1)^2")
worst = 0
for i in range(1, 2001):
    for s in (1, -1):
        t = s*mp.mpf('0.1')*i/2000 * mp.mpf('0.987654321')
        gx, gy = gamp(t)
        ic = 5 + 16*t**2 + 8*t*mp.sin(1/t) - 4*mp.cos(1/t)
        worst = max(worst, abs(gx*gx+gy*gy - ic))
        assert ic >= (2*mp.sqrt(1+4*t**2)-1)**2 - mp.mpf('1e-40') and ic >= 1 - mp.mpf('1e-40')
print("max |closed form - |gamma'|^2| over 4000 points:", mp.nstr(worst, 3))

print("== more scales")
for n in [2000, 20000, 200000]:
    c1, c2, z1, z2 = pair(n)
    print(f"1-D n={n}: c={mp.nstr(c1,15)} c'={mp.nstr(c2,15)} c'-c={mp.nstr(c2-c1,4)} |f(c)-f(c')|={mp.nstr(abs(f(c1)-f(c2)),3)}")
for m in [2000, 20000, 200000]:
    u0 = 2*mp.pi*m
    F = lambda t1, t2: [gam(t1)[0]-gam(t2)[0], gam(t1)[1]-gam(t2)[1]]
    t1, t2 = mp.findroot(F, (1/(u0+a), 1/(u0-a)))
    g1, g2 = gam(t1), gam(t2); p1, p2 = gamp(t1), gamp(t2)
    print(f"2-D m={m}: t={mp.nstr(t1,15)} t'={mp.nstr(t2,15)} t'-t={mp.nstr(t2-t1,4)} |gamma(t)-gamma(t')|={mp.nstr(mp.sqrt((g1[0]-g2[0])**2+(g1[1]-g2[1])**2),3)} det={mp.nstr(p1[0]*p2[1]-p1[1]*p2[0],5)}")
pq = 2*(-1+2*mp.cos(a))*(2*mp.sin(a))
print("limit trochoid crossing det 2pq =", mp.nstr(pq, 6))
print("pointwise check: min |gamma(t)|/|t| and min |f(c)|/|c| on 0<|t|<=0.1 grid")
print(min(mp.sqrt(gam(s*mp.mpf(i)/10000)[0]**2+gam(s*mp.mpf(i)/10000)[1]**2)/(mp.mpf(i)/10000) for i in range(1,1001) for s in (1,-1)),
      min(abs(f(s*mp.mpf(i)/10000))/(mp.mpf(i)/10000) for i in range(1,1001) for s in (1,-1)))
```

Run: `perl -e 'alarm shift; exec @ARGV' 120 python3 check.py` (mpmath 1.3.0, 2026-11-30)

```
== check 2a: closed form of f' against numerical derivative
c=0.0371  formula=1.31990587582024  numeric=1.31990587582024
c=-0.00213  formula=1.17930043458616  numeric=1.17930043458616
c=0.000517  formula=0.446356741400944  numeric=0.446356741400944
difference quotient at 0, h=1e-20: 1.0  h=-1e-20: 1.0
== check 2b: c_n = 1/(2 pi n - 1/(pi n)) -> 0 with f'(c_n) < 0
n=        1  c_n=0.16764809  f'(c_n)=-0.054700613
n=       10  c_n=0.015923561  f'(c_n)=-0.00050699107
n=      100  c_n=0.0015915575  f'(c_n)=-5.0660977e-6
n=     1000  c_n=0.00015915495  f'(c_n)=-5.0660596e-8
n=   100000  c_n=1.5915494e-6  f'(c_n)=-5.0660592e-12
n=100000000  c_n=1.5915494e-9  f'(c_n)=-5.0660592e-18
== check 2c: pairs c != c' in (0, delta) with f(c) = f(c')
delta=0.1: c=0.078819084388318094344  c'=0.08062315828808153199  in (0,delta): True  c'-c=0.00180407  |f(c)-f(c')|=0.0
delta=0.01: c=0.0079570091508953792187  c'=0.0079587553768704135164  in (0,delta): True  c'-c=1.74623e-6  |f(c)-f(c')|=0.0
delta=0.001: c=0.00079577397765243384586  c'=0.00079577572332354439762  in (0,delta): True  c'-c=1.74567e-9  |f(c)-f(c')|=0.0
== zeros of I_C(c)=f'(c)^2 arbitrarily near 0 (so 'nonsingular on a neighbourhood' excludes the 1-D example)
n=2: f' vanishes at 0.0795774715459 and 0.0816826566245; f'(z)= 6.43e-52, 1.5e-51
n=20: f' vanishes at 0.00795774715459 and 0.00795976372689; f'(z)= -3.72e-53, -4.14e-52
n=200: f' vanishes at 0.000795774715459 and 0.000795776731189; f'(z)= -1.13e-51, -7.17e-52
== 2-D example: min |gamma'(t)|^2 = I_C(t) on a grid in [-0.1,0.1] (hand bound: >= (1-4|t|)^2 >= 0.36)
grid min I_C = 1.0000012 at t = 0.0003475
difference quotient at 0, t=1.0e-6: (0.999999300012996, 1.87350425506629e-6)
difference quotient at 0, t=1.0e-12: (0.999999999998778, 1.58289260370578e-12)
trochoid half-loop angle a (sin a = a/2): 1.89549426703
== self-intersections gamma(t)=gamma(t'), t != t', in (0, delta)
delta=0.1: t=0.068279289187992340483 t'=0.093187181283032014681 in (0,delta): True  t'-t=0.0249079  |gamma(t)-gamma(t')|=1.82e-52  crossing det=-6.36354
delta=0.01: t=0.0078388359715571613801 t'=0.0080789931956855118991 in (0,delta): True  t'-t=0.000240157  |gamma(t)-gamma(t')|=9.46e-54  crossing det=-6.21138
delta=0.001: t=0.00079457554269803352483 t'=0.00079697622323889031544 in (0,delta): True  t'-t=2.40068e-6  |gamma(t)-gamma(t')|=1.86e-54  crossing det=-6.20983
== closed form I_C(t) = 5 + 16t^2 + 8t sin(1/t) - 4cos(1/t) against |gamma'(t)|^2; and lower bound (2 sqrt(1+4t^2)-1)^2
max |closed form - |gamma'|^2| over 4000 points: 4.28e-50
== more scales
1-D n=2000: c=7.95774708081426e-5 c'=7.95774725538082e-5 c'-c=1.746e-12 |f(c)-f(c')|=0.0
1-D n=20000: c=7.95774715385696e-6 c'=7.95774715560263e-6 c'-c=1.746e-15 |f(c)-f(c')|=2.04e-56
1-D n=200000: c=7.95774715458739e-7 c'=7.95774715460485e-7 c'-c=1.746e-18 |f(c)-f(c')|=2.55e-57
2-D m=2000: t=7.95654693553369e-5 t'=7.9589476071578e-5 t'-t=2.401e-8 |gamma(t)-gamma(t')|=1.69e-55 det=-6.2098
2-D m=20000: t=7.95762712218553e-6 t'=7.95786718933902e-6 t'-t=2.401e-10 |gamma(t)-gamma(t')|=5.02e-57 det=-6.2098
2-D m=200000: t=7.95773515124877e-7 t'=7.95775915796411e-7 t'-t=2.401e-12 |gamma(t)-gamma(t')|=2.48e-57 det=-6.2098
limit trochoid crossing det 2pq = -6.20981
pointwise check: min |gamma(t)|/|t| and min |f(c)|/|c| on 0<|t|<=0.1 grid
0.81749118719384962681406315751517175814077353013377 0.90867484317978387831388193237091307391933611327483
```

## Addendum: independent check of the hand derivative of γ (`/tmp/prop3_check/check_gamp.py`)

```python
import mpmath as mp
mp.mp.dps = 50
def gam(t): return (t + 2*t**2*mp.sin(1/t), 2*t**2*mp.cos(1/t))
def gamp(t):
    u = 1/t
    return (1 + 4*t*mp.sin(u) - 2*mp.cos(u), 4*t*mp.cos(u) + 2*mp.sin(u))
for t in ['0.0371', '-0.00213', '0.000517', '0.0682792891879923', '-7.3e-5']:
    t = mp.mpf(t)
    nx = mp.diff(lambda s: gam(s)[0], t); ny = mp.diff(lambda s: gam(s)[1], t)
    gx, gy = gamp(t)
    print(f"t={mp.nstr(t,8)}  hand=({mp.nstr(gx,15)}, {mp.nstr(gy,15)})  mp.diff=({mp.nstr(nx,15)}, {mp.nstr(ny,15)})  |diff|={mp.nstr(mp.sqrt((gx-nx)**2+(gy-ny)**2),3)}  |gamma'|^2 via mp.diff={mp.nstr(nx*nx+ny*ny,12)}")
```

```
t=0.0371  hand=(1.63981175164047, 1.90070078720001)  mp.diff=(1.63981175164047, 1.90070078720001)  |diff|=8.45e-51  |gamma'|^2 via mp.diff=6.30164606328
t=-0.00213  hand=(1.35860086917233, 1.96760717802839)  mp.diff=(1.35860086917233, 1.96760717802839)  |diff|=1.44e-50  |gamma'|^2 via mp.diff=5.71727432874
t=0.000517  hand=(-0.107286517198113, -1.6655091850408)  mp.diff=(-0.107286517198113, -1.6655091850408)  |diff|=2.11e-48  |gamma'|^2 via mp.diff=2.78543124223
t=0.068279289  hand=(2.21239735617365, 1.61390384845425)  mp.diff=(2.21239735617365, 1.61390384845425)  |diff|=5.98e-51  |gamma'|^2 via mp.diff=7.49938769366
t=-7.3e-5  hand=(0.438677472051958, -1.9196137905532)  mp.diff=(0.438677472051958, -1.9196137905532)  |diff|=1.27e-47  |gamma'|^2 via mp.diff=3.87735502937
```
