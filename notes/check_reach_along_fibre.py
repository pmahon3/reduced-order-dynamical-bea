"""How far the compatible set reaches along the fibres (the first limit of Proposition 4, in the Limits section).

Claim (first order, by hand): with J^T J = [[A, eps C^T], [eps C, eps^2 L]] in coordinates (c, k), the ellipsoid
{d : d^T (J^T J) d <= 1} projects onto the fibre coordinates k as {dk : eps^2 dk^T L_perp dk <= 1}, where
L_perp = L - C A^{-1} C^T. The reduced coefficients c are free to compensate, which is why the matrix is L_perp
and not L. So two models within the tolerance of the data differ along the fibres by dk with
eps * |L_perp^(1/2) dk| <= 2 tol.

Check: for random positive definite blocks and a random unit direction n in k, the largest n.dk over the
ellipsoid is sqrt(n^T (M^{-1})_kk n). Compare it with the L_perp form and with the L form.

Run:  python3 -I notes/check_reach_along_fibre.py
"""
import numpy as np

rng = np.random.default_rng(3)
worst_perp = 0.0
worst_L = 0.0
cases = 200
for _ in range(cases):
    p, q = rng.integers(1, 4), rng.integers(1, 4)           # numbers of reduced coefficients and fibre coordinates
    eps = 10 ** rng.uniform(-3, -0.5)
    B = rng.standard_normal((p + q + 3, p + q))
    G = B.T @ B                                             # a positive definite Gram matrix: the blocks at eps = 1
    A, C, L = G[:p, :p], G[p:, :p], G[p:, p:]
    M = np.block([[A, eps * C.T], [eps * C, eps ** 2 * L]])   # J^T J with the leak
    L_perp = L - C @ np.linalg.solve(A, C.T)
    n = rng.standard_normal(q)
    n /= np.linalg.norm(n)
    reach = np.sqrt(n @ np.linalg.inv(M)[p:, p:] @ n)       # largest n.dk over {d^T M d <= 1}, with c free
    with_perp = np.sqrt(n @ np.linalg.solve(L_perp, n)) / eps
    with_L = np.sqrt(n @ np.linalg.solve(L, n)) / eps
    worst_perp = max(worst_perp, abs(reach - with_perp) / reach)
    worst_L = max(worst_L, abs(reach - with_L) / reach)

print(f"{cases} random cases")
print(f"largest relative gap to the L_perp form: {worst_perp:.1e}")
print(f"largest relative gap to the L form:      {worst_L:.2f}")
