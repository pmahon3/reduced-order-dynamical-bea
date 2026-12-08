reviewed: false

# Scout: prior art for the transformation cost (2026-12-07)

Object: Psi : Theta -> laws, distance d. cost(phi) = sup_theta d(Psi(theta), Psi(phi(theta))). Subadditive under composition, equal on inverses, zero on id, zero when Psi = Lambda o rho and phi preserves fibres of rho.
Searches: 12 web searches, 7 full-text reads (PDFs extracted locally with pdftotext). Torgersen 1991, Le Cam 1964/1986, Andrews-Cheng, Stock-Wright were NOT opened this session.

## 0. Own-hand fact worth knowing before the homes (HAND, unverified by Lean)

For d = TV, Mariucci Property 3.1 (below) gives, for the experiment E = (P_theta) and the re-indexed E_phi = (P_{phi(theta)}) on the same sample space: Delta(E, E_phi) <= sup_theta TV(P_theta, P_{phi theta}) = cost_TV(phi). So cost_TV(phi) is the Property-3.1 upper bound on the Le Cam distance between E and its re-indexing. The kernel-optimised version delta_K(phi) = inf_K sup_theta ||K P_theta - P_{phi theta}|| is also subadditive (the same kernel works for E_psi vs E_{phi psi}, because the sup over psi(Theta) is at most the sup over Theta) and is <= cost. Not found stated in any source read. Keep as HAND.

## 1. Le Cam deficiency, Delta-distance

- Source: Mariucci, "Le Cam theory on the comparison of statistical models", arXiv:1605.03301. [READ, full text extracted]
- Def. 2.5: delta(P1,P2) = inf_T sup_theta ||T P_{1,theta} - P_{2,theta}||_TV, same Theta, T over Markov kernels. Def. 2.6: Delta = max of the two; "pseudo-metric", triangle inequality holds, Delta=0 does not imply equal.
- Property 3.1: same sample space, Delta_0 := sup_theta ||P_{1,theta} - P_{2,theta}||_TV; then Delta <= Delta_0. This is the exact sup-over-theta bound asked about.
- Def. 3.13: asymptotic sufficiency via Delta(P_n, P_n restricted to subalgebra) -> 0. Section 3.2. This is the approximate-sufficiency form in this source.
- Reparametrisation of Theta by a map: not discussed in this source (my reading of the text; the page fetch also reported none).
- Verdict: NEIGHBOUR, with the cost as a pointwise, kernel-free, per-transformation analogue of Delta_0 (see section 0). Cost of TV type is not Delta, and Delta is not a cost of a map phi.
- Must cite: Le Cam deficiency/Delta-distance (Mariucci Def. 2.5-2.6, Property 3.1; primary: Le Cam 1986, Torgersen 1991, unopened) for the sup-TV bound and the pseudo-metric; Le Cam 1964 for approximate sufficiency (title and venue confirmed by snippet: Ann. Math. Statist. 35, 1419-1455; content unread).
- Torgersen, Comparison of Statistical Experiments (1991): [NOT OPENED]. Whether it treats an experiment re-indexed by a map of Theta is unconfirmed. Zhu et al. (arXiv:2611.02914, Nov 2026, [SNIPPET]) cite Torgersen and Le Cam 1964 for reduced experiments; they say their quantity is "unlike deficiency"; NEIGHBOUR on "reduction", about minimax risk of reduced Gaussian experiments, not parameter transformations.

## 2. Approximate invariance / equivariance in ML

- Wang, Walters, Yu, "Approximately Equivariant Networks for Imperfectly Symmetric Dynamics", ICML 2022, arXiv:2201.11969. [READ, Sec. 2 and Def. 2.1]
- Def. 2.1: f is epsilon-approximately G-equivariant if ||f(rho_X(g)x) - rho_Y(g) f(x)|| <= epsilon "for any g". Sup over inputs, uniform over g; epsilon=0 recovers strict equivariance. With trivial action on Y this is epsilon-approximate G-invariance of f: with f=Psi, Y = laws, this is sup_{g in G} cost(g) <= epsilon. The same object, as a bound over the whole group rather than a cost per element.
- Composition: this source states only that exact equivariance is closed under composition; no approximate composition bound seen in the text.
- Assaad et al., "VN-Transformer", TMLR 2023, arXiv:2206.04176. [READ, Lemma 2 and Prop. in App. C]
- Lemma 2: f eps_f-approx. equivariant, g eps_g-approx. equivariant and L_g-Lipschitz => g o f is (L_g eps_f + eps_g)-approx. equivariant. The multi-layer version has the Lipschitz stretch. So a subadditive-under-composition error is stated, in the form with Lipschitz factor, for maps on one side.
- Difference: these compose maps f (the model); the cost composes transformations phi of the parameter space acting on a fixed Psi, where subadditivity needs no Lipschitz factor because the sup runs over all of Theta and d is a metric. (HAND: d(Psi theta, Psi phi psi theta) <= d(Psi theta, Psi psi theta) + d(Psi psi theta, Psi phi (psi theta)) <= cost psi + cost phi.)
- Petrache and Trivedi, arXiv:2305.17592 [SNIPPET]: approximation-generalisation under approximate equivariance; model and data equivariance error. Not opened.
- Verdict: OWNS IN KIND the definition "epsilon-approximate invariance of Psi under a group" (uniform over inputs, g); does not state the per-element length, the inverse symmetry, or the fibre/reduction reading. NEIGHBOUR for subadditivity (Lemma 2 is its relative).
- Must cite: Wang-Walters-Yu Def. 2.1 for epsilon-approximate equivariance/invariance; Assaad et al. Lemma 2 for error under composition.

## 3. Norms and lengths on groups

- Burago, Ivanov, Polterovich, "Conjugation-invariant norms on groups of geometric origin", Adv. Stud. Pure Math. 52 (2008), arXiv:0710.1412. [READ, Sec. 1.1 via ar5iv, partial]
- Sec. 1.1: a conjugation-invariant norm nu: G -> [0,inf): nu(1)=0, nu(g^-1)=nu(g), triangle nu(gh)<=nu(g)+nu(h), conjugation invariance, positivity off identity. Dropping positivity gives a pseudo-norm; "the set of all elements with vanishing pseudo-norm forms a normal subgroup" (paraphrase; pseudo-norm kernel = normal subgroup). Examples there: fragmentation norm (Ex. 1.14), support-volume (Ex. 1.19), Hofer (Ex. 1.21). No sup-displacement/C^0 norm in the text read.
- Difference: the cost is a pseudo-length, not conjugation-invariant in general (conjugating by chi gives sup d(Psi theta, Psi chi phi chi^-1 theta), a different displacement unless chi is an isometry of the pulled-back pseudometric rho(theta,theta') = d(Psi theta, Psi theta')). Its axioms (id, inverse, triangle) are the first three. Its kernel is a subgroup (not obtained from conjugation invariance, so not necessarily normal); HAND.
- Sup-displacement: cost(phi) = sup_theta rho(theta, phi theta), the uniform distance of phi from the identity for the pseudometric rho. The uniform / sup-metric on maps of a metric space is standard (snippet-level only: arXiv:1203.4028 mentions a uniform topology on homeomorphism groups; not opened). The identity-distance of the uniform metric on a group of bijections is a length with zero set = {maps with rho(theta, phi theta)=0 for all theta}, i.e. the maps preserving fibres of Psi (when d separates laws). That kernel is standard in the trivial sense; I did not find it stated as "the exact-symmetry group".
- Verdict: NEIGHBOUR (framework: pseudo-norm, kernel is a subgroup). A note should call the cost a length / pseudo-norm and cite BIP Sec. 1.1 for the axioms, not claim the axioms are new.
- Must cite: BIP 2008 Sec. 1.1 for norm/pseudo-norm axioms.

## 4. Identifiability with tolerance

- Yatracos, "Selection of data-generating experiments, identifiability and expected p-values", preprint (Tsinghua YMSC download; arXiv not located). [READ, Sec. 3 partial]
- Def. 3.3: theta discriminated from theta* when rho~(F_theta, F_theta*) > 0 for a strong probability distance; "the larger the distance ... the better the discrimination"; Def. 3.4 EDI = mean KS p-value over M sample pairs. Identifiable if discriminated from all theta*. This is a graded, distance-based identifiability, with d between output laws. No transformations, no group, no composition. NEIGHBOUR.
- Li, Mueller, Shu, Pearl, "Epsilon-identifiability of causal quantities", arXiv:2301.12022 [SNIPPET]: tolerance on the target quantity, not on a distance between laws. NEIGHBOUR (different object).
- Coatanhay and Dremeau, arXiv:2609.29260 (Sept 2026) [READ-abstract]: a regular model converging to a limit where a sign becomes identifiable only up to a reflection; Hellinger embedding, "weak unfolding" of an exact symmetry quotient. A neighbour on exact symmetry -> approximate (displacement two-jet along the fibre), reflection only; asymptotic regimes. Closest in spirit to "cost of order eps times displacement"; NEIGHBOUR. Worth opening to compare displacement formula.
- Maclaren, Nicholson, et al., arXiv:2502.04867 [READ-abstract]: invariant image reparameterisation; models with weakly informed combinations. Maclaren and Nicholson 2019 (shelf) NEIGHBOUR.
- Weak identification: Andrews and Cheng, Econometrica 80 (2012), on shelf (refs.bib andrews2012; Table I, D1-D3, Thm 3.2 read earlier by the user's notes). Weak identification is local-to-unidentified asymptotics in a parameter, not a sup-distance cost of a transformation. NEIGHBOUR, not re-read this session. Stock and Wright 2000 [NOT OPENED].
- Sloppy models: Transtrum et al. 2015 (shelf) and the premetric snippet (search result: a KL-premetric on Theta compared with a reference metric; paper not identified). NEIGHBOUR. "Sloppiness as approximate symmetry" stated as such: NOT FOUND.
- Must cite: Yatracos (graded discrimination by distance) and Andrews-Cheng, as the lines the tolerance reading continues.

## 5. Partial identification with a misspecification radius

- Bonhomme and Weidner, "Minimizing sensitivity to model misspecification", Quant. Econ. 13 (2022) 907-954, arXiv:1807.02161. [READ-abstract] Local asymptotics; minimax MSE in a neighbourhood of a reference model; neighbourhood size calibrated by model detection error. Neighbourhood in a divergence, not a transformation of Theta. NEIGHBOUR for "claims whose condition number times uncertainty is below a tolerance".
- Armstrong and Kolesar, "Sensitivity analysis using approximate moment condition models", Quant. Econ. 2021, arXiv:1808.07387. [READ-abstract/snippet] CIs widened by worst-case misspecification M within a set; plot as a function of M. NEIGHBOUR (same logic: tolerance parameter, report as a function of it).
- Molinari, "Microeconometrics with partial identification" (Handbook; on the shelf as a text extraction) not re-read.
- Verdict: no source found defining a graded class of claims {g : kappa_g <= K}. NEIGHBOURS only.

## 6. Not found stated (as a statement)

1. The per-element cost cost(phi) = sup_theta d(Psi theta, Psi phi theta) named as a length or "equivariance/invariance error of a single transformation", with id, inverse and subadditivity under composition. Wang et al. have the sup form for the whole group; BIP have the axioms; Assaad et al. have composition with a Lipschitz factor for maps.
2. The zero set as the "exact symmetry group of the model" in the identifiability sense stated with a tolerance filtration {cost <= epsilon} (this is not a group for epsilon>0: closed under inverse, not under composition; it is a symmetric subset, closed up to 2 epsilon). Not found stated.
3. Fibre-preserving transformations of a reduction rho forming the cost-zero set when Psi = Lambda o rho. This is elementary (HAND); not located as a named fact.
4. cost of order eps times fibre displacement under an eps-approximate reduction: no source found; Coatanhay and Dremeau is the nearest.
5. Re-indexing of an experiment by a map of Theta in Le Cam/Torgersen: not found in Mariucci; Torgersen unopened.
6. Kernel-optimised version delta_K(phi) (section 0): not found.

Honest overall status: no source found that owns the cost. OWNS IN KIND only for the definition "approximate invariance of Psi under G" (Wang et al., ML). The risk of an owner existing in the unopened Le Cam/Torgersen texts is open: Torgersen is the single most likely place.

## 7. Two reads

1. Torgersen 1991 and Le Cam 1986 (Asymptotic Methods in Statistical Decision Theory), chapters on deficiency, invariance and reparametrisation: the likely home of any "experiment E vs E o phi" statement and of invariant/approximately invariant experiments. Library request goes through the user (SFU).
2. Wang, Walters, Yu 2022 in full plus Assaad et al. App. C (composition of errors): the nearest stated ML analogue; open for the exact claim on composition and whether the error is per element or per group. Alternative if only open-access: Coatanhay and Dremeau arXiv:2609.29260 full text for the displacement jet near an emergent symmetry.
