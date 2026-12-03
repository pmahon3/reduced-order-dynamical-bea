"""Numeric check of Proposition 4 restated with a generic kernel block K.

J^T J = [[A, eps C^T], [eps C, K]], S = K - eps^2 C A^{-1} C^T,
kappa_g^2 = sup{ (Dg v)^2 : v^T M v <= 1 } = Dg M^{-1} Dg^T
          = Dc A^{-1} Dc^T + w S^{-1} w^T,  w = Dk - eps Dc A^{-1} C^T.
Checks, on random blocks:
 1. the split formula against Dg M^{-1} Dg^T, the attained maximiser and 20000 random feasible directions;
 2. Dk = 0: equals Dc (A - eps^2 C^T K^{-1} C)^{-1} Dc^T, >= Dc A^{-1} Dc^T, equality iff Dc A^{-1} C^T = 0;
 3. coarse row K = eps^2 L: eps*kappa_g -> sqrt(Dk Lperp^{-1} Dk^T), Lperp = L - C A^{-1} C^T;
    continuous row K = eps L_f: sqrt(eps)*kappa_g -> sqrt(Dk L_f^{-1} Dk^T);
 4. E factorisation J^T J = E diag(A, S) E^T, Dg E^{-T} = (Dc, w);
 5. reach: projection of {v^T M v <= r^2} on the kernel coordinates is {k^T S k <= r^2};
 6. focused information criterion: tau0^2 + omega^T Q omega with Q = (M^{-1})_kk = S^{-1}, omega = -w^T.
"""
import numpy as np

rng = np.random.default_rng(20261203)

def spd(n):
    X = rng.standard_normal((n, n))
    return X @ X.T + 0.5 * np.eye(n)

def blocks(p, q, eps, kind):
    A = spd(p)
    C = rng.standard_normal((q, p))
    if kind == 'coarse':
        # L chosen so that Lperp = L - C A^-1 C^T is positive definite
        Lperp = spd(q)
        L = Lperp + C @ np.linalg.solve(A, C.T)
        K = eps**2 * L
        return A, C, K, dict(L=L, Lperp=Lperp)
    elif kind == 'cont':
        Lf = spd(q)
        K = eps * Lf
        return A, C, K, dict(Lf=Lf)
    else:
        S = spd(q)
        K = S + eps**2 * C @ np.linalg.solve(A, C.T)
        return A, C, K, {}

def assemble(A, C, K, eps):
    return np.block([[A, eps * C.T], [eps * C, K]])

maxrel = {k: 0.0 for k in ['split', 'sup', 'dk0', 'Efac', 'reach', 'fic']}
ineq_ok = True
skipped = 0
sup_violated = 0
eq_case_ok = True
for trial in range(300):
    p, q = rng.integers(1, 4), rng.integers(1, 4)
    eps = 10 ** rng.uniform(-2, 0)
    kind = ['coarse', 'cont', 'generic'][trial % 3]
    A, C, K, extra = blocks(p, q, eps, kind)
    M = assemble(A, C, K, eps)
    S = K - eps**2 * C @ np.linalg.solve(A, C.T)
    if np.linalg.eigvalsh(S).min() <= 0:
        skipped += 1
        continue
    Dc = rng.standard_normal(p); Dk = rng.standard_normal(q)
    Dg = np.concatenate([Dc, Dk])
    w = Dk - eps * Dc @ np.linalg.solve(A, C.T)
    k2_inv = Dg @ np.linalg.solve(M, Dg)
    k2_split = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.solve(S, w)
    maxrel['split'] = max(maxrel['split'], abs(k2_inv - k2_split) / k2_inv)
    # direct sup, on a subset: attained maximiser and random feasible directions with v^T M v = 1
    if trial < 90:
        Lc = np.linalg.cholesky(M)
        U = rng.standard_normal((20000, p + q)); U /= np.linalg.norm(U, axis=1)[:, None]
        V = np.linalg.solve(Lc.T, U.T).T                  # v^T M v = 1
        rand_max = (V @ Dg).max()
        vstar = np.linalg.solve(M, Dg); vstar /= np.sqrt(vstar @ M @ vstar)
        attained = Dg @ vstar
        if rand_max > np.sqrt(k2_split) * (1 + 1e-12):
            sup_violated += 1
        maxrel['sup'] = max(maxrel['sup'], abs(attained**2 - k2_split) / k2_split)
    # Dk = 0
    Dg0 = np.concatenate([Dc, np.zeros(q)])
    k2_0 = Dg0 @ np.linalg.solve(M, Dg0)
    alt = Dc @ np.linalg.solve(A - eps**2 * C.T @ np.linalg.solve(K, C), Dc)
    maxrel['dk0'] = max(maxrel['dk0'], abs(k2_0 - alt) / alt)
    if k2_0 < Dc @ np.linalg.solve(A, Dc) - 1e-12:
        ineq_ok = False
    # E factorisation
    E = np.block([[np.eye(p), np.zeros((p, q))], [eps * C @ np.linalg.inv(A), np.eye(q)]])
    D = np.block([[A, np.zeros((p, q))], [np.zeros((q, p)), S]])
    maxrel['Efac'] = max(maxrel['Efac'], np.abs(E @ D @ E.T - M).max() / np.abs(M).max())
    DgE = Dg @ np.linalg.inv(E.T)
    maxrel['Efac'] = max(maxrel['Efac'], np.abs(DgE - np.concatenate([Dc, w])).max())
    # reach: projection of ellipsoid on kernel coordinates; support function in direction e
    e = rng.standard_normal(q)
    Minv = np.linalg.inv(M)
    supp_proj = np.sqrt(e @ Minv[p:, p:] @ e)          # max e.k over v^T M v <= 1
    supp_S = np.sqrt(e @ np.linalg.solve(S, e))        # max e.k over k^T S k <= 1
    maxrel['reach'] = max(maxrel['reach'], abs(supp_proj - supp_S) / supp_S)
    # FIC
    Q = Minv[p:, p:]
    omega = -w
    fic = Dc @ np.linalg.solve(A, Dc) + omega @ Q @ omega
    maxrel['fic'] = max(maxrel['fic'], abs(fic - k2_split) / k2_split)

# equality case: Dc A^-1 C^T = 0
for trial in range(50):
    p, q = 3, 2
    A, C, K, _ = blocks(p, q, 0.3, 'generic')
    # pick Dc with Dc A^-1 C^T = 0: Dc = A n with C n = 0 ... n in ker C
    _, _, Vt = np.linalg.svd(C)
    n = Vt[-1]
    Dc = A @ n
    assert np.allclose(Dc @ np.linalg.solve(A, C.T), 0)
    M = assemble(A, C, K, 0.3)
    Dg0 = np.concatenate([Dc, np.zeros(q)])
    if abs(Dg0 @ np.linalg.solve(M, Dg0) - Dc @ np.linalg.solve(A, Dc)) > 1e-10:
        eq_case_ok = False

# limits
print('limits as eps -> 0 (blocks held fixed):')
p, q = 2, 2
A = spd(p); C = rng.standard_normal((q, p)); Lperp = spd(q)
L = Lperp + C @ np.linalg.solve(A, C.T); Lf = spd(q)
Dc = rng.standard_normal(p); Dk = rng.standard_normal(q)
Dg = np.concatenate([Dc, Dk])
target_c = np.sqrt(Dk @ np.linalg.solve(Lperp, Dk))
target_f = np.sqrt(Dk @ np.linalg.solve(Lf, Dk))
for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
    kc = np.sqrt(Dg @ np.linalg.solve(assemble(A, C, eps**2 * L, eps), Dg))
    kf = np.sqrt(Dg @ np.linalg.solve(assemble(A, C, eps * Lf, eps), Dg))
    print(f'  eps={eps:.0e}  coarse eps*kappa/c_g = {eps*kc/target_c:.6f}   '
          f'continuous sqrt(eps)*kappa/c_g = {np.sqrt(eps)*kf/target_f:.6f}')

print('max relative discrepancies:', {k: f'{v:.1e}' for k, v in maxrel.items()})
print('random feasible v exceeding the split value:', sup_violated)
print('trials skipped (S not positive definite):', skipped)
print('Dk=0 value >= reduced value in all trials:', ineq_ok)
print('equality when Dc A^-1 C^T = 0:', eq_case_ok)

# Option (b): Proposition 4 as written, fed L := K / eps^2, reproduces the generic formula
maxdiff = 0.0
for trial in range(200):
    p, q = rng.integers(1, 4), rng.integers(1, 4)
    eps = 10 ** rng.uniform(-2, 0)
    A = spd(p); C = rng.standard_normal((q, p)); S = spd(q)
    K = S + eps**2 * C @ np.linalg.solve(A, C.T)
    L = K / eps**2
    Lperp = L - C @ np.linalg.solve(A, C.T)
    Dc = rng.standard_normal(p); Dk = rng.standard_normal(q)
    w = Dk - eps * Dc @ np.linalg.solve(A, C.T)
    as_written = Dc @ np.linalg.solve(A, Dc) + eps**-2 * w @ np.linalg.solve(Lperp, w)
    generic = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.solve(S, w)
    maxdiff = max(maxdiff, abs(as_written - generic) / generic)
    # continuous row: K = eps L_f, so L = L_f/eps and eps^2 L_perp = eps L_fperp
    Lf = K / eps
    Lfperp = Lf - eps * C @ np.linalg.solve(A, C.T)
    cont = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.solve(Lfperp, w) / eps
    maxdiff = max(maxdiff, abs(cont - generic) / generic)
    # Dk = 0 in the continuous row: Dc (A - eps C^T Lf^-1 C)^-1 Dc^T
    M = np.block([[A, eps * C.T], [eps * C, K]])
    Dg0 = np.concatenate([Dc, np.zeros(q)])
    v0 = Dg0 @ np.linalg.solve(M, Dg0)
    alt = Dc @ np.linalg.solve(A - eps * C.T @ np.linalg.solve(Lf, C), Dc)
    maxdiff = max(maxdiff, abs(v0 - alt) / alt)
print('option (b): eq:split with L = K/eps^2, continuous-row display, Dk=0 continuous value; max rel diff', f'{maxdiff:.1e}')

# singular S: kappa_g finite iff w n = 0 for n in ker S, and then the split with pseudo-inverse
viol = 0; maxrel_sing = 0.0
for trial in range(100):
    p, q = 2, 3
    eps = 10 ** rng.uniform(-2, 0)
    A = spd(p); C = rng.standard_normal((q, p))
    X = rng.standard_normal((q, q - 1)); S = X @ X.T            # rank q-1
    n = np.linalg.svd(S)[2][-1]
    K = S + eps**2 * C @ np.linalg.solve(A, C.T)
    M = np.block([[A, eps * C.T], [eps * C, K]])
    Dc = rng.standard_normal(p)
    # choose Dk so that w n = 0: w = Dk - eps Dc A^-1 C^T; project a random w off n
    w = rng.standard_normal(q); w -= (w @ n) * n
    Dk = w + eps * Dc @ np.linalg.solve(A, C.T)
    Dg = np.concatenate([Dc, Dk])
    split = Dc @ np.linalg.solve(A, Dc) + w @ np.linalg.pinv(S) @ w
    # sup over v^T M v <= 1 restricted to range: use pinv of M (Dg in range of M)
    sup = Dg @ np.linalg.pinv(M) @ Dg
    maxrel_sing = max(maxrel_sing, abs(sup - split) / split)
    # with w n != 0 the sup is infinite: direction along E^-T(0, n) has M-norm 0 and Dg != 0
    Dg_bad = np.concatenate([Dc, Dk + n])
    E = np.block([[np.eye(p), np.zeros((p, q))], [eps * C @ np.linalg.inv(A), np.eye(q)]])
    v = np.linalg.solve(E.T, np.concatenate([np.zeros(p), n]))
    if not (abs(v @ M @ v) < 1e-10 and abs(Dg_bad @ v) > 1e-6):
        viol += 1
print('singular S: split with pseudo-inverse vs sup, max rel diff', f'{maxrel_sing:.1e}', '; null-direction failures', viol)
