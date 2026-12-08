import sys, io
p = sys.argv[1]
s = io.open(p, encoding="utf-8").read()
def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:70])
    s = s.replace(old, new)
rep('''4.2-3); BROKEN 4 (F-2, 1.2-1, 2.2-2, R-2, the last in the receipts file); UNCLEAR 69; STYLE 29 (two of them single
points inside P1 and K-2), and two more STYLE points inside the list of cross-references.''',
'''4.2-3); BROKEN 4 (F-2, 1.2-1, 2.2-2, R-2, the last in the receipts file); UNCLEAR 69; STYLE 32 (27 entries of
their own, single points inside P1 and K-2, and three inside the list of cross-references). 109 in all.''')
rep('''4. **2.1-2.** The norm of class (T): on signed measures or in the units of the statistic.''',
'''4. **2.1-2, 2.1-4.** The norm of class (T): on signed measures or in the units of the statistic. Example C's
   Markov reduction: the scaling and the small parameter of its class.''')
rep('''8. **4.1-1.** A name for the noun "the reach".''',
'''8. **4.1-1.** What "the leak reaches g" means for a claim; a name for the noun "the reach".''')
rep('''2. **4.2-3.** l. 550 states the range condition on D_ker g; Limits has it, correctly, on w. A three-by-three case
   has D_ker g in the range and κ_g = ∞.''',
'''2. **4.2-3.** l. 550 states the range condition on D_ker g; Limits has it, correctly, on w. A three-by-three case
   has D_ker g in the range and κ_g = ∞ (by hand and by a script).''')
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
