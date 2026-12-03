"""C11b: the hand counterexample through both functions of c11_formula.py.
W1 = <e1,e2,e3>, W2 = <e1,e4>, W3 = <e1> in R^4.  Expected: counts say yes, generic test says no."""
import numpy as np
src = open("c11_formula.py").read().split("def rand_subspace")[0]
ns = {}; exec(src, ns)
e = np.eye(4)
Bs = [e[[0, 1, 2]], e[[0, 3]], e[[0]]]
print("generic test:", ns["has_tc"](Bs, tries=50), " counting criterion:", ns["criterion"](Bs))
