# Assemble the report's numeric tables from the saved outputs. Rows are copied; the only derived column is 2KU = diam/ratio.
import re, importlib.util, sys
spec = importlib.util.spec_from_file_location("lt", "l1_tables.py")
sys.argv = ["x", "noop", "0", ""]
src = open("l1_tables.py").read().split('if sys.argv[1] == "list":')[0]
ns = {}
exec(src, ns)
blocks = ns["blocks"]

def Kof(t):
    return float(re.search(r"sup_V kappa = ([0-9.]+)", t).group(1))

def std(path, i, cap):
    t, s, h, r = blocks(path)[i]
    K = Kof(t)
    print(f"\n{cap}\n")
    print("| U | admitted outside V | admitted in V | diam of g over Θ_U(y)∩V | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V |")
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for row in r:
        U, out, nV, d, rV, rU = row[:6]
        if d in ("nan", "-"):
            print(f"| {U} | {out} | 0 | none | | | |")
        else:
            print(f"| {U} | {out} | {nV} | {d} | {2*K*float(U):.5f} | {rV} | {rU} |")

def raw(path, i, cap, header, cols=None):
    t, s, h, r = blocks(path)[i]
    print(f"\n{cap}\n")
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join(["---:"] * len(header)) + "|")
    for row in r:
        row = row if cols is None else [row[c] for c in cols]
        print("| " + " | ".join(row) + " |")

def scanN(path, i, cap):
    # rows: U, worst rV, (t0, off), (worst-1)/U^2, worst rU, (t0, off)
    t, s, h, r = blocks(path)[i]
    print(f"\n{cap}\n")
    print("| U | largest ratio | (largest ratio − 1)/U² | largest ratio with sup over Θ_U(y)∩V |")
    print("|---:|---:|---:|---:|")
    for row in r:
        print(f"| {row[0]} | {row[1]} | {row[4]} | {row[5]} |")

def sph(path, i, cap):
    t, s, h, r = blocks(path)[i]
    K = Kof(t)
    print(f"\n{cap}\n")
    print("| U | admitted outside V | diam | 2·K·U | ratio | ratio with sup over Θ_U(y)∩V | record moved inward by U²/2: diam | ratio |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in r:
        U, out, nV, d, rV, rU, d2, rV2 = row[:8]
        print(f"| {U} | {out} | {d} | {2*K*float(U):.5f} | {rV} | {rU} | {d2} | {rV2} |")

print("### 3.0 Instrument check: unit circle, g = arclength, K = 1, Euclidean norm, V = (−1, 1), Θ = (−1.6, 1.6), spacing 5e-7")
raw("l1_cal.out", 0, "Record on the image.", ["U", "admitted outside V", "diam", "ratio diam/(2U)", "(2/U)·arcsin(U/2)", "difference", "spacing/U"])
raw("l1_cal.out", 2, "Largest ratio over 122 radial positions of the record.", ["U", "inward offset at the largest", "largest ratio", "1 + U²/6", "(largest − 1)/U²"])

print("\n### 3.1 Images that curve; record on and off the image; κ_g varying (n = r = 1, d = 2)")
print("\nParabola b = (t, t²), V = (−1, 1), Θ = (−1.5, 1.5), spacing 1e-6. g = sin 3t + t, K = 4 (at t = 0).")
std("l1_curves_A.out", 2, "Record on the image at the vertex, where κ_g is largest.")
std("l1_curves_A.out", 0, "Record on the image at t = 0.3.")
std("l1_curves_A.out", 1, "Record off the image by 0.02 at t = 0.3.")
scanN("l1_curves_A.out", 9, "g = Euclidean arclength of the image (κ_g = 1 everywhere). Largest ratio over records within U of the image (3 base points, 42 offsets each). Hand prediction at the vertex, radius of curvature 1/2: (ratio − 1)/U² → 2/3.")

print("\n### 3.2 A norm that is not Euclidean")
print("\nParabola as in 3.1, norm with matrix W = [[0.3, 0.1], [0.1, 0.5]].")
std("l1_curves_A.out", 3, "g = sin 3t + t, ball and κ_g both in the W-norm, record on the image at t = 0.3. K = 7.42962.")
scanN("l1_curves_A.out", 10, "g = arclength in the W-norm (κ_g = 1). Largest ratio over records within U of the image.")
std("l1_curves_A.out", 5, "Mismatch: ball in the W-norm, κ_g in the Euclidean norm, record at the vertex. Hand prediction for the limit: 1/√W₁₁ = 1.82574.")

print("\n### 3.3 Images that return near themselves")
print("\nSpiral b = (1 + 0.02t)(cos t, sin t), V = (0, 4π), Θ = (−0.5, 4π + 0.5), g = t, K = 0.99980. Turns at angle π are 0.12566 apart; half is 0.06283.")
std("l1_curves_B.out", 0, "Record midway between the two turns. Containment Θ_U(y) ⊆ V holds on the grid in every row.")
std("l1_curves_B.out", 1, "Record on the inner turn.")
raw("l1_curves_B.out", 2, "Largest ratio over 230 records placed across the two turns.", ["U", "largest ratio", "largest ratio with sup over Θ_U(y)∩V", "records with admitted models in V"], cols=[0, 1, 4, 7])
print("\nArc of the unit circle, g = t, K = 1.")
std("l1_curves_C.out", 0, "V = (0.05, 2π − 0.05), Θ = (0.025, 2π − 0.025), record in the gap at (cos 0.05, 0). sin 0.05 = 0.04998.")
std("l1_curves_C.out", 1, "Same V, record on the image 0.02 inside one end of V.")
std("l1_curves_C.out", 2, "V = Θ = (0, 2π): the closure of V is not in a chart. Record at (1, 0).")
print("\nAnnular sector b = (θ₁ cos θ₂, θ₁ sin θ₂) (n = r = d = 2), V = (0.5, 1) × (0.1, 2π − 0.1), Θ = (0.4, 1.1) × (0.05, 2π − 0.05), g = θ₂, K = 2 (1.9998 on the grid). Grid spacing 0.0039 in θ₂.")
std("l1_surface_3.out", 0, "Record in the gap at (0.75, 0).")

print("\n### 3.4 Rank less than dim Θ (level sets are curves): n = 2, r = 1")
print("\nb = c(θ₁ + θ₂²), c(u) = (u, u²), g = sin 3ρ + ρ with ρ = θ₁ + θ₂². V is the cube (−1, 1)² in the coordinates (θ₁ + θ₂², θ₂), Θ the cube (−1.5, 1.5)² in the same. 1,229,959 grid points, spacing 1e-4 across the level sets. Largest |Dg| on ker J over the grid: 2e-15. K = 4.")
std("l1_fibres_1.out", 0, "Record on the image at the vertex.")
std("l1_fibres_1.out", 2, "Record off the image by 0.02.")
std("l1_fibres_1.out", 4, "Weighted norm W = [[0.3, 0.1], [0.1, 0.5]] for ball and κ_g (K = 7.42962), record on the image at ρ = 0.3.")
raw("l1_fibres_4.out", 0, "Level sets with several components: b = (cos θ₁, sin θ₁) on Θ = (−8, 8) × (−1.5, 1.5), g = θ₁, V = (−1, 1)², record at (1, 0), K = 1.", ["U", "admitted outside V", "admitted in V", "diam over Θ_U(y)", "diam over Θ_U(y)∩V", "ratio (over Θ_U(y)∩V)"])
raw("l1_fibres_2.out", 0, "The remark after the lemma: b = θ₁, g = θ₂², V = (−1, 1)², record value 0. κ_g(0) = 0; κ_g is infinite at 99.9% of the grid points of V.", ["U", "admitted outside V", "admitted in V", "diam over Θ_U(y)∩V", "2·κ_g(0)·U"])
raw("l1_fibres_3.out", 0, "The first-order bounds against the spread: b = θ₁ + θ₂², π = θ₁, record value 0, θ = 0, κ(θ) = 1.", ["U", "admitted outside V", "largest abs(π(θ′) − π(θ)) over θ′ ∈ Θ_U(y)∩V", "that/(2κU)", "the same over θ′ within 0.1 of θ", "that/(2κU)"])
raw("l1_fibres_5.out", 0, "A neighbourhood that is not a cube: b = θ₁, V = (−1, 1)² less the slot {θ₁ ≥ −0.5, |θ₂| ≤ 0.3}, g = exp(−1/(θ₁ + 0.5)) on the upper arm and 0 elsewhere (smooth on V, ∂g/∂θ₂ = 0 on V), record value 0.5, K = 0.54134.", ["U", "admitted in V", "diam over Θ_U(y)∩V", "ratio"])

print("\n### 3.5 Rank less than the dimension of the statistic with two parameters: n = r = 2, d = 3")
print("\nb = (sin θ₁ cos θ₂, sin θ₁ sin θ₂, cos θ₁), V = (π/2 − 0.6, π/2 + 0.6) × (−0.6, 0.6), Θ the same with 0.9. A grid over Θ (spacing 2.2e-3) finds every admitted point; a second grid over their bounding box gives the diameter.")
sph("l1_surface_1Ea.out", 0, "Euclidean norm, g = θ₁ (κ_g = 1 everywhere), record at b(π/2, 0).")
sph("l1_surface_1Ec.out", 0, "Euclidean norm, g = identity (values in ℝ², K = 1.21101), record at b(π/2, 0).")
sph("l1_surface_1Eb.out", 0, "Euclidean norm, g = sin 3θ₁ cos 2θ₂ + θ₂² (K = 3.06150), record at b(π/2, 0), a critical point of g: κ_g = 0 there.")
sph("l1_surface_1Eb.out", 1, "Same g, record at b(π/2 + 0.3, 0.4).")
sph("l1_surface_1Wc.out", 1, "Weighted norm W = [[1, .3, 0], [.3, .5, .2], [0, .2, 2]] for ball and κ_g, g = identity (K = 2.07274), record at b(π/2 + 0.3, 0.4).")

print("\n### 3.6 κ_g varying strongly; the supremum over Θ_U(y) in place of the supremum over V")
print("\nW-shaped image b = (t, (t² − 1)²), V = (−1.6, 1.6), Θ = (−2, 2). g rises smoothly from 0 to 1 on (−0.5, 0.5) and is constant elsewhere. K = 2.")
std("l1_curves_D.out", 0, "Record at (0, −1.2), below the bump. Its distance to the two minima is 1.56205, to the top of the bump 2.2. Containment holds on the grid in every row.")
std("l1_curves_D.out", 2, "Record on the image at the top of the bump.")
raw("l1_curves_D.out", 4, "Largest ratio over records within U of the image (7 base points, 62 offsets each).", ["U", "largest ratio", "largest ratio with sup over Θ_U(y)∩V"], cols=[0, 1, 5])
