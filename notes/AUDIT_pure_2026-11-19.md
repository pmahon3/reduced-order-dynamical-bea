# Audit: `paper/core.tex` (pure, entry level + referee estimate), 2026-11-19

The auditor was an opus agent working as a hostile referee, using open web sources only and not the scout's results.

Read depth for each source is marked as follows:
- **[abs]**: abstract or snippet only.
- **[intro]**: the introduction of the primary source was read.
- **[via X]**: the source's content is known only through X's account of it.

**Declared types:** none formally. The self-description ("All of this is put together from known pieces") implies a framework or exposition note with one candidate statement. Under the theory-item rule the bars are Type 3 and Type 4.

## 1. Programme-bar verdicts

**Prop 1 (no identification on a fibre)**
- Type: theorem.
- Verdict: KNOWN, and credited.
- Owners: Lehmann–Romano ch. 6; Koopmans–Reiersøl; Rothenberg 1971.

**(eq:fisher), the Fisher split and the stiff/sloppy reading**
- Type: theorem / reading.
- Verdict: KNOWN. It is the chain rule for Fisher information through a sufficient reduction.
- Owners: Machta et al. 2013 (cited; not read this session).

**Prop 2 (the identified algebra)**
- Type: theorem.
- Verdict: KNOWN, textbook. It amounts to the definition of an identified parametric function plus injectivity. The Lean certificate checks the definitional core.

**Prop 3 (the row-span rank condition)**
- Type: theorem.
- Verdict: KNOWN (estimability, Rothenberg-type). The note's own \CHECK concedes the functional form is unconfirmed.
- The design idea is also a standard enzyme-kinetics pattern, though not verified at source: quasi-steady-state data identify K_M and V_max, and transient data identify the rest. That is Example 2 plus "the leak".
- Neighbours: Rothenberg 1971 (not read); Eilertsen–Tyczynska–Schnell, arXiv:2109.03957 [abs]; profile-likelihood reduction, PMC5010240 [abs].

**Leak block O(Tε²)**
- Type: heuristic.
- Verdict: folklore in parts (Girsanov Fisher information).
- Owners: none read.

**BEA reading (§2.4, §2.8)**
- Type: framing.
- Verdict: UNCLEAR, leaning renaming. κ = 1/σ_min(J_π) is the local-identification rank, renamed.
- Owners: Corless–Fillion (cited).

**§4.1 (observational vs interventional families; an effect is identified iff it factors through ρ)**
- Type: framework.
- Verdict: UNCLEAR, owner strongly suspected, uncredited. It needs the reads named in §6.
- Neighbours: Majda–Qi [intro], reporting Majda–Gershgorin 2010/2011a,b [via Majda–Qi]; Marschak's maxim / Heckman 2010 [abs]; Rubenstein et al. 2017, arXiv:1707.00819 [abs]; Pearl / Tian–Shpitser (not cited in the note).

**§4.2 (FDT and the Baiesi–Maes–Wynants split)**
- Type: exposition.
- Verdict: KNOWN, credited.

**Conjecture 1**
- Type: statement.
- Verdict: false or vacuous depending on reading (§5). The true part is suspected owned.
- Neighbours: Wang–Kawaguchi–Sasa–Tang, PRL 117, 070601 (2016) [abs]; Harada–Sasa 2005 (not read); Lacorata–Vulpiani, NPG 14:681 (2007) [snippet]; Wouters–Lucarini, J. Stat. Mech. P03003 (2012) [abs].

No item is NOVEL.

## 2. Referee estimate

**Research journal (e.g. J. Stat. Phys., Bernoulli): REJECT-LIKELY.**
- No new statement is exhibited. The conjecture fails or is vacuous, and Props 1–3 are textbook.
- This rests on "no new statement", not on the uncredited-owner cap, because §4.1's ownership is only UNCLEAR at present.

**Expository / philosophy-of-modelling venue (Stud. Hist. Phil. Sci., Synthese): BORDERLINE.**
- The value is carried by factor 4: it organises identification, sloppiness and BEA around one worked slow–fast example.
- Part of this BORDERLINE comes from the read-depth cap. It means "read the Majda–Gershgorin, Rubenstein and Heckman sources first", not "weak".

**Main risk a referee would raise:** "This is reduced-form vs structural identification (Koopmans, Marschak) plus sloppiness in new words, and the conjecture fails in an equilibrium gradient example."

## 3. Type 3 and Type 4

**Type 3 (method transfer): FAIL.**
- No BEA technique does any work. Conditioning is the local-identification rank under a new name.
- The stat-mech table in §4.2 is a dictionary. The one attempted transfer (FDT/BMW to identification) is the conjecture, which fails (§5).

**Type 4 (three statements + one non-trivial result): FAIL.**
- Candidate statements:
  - (a) "flow claim iff Dg(ker Dρ) = 0";
  - (b) the joint-fibre rank condition;
  - (c) "gap = frenetic directions".
- (a) and (b) are already stated in standard identification vocabulary. (c) does not hold. There is no non-trivial result.

## 4. Sentences that overclaim or lack a citation

1. "In equilibrium statistical mechanics they do, by the fluctuation--dissipation theorem." The FDT gives the response as a correlation under the *full* law, not under the law of the reduced record. See the §5 example.
2. "so the interventional response is a correlation in the observational law and the two families carry the same metric." This holds only when the conjugate statistics B are recorded.
3. "so the entropic term is a correlation between slow quantities up to the leak, and is in principle a functional of the reduced record." V(x, h(x;θ)) depends on the slaving map h, which varies along the fibre.
4. "That the stiff--sloppy hierarchy and the emergence of effective theories are one and the same thing is the result of \textcite{machta2013}; \eqref{eq:fisher} is that result in centre-manifold form." This is probably an overstatement (Machta et al. was not re-read this session). (eq:fisher) itself is the Fisher chain rule.
5. "this is the identifiability question of the do-calculus in parametric form; in words, the reduced model is causally sufficient for $d$." This has no citation; it needs Pearl / Tian–Shpitser and Rubenstein et al. 2017. "Causally sufficient" already means "no hidden common causes", so it is repurposed here, contrary to the crosswalk rule.
6. "The fluctuation--dissipation theorem is not what makes recorded responses computable from data; it is only the case of equality in \eqref{eq:cramerrao}." (eq:cramerrao) is the classical Cramér–Rao / covariance inequality and should be cited as such. Dechant–Sasa's fluctuation–response inequality (arXiv:1804.08250 [abs]) is the stat-mech neighbour. Equality needs B to lie along the score, so "only the case of equality" is too broad.
7. "There is a literature on it for ordinary differential equation models ..., and none that I know of for reduced flows." Check this against the QSSA / Michaelis–Menten identifiability and design literature before asserting it.
8. Prop 1: "there is a measurable map $g$ on $Y$, the identity on the slow coordinates and a relabelling of the fast ones". This is asserted without proof and is unnecessary. With the record being the slow variable, equality of laws follows from (eq:factor) directly, and K is decorative.
9. In the Opening, "The forward error ... is the backward error multiplied by a condition number" is a first-order local bound stated as an identity.
10. β is used both for backward error and for inverse temperature in (eq:bmw).

## 5. Conjecture 1: (a) theorem, (b) false, (c) open?

**Weights:**
- (b) false or vacuous as stated: 0.65;
- (c) open once repaired into a well-posed question: 0.25;
- (a) already a theorem in the response literature: 0.10.

**Example ⟦HAND; algebra re-derived once by a reviewer; not otherwise verified⟧**

Take an overdamped gradient system, so detailed balance holds:

U = −ε₀x²/2 + c x⁴/4 + (k/2)(y − a x²)², where y has mobility 1/ε.

1. The Gibbs x-marginal is ∝ exp(−β(−ε₀x²/2 + cx⁴/4)), independent of (a,k).
2. So the reduction is ρ = (ε₀, c), and the fibre is the pair (a,k).
3. Perturb by V = y. Completing the square:

   U − hy = (k/2)(y − ax² − h/k)² − h a x² − h²/2k.

4. The reduced linear coefficient becomes ε₀ + 2ha. The response of Q = x² is therefore ∝ a·∂_{ε₀}⟨x²⟩.
5. This response varies along the fibre, so it is not identified from the x-record, even under detailed balance. The Kubo form agrees: β d/ds⟨y(s)x²(t)⟩ ≈ a × (slow correlation).

**Caveat:** V = y moves ρ. It is "a function of the fast variables", but it is not "along ker Dρ".

**So the conjecture fails on either reading.**
- **Reading 1:** V is any fast-sector perturbation. Then the clauses "entropic term ... functional of the reduced record up to O(ε)" and "under detailed balance ... the response is identified from the record" are false.
- **Reading 2:** V is literally along ker Dρ (e.g. a shift of k). Then the stationary record law is unchanged (Prop 1), the total response of a flow observable is O(ε), and the split is vacuous.

**The underlying slip.** The conjecture conflates the unknown direction v ∈ ker I_obs with the perturbation V. Identifying the response is about whether R_QV(θ) is constant along the fibre. The slaving map h(·;θ) is fibre-dependent in every regime, so the gap comes from coarse-graining, not from broken detailed balance. The note half-says this itself.

**The true parts are suspected owned:**
- FRR violation of a slow observable measuring hidden fast dissipation (Wang–Kawaguchi–Sasa–Tang 2016; Harada–Sasa);
- slow response to fast-component perturbations (Lacorata–Vulpiani);
- reduced-subsystem response theory (Wouters–Lucarini).

**What remains open.** A well-posed residual would characterise the perturbations V for which ∂_v R_QV = O(ε) for every v ∈ ker Dρ. No statement of that form was found, but it has not yet been formulated either.

## 6. Most damaging prior-art item

**Majda–Gershgorin (2010, 2011a,b), as reported by Majda–Qi (J. Nonlinear Sci., "Improving Prediction Skill of Imperfect Turbulent Models through Statistical Response and Information Theory"; introduction read).**

Majda–Qi's introduction states:
- "equilibrium statistical fidelity is a necessary but not sufficient condition for imperfect model predictive skill";
- examples with perfect equilibrium fidelity show "the large intrinsic barrier for capturing the correct sensitivity to perturbed dynamics under imperfect models";
- Majda–Gershgorin 2011b links the FDT with empirical information theory to calibrate the response.

This is the note's §4 thesis (fit to reduced statistics ≠ correct interventional response; the FDT as the bridge), in print in climate science and uncredited. Marschak / Heckman (econometrics) and Rubenstein et al. 2017 (causal abstraction) are suspected owners of the same framing in two further fields.

**Read before any claim:**
- Majda–Gershgorin 2011a,b in full;
- Rubenstein et al. 2017;
- Heckman 2010;
- Wang et al. 2016.

**WHY.md:** whether a local view (the reduced record) fixes what acting on the world does is a genuine *unaskable joint question*, but the framing appears owned.

**Recommendation:**
- Claim neither §4.1 nor Conjecture 1.
- Retract the conjecture, or restate it against the example above.
- Reposition the note as exposition (Type 6) with the owners credited.

**Sources:**
- arXiv:1601.04463, 1804.08250, 1707.00819, 1110.6113, 2109.03957;
- NPG 14:681;
- Majda–Qi (math.purdue.edu/~qi117/publications/improve.pdf);
- NBER w16110; PMC3130312; PMC5010240.
