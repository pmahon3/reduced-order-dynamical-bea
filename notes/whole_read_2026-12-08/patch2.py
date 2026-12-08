import sys, io
p = sys.argv[1]
s = io.open(p, encoding="utf-8").read()
def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:70])
    s = s.replace(old, new)

# P4
rep('''the sentence after the display, attached to "so". Replacement for the lead-in (it also defines I_𝒞, see 2.3-2):
"For the whole record, with $I_{\\mathcal{C}}(c)$ the Fisher information of $\\Lambda(c)$ in $c$, the chain rule gives
at $\\epsilon=0$, and the expansion of Definition~\\ref{def:classes}(A) for $\\epsilon>0$,". Or author's call: leave, since the
proof has it.''',
'''the sentence after the display, attached to "so". Replacement: put back, after the footnote at l. 335, the
sentence the pass cut, word for word: "In exact form, under that hypothesis, \\eqref{eq:fisher} is the chain rule for
Fisher information." Or author's call: leave, since the proof has it. (I_𝒞 is undefined at (12) either way: 2.3-2.)''')

# 2.3-2
rep('''the whole record. Replacement: see P4.''',
'''the whole record. Replacement: "For the whole record the Fisher information splits, with $I_{\\mathcal{C}}(c)$ the
Fisher information of $\\Lambda(c)$ in $c$, as".''')

# 1.4-6 (a)
rep('''- Author's call. (a) One sentence at l. 203: "With noise, 'the whole record' means a statistic of it whose
  binding function has $J^{\\top}J=I_1$ in the units of Definition~\\ref{def:cond}; $\\Theta_{\\unc}(y)$ is then, to
  first order, an information ellipsoid about the record's value." (b) State it as a convention in both places
  ("Let"), and drop "by (1)".''',
'''- Author's call; no replacement is offered as certain. (a) One sentence at l. 203 that says what the statistic
  is: "With noise, 'the whole record' means a statistic of it whose binding function has $J^{\\top}J=I_1$ in the
  units of Definition~\\ref{def:cond}." Θ_U(y) is then, to first order, a sublevel set of the information form,
  unbounded along the null space of I_1 (so not an ellipsoid at ε = 0); whether such a statistic exists where I_1 is
  singular is not argued here. (b) State it as a convention in both places ("Let"), and drop "by (1)".''')

# 2.1-4
rep('''order 1/δ (`notes/LEAK_CLASSES_RECAST_2026-12-05.md`, l. 143; not rechecked). Replacement: "…so (A) too for a
sampled record, in $\\epsilon=\\delta^{-2}$ with the other parameters fixed (Appendix~\\ref{app:exC})."''',
'''order 1/δ (`notes/LEAK_CLASSES_RECAST_2026-12-05.md`, l. 143; not rechecked). The script checks the size of the
spectrum's gap only, not its derivatives in θ and not a sampled record, so no replacement is offered as certain.
Author's call: name the scaling and the small parameter at l. 243, for instance "…so (A) too for a sampled record,
in $\\epsilon=\\delta^{-2}$ with the other parameters fixed (Appendix~\\ref{app:exC})", after checking the
derivatives.''')

# 2.2-3 label
rep('''fibres (solid)." Label in the figure: "fibres of $\\rho$; each $g\\in\\mathcal{A}_\\rho$ is constant on them".''',
'''fibres (solid)." Label in the figure: "fibres of $\\rho$; $g\\in\\mathcal{A}_\\rho$ is constant on each" (about
the length of the present label; whether it fits the panel needs a build).''')

# 4.1-1
rep('''- Replacement, after the cases display of l. 495: "The leak \\emph{reaches} $v$ where this is not zero: to first
  order, where $Lv\\neq0$ in \\eqref{eq:blocksJ}. It reaches a claim $g$ where $D_{\\ker}g\\,v\\neq0$ for such a $v$."
  For the noun, author's call: keep "the reach", or "the extent along the fibre".''',
'''- Replacement for a direction, after the cases display of l. 495: "The leak \\emph{reaches} $v$ where this is not
  zero: to first order, where $Lv\\neq0$ in \\eqref{eq:blocksJ}."
- For a claim, author's call. The paper's use at l. 550 goes by a range ("does not reach g" where D_ker g is
  outside it), and that is not "g varies along some v the leak reaches": with L = diag(1, 0), C = 0 and
  D_ker g = (1, 1) the leak reaches e_1, g varies along e_1, and D_ker g is outside the range ⟦HAND⟧. A wording
  that agrees with l. 550 and with Limits: "the leak reaches $g$ where $D_{\\ker}g\\neq0$ and $D_{\\ker}g\\,n=0$ for
  every $n$ with $Ln=0$".
- For the noun, author's call: keep "the reach", or "the extent along the fibre".''')

# 4.2-3 second route
rep('''  J^⊤J has the null vector (−εc, 0, 1), on which Dg is −εc ≠ 0: κ_g = ∞ (Lemma 1). The record resolves nothing of g
  at this order, although D_ker g is in the range.''',
'''  J^⊤J has the null vector (−εc, 0, 1), on which Dg is −εc ≠ 0: κ_g = ∞ (Lemma 1). The record resolves nothing of g
  at this order, although D_ker g is in the range. Second route, `scripts/case550.py` (ε = 0.1, c = 0.7): the
  eigenvalues of J^⊤J are 0, 0.01, 1.0049; along the null vector |Dg v| grows as 0.0698 t with v^⊤J^⊤Jv at
  rounding.''')

# cross-references paragraph
rep('''All 236 `\\ref` and `\\eqref` resolve (no "??" in the PDF; every target has its label), and each was read in its
sentence: each points at what the sentence says. None points at something cut or moved. Sections without a label
are named in words ("Limits" at l. 817, "Opening" at l. 698), correctly. The loose ones:''',
'''All 236 `\\ref` and `\\eqref` resolve (no "??" in the PDF; every target has its label). Each was printed with its
resolved number and its sentence (`~/.claude/jobs/898b1db8/tmp/wholeread/reflist.txt`) and the list read through:
each points at what its sentence says. None points at something cut or moved. Sections without a label are named
in words ("Limits" at l. 817, "Opening" at l. 698), correctly. The loose ones:
- l. 552, "(Conjecture 1, §A.2)", where every other pointer to the appendix reads "Appendix A.x". STYLE.
  Replacement: "Appendix~\\ref{app:exA}".''')
rep('''- Hard-coded section numbers: every one is a source's, inside a citation, except the bare "(§5.3)" at l. 658
  (4.4-1).''',
'''- Hard-coded section numbers: every one is a source's. All are inside a citation except three in prose: l. 161
  ("in the journal version, §2 and … §2.1, p. 421"), l. 251 ("In their §§4–5"), both marked as the source's, and
  the bare "(§5.3)" at l. 658, which is not (4.4-1).''')

# typesetting: Figure 2 labels
rep('''**T-3.** Pages 6, 12, 13, 15, 17, 18 and 23 were looked at as images:''',
'''**T-4. STYLE.** Figure 2, right panel (page 7, seen at 220 dpi): the curve φ′(𝒞) runs through the labels
"φ(Ψ(θ̂))" and "φ(Ψ(θ′))". In the left panel a dotted line ends in the label "level sets of g ∉ 𝒜_ρ". Replacement:
move the two labels off the curve (for instance `below right` to `right` with a shift, and `left` to
`above left`); not built here. Figure 1 (page 3) is clean.

**T-3.** Pages 3, 6, 7, 12, 13, 15, 17, 18 and 23 were looked at as images:''')

# not checked: figures
rep('''- Figures 1 and 2 were read in source, not as images; Figure 3 as an image.''',
'''- Figures 1, 2 and 3 were looked at as images; no change to a figure proposed here was built.''')

# counts
rep('''4.2-3); BROKEN 4 (F-2, 1.2-1, 2.2-2, R-2, the last in the receipts file); UNCLEAR 69; STYLE 28 (two of them single
points inside P1 and K-2).''',
'''4.2-3); BROKEN 4 (F-2, 1.2-1, 2.2-2, R-2, the last in the receipts file); UNCLEAR 69; STYLE 29 (two of them single
points inside P1 and K-2), and two more STYLE points inside the list of cross-references.''')

io.open(p, "w", encoding="utf-8").write(s)
print("ok")
