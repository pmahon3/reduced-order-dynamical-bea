# Prior-art targets for the core note (drafted 2026-11-19; nothing below has been read in this project unless marked)

Purpose: the hostile cross-field pass must try to find each claim of `paper/core.tex` already in print. Fields: numerical
analysis (BEA), econometrics/statistics (identification), systems biology (structural identifiability, sloppiness),
statistical physics (RG, information geometry of thermodynamics, FDT), dynamical systems (GSPT, averaging), philosophy
of science (Fillion–Corless epistemology).

| Claim in the note | Nearest owners to read | Expected verdict |
|---|---|---|
| Prop 1 (invariance pair ⇒ non-identification on fibre) | Lehmann & Romano ch. 6 (read, v3); Koopmans–Reiersøl 1950; Rothenberg 1971 | owned (stated as such) |
| Prop 2 identified algebra (identified ⇔ factors through ρ) | standard identifiability ("identified parametric functions"); Rothenberg 1971 §; Bowden 1973; structural identifiability reviews (Chis, Banga, Balsa-Canto 2011; Villaverde) | owned / textbook |
| Prop 3 rank condition across conditions + constraints | Rothenberg 1971 Thm 1–2 (θ only; functional form = estimability); experimental design for identifiability (Villaverde & Banga); Sedoglavic | owned, with the "stacked reductions" packaging possibly unstated |
| stiff/sloppy = ker Dρ; Fisher splits as Dρᵀ I_C Dρ | Machta, Chachra, Transtrum, Sethna 2013 (cited); Transtrum et al. 2015 "Perspective: sloppiness and emergent theories"; Quinn et al. 2022 review | owned |
| leak = defect of the reduction; two parts | Tikhonov; Vasil'eva; Fenichel 1979; Haken 1983 slaving at next order; Pavliotis & Stuart 2008 (averaging weak error) | owned (naming only ours) |
| information about leak directions O(Tε²), concentrated where slow flow is fast | likely folklore in parameter estimation for SDEs (Girsanov Fisher information; Kutoyants) | probably owned in parts; check |
| BEA reading of reductions (β on reduced observables, κ=∞ on fibre) | Corless & Fillion 2013; Fillion & Corless 2014; Fillion & Moir 2018 | the pairing with identification not found in v3's search; recheck |
| fibre as content (robustness = prediction about ker Dρ) | sloppy-models "parameter compensation"; Daniels et al. 2008 sloppiness/robustness; Gutenkunst 2007 | partly owned |
| O6: Fisher = susceptibility (FDT) ⇒ data metric = intervention metric in equilibrium; gap = FDT violation | Crooks 2007 PRL thermodynamic length; Ruppeiner 1995 RMP; Sivak & Crooks 2012; Harada & Sasa 2005 PRL; Seifert & Speck 2010 (FDT in NESS); Lynn et al. 2021 PNAS (brain) | the identity is textbook; the "gap = FDT violation" reading is the candidate novelty; must be checked against Seifert–Speck and the "effective temperature" literature |

Search discipline (CLAUDE.md): shelf and taxonomies first (`notes/literature_review/literature/SHELF_INDEX.json` in the maths
repo, and every `*_taxonomy.json` owned_regions), then the web; never exclude a field as "already known".

## Update 2026-11-19 (evening): the (obs, do) reformulation and BMW

- **Correction found while reformulating:** a "gap" defined as {I_obs = 0, response of a *recorded* observable > 0} is empty
  by Cauchy–Schwarz on the score ((∂_v E B)² ≤ Var(B)·I[v,v]). The gap must be between two families: Ψ_obs (the record)
  and Ψ_d (laws under intervention d). Gap = ker I_obs \ ker I_d. Prop 2 with g = Ψ_d is the do-calculus identifiability
  question in parametric form. Owners to check for this exact framing: Pearl (identifiability of interventional
  distributions); "causal sufficiency of reduced models"; Rubenstein et al. 2017 "Causal consistency of structural
  equation models" / Beckers–Halpern abstraction of causal models (these are the likely owners of "reduction that
  preserves interventions"; unread).
- **Baiesi–Maes–Wynants 2009 (read via arXiv HTML by a scout):** R_QV(t,s) = (β/2) d/ds⟨V(s)Q(t)⟩ − (β/2)⟨LV(s)Q(t)⟩
  (eq. 11); frenetic term = −(β/2)⟨[(L−L*)V](s)Q(t)⟩ (eq. 13); reduces to Kubo under detailed balance; all averages under
  the unperturbed law, so linear response is a functional of the unperturbed FULL path measure. Consequence: FDT
  violation does not by itself create non-identifiability of response; the gap is coarse-graining (the record is the
  slow sector) and the frenetic term is the piece that reads the fast generator. Conjecture restated accordingly.
- Bib added: baiesi2009, maes2020 (DOIs from primary pages); harada2005, seifert2010 (unverified).


## Added 2026-11-20 (Conjecture 1 batch; scout + fetch agent, HTML versions read, PDFs unreadable; abstract-level unless noted)
| Claim | Owner | Location | Verdict |
|---|---|---|---|
| First correction of the averaging expansion (drift `<F·∇ₓΦ>`, diffusion `<F⊗Φ>`, slow-noise cross term `2D<∇ₓΦ>`) | Pavliotis–Stuart 2008 (method; homogenised drift has the same corrector term one order up) | Ch. 10–11 formal, Ch. 17–18 rigorous (chapter numbers from a TOC listing; book not read) | owned as method; our use is the averaging-scaling instance, checked exactly (linear) and by Monte Carlo (Example A) |
| Finite-ε corrections for slow–fast systems | Wouters–Gottwald, Proc. R. Soc. A 2019, arXiv:1708.06984 | eq. (17) drift with `L₀⊥⁻¹`; Edgeworth expansion of the transition density to O(ε^{3/2}) | adjacent (homogenisation scaling; no corrected SDE) |
| Averaging + fluctuation + memory decomposition of the reduced dynamics | Wouters–Lucarini, J. Stat. Mech. 2012, arXiv:1110.6113 | eq. (32): `F_X + M1 + M2 + M3`; coupling expansion, no time-scale separation | adjacent (response to the coupling, not to an external perturbation) |
| Reduced model reproduces the slow statistics but not the response to a forcing of the slow variables | Abramov–Kjerland 2013, arXiv:1305.0862 | eq. (3.16a) response with `ρ(y|x)`; three conditions after (3.19): pathwise agreement over the correlation time, density, autocorrelations | adjacent to the NON-REVERSIBLE question (push on recorded x): Example C's fibre meets conditions 2–3 and not 1. Read §3 before citing in that thread |
| Statistical fidelity vs sensitivity | Majda–Gershgorin PNAS 2010, 2011 | abstract level | adjacent |
| Static covariance at O(1) plus kinetic (time-integrated) correction at O(ε) for a hidden-sector tilt; identifiability reading | — | — | not found (not claimed) |


## Added 2026-11-20 (non-reversible batch; fetch agent read arXiv HTML versions; PDFs saved locally)
| Claim | Owner | Location | Verdict |
|---|---|---|---|
| Response in a NESS = Kubo form + a term in the local mean velocity ν_s = j_s/p_s ("velocity form") | Speck & Seifert, EPL 74, 391 (2006), cond-mat/0511696 | Eq. (2)–(3) j_s, ν_s; Eq. (13) T R_ẋ = ⟨ẋẋ⟩ − ⟨ẋ ν_s⟩; Eq. (15)–(16) restored FDT with v = ẋ − ν_s; Eq. (25) static susceptibility | OWNED (1-D overdamped, single T) |
| Same, general observable; B^(e) = (ẋ − ν)/T | Seifert & Speck, EPL 89, 10007 (2010), arXiv:0907.5478 | Eq. (17), (37), (40); Agarwal form Eq. (38) | OWNED |
| Eulerian modified FDT for diffusions with the current velocity: β⁻¹R = ∂_sC − B, B = ϱ₀⁻¹ j₀·∇O | Chetrite, Falkovich, Gawędzki, J. Stat. Mech. P08005 (2008), arXiv:0806.1875 | Eq. (4.4)–(4.5); model Eq. (2.1) allows a mobility matrix Γ | OWNED (general diffusions; the form we use) |
| Same split as entropic + (L − L*) term, L − L* = 2(j/ρ)·∇ | Baiesi, Maes, Wynants, PRL 103, 010602 (2009), arXiv:0902.3955 | Eq. (6), (11), (13) | OWNED |
| Prost, Joanny, Parrondo, PRL 103, 090601 (2009) | — | not located on arXiv by title query; cited from Seifert–Speck's reference list | unread \CHECK |
| Identification reading: for a push on a recorded coordinate, response identified from the record iff the current term is a reduced observable; linear class: current term = (A⁻¹Q)₁₁/2, ν_s = −(Q/2)P⁻¹x | — | ours (Lean `response_split`, `local_mean_velocity_matrix`; `notes/check_response_split.py`) | not found; not claimed beyond the reading |


## Added 2026-11-20 (two kinds of fibre direction; scout, abstracts and snippets only; no full text read)
| Claim | Owner | Location | Verdict |
|---|---|---|---|
| Non-identifiability from state (similarity) transformations of the hidden state | Bellman–Åström 1970; Kalman's equivalence of minimal realisations; Vajda, Godfrey, Rabitz, Math. Biosci. 93 (1989) 217–248 (local state isomorphism, nonlinear); Walter–Pronzato | not looked up beyond abstracts | OWNED (first kind) |
| Set of minimal stochastic realisations of one output spectrum (beyond similarity) | Anderson 1969, J. Stat. Phys. 1, 133–147; Lindquist–Picci (SICON 1985 §"State space isomorphism"; 2015 book ch. 12: all minimal realisations from an LMI); Faurre 1976 (unconfirmed) | open PDFs at people.kth.se/~alq/ (SICON85, LP96, LPR79, LMP) | adjacent (second kind in the linear class); no statement found that different P give different input responses |
| Explicit split: coordinate change vs distinct realisation, "invisible to data, relevant to interventions" | — | — | NOT FOUND (not claimed; presented as a definition + elementary proposition) |
| Scalar Gaussian ARMA process is time-reversible | Weiss 1975, J. Appl. Probab. 12, 831–836 (via secondary summaries) | exact statement unchecked | adjacent; dropped from the paper text, reason given in one line instead |
| Interventions must be well specified under maps between models | Rubenstein et al. 2017 (arXiv:1707.00819); Beckers–Halpern 2019 (arXiv:1812.03789) | abstracts | adjacent (cited in the footnote) |
| Latents identifiable only up to scaling/affine maps | causal representation learning (Khemakhem et al. iVAE; von Kügelgen et al.; Buchholz et al. arXiv:2306.00542) | snippets | adjacent (cited in the footnote as a class, no single owner) |
Next reads if this is ever claimed: Lindquist–Picci SICON85 (does the state-covariance freedom change the input-to-state response?), Weiss 1975 theorem, Vajda et al. §on the similarity group.

| Minimal stochastic realisations are not unique; classify them and divide out the equivalence to get a falsifiable model; contrast with econometric "identifiability" (Kalman's critique) | van Schuppen 1986, in Byrnes–Lindquist (eds), Modelling, Identification and Robust Control, North-Holland, pp. 259–275 | p. 264 ("fundamental fact…"; "dividing out the equivalence relation"); pp. 264–265 identifiability in econometrics | READ (open CWI copy); cited in §5.2. Nearest owner of §5's stance; the response/intervention reading is not there |
| Lindquist–Picci 1985 SICON (LMI set of state covariances) | — | KTH open copy 404 (2026-11-20); DTIC report 403; not read | \CHECK stays in §5.2 |

| Basic theorem of stochastic realisation: all minimal realisations up to linear equivalence = solutions Q of FQ+QFᵀ ≤ 0, QHᵀ = G; convex, compact, Q₋ ≤ Q ≤ Q₊ | Willems, SIAM J. Control Optim. 22 (1984) 845–855, Thm 2 (citing Kalman 1965?, Faurre 1973, Anderson 1969, Lindquist–Picci 1979, Ruckebusch) | open copy homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/1984.1.pdf; READ 2026-11-20 | cited in §5.2 in place of the unread Lindquist–Picci 1985 |
