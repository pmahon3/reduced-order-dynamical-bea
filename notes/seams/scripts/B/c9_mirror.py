"""C9: mirror-pair construction.  Bands |b - P_k(a)| <= 1/2 with P_{2i-1} = q_i/2, P_{2i} = -q_i/2,
q_i(a) = (a - m_i)^2 - 1 - delta.  Hand claim: the family fails at a iff max_i |q_i(a)| > 1; the sets
G_i = {|q_i| <= 1} are 'annuli' around m_i whose holes (dips) tile a segment, so every index is essential.
Independent check: the exact envelope test of c8 on the bands themselves (no use of the mirror structure)."""
import itertools, sys, numpy as np
sys.argv = [sys.argv[0], "0"] + sys.argv[1:]
src = open("c8_construct.py").read().split("GRID = np.linspace")[0]
ns = {}; exec(src, ns); env_min = ns["env_min"]

for m in [int(x) for x in sys.argv[2].split(",")]:
    q = 1.9 * (m - 1.5) + 1  # R/r inside the window (1.9(m-2)+1, 1.9(m-1)+1]
    delta = 2.0 / (q * q - 1)
    r = np.sqrt(delta)
    centres = np.array([2 * r * i * 0.95 for i in range(m)])
    P = []
    for mi in centres:
        qi = np.array([1.0, -2 * mi, mi * mi - 1 - delta])
        P += [qi / 2, -qi / 2]
    P = np.array(P); U = np.full(2 * m, 0.5); n = 2 * m
    full, lead = env_min(P, U, range(n))
    subs = [env_min(P, U, T)[0] for T in itertools.combinations(range(n), n - 1)]
    print(f"n={n} (m={m}, delta={delta:.4f}): all n bands: envelope min {full:+.3e}, leading coeff {lead:+.2f}; "
          f"(n-1)-subfamilies: max envelope min {max(subs):+.3e}  ->  missing face of size {n}: "
          f"{full > 0 and lead > 0 and max(subs) <= 0}", flush=True)
