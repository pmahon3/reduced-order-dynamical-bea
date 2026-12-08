reviewed: false

# Lemma 1 (a) and (c): hostile second read

Date: 2026-12-08. Second reader: an LLM agent with no access to the project's notes or logs.

Read: `paper/core.tex` only (built `paper/core.pdf` for numbering): §1.2, §1.4 (Definitions 1 and 2, Lemma 1, its
proof, the three paragraphs after it), and every place that cites `lem:bound`, `eq:slices`, `eq:forwardrho`.
Numbers below are the PDF's: (3) = `eq:diam`, (4) = `eq:condg`, (5) = `eq:slices`, (6) = `eq:settled`,
(7) = `eq:forward`, (8) = `eq:forwardg`, (9) = `eq:forwardrho`; Proposition 2 = `prop:target`, 3 = `prop:rank`,
4 = `prop:forward`. ρ is the paper's reduction throughout.

All mathematics here is by the second reader and is marked ⟦HAND⟧; none is machine-checked. Numerical runs are in
`~/.claude/jobs/898b1db8/tmp/secondread/l1_*.py`. That folder already held scripts `s1`–`s9`; they were not opened.

Notation. b = φ∘Ψ is the binding function, J = Db, z = φ(y) the record's value, n = dim Θ, d the dimension of the
statistic, r = rank J. κ_g(x) is (4) at the point x. K = sup of κ_g over V.

## 1. What each statement asserts, read precisely

### 1.1 Lemma 1(a)

⟦HAND⟧ Reading. Θ ⊆ ℝⁿ open; f : Θ → ℝᵐ smooth (the lemma does not name the target); rank Df = r on a neighbourhood
of θ; g totally (Fréchet) differentiable on a neighbourhood of θ, values in ℝ^q. Then inside every neighbourhood of θ
there is a neighbourhood V of θ with:

1. There are a chart (O, α) of Θ about θ and a chart (O′, β) of ℝᵐ about f(θ) with f(O) ⊆ O′ and
   β∘f∘α⁻¹(x₁,…,xₙ) = (x₁,…,x_r, 0,…,0). α(V) is an open cube Q × Q′ (Q in the first r coordinates, Q′ in the last
   n − r), and its closure lies in α(O).
2. For each value c, f⁻¹(c) ∩ V is empty or is one set α⁻¹({a} × Q′): connected, an embedded submanifold of
   dimension n − r, with tangent space ker Df(x) at each of its points x.
3. On each such slice S, (5): g is constant on S ⟺ Dg(x) vanishes on ker Df(x) at every x ∈ S.

### 1.2 Lemma 1(c), the three first-order bounds (6), (7), (8)

⟦HAND⟧ Reading. Let g and b be differentiable at θ and κ_g(θ) finite. Exact content:

    ‖Dg(θ)Δθ‖ ≤ κ_g(θ)‖J(θ)Δθ‖                                   for every Δθ.

Content for the true differences, with θ′ ∈ Θ_U(y):

    ‖g(θ′) − g(θ)‖ ≤ κ_g(θ)(‖Δφ(θ)‖ + U) + rem(θ′),
    rem(θ′) = ‖g(θ′) − g(θ) − Dg Δθ‖ + κ_g(θ)‖b(θ′) − b(θ) − JΔθ‖ = o(‖Δθ‖) as θ′ → θ.

The remainder is small against ‖Δθ‖, not against U and not against the right-hand side. ‖Δθ‖ is controlled by U only
if J is injective at θ and θ′ is near θ. So (6)–(8) say nothing about the spread of π or g over Θ_U(y), even near θ,
when ker J ≠ 0. In (6) θ need not be admitted; if it is not, then at fixed y and U no admitted θ′ tends to θ (Θ_U(y)
is closed), and only the exact content about linear parts is left. For κ_g(θ) infinite nothing is asserted (the
proof: "the bounds are empty"); the product ∞·0 has to be read as ∞.

### 1.3 Lemma 1(c), the neighbourhood bound (9)

⟦HAND⟧ Reading. Hypotheses: Θ ⊆ ℝⁿ open, b smooth with J of constant rank r near θ; V as in 1.1 for f = b; g
differentiable on V; Dg(x) vanishes on ker J(x) for every x ∈ V; K = sup_V κ_g. Assertion (the strongest reading
that "how small U must be depends on V" supports, uniform in the record):

    there is η_V(U) → 0 as U → 0, depending on b and V only, with
    diam g(Θ_U(y)) ≤ 2 K U (1 + η_V(U))      for every record with Θ_U(y) ⊆ V.

Conventions the text leaves open: for Θ_U(y) empty the left side is a supremum over nothing and the bound says
nothing; for K = ∞ the bound says nothing. Θ_U(y) is the inverse image in all of Θ, not in V. The weaker reading (y
fixed, U → 0) follows from this one.

A second reading that the words "how small U must be depends on V" invite: there is U₀(V) > 0 below which the
inequality ‖g(θ′) − g(θ″)‖ ≤ 2KU holds exactly. That reading is false (§4.3, item 3).

### 1.4 The containment hypothesis "Θ_U(y) ⊆ V" ⟦HAND⟧

Worked case first. b(θ₁,θ₂) = θ₁ on Θ = ℝ², V = (−1,1)². Θ_U(y) = {|θ₁ − z| ≤ U} is a vertical strip. It is never
inside V.

General statement. If r < n, V is as in 1.1 and Θ_U(y) ⊆ V, then Θ_U(y) is empty.

Proof. Let x ∈ Θ_U(y) ∩ V, α(x) = (a, w) ∈ Q × Q′. n − r ≥ 1, so Q′ is a bounded open cube of positive dimension and
has a boundary point w*. (a, w*) lies in the closure of α(V), which lies in α(O) (closure in the chart). Put
x* = α⁻¹(a, w*) ∈ O ⊆ Θ. Then x* ∉ V, and b(x*) = β⁻¹(a, 0) = b(x), so ‖b(x*) − z‖ ≤ U and x* ∈ Θ_U(y). ∎

Consequence. As printed, (9) has content only when r = n (level sets are points). Then ker J = 0 on V and "Dg
vanishes on ker J" holds for every g. When r < n, the case where that condition and (5) do work (a reduction with
fibres, ε = 0, Proposition 4(i)), no non-empty Θ_U(y) meets the hypothesis. The closure of the cube in the chart, which
the proof needs for the length of the path, is what makes the containment impossible.

The paper states the fact behind this itself. At ε = 0, by `eq:tube` and the caption of the figure that follows it,
Θ_U(y) is "a union of whole fibres" of ρ; the paragraph before Proposition 3 repeats it ("each Θ_{U_k}(y_k) is a
union of fibres of its own ρ_k by `eq:tube`"). A whole fibre of positive dimension does not fit in a cube whose closure lies
in Θ.

What the proof of (9) in the paper argues is a bound over Θ_U(y) ∩ V. That statement is examined in §4.

## 2. Predictions written before the runs (2026-12-08)

Each line: the prediction, and the outcome that would defeat it. "Ratio" = diam g(Θ_U(y) ∩ V) / (2 K U) unless said.

- P0, instrument check. Unit circle, g = arclength, Euclidean norm, record on the image: ratio = (2/U)·arcsin(U/2)
  exactly. Record moved inward by U²/2: ratio ≈ 1 + U²/6. Defeat: grid values off these by more than the grid's
  resolution (spacing/U).
- P1, containment. In every case with r < n, whenever Θ_U(y) ∩ V has a grid point, Θ_U(y) has grid points outside V.
  Defeat: a case with r < n and a non-empty Θ_U(y) inside V.
- P2, the bound over Θ_U(y) ∩ V. For V as in 1.1 and Dg vanishing on ker J on V, the largest ratio over record
  positions tends to at most 1 as U → 0, with excess shrinking with U. Defeat: a case in which the ratio stays above 1
  by a margin that does not shrink over the last three values of U.
- P3, images that return. Spiral, record midway between two turns a distance s apart: for U just above s/2, Θ_U(y) ⊆ V
  holds and the ratio is about (length of one turn)/(2U), far above 1; below s/2 the set is empty; scanning the record
  at U < s/2 the largest ratio is at most 1 plus a small excess. Arc of the unit circle on (a, 2π − a), record in the
  gap: ratio about π/U for U above sin a and no admitted model in V below; with a = 0 (closure not in a chart) the
  ratio grows like π/U without limit as U → 0. Defeat: a ratio near 1 at U just above s/2, or a ratio above 1.05 at U
  well below s/2.
- P4, the norm. Ball and κ_g in the same weighted norm: ratio → at most 1. Ball in the weighted norm, κ_g in the
  Euclidean one: on a one-dimensional image with tangent τ the ratio tends to ‖τ‖_E/‖τ‖_W, not 1. Defeat: same-norm
  ratio settling away from ≤ 1.
- P5, κ_g varying. With K = sup over V the ratio is at most 1 plus the excess and can be far below 1. With the supremum
  over Θ_U(y) ∩ V in place of K: at one fixed U on a W-shaped image with a step-shaped claim the supremum is 0 and the
  diameter is 1; on any fixed image the ratio with that supremum is at most 1 plus an excess of order U once U is
  small. Defeat: the W-shaped case giving a finite ratio, or a fixed image where the ratio with the local supremum
  stays above 1 by a fixed margin as U → 0.
- P6, another shape. b = θ₁ on a C-shaped V, g smooth with ∂g/∂θ₂ = 0 on V but different on the two arms: the diameter
  over Θ_U(y) ∩ V does not shrink with U. Defeat: it shrinks like U.
- P7, the first-order bounds are not diameter bounds. b = θ₁ + θ₂², π = θ₁, record value 0, θ = 0: κ = 1 at θ, and
  |π(θ′) − π(θ)|/(2κU) over θ′ ∈ Θ_U(y) ∩ V is of order 1/U. Defeat: a ratio bounded as U → 0.

## 3. Numerical attacks (run 2026-12-08)

Scripts: `l1_cal.py`, `l1_curves.py` (arguments A, B, C, D), `l1_fibres.py` (1–5), `l1_surface.py` (1Ea … 1Wc, 3);
outputs `l1_*.out` beside them; the tables below are copied from the outputs by `l1_tables_driver.py`.
numpy 1.26.4. One process at a time, each under a 120 s alarm; the runs reported are under about 0.5 GB each by array
sizes (estimated, not measured). One earlier run of `l1_surface.py` broke the memory cap: its diameter routine
allocated (admitted points × 720 directions) doubles, about 4 GB by an estimate made afterwards. The alarm killed it
at 120 s. The routine now takes 8 directions at a time; no number from the killed run is used.

How to read the tables.

- Every case is computed on a grid over all of Θ, with Θ wider than V. "Admitted outside V" counts the grid points of
  Θ_U(y) outside V: the printed hypothesis Θ_U(y) ⊆ V holds on the grid exactly when it is 0.
- "diam" is the largest minus the smallest value of g over the admitted grid points in V (for g = identity, the
  largest distance). It is low by at most two grid spacings times the slope of g.
- K is the largest κ_g over the grid points of V. κ_g is computed from J and Dg: |g′|/‖b′‖ for one parameter; for
  two parameters from JᵀWJ (eigen-decomposition, or the explicit inverse where J is injective), checked at sample
  points by a direct scan of (4) over directions (agreement to 6 digits).
- "ratio" = diam/(2·K·U). "Ratio with sup over Θ_U(y)∩V" uses the largest κ_g over the admitted points in V in
  place of K.
- "none" = no admitted grid point in V.

Withdrawn rows. (i) In an early run of case D the ratio with the local supremum printed as infinite for a record at a
flat part of g: the diameter was 1e-16 (rounding) and the local supremum 0. Diameters below 1e-12 are now reported as
ratio 0. (ii) A second annular-sector table (record on the image) was dropped: the grid there was too coarse for the
smallest U (8 cells across the admitted set).

### 3.0 Instrument check: unit circle, g = arclength, K = 1, Euclidean norm, V = (−1, 1), Θ = (−1.6, 1.6), spacing 5e-7

Record on the image.

| U | admitted outside V | diam | ratio diam/(2U) | (2/U)·arcsin(U/2) | difference | spacing/U |
|---:|---:|---:|---:|---:|---:|---:|
| 0.400 | 0 | 0.80543100 | 1.00678875 | 1.00678960 | -8.54e-07 | 1.3e-06 |
| 0.200 | 0 | 0.40066900 | 1.00167250 | 1.00167421 | -1.71e-06 | 2.5e-06 |
| 0.100 | 0 | 0.20008300 | 1.00041500 | 1.00041714 | -2.14e-06 | 5.0e-06 |
| 0.050 | 0 | 0.10001000 | 1.00010000 | 1.00010420 | -4.20e-06 | 1.0e-05 |
| 0.025 | 0 | 0.05000100 | 1.00002000 | 1.00002604 | -6.04e-06 | 2.0e-05 |

Largest ratio over 122 radial positions of the record.

| U | inward offset at the largest | largest ratio | 1 + U²/6 | (largest − 1)/U² |
|---:|---:|---:|---:|---:|
| 0.400 | +0.08400 | 1.02879000 | 1.02666667 | 0.1799 |
| 0.200 | +0.02000 | 1.00678750 | 1.00666667 | 0.1697 |
| 0.100 | +0.00500 | 1.00167000 | 1.00166667 | 0.1670 |
| 0.050 | +0.00125 | 1.00041000 | 1.00041667 | 0.1640 |
| 0.025 | +0.00025 | 1.00010000 | 1.00010417 | 0.1600 |

### 3.1 Images that curve; record on and off the image; κ_g varying (n = r = 1, d = 2)

Parabola b = (t, t²), V = (−1, 1), Θ = (−1.5, 1.5), spacing 1e-6. g = sin 3t + t, K = 4 (at t = 0).

Record on the image at the vertex, where κ_g is largest.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 749165 | 2.552616 | 3.20000 | 0.79769 | 0.79769 |
| 0.20000 | 0 | 392513 | 1.503186 | 1.60000 | 0.93949 | 0.93949 |
| 0.10000 | 0 | 199017 | 0.787236 | 0.80000 | 0.98404 | 0.98404 |
| 0.05000 | 0 | 99875 | 0.398377 | 0.40000 | 0.99594 | 0.99594 |
| 0.02500 | 0 | 49985 | 0.199796 | 0.20000 | 0.99898 | 0.99898 |
| 0.01250 | 0 | 24999 | 0.099974 | 0.10000 | 0.99974 | 0.99974 |

Record on the image at t = 0.3.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 689249 | 1.935976 | 3.20000 | 0.60499 | 0.60499 |
| 0.20000 | 0 | 343993 | 0.986408 | 1.60000 | 0.61651 | 0.66209 |
| 0.10000 | 0 | 171642 | 0.492047 | 0.80000 | 0.61506 | 0.78099 |
| 0.05000 | 0 | 85767 | 0.245752 | 0.40000 | 0.61438 | 0.87503 |
| 0.02500 | 0 | 42877 | 0.122839 | 0.20000 | 0.61419 | 0.93312 |
| 0.01250 | 0 | 21438 | 0.061414 | 0.10000 | 0.61414 | 0.96537 |

Record off the image by 0.02 at t = 0.3.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 692803 | 1.919308 | 3.20000 | 0.59978 | 0.59978 |
| 0.20000 | 0 | 343972 | 0.967003 | 1.60000 | 0.60438 | 0.65620 |
| 0.10000 | 0 | 169605 | 0.475680 | 0.80000 | 0.59460 | 0.77274 |
| 0.05000 | 0 | 80823 | 0.226446 | 0.40000 | 0.56612 | 0.83333 |
| 0.02500 | 0 | 31389 | 0.087918 | 0.20000 | 0.43959 | 0.69984 |
| 0.01250 | 0 | 0 | none | | | |

g = Euclidean arclength of the image (κ_g = 1 everywhere). Largest ratio over records within U of the image (3 base points, 42 offsets each). Hand prediction at the vertex, radius of curvature 1/2: (ratio − 1)/U² → 2/3.

| U | largest ratio | (largest ratio − 1)/U² | largest ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|
| 0.20000 | 1.026061 | +0.6515 | 1.026061 |
| 0.10000 | 1.006617 | +0.6617 | 1.006617 |
| 0.05000 | 1.001644 | +0.6576 | 1.001644 |
| 0.02500 | 1.000376 | +0.6023 | 1.000376 |

### 3.2 A norm that is not Euclidean

Parabola as in 3.1, norm with matrix W = [[0.3, 0.1], [0.1, 0.5]].

g = sin 3t + t, ball and κ_g both in the W-norm, record on the image at t = 0.3. K = 7.42962.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 1154538 | 3.012838 | 5.94370 | 0.50690 | 0.50690 |
| 0.20000 | 0 | 540831 | 1.593895 | 2.97185 | 0.53633 | 0.54030 |
| 0.10000 | 0 | 261218 | 0.755986 | 1.48592 | 0.50876 | 0.66227 |
| 0.05000 | 0 | 129474 | 0.371925 | 0.74296 | 0.50060 | 0.79792 |
| 0.02500 | 0 | 64597 | 0.185184 | 0.37148 | 0.49850 | 0.88901 |
| 0.01250 | 0 | 32281 | 0.092493 | 0.18574 | 0.49797 | 0.94173 |

g = arclength in the W-norm (κ_g = 1). Largest ratio over records within U of the image.

| U | largest ratio | (largest ratio − 1)/U² | largest ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|
| 0.20000 | 1.148589 | +3.7147 | 1.148589 |
| 0.10000 | 1.040262 | +4.0262 | 1.040262 |
| 0.05000 | 1.010356 | +4.1426 | 1.010356 |
| 0.02500 | 1.002597 | +4.1556 | 1.002597 |

Mismatch: ball in the W-norm, κ_g in the Euclidean norm, record at the vertex. Hand prediction for the limit: 1/√W₁₁ = 1.82574.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 1186589 | 3.116897 | 3.20000 | 0.97403 | 0.97403 |
| 0.20000 | 0 | 680660 | 2.379732 | 1.60000 | 1.48733 | 1.48733 |
| 0.10000 | 0 | 358417 | 1.382171 | 0.80000 | 1.72771 | 1.72771 |
| 0.05000 | 0 | 181728 | 0.720164 | 0.40000 | 1.80041 | 1.80041 |
| 0.02500 | 0 | 91182 | 0.363871 | 0.20000 | 1.81936 | 1.81936 |
| 0.01250 | 0 | 45630 | 0.182409 | 0.10000 | 1.82409 | 1.82409 |

### 3.3 Images that return near themselves

Spiral b = (1 + 0.02t)(cos t, sin t), V = (0, 4π), Θ = (−0.5, 4π + 0.5), g = t, K = 0.99980. Turns at angle π are 0.12566 apart; half is 0.06283.

Record midway between the two turns. Containment Θ_U(y) ⊆ V holds on the grid in every row.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.20000 | 0 | 149534 | 6.619344 | 0.39992 | 16.55167 | 17.53399 |
| 0.10000 | 0 | 61211 | 6.419602 | 0.19996 | 32.10443 | 34.07582 |
| 0.07000 | 0 | 24289 | 6.336110 | 0.13997 | 45.26698 | 48.08549 |
| 0.06400 | 0 | 9614 | 6.302931 | 0.12797 | 49.25150 | 52.33489 |
| 0.06320 | 0 | 5431 | 6.293471 | 0.12637 | 49.80008 | 52.92265 |
| 0.06300 | 0 | 3724 | 6.289614 | 0.12597 | 49.92755 | 53.06010 |
| 0.06290 | 0 | 2465 | 6.286765 | 0.12577 | 49.98428 | 53.12184 |
| 0.06280 | 0 | 0 | none | | | |
| 0.06270 | 0 | 0 | none | | | |
| 0.06200 | 0 | 0 | none | | | |
| 0.05000 | 0 | 0 | none | | | |

Record on the inner turn.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.20000 | 0 | 144610 | 6.608333 | 0.39992 | 16.52414 | 17.49962 |
| 0.13000 | 0 | 67251 | 6.433385 | 0.25995 | 24.74874 | 26.24253 |
| 0.12600 | 0 | 56179 | 6.408346 | 0.25195 | 25.43503 | 26.97217 |
| 0.12000 | 0 | 49953 | 0.225889 | 0.23995 | 0.94139 | 0.99839 |
| 0.10000 | 0 | 41620 | 0.188206 | 0.19996 | 0.94122 | 0.99856 |
| 0.05000 | 0 | 20805 | 0.094078 | 0.09998 | 0.94097 | 0.99919 |
| 0.02500 | 0 | 10402 | 0.047035 | 0.04999 | 0.94088 | 0.99953 |
| 0.01250 | 0 | 5200 | 0.023511 | 0.02500 | 0.94061 | 0.99947 |

Largest ratio over 230 records placed across the two turns.

| U | largest ratio | largest ratio with sup over Θ_U(y)∩V | records with admitted models in V |
|---:|---:|---:|---:|
| 0.10000 | 32.10514 | 34.10331 | 230 |
| 0.07000 | 45.26712 | 48.11867 | 230 |
| 0.06400 | 49.24801 | 52.28525 | 230 |
| 0.06000 | 0.94192 | 0.99913 | 222 |
| 0.05000 | 0.94124 | 0.99910 | 198 |
| 0.02500 | 0.93989 | 0.99908 | 98 |
| 0.01250 | 0.93898 | 0.99818 | 50 |

Arc of the unit circle, g = t, K = 1.

V = (0.05, 2π − 0.05), Θ = (0.025, 2π − 0.025), record in the gap at (cos 0.05, 0). sin 0.05 = 0.04998.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.20000 | 24066 | 144828 | 6.183183 | 0.40000 | 15.45796 | 15.45796 |
| 0.10000 | 24066 | 48222 | 6.183183 | 0.20000 | 30.91591 | 30.91591 |
| 0.06000 | 24066 | 9658 | 6.183183 | 0.12000 | 51.52652 | 51.52652 |
| 0.05100 | 24066 | 984 | 6.183183 | 0.10200 | 60.61944 | 60.61944 |
| 0.05000 | 24066 | 20 | 6.183183 | 0.10000 | 61.83183 | 61.83183 |
| 0.04990 | 23990 | 0 | none | | | |
| 0.04000 | 14448 | 0 | none | | | |
| 0.02000 | 0 | 0 | none | | | |
| 0.01000 | 0 | 0 | none | | | |
| 0.00500 | 0 | 0 | none | | | |

Same V, record on the image 0.02 inside one end of V.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.20000 | 24066 | 144711 | 6.183183 | 0.40000 | 15.45796 | 15.45796 |
| 0.13000 | 24066 | 77095 | 6.183183 | 0.26000 | 23.78147 | 23.78147 |
| 0.11000 | 19280 | 62595 | 0.130053 | 0.22000 | 0.59115 | 0.59115 |
| 0.10000 | 14460 | 57775 | 0.120039 | 0.20000 | 0.60019 | 0.60019 |
| 0.05000 | 12033 | 33693 | 0.070003 | 0.10000 | 0.70003 | 0.70003 |
| 0.02500 | 2407 | 21658 | 0.044997 | 0.05000 | 0.89995 | 0.89995 |
| 0.01250 | 0 | 12032 | 0.024997 | 0.02500 | 0.99989 | 0.99989 |
| 0.00625 | 0 | 6016 | 0.012498 | 0.01250 | 0.99980 | 0.99980 |

V = Θ = (0, 2π): the closure of V is not in a chart. Record at (1, 0).

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.20000 | 0 | 191304 | 6.283181 | 0.40000 | 15.70795 | 15.70795 |
| 0.10000 | 0 | 95532 | 6.283181 | 0.20000 | 31.41591 | 31.41591 |
| 0.06000 | 0 | 57304 | 6.283181 | 0.12000 | 52.35984 | 52.35984 |
| 0.05100 | 0 | 48706 | 6.283181 | 0.10200 | 61.59981 | 61.59981 |
| 0.05000 | 0 | 47750 | 6.283181 | 0.10000 | 62.83181 | 62.83181 |
| 0.04990 | 0 | 47654 | 6.283181 | 0.09980 | 62.95773 | 62.95773 |
| 0.04000 | 0 | 38198 | 6.283181 | 0.08000 | 78.53976 | 78.53976 |
| 0.02000 | 0 | 19098 | 6.283181 | 0.04000 | 157.07953 | 157.07953 |
| 0.01000 | 0 | 9548 | 6.283181 | 0.02000 | 314.15906 | 314.15906 |
| 0.00500 | 0 | 4774 | 6.283181 | 0.01000 | 628.31811 | 628.31811 |

Annular sector b = (θ₁ cos θ₂, θ₁ sin θ₂) (n = r = d = 2), V = (0.5, 1) × (0.1, 2π − 0.1), Θ = (0.4, 1.1) × (0.05, 2π − 0.05), g = θ₂, K = 2 (1.9998 on the grid). Grid spacing 0.0039 in θ₂.

Record in the gap at (0.75, 0).

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 103528 | 243464 | 6.08283 | 1.59984 | 3.8022 | 3.8022 |
| 0.20000 | 21052 | 54670 | 6.08283 | 0.79992 | 7.6045 | 8.5348 |
| 0.16000 | 16408 | 28020 | 6.08283 | 0.63994 | 9.5056 | 11.4991 |
| 0.14000 | 14032 | 17842 | 6.08283 | 0.55994 | 10.8636 | 13.6449 |
| 0.10000 | 8976 | 3906 | 6.08283 | 0.39996 | 15.2090 | 20.6976 |
| 0.08000 | 6038 | 424 | 6.08283 | 0.31997 | 19.0112 | 27.3172 |
| 0.07400 | 4944 | 0 | none | | | |
| 0.05000 | 764 | 0 | none | | | |
| 0.02500 | 0 | 0 | none | | | |
| 0.01250 | 0 | 0 | none | | | |

### 3.4 Rank less than dim Θ (level sets are curves): n = 2, r = 1

b = c(θ₁ + θ₂²), c(u) = (u, u²), g = sin 3ρ + ρ with ρ = θ₁ + θ₂². V is the cube (−1, 1)² in the coordinates (θ₁ + θ₂², θ₂), Θ the cube (−1.5, 1.5)² in the same. 1,229,959 grid points, spacing 1e-4 across the level sets. Largest |Dg| on ker J over the grid: 2e-15. K = 4.

Record on the image at the vertex.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 104874 | 202257 | 2.552240 | 3.20000 | 0.79757 | 0.79757 |
| 0.20000 | 54950 | 105975 | 1.502794 | 1.60000 | 0.93925 | 0.93925 |
| 0.10000 | 27874 | 53757 | 0.787174 | 0.80000 | 0.98397 | 0.98397 |
| 0.05000 | 13986 | 26973 | 0.398083 | 0.40000 | 0.99521 | 0.99521 |
| 0.02500 | 6986 | 13473 | 0.199061 | 0.20000 | 0.99531 | 0.99531 |
| 0.01250 | 3486 | 6723 | 0.099183 | 0.10000 | 0.99183 | 0.99183 |

Record off the image by 0.02.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 96992 | 187056 | 1.919114 | 3.20000 | 0.59972 | 0.59972 |
| 0.20000 | 48146 | 92853 | 0.966572 | 1.60000 | 0.60411 | 0.65598 |
| 0.10000 | 23744 | 45792 | 0.475351 | 0.80000 | 0.59419 | 0.77236 |
| 0.05000 | 11312 | 21816 | 0.226097 | 0.40000 | 0.56524 | 0.83223 |
| 0.02500 | 4396 | 8478 | 0.087675 | 0.20000 | 0.43838 | 0.69797 |
| 0.01250 | 0 | 0 | none | | | |

Weighted norm W = [[0.3, 0.1], [0.1, 0.5]] for ball and κ_g (K = 7.42962), record on the image at ρ = 0.3.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 161630 | 311715 | 3.012778 | 5.94370 | 0.50689 | 0.50689 |
| 0.20000 | 75712 | 146016 | 1.593474 | 2.97185 | 0.53619 | 0.54018 |
| 0.10000 | 36582 | 70551 | 0.755930 | 1.48592 | 0.50873 | 0.66225 |
| 0.05000 | 18130 | 34965 | 0.371726 | 0.74296 | 0.50033 | 0.79756 |
| 0.02500 | 9044 | 17442 | 0.184889 | 0.37148 | 0.49771 | 0.88788 |
| 0.01250 | 4522 | 8721 | 0.092270 | 0.18574 | 0.49677 | 0.93950 |

Level sets with several components: b = (cos θ₁, sin θ₁) on Θ = (−8, 8) × (−1.5, 1.5), g = θ₁, V = (−1, 1)², record at (1, 0), K = 1.

| U | admitted outside V | admitted in V | diam over Θ_U(y) | diam over Θ_U(y)∩V | ratio (over Θ_U(y)∩V) |
|---:|---:|---:|---:|---:|---:|
| 0.40000 | 209408 | 56385 | 13.37163 | 0.805390 | 1.00674 |
| 0.20000 | 104182 | 28049 | 12.96704 | 0.400595 | 1.00149 |
| 0.10000 | 52026 | 14007 | 12.76644 | 0.199998 | 0.99999 |
| 0.05000 | 26004 | 7007 | 12.66624 | 0.099999 | 0.99999 |
| 0.02500 | 13004 | 3507 | 12.61624 | 0.049999 | 0.99999 |
| 0.01250 | 6504 | 1757 | 12.59124 | 0.025000 | 0.99999 |

The remark after the lemma: b = θ₁, g = θ₂², V = (−1, 1)², record value 0. κ_g(0) = 0; κ_g is infinite at 99.9% of the grid points of V.

| U | admitted outside V | admitted in V | diam over Θ_U(y)∩V | 2·κ_g(0)·U |
|---:|---:|---:|---:|---:|
| 0.40000 | 128400 | 257121 | 0.996675 | 0.000000 |
| 0.20000 | 64400 | 128961 | 0.996675 | 0.000000 |
| 0.10000 | 32400 | 64881 | 0.996675 | 0.000000 |
| 0.05000 | 16400 | 32841 | 0.996675 | 0.000000 |
| 0.02500 | 8400 | 16821 | 0.996675 | 0.000000 |
| 0.01250 | 4400 | 8811 | 0.996675 | 0.000000 |

The first-order bounds against the spread: b = θ₁ + θ₂², π = θ₁, record value 0, θ = 0, κ(θ) = 1.

| U | admitted outside V | largest abs(π(θ′) − π(θ)) over θ′ ∈ Θ_U(y)∩V | that/(2κU) | the same over θ′ within 0.1 of θ | that/(2κU) |
|---:|---:|---:|---:|---:|---:|
| 0.10000 | 40100 | 1.08677 | 5.434 | 0.09997 | 0.500 |
| 0.05000 | 20100 | 1.03678 | 10.368 | 0.05630 | 0.563 |
| 0.02500 | 10100 | 1.01179 | 20.236 | 0.03298 | 0.660 |
| 0.01250 | 5100 | 0.99929 | 39.972 | 0.02049 | 0.820 |
| 0.00625 | 2500 | 0.99280 | 79.424 | 0.01399 | 1.119 |

A neighbourhood that is not a cube: b = θ₁, V = (−1, 1)² less the slot {θ₁ ≥ −0.5, |θ₂| ≤ 0.3}, g = exp(−1/(θ₁ + 0.5)) on the upper arm and 0 elsewhere (smooth on V, ∂g/∂θ₂ = 0 on V), record value 0.5, K = 0.54134.

| U | admitted in V | diam over Θ_U(y)∩V | ratio |
|---:|---:|---:|---:|
| 0.20000 | 112000 | 0.434528 | 2.0067 |
| 0.10000 | 56000 | 0.402824 | 3.7206 |
| 0.05000 | 28000 | 0.385757 | 7.1260 |
| 0.02500 | 14000 | 0.376900 | 13.9247 |
| 0.01250 | 7000 | 0.372387 | 27.5159 |
| 0.00625 | 3500 | 0.370018 | 54.6817 |

### 3.5 Rank less than the dimension of the statistic with two parameters: n = r = 2, d = 3

b = (sin θ₁ cos θ₂, sin θ₁ sin θ₂, cos θ₁), V = (π/2 − 0.6, π/2 + 0.6) × (−0.6, 0.6), Θ the same with 0.9. A grid over Θ (spacing 2.2e-3) finds every admitted point; a second grid over their bounding box gives the diameter.

Euclidean norm, g = θ₁ (κ_g = 1 everywhere), record at b(π/2, 0).

| U | admitted outside V | diam | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V | record moved inward by U²/2: diam | ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 0.805355 | 0.80000 | 1.00669 | 1.00669 | 0.822869 | 1.02859 |
| 0.20000 | 0 | 0.400521 | 0.40000 | 1.00130 | 1.00130 | 0.402586 | 1.00646 |
| 0.10000 | 0 | 0.200068 | 0.20000 | 1.00034 | 1.00034 | 0.200308 | 1.00154 |
| 0.05000 | 0 | 0.099986 | 0.10000 | 0.99986 | 0.99986 | 0.100028 | 1.00028 |
| 0.02500 | 0 | 0.049981 | 0.05000 | 0.99963 | 0.99963 | 0.050003 | 1.00007 |

Euclidean norm, g = identity (values in ℝ², K = 1.21101), record at b(π/2, 0).

| U | admitted outside V | diam | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V | record moved inward by U²/2: diam | ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 0.810895 | 0.96881 | 0.83700 | 0.93289 | 0.828855 | 0.85554 |
| 0.20000 | 0 | 0.401322 | 0.48440 | 0.82849 | 0.98325 | 0.403401 | 0.83278 |
| 0.10000 | 0 | 0.200154 | 0.24220 | 0.82640 | 0.99579 | 0.200404 | 0.82743 |
| 0.05000 | 0 | 0.100014 | 0.12110 | 0.82587 | 0.99890 | 0.100050 | 0.82617 |
| 0.02500 | 0 | 0.050000 | 0.06055 | 0.82576 | 0.99969 | 0.050004 | 0.82583 |

Euclidean norm, g = sin 3θ₁ cos 2θ₂ + θ₂² (K = 3.06150), record at b(π/2, 0), a critical point of g: κ_g = 0 there.

| U | admitted outside V | diam | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V | record moved inward by U²/2: diam | ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 0.644002 | 2.44920 | 0.26294 | 0.28730 | 0.668847 | 0.27309 |
| 0.20000 | 0 | 0.175210 | 1.22460 | 0.14308 | 0.25823 | 0.176673 | 0.14427 |
| 0.10000 | 0 | 0.044643 | 0.61230 | 0.07291 | 0.25194 | 0.044706 | 0.07301 |
| 0.05000 | 0 | 0.011207 | 0.30615 | 0.03661 | 0.25038 | 0.011215 | 0.03663 |
| 0.02500 | 0 | 0.002807 | 0.15308 | 0.01834 | 0.25004 | 0.002807 | 0.01834 |

Same g, record at b(π/2 + 0.3, 0.4).

| U | admitted outside V | diam | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V | record moved inward by U²/2: diam | ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 30358 | 1.411962 | 2.44920 | 0.57650 | 0.57659 | 1.417204 | 0.57864 |
| 0.20000 | 149 | 0.913443 | 1.22460 | 0.74591 | 0.81297 | 0.917436 | 0.74917 |
| 0.10000 | 0 | 0.475400 | 0.61230 | 0.77642 | 0.93721 | 0.476042 | 0.77747 |
| 0.05000 | 0 | 0.240269 | 0.30615 | 0.78481 | 0.97960 | 0.240328 | 0.78500 |
| 0.02500 | 0 | 0.120459 | 0.15308 | 0.78693 | 0.99212 | 0.120481 | 0.78707 |

Weighted norm W = [[1, .3, 0], [.3, .5, .2], [0, .2, 2]] for ball and κ_g, g = identity (K = 2.07274), record at b(π/2 + 0.3, 0.4).

| U | admitted outside V | diam | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V | record moved inward by U²/2: diam | ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 28620 | 0.934490 | 1.65819 | 0.56356 | 0.56740 | 0.987089 | 0.59528 |
| 0.20000 | 4873 | 0.573997 | 0.82910 | 0.69232 | 0.75666 | 0.582659 | 0.70276 |
| 0.10000 | 0 | 0.356213 | 0.41455 | 0.85928 | 0.96822 | 0.358624 | 0.86510 |
| 0.05000 | 0 | 0.179085 | 0.20727 | 0.86400 | 0.98621 | 0.179394 | 0.86549 |
| 0.02500 | 0 | 0.089700 | 0.10364 | 0.86552 | 0.99383 | 0.089728 | 0.86579 |

### 3.6 κ_g varying strongly; the supremum over Θ_U(y) in place of the supremum over V

W-shaped image b = (t, (t² − 1)²), V = (−1.6, 1.6), Θ = (−2, 2). g rises smoothly from 0 to 1 on (−0.5, 0.5) and is constant elsewhere. K = 2.

Record at (0, −1.2), below the bump. Its distance to the two minima is 1.56205, to the top of the bump 2.2. Containment holds on the grid in every row.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 2.30000 | 0 | 2020803 | 1.000000 | 9.20000 | 0.10870 | 0.10870 |
| 2.20000 | 0 | 1982831 | 1.000000 | 8.80000 | 0.11364 | 0.11364 |
| 1.90000 | 0 | 1175844 | 1.000000 | 7.60000 | 0.13158 | 14812.01691 |
| 1.60000 | 0 | 485940 | 1.000000 | 6.40000 | 0.15625 | inf |
| 1.57000 | 0 | 367900 | 1.000000 | 6.28000 | 0.15924 | inf |
| 1.56210 | 0 | 330288 | 1.000000 | 6.24840 | 0.16004 | inf |
| 1.50000 | 0 | 0 | none | | | |

"inf": the largest κ_g over the admitted points in V is 0 (g is constant on both admitted arcs) and the diameter is 1.
At U = 1.9 the admitted arcs reach t = ±0.45, where g has begun to rise and κ_g is of order 1e-5; hence 14812.

Record on the image at the top of the bump.

| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|---:|---:|---:|---:|
| 0.40000 | 0 | 506173 | 0.986041 | 1.60000 | 0.61628 | 0.61628 |
| 0.20000 | 0 | 281477 | 0.703228 | 0.80000 | 0.87904 | 0.87904 |
| 0.10000 | 0 | 147217 | 0.387035 | 0.40000 | 0.96759 | 0.96759 |
| 0.05000 | 0 | 74633 | 0.198345 | 0.20000 | 0.99172 | 0.99172 |
| 0.02500 | 0 | 37453 | 0.099788 | 0.10000 | 0.99788 | 0.99788 |

Largest ratio over records within U of the image (7 base points, 62 offsets each).

| U | largest ratio | largest ratio with sup over Θ_U(y)∩V |
|---:|---:|---:|
| 0.20000 | 0.926000 | 0.926000 |
| 0.10000 | 0.985106 | 0.985106 |
| 0.05000 | 0.996184 | 0.996184 |
| 0.02500 | 0.998363 | 0.998363 |
| 0.01250 | 0.998192 | 0.998192 |

### 3.7 Outcomes against the predictions of §2

- P0 held. On the image the grid ratio equals (2/U)·arcsin(U/2) to within the grid's resolution; the largest ratio
  over record positions is 1 + 0.16·U² to 1 + 0.18·U² (prediction 1 + U²/6).
- P1 held. In every row of §3.4 that reports the count and has an admitted point in V, there are admitted points
  outside V. No case with r < n had a non-empty Θ_U(y) inside V.
- P2 held. With V a cube as in (a) and Dg vanishing on ker J, the largest ratio found tends to 1 from either side.
  Where it exceeds 1 (g = arclength on a curved image, §3.0, §3.1, §3.2, §3.5) the excess is a constant times U²:
  0.17 U² on the unit circle and the unit sphere, 0.66 U² on the parabola, 4.1 U² in the weighted norm.
- P3 held. Spiral, record midway: Θ_U(y) ⊆ V holds on the grid and the ratio is 50 at U = 0.0629; no admitted model
  at U ≤ 0.0628. Over 230 record positions the largest ratio is 49 at U = 0.064 and 0.94 at U = 0.06 and below. Arc
  with ends 0.05 from closing: ratio 62 at U = 0.05, none below sin 0.05, and here the admitted set always has
  points outside V. Arc on (0, 2π), closure not in a chart: ratio π/U at every U, 628 at U = 0.005.
- P4 held. Same norm in the ball and in κ_g: as P2. Mismatched norms: the ratio settles at 1.824 (prediction 1.826).
- P5 held. With K over V the ratio is far below 1 where κ_g is small locally (0.018 at a critical point of g, §3.5).
  With the supremum over Θ_U(y)∩V: infinite at U from 1.5621 to 1.6 on the W-shaped image (the supremum is 0, the
  diameter 1, and Θ_U(y) ⊆ V holds). Away from images that return, it exceeds 1 only where the ratio with K does
  (κ_g constant, curved image): 1.149 at U = 0.2 falling to 1.003 at U = 0.025 in the weighted norm.
- P6 held. On the C-shaped V the diameter stays at 0.37 as U falls; the ratio doubles each time U halves.
- P7 held. With κ(θ) = 1: the largest |π(θ′) − π(θ)|/(2κU) over admitted θ′ within 0.1 of θ is 0.50 at U = 0.1 and
  1.12 at U = 0.00625, and over V it is 79 at U = 0.00625.

No prediction was defeated. The runs do not show the bound over Θ_U(y)∩V failing in the limit U → 0 in any case that
meets the hypotheses of (a). They show it failing by factors of 16 to 628 at fixed U when the image comes close to
itself, and failing without limit when V is not a cube or its closure is not in a chart.

### 3.8 The constants of the proof in §4, checked after the proof was written (`l1_cv.py`)

Not registered in §2. For a one-parameter image e on the closed interval, m, M and C_V = 2M/(3m²) of §4.2 were
computed on a grid of 2001 points (m over all pairs of grid points, so not below the true infimum), and the two
inequalities of Steps 6 and 7 were evaluated for every pair, with g = Euclidean arclength (K = 1). Claim: both
quotients are at most 1.

| image | m | M | C_V | largest arclength/chord | largest \|Δg\|/(δ + (M/3)\|Δa\|²) | largest \|Δg\|/(δ(1 + C_V δ/2)) |
|---|---:|---:|---:|---:|---:|---:|
| arc of the unit circle on [0.05, 2π − 0.05] | 0.01617 | 1.0000 | 2550.9 | 61.858 | 0.99897 | 0.48141 |
| spiral r = 1 + 0.02t on [0, 4π] | 0.02000 | 1.2520 | 2086.6 | 59.433 | 0.99791 | 0.44989 |

Both hold on every pair. The factor 1 + C_V U is 128.5 at U = 0.05 on the arc (ratio found in §3.3: 61.8) and 132.2
at U = 0.0629 on the spiral (ratio found: 50.0). The constant is not sharp; it is of the right size.

## 4. The neighbourhood bound: what is true, with proof ⟦HAND⟧

### 4.1 Statement

Hypotheses. Θ ⊆ ℝⁿ open. b : Θ → ℝᵈ smooth, J of constant rank r near θ. V as in §1.1 for f = b: charts (O, α),
(O′, β) with b(O) ⊆ O′, β∘b∘α⁻¹(a, w) = (a, 0), α(V) = Q × Q′ an open cube with closure in α(O). g differentiable on
V with Dg(x) vanishing on ker J(x) for every x ∈ V. ‖·‖ any norm on ℝᵈ, the same in B_U and in κ_g; any norm on the
values of g. K = sup_V κ_g.

Claim. There is a constant C_V ≥ 0, depending on b, the charts, the cube and the norm on ℝᵈ, and not on g, y or U,
such that for every record and every U ≥ 0

    ‖g(θ′) − g(θ″)‖ ≤ K·δ·(1 + C_V δ/2) ≤ 2 K U (1 + C_V U)     for θ′, θ″ ∈ Θ_U(y) ∩ V,   δ = ‖b(θ′) − b(θ″)‖.

For K = ∞ nothing is claimed. K may be replaced by the supremum of κ_g over Θ_{U(1+3C_V U)}(y) ∩ V.

### 4.2 Proof

Step 1, the straightened image. [closure in the chart] For a in the closed cube Q̄ pick any w ∈ Q̄′. (a, w) ∈ α(O),
so x = α⁻¹(a, w) ∈ O, b(x) ∈ O′ and β(b(x)) = (a, 0). So Q̄ × {0} ⊂ β(O′), an open set, and e(a) = β⁻¹(a, 0) is
smooth on a neighbourhood of Q̄. e is injective with injective differential (β⁻¹ is a diffeomorphism). And
b(α⁻¹(a, w)) = e(a) on the closed cube.

Step 2, two constants. [closure in the chart: Q̄ compact] [convexity] [smoothness: two derivatives]

    M = max { ‖D²e(a)(h, k)‖ : a ∈ Q̄, |h| = |k| = 1 } < ∞,
    m = inf { ‖e(a) − e(c)‖ / |a − c| : a ≠ c in Q̄ } > 0.

m > 0: take a_k ≠ c_k with the quotient tending to 0 and pass to a convergent subsequence, with limits a*, c*. If
a* ≠ c* then e(a*) = e(c*), against injectivity. If a* = c*, the segment from c_k to a_k lies in Q̄ [convexity] and
e(a_k) − e(c_k) = ∫₀¹ De(c_k + t(a_k − c_k))(a_k − c_k) dt, whose norm is at least (μ − o(1))|a_k − c_k| with
μ = min over Q̄ and |h| = 1 of ‖De(a)h‖ > 0. A contradiction either way.

Step 3, g factors. [Dg vanishes on ker J on V] [(5)] [g differentiable] By (5) g is constant on each slice
α⁻¹({a} × Q′). Fix w₀ ∈ Q′ and put Γ(a) = g(α⁻¹(a, w₀)) for a ∈ Q. Then g(x) = Γ(a) whenever α(x) = (a, w), and Γ
is differentiable on Q (chain rule).

Step 4, the differential of Γ. [definition (4)] For a ∈ Q and h ∈ ℝʳ let x = α⁻¹(a, w₀) and v = Dα⁻¹(a, w₀)(h, 0).
Then DΓ(a)h = Dg(x)v and J(x)v = De(a)h, so

    ‖DΓ(a)h‖ ≤ κ_g(x) ‖De(a)h‖ ≤ K ‖De(a)h‖.

(So κ_g(x) is the norm of the differential of g, as a function of the value of b, on the tangent space of the image;
it depends on x only through b(x).)

Step 5, the two points. Let θ′, θ″ ∈ Θ_U(y) ∩ V with α-coordinates (a′, w′), (a″, w″). b(θ′) = e(a′) and
b(θ″) = e(a″) lie in B_U(z), so δ = ‖e(a″) − e(a′)‖ ≤ 2U [triangle inequality, any norm].

Step 6, the path. [convexity] a_t = a′ + t(a″ − a′) ∈ Q for t ∈ [0, 1]. γ(t) = e(a_t), γ′(t) = De(a_t)(a″ − a′),
‖γ′(t) − γ′(s)‖ ≤ M |a″ − a′|² |t − s|. With the chord Δ = γ(1) − γ(0) = ∫₀¹ γ′(s) ds, ‖Δ‖ = δ,

    ‖γ′(t)‖ ≤ ‖Δ‖ + ∫₀¹ ‖γ′(t) − γ′(s)‖ ds,
    L = ∫₀¹ ‖γ′(t)‖ dt ≤ δ + M |a″ − a′|² ∫₀¹∫₀¹ |t − s| ds dt = δ + (M/3)|a″ − a′|² ≤ δ (1 + M δ / (3m²)).

The last step uses |a″ − a′| ≤ δ/m [Step 2].

Step 7, the claim along the path. [mean value inequality, g differentiable only] ϕ(t) = Γ(a_t) is differentiable on
[0, 1] with ‖ϕ′(t)‖ = ‖DΓ(a_t)(a″ − a′)‖ ≤ K ‖γ′(t)‖. The mean value inequality in its comparison form (‖ϕ′‖ ≤ ψ′
gives ‖ϕ(1) − ϕ(0)‖ ≤ ψ(1) − ψ(0), ψ(t) = K∫₀ᵗ‖γ′‖) holds for differentiable ϕ with no continuity of ϕ′. So

    ‖g(θ″) − g(θ′)‖ = ‖ϕ(1) − ϕ(0)‖ ≤ K L ≤ K δ (1 + M δ/(3m²)) ≤ 2 K U (1 + C_V U),     C_V = 2M/(3m²).  ∎

The local supremum. ‖γ(t) − (γ(0) + tΔ)‖ ≤ ∫₀ᵗ ‖γ′(s) − Δ‖ ds ≤ M|a″ − a′|²/2 ≤ 2MU²/m², and γ(0) + tΔ ∈ B_U(z)
(a ball is convex). So γ stays in B_{U(1+3C_V U)}(z), and K in Step 7 may be the supremum of κ_g over
Θ_{U(1+3C_V U)}(y) ∩ V.

Where each hypothesis is used, and what fails without it.

- Closure of the cube in the chart: e is an injective immersion of a compact set, which gives m > 0 and M < ∞. Without
  it (arc on (0, 2π), §3.3) m = 0 and the ratio is π/U at every U.
- Convexity of the cube: the segment in Step 6 and the near-diagonal case in Step 2. Without it (C-shaped V, §3.4)
  the level sets in V are disconnected, Step 3 fails, and the diameter does not shrink with U.
- Smoothness of b: two derivatives give the factor 1 + C_V U. One continuous derivative would give 1 + o(1).
- g: total differentiability on V only. No continuity of Dg.
- The norm on the statistic's values: any norm, provided the ball and κ_g use the same one. An inner product is not
  needed. With different norms the ratio tends to a number other than 1 (1.824 in §3.2).
- Constant rank: through (a) only.

### 4.3 Consequences

1. The printed statement (9) follows: if Θ_U(y) ⊆ V the bound holds for all θ′, θ″ ∈ Θ_U(y), with η_V(U) = C_V U.
   So (9) as printed is true in the first reading of §1.3, and only as a first-order statement (item 3). By §1.4 it
   is empty when r < n.
2. The factor 2 is sharp: for an affine b and a linear g the two sides are equal when the record's value is on the
   image; on the parabola the ratio is 0.99974 at U = 0.0125 (§3.1).
3. 2·K·U is not an exact bound at any fixed U > 0 when the image curves, even with κ_g constant. Unit circle, g =
   arclength, record on the image: the diameter is 4·arcsin(U/2) > 2U for every U > 0 for which the admitted arc
   lies in V (exact; grid: §3.0), and
   2U(1 + U²/6 + …) for the record moved inward by U²/2 (hand expansion). So the second reading of §1.3 (the
   inequality exact below some U₀(V)) is false. The runs show an excess of relative order U² in every case; the proof
   above gives order U. Whether order U² holds in general is not proved here.
4. The supremum over V is sufficient to first order. The supremum over Θ_U(y) ∩ V is not sufficient at a fixed U
   (W-shaped image, §3.6: supremum 0, diameter 1, with Θ_U(y) ⊆ V). For U → 0 with V fixed the supremum over the
   slightly larger set Θ_{U(1+3C_V U)}(y) ∩ V is sufficient. Whether the supremum over Θ_U(y) ∩ V itself is
   sufficient for small U is not proved here.
5. How small U must be: the correction is C_V U with C_V = 2M/(3m²). m is small when the image of the closed cube
   comes close to itself (spiral: m ≈ 0.02, and the bound fails by a factor 50 at U = 0.063, half the gap). No
   quantity in the statement of (9) measures this; κ_g does not.

## 5. Verdict per clause

### 5.1 Lemma 1(a)

- "Let Θ be an open set of a Euclidean space, f a smooth map on Θ … g differentiable near θ." The target of f is not
  named. Every use has a Euclidean target. "Differentiable" has to mean totally differentiable.
- "V is an open cube, with closure in the chart, in coordinates in which f is a linear projection." TRUE-WITH-CHANGE
  (wording). "The chart" has no antecedent, and one chart is not enough: the clause needs a chart near θ and a chart
  near f(θ). Read as in §1.1 (cube in the chart near θ, closure in that chart's domain) it is true by the rank theorem.
  "Linear projection" is (x₁,…,xₙ) ↦ (x₁,…,x_r, 0,…,0); for r = n < m this is an inclusion.
- "each level set of f meets V in one connected slice, with tangent space ker Df." TRUE. ⟦HAND⟧ Two points of V with
  equal f have equal β∘f, so equal first r coordinates; the set with given first r coordinates is {a} × Q′, convex in
  the chart. This uses f(O) ⊆ O′ and the injectivity of β. Tangent space: the slice is α⁻¹({a} × Q′) and
  ker D(β∘f∘α⁻¹) = {0} × ℝ^{n−r}.
- (5), both directions, g differentiable and not C¹. TRUE. ⟦HAND⟧ g∘χ is differentiable with
  D(g∘χ) = Dg(χ)Dχ (chain rule for a totally differentiable g and a smooth χ); a differentiable function on a
  connected open set of ℝ^{n−r} is constant exactly when its differential vanishes (mean value theorem on segments,
  no continuity of the derivative); the range of Dχ(x) is ker Df(χ(x)).
- The proof proves all of it. It uses three things it does not state: the chart near f(θ) with f(O) ⊆ O′ (this is
  what makes "one slice" true), that V is taken inside the set where g is differentiable, and total
  differentiability of g.

Smallest cases ⟦HAND⟧.

1. Rank 0. f ≡ 5 on ℝ, V = (−s, s). The level set meets V in V; tangent space ℝ = ker Df. (5): g constant on V ⟺
   g′ = 0 on V. For g = x² sin(1/x), g(0) = 0 (differentiable, g′ not continuous at 0): g is not constant and g′ is
   not identically 0; both sides false.
2. Rank n. f(t) = (cos t, sin t) on ℝ, θ = 0. Slices are points, ker Df = 0, (5) reads true ⟺ true. V = (−s, s) is
   of the kind in (a) exactly for s < π. For s > π a level set meets V in two points. For s = π each level set meets
   V in one point, but f(−π) = f(π): the closure of V lies in no chart that straightens f. That V is the arc on
   (0, 2π) of §3.3, on which (9) fails at every U.
3. Level sets with several components in Θ. f = (cos θ₁, sin θ₁) on ℝ², g = θ₁, V = (−s, s)², s < π. A level set of
   f is a family of vertical lines 2π apart; it meets V in one segment. Dg vanishes on ker Df everywhere and g is
   constant on each slice. g is not constant on a level set of f in Θ. (a) speaks of slices only (§3.4, fourth table:
   diameter 12.6 over Θ_U(y), 2U over Θ_U(y) ∩ V).
4. g differentiable, not C¹. f = θ₁ on ℝ², h(x) = x² sin(1/x). For g = h(θ₁): Dg = (h′(θ₁), 0) vanishes on ker Df
   and g is constant on slices. For g = h(θ₂): g is not constant on a slice and Dg e₂ = h′(θ₂) is not identically 0.
5. Rank failing nearby. f(x) = x² on ℝ, θ = s > 0. V = (s − ℓ, s + ℓ) is of the kind in (a) for ℓ < s. For ℓ = s the
   closure of V contains 0, where the rank drops; with b = f and g = x, κ_g = 1/(2x) is unbounded on V and K = ∞.
   If the hypothesis fails at θ itself the conclusions fail: f = x² at 0 has level sets {±c} in every V; f = x³ at 0
   has one-point level sets, ker Df(0) = ℝ, and g = x is constant on the slice {0} with Dg ≠ 0 on ker Df(0).

### 5.2 Lemma 1(c), (6), (7), (8)

- (6): TRUE in the reading of §1.2. ⟦HAND⟧ For κ finite, (4) gives ‖Dπ Δθ‖ ≤ κ‖JΔθ‖ for every Δθ: by scaling when
  JΔθ ≠ 0; when JΔθ = 0, (4) applied to sΔθ for every s gives Dπ Δθ = 0. Then JΔθ = Δφ(θ′) − Δφ(θ) to first
  order and the triangle inequality.
- (7), (8): TRUE in the same reading.
- "With g = π": legitimate. ⟦HAND⟧ In coordinates (π, t), Dπ(Δπ, Δt) = Δπ and
  κ_π = sup{‖Δπ‖ : min over Δt of ‖J₁Δπ + J₂Δt‖ ≤ 1} = sup{‖Δπ‖ : ‖J_πΔπ‖ ≤ 1} = 1/σ_min(J_π), with 1/0 = ∞. The
  minimum over Δt is ‖(I − P)J₁Δπ‖ because P is orthogonal in the inner product of the statistic's norm. The norm on
  the values of g = π is the chosen norm on Π; Definition 2 names no norm on ℝ^q for a general g.
- κ infinite: the statement does not say what (6)–(8) mean then; the proof says the bounds are empty. With
  ‖Δφ(θ)‖ + U = 0 the right side of (6) is ∞·0. The proof's display ‖Dg Δθ‖ ≤ κ_g‖JΔθ‖ needs the same convention
  (∞·0 = ∞), since it is printed before the sentence that sets the infinite case aside.
- Dg Δθ ≠ 0 with JΔθ = 0: possible exactly when κ_g(θ) = ∞ (Lemma 1(b)); then nothing is asserted. For κ_g finite
  JΔθ = 0 forces Dg Δθ = 0 and the chain reads 0 ≤ 0.
- What (6)–(8) do not give ⟦HAND⟧. b = θ₁ + θ₂², π = θ₁, record value 0, θ = 0, κ(θ) = 1. θ′ = (−s², s) ∈ Θ₀(y) for
  every s, |Δπ| = s², and the right side of (7) is 2U. The excess s² is of second order in Δθ, so (7) holds "to first
  order in Δθ" and fails as an inequality by any factor as U → 0 (§3.4, sixth table). The diameter of π over
  Θ_U(y) ∩ V does not shrink with U. (9) rightly excludes this case: Dπ does not vanish on ker J beside θ.

### 5.3 Lemma 1(c), (9)

- As printed: TRUE in the first reading of §1.3 (a first-order statement, uniform in the record; §4.3, item 1), and
  empty when rank J < dim Θ (§1.4). In the only case with content, rank J = dim Θ, the condition "Dg vanishes on
  ker J" holds for every g.
- As printed, read as an exact inequality for U below some U₀(V): FALSE. On the unit circle with g = arclength and
  the record on the image the diameter is 4·arcsin(U/2) > 2·K·U at every U (§3.0: ratio 1.00002604 at U = 0.025 by
  the formula, 1.00002000 on the grid).
- For what the proof argues and the paper uses: TRUE-WITH-CHANGE. The bound holds over Θ_U(y) ∩ V, for every U, with
  the factor 1 + C_V U (§4).
- "with κ_g its supremum on V": sufficient. Not replaceable by the supremum over Θ_U(y) at a fixed U (§4.3, item 4).
- "how small U must be depends on V": true, and it depends on V through how close the image of the closed cube comes
  to itself (§4.3, item 5).
- The remark after the proof (binding function θ₁, g = θ₂²): the facts are right (§3.4, fifth table: diameter 0.997 at
  every U, 2κ_g(0)U = 0). Under the printed hypothesis the example has no Θ_U(y) inside any V (a strip). It is an
  example for the bound over Θ_U(y) ∩ V.

The paper's proof of (9), line by line.

1. "by (a) the level sets of the binding function in V are connected, with tangent space ker J" Right.
2. "the image of V is a piece of an embedded submanifold" Right. Not in the statement of (a); it follows from the
   normal form (§4.2, Step 1). Gestured.
3. "Dg vanishes on ker J there, so by (5) g is constant on those level sets: it is a function of the value of the
   binding function, with a differential of norm κ_g" Right (Steps 3 and 4). That the function is differentiable,
   and in which norm, is gestured.
4. "Two points of Θ_U(y) have values within U of φ(y), so within 2U of each other." Right.
5. "By (a) the piece is the image of a cube whose closure lies in the chart, so a path in it joins the two values
   with length at most 2U to first order in U." The conclusion is right. The argument is gestured: it needs the
   lower bound m (compactness and injectivity), the convexity of the cube, and a bound on the second derivative
   (Steps 2 and 6). Convexity is never named.
6. "Along it g changes by at most κ_g times the length." Right (Step 7), with κ_g the supremum along the path.
7. "On a neighbourhood of another shape the level sets can be disconnected and the bound can fail." Right (§3.4, last
   table).

No step is wrong. The fault is in the statement: the proof places both points in V and never uses Θ_U(y) ⊆ V beyond
that, and it does not notice that with level sets of positive dimension the hypothesis leaves no admitted model.

## 6. The uses

Proposition 2, "Locally". It takes from (a): V arbitrarily small; two points of V have equal ρ exactly when they lie
on one slice; (5) in both directions on every slice. (a) gives each. The hypotheses of (a) are met (Θ open and ρ
smooth by the standing assumptions of §2, Dρ of constant rank and g differentiable near the point). "A neighbourhood
on which either holds contains such a V" is right: identification on a set and annihilation on a set both pass to
subsets. Nothing beyond the lemma is taken.

Proposition 3, proof. The map is F = (ρ₁,…,ρ_K, h) with differential R; smooth by the standing assumption, of
constant rank by hypothesis. h is a component of F, so h is constant on each slice of V: a slice lies in Θ_adm or
misses it, and V ∩ Θ_adm is a union of whole slices. That is what the argument needs. Two jointly equivalent points
of V ∩ Θ_adm lie on one level set of F, so on one slice ("one slice" from (a)); two points of one slice are jointly
equivalent. So g is identified on V ∩ Θ_adm exactly when it is constant on each slice in Θ_adm, and (5) is applied
slice by slice, which is how (a) states it. Nothing beyond the lemma is taken. The first V of the proof (from the
injectivity of the Λ_k) has to be shrunk also into the neighbourhood on which g is assumed identified; the proof
does not say so, and (a) allows it.

Proposition 4, the sentence at the end of the statement ("With the supremum of these values over V, (9) bounds the
diameter of g over Θ_U(y), under its hypotheses"). It takes more than (9) gives in case (i). There ε = 0 and J has
the kernel v_C = 0. When the fibres have positive dimension, rank J < dim Θ, and by §1.4 no non-empty Θ_U(y) lies in
V: for case (i) the sentence bounds the diameter of the empty set. For case (ii) (J injective) it is right as
printed. Also, "these values" are κ_g at θ; a supremum over V needs the proposition's hypotheses (the block form, A
and L_⊥ positive definite) at every point of V, which "under its hypotheses" does not cover, since those are the
hypotheses of (9).

The paragraph after Proposition 4's proof ("A model that reproduces the system's regularity … lies in Θ_U(y) …, so
(9) covers it"). Right under the printed hypothesis Θ_U(y) ⊆ V, so only for J injective. With the bound restated
over Θ_U(y) ∩ V it holds only for such a model in V.

§4.4 ("(9) bounds the diameter of a set"). Descriptive; takes nothing.

Limits, first bullet ("(9) needs Θ_U(y) inside one neighbourhood of the kind in Lemma 1(a) … Θ_U(y) leaves it").
This matches the printed hypothesis and reads correctly for a leak with L_⊥ positive definite, where J is injective
and "the fibre's slice" is that of a fibre of ρ. It does not say that at ε = 0 the requirement can never be met by a
non-empty Θ_U(y). The sentence before the bullets ("The bound (9) is to first order") is right.

The remark after the lemma and the footnote to (9): see §5.3 and §8.

## 7. Must change

Each item: where, the printed text, the replacement. Items 1–5 go together (the containment hypothesis). Items 6 and
7 are wording; no clause they touch is false under the reading of §1.

1. Lemma 1(c), statement of (9) (`core.tex` lines 190–195).
   Printed: "Let the binding function be smooth and $V$ a neighbourhood of $\theta$ of the kind in (a) for it, on
   which $Dg$ vanishes on $\ker J$. If $\Theta_{\unc}(y)\subseteq V$ then, to first order in $\unc$ as $\unc\to0$ with
   $V$ fixed, [display] $\|g(\theta')-g(\theta'')\|\le2\,\cond_g\,\unc$ for $\theta',\theta''\in\Theta_{\unc}(y)$,
   with $\cond_g$ its supremum on $V$; how small $\unc$ must be depends on $V$."
   Replacement:

       Let the binding function be smooth, with $J$ of constant rank near $\theta$, and $V$ a neighbourhood of
       $\theta$ of the kind in (a) for it, on which $Dg$ vanishes on $\ker J$. Then there is a constant $C_V$, which
       depends on the binding function, on $V$ and on the norm on the values of $\varphi$, and not on $g$, the record
       or $\unc$, with
       \begin{equation}
       \|g(\theta')-g(\theta'')\|\ \le\ 2\,\cond_g\,\unc\,(1+C_V\,\unc)\qquad\text{for }\theta',\theta''\in\Theta_{\unc}(y)\cap V,
       \label{eq:forwardrho}
       \end{equation}
       with $\cond_g$ its supremum on $V$. The bound is over the admitted models in $V$: where $J$ is not injective
       the only $\Theta_{\unc}(y)$ inside $V$ is the empty set.

   Optional further sentence, for a bound over all of Θ_U(y) (its cost: a hypothesis on g over all of Θ, which the
   condition on Dg in V does not give; §3.4, fourth table):

       If $g$ is constant on every level set of the binding function in $\Theta$, and every such level set that
       meets $\Theta_{\unc}(y)$ meets $V$, the bound holds for all $\theta',\theta''\in\Theta_{\unc}(y)$.

2. Lemma 1, proof of (9) (`core.tex` line 219, from "For \eqref{eq:forwardrho}, by (a)" to "times the length.").
   Replacement:

       For \eqref{eq:forwardrho}, take the coordinates of (a) for the binding function $b$, with $V$ the open cube
       $Q\times Q'$. On the closed cube $b(a,w)=e(a)$, and $e$ is smooth and injective on $\bar Q$ with injective
       differential. $\bar Q$ is compact and convex, so
       \[
       m=\inf_{a\neq c}\frac{\|e(a)-e(c)\|}{|a-c|}>0,\qquad M=\max_{a\in\bar Q,\ |h|=|k|=1}\|D^{2}e(a)(h,k)\|<\infty .
       \]
       $Dg$ vanishes on $\ker J$ on $V$, so by \eqref{eq:slices} $g$ is constant on the slices: on $V$ it is a
       function $\Gamma(a)$, and by \eqref{eq:condg} $\|D\Gamma(a)h\|\le\cond_g\|De(a)h\|$, with $\cond_g$ the supremum
       on $V$. Let $\theta',\theta''\in\Theta_{\unc}(y)\cap V$ have first coordinates $a',a''$. The values $e(a')$ and
       $e(a'')$ lie within $\unc$ of $\varphi(y)$, so $\delta=\|e(a'')-e(a')\|\le2\unc$. The segment from $a'$ to $a''$
       lies in $Q$. Along it $De$ changes by at most $M|a''-a'|$, so its image has length at most
       $\delta+\tfrac13M|a''-a'|^{2}\le\delta\,(1+M\delta/3m^{2})$. By the mean value inequality $\Gamma$ changes along
       the segment by at most $\cond_g$ times that length. This is \eqref{eq:forwardrho} with $C_V=2M/3m^{2}$.

   The last sentence of the printed proof ("On a neighbourhood of another shape …") stays.

3. Proposition 4, last sentence of the statement (`core.tex` line 590).
   Printed: "With the supremum of these values over $V$, \eqref{eq:forwardrho} bounds the diameter of $g$ over
   $\Theta_{\unc}(y)$, under its hypotheses."
   Replacement:

       Where the hypotheses above hold at every point of $V$, with the supremum of these values over $V$,
       \eqref{eq:forwardrho} bounds the diameter of $g$ over $\Theta_{\unc}(y)\cap V$, under its hypotheses.

4. The paragraph after Proposition 4's proof (`core.tex` line 607).
   Printed: "… lies in $\Theta_{\unc}(y)$ at the stated level of confidence, so \eqref{eq:forwardrho} covers it; none
   is assumed to exist."
   Replacement:

       … lies in $\Theta_{\unc}(y)$ at the stated level of confidence, so \eqref{eq:forwardrho} covers it if it lies
       in $V$; none is assumed to exist.

5. Limits, first bullet, first sentence (`core.tex` line 668).
   Printed: "\eqref{eq:forwardrho} needs $\Theta_{\unc}(y)$ inside one neighbourhood of the kind in
   Lemma~\ref{lem:bound}(a)."
   Replacement:

       \eqref{eq:forwardrho} bounds only the part of $\Theta_{\unc}(y)$ inside one neighbourhood of the kind in
       Lemma~\ref{lem:bound}(a), and its constant $C_V$ grows as the image of that neighbourhood comes close to
       itself. At $\epsilon=0$, where the fibres have positive dimension, no $\Theta_{\unc}(y)$ but the empty set
       lies inside one. With a leak and $L_\perp$ positive definite $J$ is injective and $\Theta_{\unc}(y)$ can.

   The rest of the bullet stays.

6. Lemma 1(a), statement (`core.tex` line 170). Wording.
   Printed: "Let $\Theta$ be an open set of a Euclidean space, $f$ a smooth map on $\Theta$ with $Df$ of constant
   rank near $\theta$, and $g$ differentiable near $\theta$. Then $\theta$ has arbitrarily small neighbourhoods $V$
   of this kind: $V$ is an open cube, with closure in the chart, in coordinates in which $f$ is a linear projection;"
   Replacement:

       Let $\Theta$ be an open set of a Euclidean space, $f$ a smooth map from $\Theta$ to a Euclidean space with $Df$
       of constant rank $r$ near $\theta$, and $g$ differentiable near $\theta$. Then there are coordinates near
       $\theta$ and near $f(\theta)$ in which $f$ is $(x_1,\dots,x_n)\mapsto(x_1,\dots,x_r,0,\dots,0)$, and $\theta$
       has arbitrarily small neighbourhoods $V$ of this kind: $V$ is an open cube in the coordinates near $\theta$,
       with closure in their domain;

   In the proof of (a), after "there are coordinates near $\theta$" add "and near $f(\theta)$".

7. Lemma 1(c), first sentence (`core.tex` line 176). Wording.
   Printed: "To first order in $\Delta\theta$,"
   Replacement:

       Where $\cond$ is finite, up to a term of smaller order than $\|\Delta\theta\|$ as $\theta'\to\theta$,

   and in the proof of (c) (`core.tex` line 215) "By \eqref{eq:condg}," becomes "By \eqref{eq:condg}, for $\cond_g$
   finite,". The same gloss serves "then to first order" before (7) and (8), with $\cond_g$ for $\cond$ in (8).

## 8. Could not check

- The statement of the rank theorem cited (Lee 2012, Thm 4.12, p. 81), in particular that its two charts satisfy
  f(O) ⊆ O′. Recalled, not read: the brief limited reading to `core.tex`.
- The mean value inequality in comparison form for a merely differentiable map (recalled as Dieudonné, Foundations
  of Modern Analysis, 8.5.1). Not read.
- Whether the correction in (9) is of relative order U² in general. Observed in every run; the proof of §4 gives
  order U.
- Whether the supremum of κ_g over Θ_U(y) ∩ V (not over a slightly larger set) is sufficient once U is small. I expect
  it from the convexity of small balls in a set of positive reach; no source was read and no proof is given.
- The attribution in the footnote to (9) (Higham 2002; Corless and Fillion 2016).
- Lemma 1(b) was read as far as (c) leans on it (κ_g finite exactly when Dg vanishes on ker J) and not attacked.
- The numbers in Appendix S that instantiate (6), and `notes/check_forward_error_through_reduction.py`: not opened.
- Nothing here is machine-checked. The grids support the hand results at the sizes run; they cannot establish a
  limit.

## Applied 2026-12-08 (by the session that ordered this read; reviewed: false)

The proof of §4 was read through by hand before anything was changed: the chord is the integral of De along the
segment, De varies by at most M|a″ − a′| in operator norm, the mean of |s − t| over the unit square is 1/3, and
|a″ − a′| ≤ chord/m; the bound on Γ is the mean value inequality with the path length as majorant. Scripts and
outputs are copied to `notes/lemma1_second_read_2026-12-08/`. Build after: 27 pp., no undefined reference.
- **Items 1 and 2** (statement and proof of the neighbourhood bound): applied. Letters changed to keep clear of the
  paper's: m_V and M_V for the two constants (M is the positive definite matrix of part (b)); the chord has no
  letter; M_V is written as the largest norm of D²e on the closed cube. "on which g is differentiable" added to the
  hypothesis. The last sentence reads "where J is not injective, Θ_U(y) lies in no such V unless it is empty". The
  optional sentence for a bound over all of Θ_U(y) was not added.
- **Item 3** (Proposition 4's pointer) and **item 4** ("covers it if it lies in V"): applied as proposed.
- **Item 5** (Limits): the first sentence only, "bounds the spread of g over the part of Θ_U(y) inside one
  neighbourhood …; its constant C_V grows as the image of that neighbourhood comes close to itself". The two
  further sentences on ε = 0 were not added; the lemma now says it, and the bullet's next sentences already follow
  Θ_U(y) out of the neighbourhood.
- **Item 6** (Lemma 1(a), the two sets of coordinates): applied, without the explicit normal form ("in which f is
  a linear projection" kept). **Item 7** (what "to first order in Δθ" means): applied as a gloss on the paper's own
  phrase, once, before (settled).
- The same statement and proof were put into the text without the centre (Proposition 4 there), so that
  `notes/CENTRE_2026-12-08.patch` still reverses to a correct text; that text builds and has had no reader.
- Not edited, in another repository: the application's paper states the bound as "Over Θ_U(y), ‖Δg‖ ≤ 2κ_gU".

