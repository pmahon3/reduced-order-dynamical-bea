reviewed: false

# Audit: INTERVENTION_DESIGN_PROBE_2026-11-23.md (mode: full)

Auditor: opus agent given `~/.claude/skills/audit/SKILL.md`, 2026-11-23. Hostile referee. Read depth is marked on
every source: [body], [abstract], [could not read], [not read; recall]. Hand work by the auditor is marked ⟦HAND⟧.
Numerical checks are in the session scratchpad (`chk.py`). They are not kept in the project.

## Audit: intervention design probe (mode: full)

### Declared contribution type(s)
- C1: Type 4 (test and locate as two roles of one experiment, with a fibre-rank dial).
- C2: Type 6 only; expected KNOWN.
- C5: Type 6 (translation for TVB / whole-brain modelling).
- Probe 4 and the off-equilibrium reading: illustrations of Type 6.

**Undeclared types the note implicitly claims:**
- Type 1. "Locates in exactly…" and "pure test iff…" are theorem-shaped.
- Type 7. Probe 4 gives a procedure: N single-node stimulations recover P, then lesion effects are predictions.
- Type 5-like. Probe 3 says the backwards problem is ill-posed without an actuator model.
All are evaluated below.

### Internal correctness (checked before the literature)

1. **Schur formula (Probe 2): correct as an identity. The sentence that motivates it is wrong in the main regime.**
   - Conditions the note leaves implicit:
     - the two experiments are independent, so information adds;
     - a fibre-adapted chart θ = (r, v) exists, which constant rank gives locally;
     - I_obs,rr + I_d,rr is invertible.
   - Under these conditions I_eff = I_d,vv − I_d,vr (I_obs,rr + I_d,rr)⁻¹ I_d,rv is the efficient information for v with
     r as nuisance.
   - ⟦HAND⟧ Smallest case: I_obs = diag(a, 0) and I_d = s sᵀ with s = (s_r, s_v). Then I_eff = s_v² · a/(a + s_r²).
     This was checked numerically at a = 10⁻³ … 10³.
   - So "I_d,vv > 0 and I_eff ≈ 0" holds only when the record's information on r is small against the intervention's
     (a ≪ s_r²).
   - In the regime the paper cares about, a long record (I_obs,rr ∝ T) and a bounded intervention, I_eff → I_d,vv. The
     session's "make I_d large on the gap set" is then the right object to first order. "Wrong object" overstates the
     correction.
   - In general I_eff lies between I_d's own Schur complement (record uninformative) and I_d,vv (r known).
   - Second caveat: the "fibre coordinate" v is chart-dependent. Only ∂/∂v, the fibre tangent, is canonical, while v
     itself as a functional is not. The paper's own stance (§3: targets are functionals g) says the design target should
     be the efficient information for a target g, which is (Dg I_tot⁻¹ Dgᵀ)⁻¹. It should not be "the fibre directions".
2. **"Locates exactly in ker I_obs \ ker I_d": imprecise, and not new.**
   - A set difference is not a subspace. For example, take K = ker I_obs two-dimensional and K ∩ ker I_d a line. Then
     K \ ker I_d contains vectors with a component along the line that d does not locate.
   - The correct statement: jointly ker(I_obs + I_d) = K ∩ ker I_d, because both are positive semidefinite. So d resolves
     K modulo K ∩ ker I_d, of dimension rank(DΨ_d|_K), which is the note's own "dial".
   - This is the paper's eq:gap (core.tex l. 474) and so is not new in the note.
3. **"Pure test iff ker I_obs ⊆ ker I_d (Ψ_d locally factors through ρ)": correct under hypotheses it leaves unstated.
   It is the paper's eq:doident.**
   - Suppose both Dρ and [Dρ; DΨ_d] have constant rank near θ. Then inclusion at θ is equivalent to the two ranks being
     equal, so it holds on the neighbourhood.
   - The paper's counterexample (ρ = θ₁, g = θ₂² at 0, core.tex l. 276) has a rank jump and is excluded.
   - The note's Setting says only "local analysis under constant rank" without naming the maps. It should name both.
   - It also omits that ker I_obs = ker Dρ needs I_C nonsingular. Prop 3 gives the caveat: c ↦ c³.
   - A "pure test" still adds information on r. It is pure only with respect to the fibre.
4. **Pillai–Jirsa instance (Probe 4): the first line is correct given the README's reading. Bullet 1 is ill-posed and
   bullet 2's conclusion is false for the record the probe declares (ξ = Pq).**
   - "u·c adds P c u to ξ̇": from q̇ = R(Pq)q + μwF(Pq) + cu, ξ̇ = R(ξ)ξ + μF(ξ) + Pcu when Pw = I. This needs R to be a
     scalar (or to commute with P).
     - In `sim/pillai_jirsa_lesion.py` R(ξ) = 1 − |ξ|² is a scalar, so the line holds for the project's reading of
       Pillai–Jirsa 2017 p. 1018. The primary source was not reopened by this audit.
   - **Bullet 1 (c = w e is a pure test): ill-posed for a ξ-record.**
     - Under a ξ-record the fibre is {(P, w): Pw = I}, and w moves along it.
     - "c = w e" is therefore not a θ-independent design. It is an intervention stated in a hidden chart, the paper's own
       Proposition "two kinds" (core.tex l. 433).
     - A fixed c built from one fibre point gives Pc = (1, 0) there and (0.80, −0.44) at another point (⟦HAND⟧,
       numerical check).
     - The bullet is correct only when w is known, for example from a node-level record.
   - **Bullet 2 ("N single-node stimulations recover P, after which lesion effects M_k = p_k w_kᵀ are predictions"):**
     - The first half is correct: ξ̇ gains p_k u.
     - The second half is false under a ξ-record. Given P, w = P⁺ + (I − P⁺P)Z for any Z, so the row w_k and hence M_k
       stay free. Numerically, M_1 changed between two w with the same P.
     - It holds only with a node-level record, which fixes w (README, 2026-11-23, third entry).
   - Bullet 3 (node-level record) is consistent with the README, and its Q3–Q4 failures are honestly reported.
5. **C2 wording: "T-optimal of I_eff" is ambiguous at best. Say which T.**
   - In the standard OED vocabulary T-optimality is not a criterion on an information matrix. It is the maximin distance between the true model's mean
     response and the rival model's prediction set. Dette, Melas and Shpilev 2013, Ann. Stat. 41:1693, §2 eq. (2.1)
     [body] state it as "T(ξ, θ2) = min_{θ1∈Θ1} ∫ (η1(x, θ1) − η2(x, θ2))² ξ(dx)".
   - Some authors use "T" for the trace criterion on an information matrix [recall, unverified]. If that is meant, it
     must be said.
   - The standard name for "D-optimal on the Schur complement with nuisance" is **D_s-optimality** (Atkinson and Cox
     1974). The LTCC notes on optimum design [body] define it: "the Ds-optimum design for ϑ(2) maximises log |M(ξ,ϑ)| /
     |M11(ξ,ϑ)|".
   - With the record as prior information it is **Bayesian D_s**. In Chaloner–Verdinelli 1995 [body] the criterion is
     det(nM(ξ) + R) with R a prior precision that "may be based on previous experiments and past data" (§9). Their §5.1
     adds that "A Bayesian Ds-criterion and its corresponding equivalence theorem can also be easily derived."
   - T-optimality belongs instead to C1's *test* role. It measures how far an alternative lies from a prediction set,
     which is exactly "outcome ∉ Ψ_d(F)".
6. **Off-equilibrium reading (Probe 5): not wrong; owned.** Lucente et al. 2022 (arXiv:2205.08961, abstract as quoted in
   `LEAK_MAP_2026-11-23.md`) say a single observed variable is "always indistinguishable from an equilibrium one (unless
   a perturbation-response experiment is available)". That is the "opportunity" sentence. It is not credited in the note,
   and LEAK_MAP already lists it as uncredited in core.tex.

### Pure Verdict: KNOWN
Stripped of vocabulary, the note states the following:
- (a) After fitting, an experiment's predicted outcome is the image of the confidence region (here, the fibre).
- (b) If that image is a point, the experiment validates the model and adds nothing to calibration. If it has spread,
  the experiment calibrates.
- (c) The design for the fibre part is D_s-optimal with the rest as nuisance and the record as prior information.
- (d) The design needs a model of how the input enters.

Each piece is in print:
- **(a)+(b), C1: OWNED, nearest owner read at body.**
  - Owner: Kreutz, Raue, Timmer, "Likelihood based observability analysis and confidence intervals for predictions of
    dynamic models", arXiv:1107.0013 (BMC Syst. Biol. 6:120, 2012) [body: abstract, Discussion, Appendix "Experimental
    design conclusions"]. Verbatim:
    > "Experimental conditions with a very narrow prediction confidence interval are very accurately specified by the
    > available data. New measurements for such a condition on the one hand does not provide very much additional
    > information to better calibrate the model parameters, and hence is from this point of view a bad choice for
    > additional measurements. On the other hand, it very precisely predicts the model behavior under these certain
    > conditions and is therefore a very powerful candidate setting for validating the model structure. Contrarily, large
    > prediction confidence intervals indicate conditions which are weakly specified by the existing data and therefore
    > constitute informative experimental designs for better calibrating the model."
  - And in the Appendix: "such a setting which is appropriate for validating the whole model is not informative for
    improving the model parameters."
  - On testing, their §B "The validation profile likelihood" says: "A validation confidence interval satisfying [12]
    allows a rejection of the model if a noisy validation measurement with error SD is outside the interval." The
    interval is defined for any validation design D_vali, wide or narrow.
  - So both halves of C1 are printed for every design: rejection outside the interval, and calibration value growing
    with the interval's width. Their prediction profile likelihood is the prediction set, and their non-observability is
    a positive-width set.
  - What Kreutz states is the note's pre-refinement table, the dichotomy. The refinement ("a wide-set experiment also
    tests") was not found as one sentence. It is the conjunction of the two printed statements, and the rank dial is the
    paper's eq:gap. Kreutz 2012 is already in the paper's bibliography (core.tex l. 377,
    for identifiability of a prediction under a new stimulation).
  - The dual problem (discrimination + estimation by one design) also has an early statistical owner: Hill, Hunter and
    Wichern 1968, Technometrics 10:145, "A joint design criterion for the dual problem of model discrimination and
    parameter estimation" [could not read; existence and aim via a search summary only]. See also Spezzaferri 1988 as
    reported in Chaloner–Verdinelli §8.3 [body]: Bayesian design "with the dual goal of model selection and parameter
    estimation".
  - Discrete analogue: Hauser and Bühlmann 2014, arXiv:1205.4174 [body: abstract, §1–2]: "From observational data alone, a
    causal DAG is only identifiable up to Markov equivalence… the gain of an intervention strongly depends on the
    intervention target". Interventions are chosen to maximise the number of orientable edges, which is locating within
    the observational class (the fibre).
  - Eberhardt, Glymour and Scheines 2005 [not read; recall].
  - The set-difference and rank statements are the paper's eq:gap and eq:doident, which the paper already credits
    (Rubenstein; Beckers–Halpern; Pearl; Tian–Shpitser) and Rothenberg.
- **(c), C2: OWNED.** D_s-optimality (Atkinson and Cox 1974, via the LTCC notes [body]) and Bayesian D_s with the record
  as prior precision (Chaloner–Verdinelli 1995 [body] §2, §5.1, §9). Efficient information as a Schur complement is
  textbook (Cox and Reid 1987; Bickel–Klaassen–Ritov–Wellner) [not read; recall].
- **(d), C5: OWNED in several fields.**
  - Paper's own Proposition "two kinds" (core.tex l. 433): "the same symbol names a different action at θ and at θ^ψ".
  - Zheng–Lu 2026 (as quoted in LEAK_MAP): "does not specify how a laboratory control acts on the hidden or auxiliary
    coordinates".
  - DCM: the input gains are among the evolution parameters, which are "a set of unknown evolution parameters"
    estimated by variational Bayesian inversion. The design itself is "the (known) experimental manipulation (or
    design)". Their Results add that "the feedback connections and the driving effects of the pacing stimuli are not
    perfectly separable".
    - Source: Daunizeau et al. 2011 [body via fetch summary; quoted strings confirmed by a second, string-specific
      fetch. Matrix symbols did not render, so "C" is not confirmed.]
  - Control and system identification: Villaverde 2019, arXiv:1812.04525 [body, input sections]. Unknown constant inputs
    are handled "by considering them as additional parameters – which are unknown and constant by definition". A model
    "structurally unidentifiable from an experiment with a constant input … becomes structurally identifiable with a
    continuous time-varying input such as a ramp". That is input design resolving a fibre, in the identifiability
    literature.
  - Ogino et al. 2026 [body]: "we assume the input matrix B is known". Their eLife referee: "the B matrix is unlikely to
    be known perfectly".
  - Input design in system identification more broadly (Goodwin and Payne 1977; persistence of excitation) [not read;
    recall].

Search coverage:
- Box–Hill 1967, Technometrics 9:57 [search summary only: a sequential entropy criterion for the next most discriminating
  run].
- Hunter–Reiner 1965, Technometrics 7:307 [bibliographic only].
- Atkinson–Fedorov 1975 [definition read through Dette et al. 2013, body].
- Lindley 1956, AMS 27:986 [abstract].
- Eberhardt–Glymour–Scheines 2005, arXiv:1207.1389 [abstract: log₂N + 1 experiments suffice and are worst-case
  necessary].
- Cox–Reid 1987 [bibliographic only].
- Kreutz–Timmer 2009 FEBS J [search summary only: covers the choice of "the pattern of stimulation and the observables"].
- Raue et al. 2010 Chaos [could not read: host refused connection].
Apgar et al. 2010 [abstract: five complementary perturbation experiments jointly constrain all parameters, none alone],
Transtrum–Qiu 2012 [abstract: Fisher-information experiment selection, DREAM6], Liu–Maini–Baker 2025, arXiv:2506.11311
[abstract: OED for practical identifiability (profile likelihood) and for model discrimination (optimal control input)],
He–Geng 2008 [not read].

### Applied Verdict: FAIL
- No computation compares a criterion with a standard heuristic.
- The one concrete procedure (Probe 4, bullet 2) fails for the declared record.
- **Practitioner test.**
  - A systems biologist: "I already rank candidate experiments by prediction-profile width (Kreutz 2012 [body];
    Data2Dynamics software [recall]) or by Fisher-information criteria (Transtrum–Qiu 2012 [abstract]; Apgar 2010
    [abstract])." 
  - A DCM user: "I already choose the TMS site by the Laplace–Chernoff risk (Daunizeau et al. 2011)."
  - A linear-systems neuroscientist: "I already design tACS/TMS inputs after a passive recording (Ogino et al. 2026)."
  - The note offers no concrete answer to any of them. Calling the nuisance "the reduced coordinates fixed by the
    record" is a relabelling of the nuisance block.

### Contribution Type Verdicts
- **Type 4 (C1, vocabulary): FAIL.**
  - Three-statements test. Candidates:
    - (i) every intervention tests "outcome ∈ Ψ_d(F(θ̂))";
    - (ii) d resolves K modulo K ∩ ker I_d, with dial rank(DΨ_d|_K);
    - (iii) pure test iff Ψ_d factors through ρ.
  - All three are stateable in standard vocabulary:
    - (i) is the prediction confidence region and validation experiment of Kreutz 2012;
    - (ii) is ker(I_obs + I_d) = ker I_obs ∩ ker I_d, a Rothenberg-type rank condition, and is eq:gap;
    - (iii) is eq:doident, which in Kreutz's terms is an "observable" prediction.
  - No non-trivial new result is attached.
  - The central notion, test/locate as two roles of one experiment with a prediction set, is an existing notion under a
    new name: validation versus calibration (Kreutz), the dual problem (Hill–Hunter–Wichern; Spezzaferri).
  - The note's registered defeat condition ("test/locate with a prediction set is standard in OED… vocabulary") is
    MET on what is printed in Kreutz 2012: validation versus calibration by interval width, and rejection outside the
    validation interval for any design.
- **Type 6 (C2 + C5 + Probe 4, translation for TVB / whole-brain modelling): FAIL.**
  - (a) Audience: whole-brain / TVB modellers. Named.
  - (b) Literature they cannot access:
    - Not shown. The design-for-stimulation translation already exists in their neighbouring community.
    - In the neighbouring neuroimaging community (DCM, not whole-brain modelling), Daunizeau et al. 2011 [body via
      fetch; quotes string-confirmed] optimise "the intervention site, i.e. either on region 1 or on region 2" for TMS in DCM.
      They found "using on-line TMS generally improves the discriminability over models" and warned "However, the
      expected gain is strongly dependent upon its physiological effects, which are still not fully known". That
      warning is C5's actuator caveat.
    - Ogino et al. 2026 design perturbations after a passive recording, and referees flag the known-B assumption.
    - Hashemi et al. 2024 (bioRxiv 10.1101/2024.02.21.581243; MLST 5:035019) [body, first half via fetch summary]: in a
      TVB model, "SBI on β mask shows poor estimation when the stimulation is off, but reliable estimation when the
      stimulation is on". In the half read there is no design criterion and no statement on stimulus-model uncertainty
      ("a repetitive step current … 1.2 μA/cm2 to the membrane potential variable … within the limbic system").
    - A formal stimulation-design criterion inside TVB was not found. It is UNLOCATED after one search, not shown to be
      open. If it is absent, importing D_s or Laplace–Chernoff fills it, which is a citation and not a conceptual
      translation.
  - (c) Non-trivial translation work: not shown. Probe 4, the only worked case, is "forced by linearity" (the note's
    words) and has the two errors above.
  - The registered defeat condition is MET in the neighbouring neuroimaging community (DCM) and for linear network
    models (Ogino). It is MET only partly for TVB itself (Hashemi: stimulation, no design criterion in the half read).
- **Type 1 (implicit, the "exactly" and "iff" claims): FAIL.** These are restatements of eq:gap and eq:doident in the
  paper, with hypotheses missing (item 3 above).
- **Type 7 (implicit, Probe 4 procedure): FAIL.** No method beyond known input design. The lesion-prediction step is
  wrong for a ξ-record.
- **Type 5-like (C5, ill-posedness without an actuator model): FAIL.** Already in the paper (Proposition "two kinds")
  and in Zheng–Lu 2026, DCM practice and the Ogino referee report.

### Scoring of the note's registered priors
- C1 owned 0.75: HELD (owned; Kreutz 2012 read at body).
- C2 owned 0.95: HELD (D_s; Bayesian D_s with prior precision).
- C5 owned in some field 0.7: HELD (DCM; Zheng–Lu; system identification by recall; the paper itself).
- Type 6 passes for neuroscience 0.4: FAILED. The owner that defeats it is Daunizeau et al. 2011, not only Hashemi 2024.

### Cross-reference
- Known components and a known assembly.
- The probe's real yield is corrective, not contributive:
  - (1) The Schur correction is right as an object, but the long-record limit returns the original target I_d,vv.
  - (2) Probe 4 needs the record type stated per bullet. Under a ξ-record, "c = w e" is a hidden-chart intervention, an
    instance of the paper's own Proposition "two kinds". Lesion predictions need w.
  - (3) C2 should read "Bayesian D_s with the record as prior precision". T-optimality belongs to the test role.

### Recommendation
- **Park** C1, C2 and C5 as contributions. Types evaluated: 4, 6, and implicitly 1, 5 and 7. All bars fail: Type 4 on
  renaming (Kreutz 2012), Type 6 on accessible literature (Daunizeau 2011; Ogino 2026; Hashemi 2024).
- Owed, as proposals only, not applied:
  - (i) If the paper keeps any sentence on intervention design, credit Kreutz–Raue–Timmer 2012 for validate-versus-
    calibrate and Chaloner–Verdinelli / D_s for the criterion.
  - (ii) Fix the Probe 2 sentence and the Probe 4 bullets before anything moves into `~/Research/Neuroscience/critique-fousek2024-sfm/`.
  - (iii) Credit Lucente et al. 2022 (already owed per LEAK_MAP).
- The Pillai–Jirsa material keeps its value as an application inside the neuroscience critique, not as a contribution.

**Bearing on the WHY (one line):** the record is one local view and an intervention another. The fibre is where they
fail to add up, and design asks which further view glues them. This is a lens; the bars are unchanged.

### Referee estimate: REJECT-LIKELY
- Venue class: none as a standalone piece. At most a short remark inside the existing paper, with credit.
- Value carried by: none of factors 1–4. The central notion is an existing notion renamed (Kreutz 2012 [body];
  D_s-optimality [body]; Hill–Hunter–Wichern 1968 [could not read]), and no new statement is exhibited. This falls
  under the renaming rule.
- Main risk a referee would raise: "This is prediction-profile-likelihood experimental design (Kreutz et al. 2012) and
  D_s-optimal design with prior information (Chaloner–Verdinelli 1995). The neural instance is DCM stimulation design
  (Daunizeau et al. 2011)."

## Sources and read depth
- Kreutz, Raue, Timmer 2012, arXiv:1107.0013 / BMC Syst. Biol. 6:120 [body: abstract, Discussion, Appendix design section].
- Chaloner and Verdinelli 1995, Stat. Sci. 10:273 [body: tech-report PDF, §2, §5.1, §6, §8.3, §9].
- LTCC lecture notes on optimum design (D_s-optimality; Atkinson and Cox 1974 origin) [body]. Atkinson and Cox 1974 [not read].
- Dette, Melas and Shpilev 2013, Ann. Stat. 41:1693, arXiv:1309.4652 [body, §1–2] (definition of T-optimality). Atkinson
  and Fedorov 1975a, Biometrika 62:57 [not read directly].
- Daunizeau, Preuschoff, Friston and Stephan 2011, PLoS Comput. Biol. 7:e1002280 [body via fetch summaries of the PMC
  and PLoS full text; quoted strings confirmed by a string-specific fetch; raw text not extracted].
- Villaverde 2019, arXiv:1812.04525 [body, input sections, pdftotext].
- Ogino, Sekizawa, Kitazono and Oizumi 2026, eLife RP110030 [body, preprint PDF including reviews and author response].
- Hashemi et al. 2024, bioRxiv 10.1101/2024.02.21.581243 / MLST 5:035019 [body, first ~half, via fetch summary; Eq. 2 not visible].
- Hauser and Bühlmann 2014, arXiv:1205.4174 [body: abstract, §1, §2 (I-essential graphs, Fig. 2), opening of §3].
- Hill, Hunter and Wichern 1968, Technometrics 10:145 [could not read; search summary only].
- Raue, Becker, Klingmüller and Timmer 2010, Chaos 20:045105 [could not read: host refused connection].
- Apgar, Witmer, White and Tidor 2010, Mol. BioSyst. 6:1890 [abstract]. Transtrum and Qiu 2012, BMC Bioinf. 13:181
  [abstract]. Liu, Maini and Baker 2025, arXiv:2506.11311 [abstract].
- Lucente et al. 2022, arXiv:2205.08961 and Zheng–Lu 2026, arXiv:2608.20328 [as quoted in LEAK_MAP_2026-11-23.md; not
  re-read].
- Searched, read at search-summary or abstract level only: Box and Hill 1967; Hunter and Reiner 1965; Lindley 1956;
  Eberhardt, Glymour and Scheines 2005; Cox and Reid 1987; Kreutz and Timmer 2009.
- Not read; recall only: He and Geng 2008; Goodwin and Payne 1977; Spezzaferri 1988 (reported through
  Chaloner–Verdinelli).
