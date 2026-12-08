reviewed: false

# Audit seed: what the exact structure becomes under a leak (2026-12-07)

Types declared by Claude for the user's veto (the user asked to "resolve this to its conclusion"; the declaration is
the user's to change). Sources: `notes/HUB_2026-12-07.md`, `notes/COLLAPSE_2026-12-07.md` (all sections, with its
pre-registrations and results), `notes/seams/SEAM_A_2026-12-03.md` with its second read, the scouts and reads of
2026-12-07 (`SCOUT_LEAK_GEOMETRY`, `SCOUT_COST`, `READS_LEAK_GEOMETRY`), the Lean cards (`LEAN_HUB`, `LEAN_LOCAL_FIBRES`,
`LEAN_LEAK_GEOMETRY`), and the paper `paper/core.tex`.

## The claims, stripped of project vocabulary

- **C1 (framework).** For a statistical model fitted through a reduced model: (i) exactly, the parameters with the
  same law form fibres, the functions of the parameter fixed by the data are those constant on fibres, and where the
  rank of the model map is constant the null space of the Fisher information is the tangent field of the fibres;
  (ii) when the reduced model is only approximate, with error ε, "constant on fibres or not" is replaced by the spread
  of the functional over the parameters compatible with the data, as a function of the data uncertainty U, with three
  regimes: order κ_g U (regular; κ_g of order 1/ε off the invariants), order U^p with p < 1 (singular), not tending
  to zero (not identified).
- **C2 (small definition and lemma).** The cost of a transformation φ of the parameter space, sup over θ of the
  distance between the laws at θ and at φ(θ): zero for the identity, subadditive under composition, symmetric under
  inverse, zero for maps preserving the fibres of an exact reduction; so the fibre-preserving bijections are a group
  with a length whose null elements are the exact symmetries.
- **C3 (identity and computation).** In coordinates (reduced coefficients c, fibre coordinate k), the obstruction to
  making k orthogonal, in the expected information, to two or more reduced coefficients equals
  (E[(∂_k s̃₁)s̃₂] − E[(∂_k s̃₂)s̃₁]) / i_kk with s̃ the efficient scores; it vanishes for the observed information and
  for canonical exponential families; computed nonzero for a sampled linear slow–fast Gaussian process, and there
  below the resolution of k at every record length at which k is resolved.
- **C4 (distinction).** The volume exponent of the set of parameters compatible with the data does not determine
  the exponent with which a given functional's spread shrinks: a pair of models with equal volume exponents and
  spreads of order U^{1/4} and of order one for the same functional.

## Declared types and bars

- **Type 3 (unifying framework), for C1.** Bar: method transfer, not analogy. Suspected owners: Rothenberg 1971;
  Lehmann; the constant rank theorem; Donoho and Liu's modulus; optimal recovery; Hölder stability in inverse
  problems; Andrews and Cheng; Watanabe.
- **Type 1 (new, small), for C2.** Bar: not known. Suspected owners: Le Cam and Torgersen (deficiency; unopened);
  approximate equivariance; norms on transformation groups.
- **Type 1 (new, small) or Type 2 (new proof or computation of a known thing), for C3.** Suspected owners: Cox and
  Reid 1987 (the condition); Amari 1985; O'Neill's tensors; Bates and Watts 1980; Barndorff-Nielsen.
- **Type 5 or 6 (sharpening, counterexample), for C4.** Suspected owners: Watanabe's singular learning theory;
  Donoho and Liu; the literature on real log canonical thresholds against minimax rates.

## Honest distance (for the auditor)

One computed model for C3 (four points; one of them by two routes; the identity checked at one point at two sample
sizes). One family for C4. C1(ii) is assembled from the paper's Proposition 4 and seam A; the hand statements of
`COLLAPSE` §§8–10 have had no second read at the time of this seed. Prior-art searches so far: about 60 queries over
four scouts, mostly at snippet depth; Torgersen, Le Cam 1986, Amari 1985, Bates and Watts, Kouchnirenko and the
discussion of Cox and Reid are unread; C4 has not been searched at all.
