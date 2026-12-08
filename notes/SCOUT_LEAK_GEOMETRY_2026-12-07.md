reviewed: false

# Scout: who owns the seven readings in COLLAPSE_2026-12-07 (2026-12-07)

Method: ~17 searches; full text read (pdftotext) of three sources; the rest are abstracts, snippets or memory. Read depth is
marked on each item. "Memory" means not checked this session. Quotes under 15 words. Prior: everything is owned.

Full texts read: Amari and Kawanabe METR 93-20 (1993 tech report, shelved? no: in `/tmp` only, not shelved; it is the
preprint of the Bernoulli 1997 paper, versions differ); de Sá, arXiv 2608.15312v1 (shelved); Cheng, Niu, Tong and Yau,
arXiv 2609.28062v1 (read abstract and Thm 3, Remark 5 only). Shelf PDFs grepped: Transtrum et al. 2015 (abstract and
sections on widths/curvature), Machta 2013, Raju-Machta-Sethna 2018, Transtrum-Qiu 2014/2016 (nothing on submersion,
orthogonal parameters, or symmetry-as-approximate).

## Per reading

### 1. Two efficient informations; H as direction of efficient score
- Owner A: Bickel, Klaassen, Ritov and Wellner 1993 (efficient score = projection of the score on the orthogonal
  complement of the nuisance tangent space; BKRW Appendix A.2 as cited by arXiv math/0406452). [SNIPPET, secondary].
  The block formula I11 − I12 I22⁻¹ I21 was not confirmed in any retrieved text; it is the standard form (memory).
- Owner B (exact formula and exact geometry): de Sá 2026, arXiv 2608.15312v1, Sect. 3, Eq. (13)-(16). [READ]
  Writes G = (Gθθ, Gθη; Gηθ, Gηη), horizontal lift Hor(v) = (v, −Gηη⁻¹Gηθ v) and G_prof = Gθθ − Gθη Gηη⁻¹ Gηθ as the
  "Schur complement" quotient metric; profiling is the "information-orthogonal horizontal lift". This is our H and
  A − CᵀL⁻¹C with C ↔ Gηθ (ε scaling absorbed).
- Owner C: Amari and Kawanabe, METR 93-20 §3-4 and the Bernoulli 1997 paper. [READ for the tech report]. Intro: efficient
  score is the projection "on the space orthogonal to the score" of nuisance parameters; effective Fisher information via
  the projected score (credits Levit 1978, Begun et al. 1983, Small and McLeish 1989, BKRW 1993).
- The second efficient information, ε²(L − CA⁻¹Cᵀ) (fibre with c unknown), is the same Schur formula with roles swapped
  (the role-reversed lift appears in de Sá near Eq. (33), [SNIPPET: "role-reversed"]).
- Verdict: OWNS. Cite BKRW 1993 (and van der Vaart 1998 ch. 25, memory) for the statistics; de Sá 2026 for the geometric
  statement; Amari-Kawanabe for the fibre-bundle form.

### 2. Submersion with fibre metric, base form, connection −ε⁻¹L⁻¹C; base form not constant on fibres
- Owner: de Sá 2026 §2-3 [READ]: base P → M (parameter of interest), nuisance manifolds as fibres, "Fisher orthogonality
  defines a horizontal distribution", connection one-form ω = dη + Gηη⁻¹Gηθ dθ (Eq. 14), Hor_z P = ker ω. This is our
  connection −L⁻¹C/ε, to the sign convention. The paper says all identities are "local" and refers to Murphy and van der
  Vaart 2000 (JASA 95, 449-465) for Schur complement as the induced metric on the profile (cited as [4]; [not read]).
- Owner (earlier, bundle language): Amari and Kawanabe: Hilbert fibre bundle H_{θ,z} over (θ,z) with information fibre,
  nuisance fibre, and e-/m-parallel transport; "nuisance bre space F_N ... orthogonal complement" (§4, Eq. 4.5-4.9)
  [READ]. Their bundle is the Hilbert bundle of score spaces, not a submersion of the parameter space; the structure is
  analogous, not identical.
- Owner (exact fibres, different aim): Cheng, Niu, Tong and Yau 2026, arXiv 2609.28062, Thm 3: Riemannian submersion
  π: M → B with horizontal space (ker dπ)^⊥ and quotient metric equal to the Fisher matrix [READ-abstract + Thm 3 + Remark
  5]. A very recent filtering-theory preprint with large claims; treat as unvetted; it assumes the submersion
  ("Assumption 2"), as we note is forced.
- Not found: any statement that the Schur base form need not be constant along a fibre (condition B). This is the
  standard fact that profile information depends on the nuisance value; in the Riemannian-submersion vocabulary the
  condition is that the base metric is basic/bundle-like (O'Neill 1966, Besse *Einstein manifolds* ch. 9, memory).
  Stated as a failure of "submersion" in the fixed-ε structure: not located.
- Verdict: OWNS (de Sá for the exact formulas; O'Neill for the vocabulary). Condition (B) in this vocabulary: NOT FOUND,
  but trivially recognised as the "Riemannian" part of a Riemannian submersion.

### 3. Orthogonal parameters; flatness as obstruction; one coefficient always, several a condition
- Owner: Cox and Reid 1987, JRSS B 49, 1-39 (de Sá cites pp. 1-18; the page range differs between sources, check). [SNIPPET
  via secondary summaries]. Statement found: the parameter of interest is scalar and nuisances are made orthogonal to it
  by reparametrisation, "the solution to partial differential equations"; for a vector of interest orthogonalisation
  "cannot always be found", only local orthogonality in general; Cox and Reid's own open question (viii) asks for the
  vector case. Follow-up: Shen, Li and Tong, arXiv 2501.08093 (global existence for some families) [SNIPPET].
- Mapping: our "fibre coordinates orthogonal to all reduced coefficients" = nuisance orthogonal to a vector of interest.
  Always possible for one c, so the scalar case matches Cox-Reid exactly. The identification of the obstruction with
  the curvature (integrability) of the Fisher-orthogonal horizontal distribution: de Sá cites Cox-Reid for "Fisher
  orthogonality defines a horizontal distribution" but only says curvature "adds path-dependence" in §10 [READ];
  O'Neill's A-tensor as exactly the integrability obstruction of the horizontal distribution is textbook (memory,
  unverified, check O'Neill 1966 and Besse 9.x).
- Verdict: OWNS (Cox and Reid for the scalar existence and the vector failure). Curvature-as-obstruction in the
  Frobenius form: OWNS IN KIND by Frobenius plus O'Neill; no statistics source found that states it for the Fisher
  horizontal distribution (searches were limited).

### 4. Collapse as ε → 0; thin directions
- Owner (thin directions): Transtrum, Machta, Brown, Daniels, Myers, Sethna 2015 (J. Chem. Phys. 143, 010901,
  arXiv 1501.07668): FIM as Riemannian metric on model space; "Sloppy model manifolds are bounded with a hierarchy of
  widths" [READ abstract and sections III-IV on shelf `transtrum_2015`]. Original: Transtrum, Machta and Sethna 2011
  Phys. Rev. E 83, 036701 (arXiv 1010.1449) [SNIPPET]; Machta et al. 2013 Science [shelf, grep only]. Hyper-ribbon with
  geometric series of widths is theirs.
- Gap to our reading: they treat widths of the image (model manifold in data space); we treat a family of metrics
  g_ε = A-part + ε²L-part on the parameter space, collapsing onto the base. Not stated in this form in anything read.
- Geometry owner (collapse with fibres shrinking): Cheeger and Gromov; Cheeger, Fukaya and Gromov 1992 (bounded curvature
  collapse gives fibrations with infranil fibres) [SNIPPET]; shrinking the fibre metric of a submersion is the
  "canonical variation" (Bérard-Bergery and Bourguignon 1982; Besse ch. 9; memory, not searched successfully);
  adiabatic limit literature (Witten, Bismut-Cheeger; memory). Not searched in a statistical context: no hit
  applying these to a Fisher metric.
- Verdict: OWNS IN KIND (sloppy models for thin directions; canonical variation for the metric deformation). The exact
  statement "Fisher metric of a reduced model with leak ε is a canonical variation of the Fisher-orthogonal submersion
  and collapses to the base as ε → 0": NOT FOUND.

### 5. Invariants become a scale; κ_g = (dg M⁻¹ dgᵀ)^½; identified iff κ_g × U ≤ tolerance
- Nearest: the delta method gives the standard error sqrt(dg I⁻¹ dgᵀ/n) (van der Vaart 1998, memory); practical
  identifiability via profile likelihood (Raue et al. 2009, Bioinformatics, on shelf, not read here); sloppiness
  literature reads small eigenvalues as practical non-identifiability (Transtrum 2015 [READ]; Lill et al. 2019 PLoS ONE
  "Local Riemannian geometry of model manifolds..." [SNIPPET of the PMC text]: flat directions as practical
  non-identifiability; no κ_g and no tolerance form).
- Nearest by construction: Brun, Reichert and Künsch 2001, Water Resour. Res. (identifiability as sensitivity-based
  collinearity; memory, not checked). Treated as unchecked.
- Verdict: OWNS IN KIND (delta-method standard error is κ_g/√n, so grading a function by its asymptotic standard error is
  standard). The step "identified at tolerance m ⟺ κ_g U ≤ m, with 𝒜^(K)={g : κ_g ≤ K} as a graded replacement of the
  algebra of invariants": NOT FOUND stated.

### 6. A group with a cost; subadditive; approximate symmetry
- Searched: approximate symmetries in PDEs: Baikov, Gazizov and Ibragimov, Math. USSR Sbornik 64 (1989) 427-441
  (Russian 1988) "Approximate symmetries" [SNIPPET of abstract]: "approximate group" of transformations for equations
  with a small parameter, approximate Lie theorem. Different object (symmetries of perturbed equations, expansions in
  ε), not a group of fibre-preserving maps with a length.
- ML literature on approximate equivariance (arXiv 2305.17592; 1907.10905; 2512.11855) [SNIPPETS]: invariance as
  approximate equality in distribution; no subadditive cost on the group, no link to identifiability.
- Symmetry-based structural identifiability: Merkt, Timmer and Kaschek, Phys. Rev. E 92, 012920 (2015) [SNIPPET]; and
  arXiv 2410.03757, 2603.11387 [SNIPPETS]: exact Lie symmetries of ODEs = structural non-identifiability. Nothing on
  approximate.
- The cost c(φ) = sup_θ d(P_θ, P_φθ) with subadditivity is a displacement function of an isometric-type action
  (d is a metric; sup of metric displacement is subadditive when the action is by isometries of the law space or the
  composition is bounded). Not matched to a source (memory: Le Cam deficiency distance and approximate invariance in
  Le Cam 1986 / Torgersen 1991 are plausible neighbours; Torgersen ch. 1-2, 7 are on the shelf, not opened).
- Verdict: NOT FOUND as stated. OWNS IN KIND only for the pieces (approximate-symmetry idea; exact-symmetry
  identifiability). Check Torgersen/Le Cam deficiency before claiming novelty.

### 7. Curvature as a loop effect (holonomy)
- Owner in kind: Cheng, Niu, Tong and Yau 2026, arXiv 2609.28062, Remark 5 [READ]: non-zero curvature "induces a
  non-trivial holonomy shift along the vertical gauge fiber". Asserted for the Fisher-Rao submersion of a filtering
  problem; no formula, no example computed; preprint unvetted.
- Generic: holonomy of a connection on a (principal or Riemannian-submersion) fibration equals the integrated curvature
  (Ambrose-Singer; O'Neill A-tensor; memory).
- de Sá 2026 §10 [READ]: "curvature adds path-dependence to parallel identification of frames". Qualitative.
- Information-geometric holonomy: Amari and Kawanabe's e-/m-parallel transport and "m-curvature freeness" [READ-partial:
  transport between fibres of H_{θ,z}; curvature condition in their abstract only]. Different connection (dual
  parallel transport of score spaces).
- Physics geometric phases in quantum estimation: searched; nothing on classical holonomy of the Fisher horizontal
  distribution.
- Verdict: OWNS IN KIND (Cheng et al. in the sentence; the general fact is classical). A concrete computed loop
  shift in a fitted model: NOT FOUND.

## Not found stated anywhere, and the exact forms
1. The parametrised family g_ε (fibre metric ε²L) as a canonical variation, collapsing to the base, applied to a Fisher
   metric of a reduced model with leak ε (reading 4 in full).
2. The graded algebra 𝒜^(K) = {g : κ_g ≤ K}, with "identified at tolerance m iff κ_g U ≤ m", replacing the algebra of
   fibrewise-constant functions (reading 5 in full).
3. A group of fibre-preserving maps with a subadditive sup-displacement cost; exact symmetries at cost zero; the
   cost scaling as ε times fibre displacement (reading 6).
4. A computed loop holonomy in a fitted model (reading 7), and the identification of Cox-Reid vector orthogonality
   obstruction with the curvature of the Fisher-orthogonal horizontal distribution in the same breath.
Caveat: absence is from about 17 searches, mostly snippets. Not searched: Le Cam deficiency, adiabatic limit and
canonical variation sources, the sloppy-model symmetry literature beyond one hit, Murphy-van der Vaart text.

## Three sources worth a full read
1. de Sá 2026, arXiv 2608.15312 (shelved at `notes/literature/desa_2026_profile_geometry/`): has the exact connection
   and Schur metric in our notation; check §10 (curvature) and Murphy and van der Vaart 2000 (its source for the Schur
   quotient metric); it is a single-author v1 preprint, so verify the formulas by hand.
2. Cox and Reid 1987 (JRSS B 49), with the vector-parameter discussion and the PDE condition: needed for reading 3.
   Not open-access; request through the library (user's step).
3. Amari and Kawanabe 1997 (Bernoulli 3, 29-54, open access at Project Euclid) for the fibre-bundle structure and
   m-curvature freeness; the 1993 tech report was read for §3-4 only. Fourth if budget allows: O'Neill 1966 /
   Besse ch. 9 (A-tensor, canonical variation) for readings 3, 4, 7.

## Flags for the note
- Cite de Sá 2026 only as "formulas agree"; recent preprint, formulas not independently verified.
- Cheng et al. 2026 makes sweeping claims (e.g. "four-decade crisis"); cite for holonomy statement at most, with the
  caution that it is an unvetted preprint.
- Cox-Reid page range differs in sources (1-39 versus 1-18); check against the journal.
- Downloaded: only de Sá. Cheng et al. and the Amari-Kawanabe tech report sit in the harness tool-results folder, not on the shelf.
