import sys, io
p = sys.argv[1]
s = io.open(p, encoding="utf-8").read()
old_start = s.index("**2.1-4 (l. 243 against A.4, l. 867). UNCLEAR.**")
old_end = s.index("**2.1-5 (ll. 247–251).**")
new = """**2.1-4 (l. 243 against A.4, l. 867). UNCLEAR.** "its Markov reduction is (T) …, so (A) too for a sampled record".
Neither the small parameter nor the scaling is named. With the other parameters fixed, which is A.4's scaling, the
leak is O(δ^{−2}) relative to S_xx, confirmed (`scripts/exC_gap.py`: at ω = 1 the gap falls by 4 and the dropped
pole by 16 per doubling of δ; at ω = 0 their difference is zero to rounding). So there the ε of class (A) is
δ^{−2}, not the fast time scale 1/δ. With μ′ and σ_z² of order δ, the scaling of §4.2's linear pair, the notes give
order 1/δ (`notes/LEAK_CLASSES_RECAST_2026-12-05.md`, l. 143; not rechecked). Replacement: "…so (A) too for a
sampled record, in $\\epsilon=\\delta^{-2}$ with the other parameters fixed (Appendix~\\ref{app:exC})."

"""
s = s[:old_start] + new + s[old_end:]
io.open(p, "w", encoding="utf-8").write(s)
print("patched")
