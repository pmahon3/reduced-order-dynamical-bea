reviewed: false

# Hostile check: `core.tex` §"Across a time-scale separation" (ll. 603–638) and §"Out of equilibrium" (ll. 639–652)

Date 2026-11-23. Fresh checker, own algebra plus numerics; scripts and raw output are in the appendix. No existing file was edited.

Conventions. The generator is L = b·∇ + D:∇², so j = b p − D∇p, ν_s = j/p = b − D∇log p. The dynamic score is B_d = K_d^*π/π (prop:projection). The static score is s_d = ∂_h log π_h. The time-reversed drift is b̃ = −b + 2D∇log p. **b\* := 2ν_s − b = −b̃** is Nelson's mean *backward* velocity.

---

## Passage 1: prop:avg and the sentences after it. Verdict: PARTLY

### (a) Formula and hypotheses
- **Formula correct.** At fixed x, d/dh ∫F e^{−β(U−hV)} / ∫e^{−β(U−hV)} at h=0 equals β Cov_{ν_x}(F,V). This is a one-line quotient derivative. Numerically it matches finite differences of the averaged drift exactly (case 2: 0.55769, 0.53241, 0.46891 at x = 0, 1, 2).
- **It matches the full system.** I solved the full 2-d Fokker–Planck equation on a grid (Markov-chain discretisation), with slow noise, at h = ±10⁻³. The derivative of the x-marginal converges to the prediction from the 1-d averaged slow SDE with drift F̄_h. The error is linear in ε:

  | system | ε = 0.1 | 0.03 | 0.01 | 0.003 |
  |---|---|---|---|---|
  | Example A, noisy fast sector, push on y's rest position (V = y − ax², β = 1/s²) | 0.268 | 0.103 | 0.038 | 0.012 |
  | non-Gaussian fast well (U = z⁴/4 + k(z−x)²/2, F = x − x³ + bz, V = z) | 0.042 | 0.014 | 0.0047 | 0.0015 |

  Entries are the max relative error of dπ_x/dh. The ⟨x²⟩ response in Example A is −0.59468 direct against −0.59497 predicted at ε = 0.003.
- **Hypotheses are not quite sufficient for the sentence that follows.** The displayed formula is the h-derivative of the *averaged drift*. It becomes a statement about the record's law (eq:reducedeffect) only under unstated conditions:
  1. the slow variable carries noise, so that a record stationary law exists (Example A as written at l. 79 has none);
  2. the slow diffusion is independent of z and of h;
  3. the tilt acts at the fast rate (U is the ε⁻¹-scaled potential);
  4. ε → 0 and d/dh commute. This holds in both test cases above but is not proved.
- **The "iff" clause (l. 611).**
  - With one slow dimension and constant slow noise D_x, the law determines the drift: ∂_hF̄ = D_x ∂_x E[s_d | x]. The iff is then correct provided D_x is itself a reduced coefficient.
  - With several slow dimensions, a drift change that is p̄-divergence-free, ∇·(p̄ δF̄) = 0, does not move the law. Then "if" holds and "only if" fails for P_θd.

### (b) Is "the projected score at ε = 0" (l. 616) B̂_d, the conditional static score, or neither? **Neither.**
- **Not B̂_d.** For the fast tilt, K_d = ε⁻¹ ∂_zV ∂_z. Then K_d^*π = −ε⁻¹ ∂_z(∂_zV π), and with π(z|x) = ν_x + O(ε),

  B_d = −ε⁻¹[∂_z²V − β ∂_zU ∂_zV] + O(1) = −(β/ε) L₀V + O(1),

  where L₀ = β⁻¹∂_z² − ∂_zU ∂_z. This is O(1/ε) and has zero ν_x-mean. It is a random variable, not the function x ↦ β Cov(F,V).
- **Not the conditional static score.** At ε = 0, π_h = p̄_h(x) ν_x^h(z). So s_d = ∂_h log p̄_h(x) + β(V − E_{ν_x}V), and

  E[s_d | x] = ∂_h log p̄_h(x) = D_x⁻¹ ∫^x β Cov_{ν_{x'}}(F,V) dx' − const (one slow dimension).

  In Example A this is −b x²/(2D_x) + c, which is even in x. β Cov = −b x is odd. The grid at ε = 0.003 gives E[s_d|x] = +0.889, +0.639, −1.338 at x = 0, ±0.5, ±1.5. The integral formula gives +0.895, +0.645, −1.355. β Cov gives 0, ∓0.5, ∓1.5.
- **What β Cov_{ν_x}(F,V) actually is:** the shift of the averaged drift. Equivalently, it is the ν_x-covariance of the slow field F with the *fast* static score β(V − E_{ν_x}V).

### (c) Is "conditional covariance" the right name?
- **Yes for the formula, with a missing factor β_th.** At ε = 0 the conditional law of z given x is ν_x, so β Cov(F,V | X = x) is a correct name.
- **No for the object it is attached to.** l. 611 calls it "the reduced effect of d", which by eq:reducedeffect is P_θd, a change of law. It is the drift shift ∂_hF̄, the quantity Δ_d expands. **This is true but names the wrong object.**

### (d) Stiff-well limit (l. 616)
- **Correct as a limit:** β Cov → ∂_zF (∂_z²U)⁻¹ ∂_zV as β → ∞.
- **Exact** for quadratic U with F linear in z (Example A).
- **Non-Gaussian check** (case 2 fast law, β Cov against the stiff formula):

  | β | x = 0: β Cov | x = 0: stiff | x = 1: β Cov | x = 1: stiff |
  |---|---|---|---|---|
  | 1 | 0.558 | 2.000 | 0.532 | 0.648 |
  | 10 | 1.231 | 2.000 | 0.750 | 0.648 |
  | 100 | 1.813 | 2.000 | 0.662 | 0.648 |
  | 1000 | 1.977 | 2.000 | 0.649 | 0.648 |

  The approach is slow (rate ~β^{-1/2}) at x = 0, where the well is quartic-dominated.
- Example A: −b x, as stated.

### Sentences, with minimal corrections
- **l. 611**, "so at ε = 0 the reduced effect of d is the conditional covariance of the slow field with the perturbation". *True but names the wrong object, and drops β.*
  → "so at ε = 0 the averaged slow drift shifts by β_th times the conditional covariance of the slow field with the perturbation. With one slow coordinate and slow noise D_x independent of z and h, the reduced effect is P_θd = p̄(x)[D_x⁻¹∫^x β_th Cov_{ν_{x'}}(F,V)dx' − const]."
- **l. 611**, "identified from the record iff x ↦ Cov_{ν_x}(F,V) depends on θ only through ρ(θ)". *True for one slow dimension with D_x reduced. Only "if" in general.*
  → add "(one slow coordinate, D_x a reduced coefficient; in higher slow dimension 'if' only)".
- **l. 616**, "The projected score at ε = 0 is the conditional covariance under ν_x." *False.* Neither B̂_d nor E[s_d|x] is this.
  → "At ε = 0 the drift shift is the ν_x-covariance of F with the fast static score β_th(V − E_{ν_x}V). The conditional static score of eq:fisherid is its integral, E[s_d|x] = D_x⁻¹∫^x β_th Cov_{ν_{x'}}(F,V)dx' − const. The dynamic score B_d = −(β_th/ε)L₀V + O(1) is of order 1/ε."
- **l. 616**, the stiff-well formula. *True as the β_th → ∞ (stiff) limit.* Optionally add "exact when U is quadratic and F linear in z, as in A".

---

## Passage 2: prop:recorded. Verdict: PARTLY (proposition correct; the proof's displayed B̂_d identity and l. 651 are wrong)

### (a) The proposition
- **eq:velocitysplit is correct.** Proof by Agarwal:
  1. χ = ∫₀^∞ E[A(X_t) B_d(X₀)] dt.
  2. B_d = (ν₁ − b₁)/D₁ = (b\*₁ − ν₁)/D₁.
  3. For t ≥ 0, E[A(X_t)(L̃x₁)(X₀)] = d/dt E[A(X_t)x₁(X₀)], and L̃x₁ = b̃₁ = −b\*₁. So ∫₀^∞ E[A(X_t) b\*₁(X₀)] dt = Cov_π(A, x₁).
  4. Hence χ = D₁⁻¹[Cov_π(A,x₁) − ∫₀^∞ E[A(X_t) ν₁(X₀)] dt].
- **Identification consequences are correct.** Cov(A,x₁) and D₁ are record functionals, and detailed balance on the admissible set gives ν_s ≡ 0.

### (b) The score
- **B_d = −∂₁ log p_s is correct.** K_d = ∂₁, so K_d^* p = −∂₁p.
- **(ν_{s,1} − b₁)/D₁ is correct, sign included.** ν_{s,1} = b₁ − (D∇log p)₁ = b₁ − D₁∂₁ log p, using De₁ = D₁e₁ and D symmetric.
- Verified coefficientwise in Example C at three parameter sets.

### (c) Is D₁⁻¹(ẋ₁ − E[ν_{s,1} | X_{[0,∞)}]) literally B̂_d? **No.**
- **The literal projection** of the state function B_d = D₁⁻¹(b\*₁ − ν₁)(X₀,Z₀) is

  B̂_d = D₁⁻¹(E[b\*₁ | X_{[0,∞)}] − E[ν_{s,1} | X_{[0,∞)}]).

  It is a square-integrable path functional with Var B̂_d ≤ Var B_d = (P⁻¹)₁₁ in OU. This holds because −∂₁ log p_s = (P⁻¹X)₁ in OU.
- **ẋ₁ is not a random variable.**
  - The forward increment is path-measurable but not in L².
  - The increment b\* averages, the one arriving at time 0, is not X_{[0,∞)}-measurable.
  - So E[b\*₁ | path] ≠ ẋ₁.
- **The note's expression is a different object.** It is the velocity-form conjugate variable of Speck–Seifert / Chetrite–Falkovich–Gawędzki, a generalized path functional. For every t > 0 it has the same correlation with A(X_t) as B_d:

  E[A(X_t)"ẋ₁(0)"] := ∂_s E[A(X_t)x₁(s)]|_{s=0} = E[A(X_t) b\*₁(X₀)].

  So the two agree pointwise in t > 0, not merely after time integration. The OU difference is below 2·10⁻¹⁵ at t = 0.1, 0.5, 1, 2, reversible and non-reversible.
- **At t = 0 the value depends on convention:** forward increment −1, Stratonovich 0, backward increment +1. Only the backward one reproduces the state-function value E[x₀B_d] = 1.
- **The sense in which ẋ₁ can appear:** as the mean backward velocity b\*₁ = 2ν_{s,1} − b₁, a state function, tested only against A(X_t) for t > 0.
- **Sign of the current.** B_d contains +ν₁ as (ν₁ − b₁)/D₁, but −ν₁ once written with b\*. The note's expression has −E[ν₁|path]. That matches the b\* form, which is the right one.

### (d) Example C (x recorded, constant push on x)

| point | reversible | (A⁻¹)₁₁ direct | eq:velocitysplit | literal-score Agarwal | with "+current" (l. 651 wording) | 2P₁₁/σ_x² |
|---|---|---|---|---|---|---|
| (1, 2, 1, 0.5, 1, 1) | no | 1.333333 | 1.333333 | 1.333333 | 1.555556 | 1.444444 |
| (1.5, 1.5, 1, 0.75, 1, √2.75) | no | 1.000000 | 1.000000 | 1.000000 | 1.888889 | 1.444444 |
| A = D·[[2, .6], [.6, 1.5]], D = I/2 | yes | 1.136364 | 1.136364 | 1.136364 | 1.136364 | 1.136364 |

- eq:velocitysplit is exact in all three settings.
- The "+current" reading of l. 651 is wrong off detailed balance.
- The reversible value 2P₁₁/σ_x² (l. 505) is confirmed.
- The two trade-mate points share a record yet have responses 1.33 and 1.00, as l. 487 says.

### Sentences, with minimal corrections
- **l. 649**, "The score is B_d = −∂₁ log p_s = (ν_{s,1} − b₁)/D₁". *True.*
- **l. 649**, "the velocity form … turns the b₁ part into the recorded increment ẋ₁, whose integrated correlation with A is Cov_π(A,x₁)". *Imprecise.* The b₁ part −b₁/D₁ becomes (ẋ₁ − 2ν₁)/D₁, not ẋ₁/D₁.
  → "writing −b₁ = b\*₁ − 2ν_{s,1}, with b\* = 2ν_s − b the mean backward velocity, gives B_d = D₁⁻¹(b\*₁ − ν_{s,1}). For t > 0, E[A(X_t)b\*₁(X₀)] = ∂_s E[A(X_t)x₁(s)]|_{s=0}, the correlation with the recorded increment, whose time integral is Cov_π(A,x₁)."
- **l. 649**, "So B̂_d = D₁⁻¹(ẋ₁ − E[ν_{s,1} | X_{[0,∞)}])". *False as an identity of random variables.*
  → "So B̂_d = D₁⁻¹(E[b\*₁ | X_{[0,∞)}] − E[ν_{s,1} | X_{[0,∞)}]). For every t > 0 its correlation with A(X_t) equals that of the velocity-form conjugate D₁⁻¹(ẋ₁(0) − ν_{s,1}(X₀)) [Speck–Seifert], a fixed functional of the record plus the projected current."
- **l. 651**, "The projected score of a recorded push is the recorded increment plus the projected current." *False twice:* the object is the velocity-form conjugate, not the projected score, and the sign is minus. It also drops 1/D₁.
  → "For t > 0 the response of a recorded push is the correlation of A with D₁⁻¹ times the recorded increment minus the current velocity, and only the current needs the hidden coordinates."
- **l. 654** ("In sum": "the fibre dependence of the conditional static score … the projected current for a recorded push"). Outside scope, but by (c) above the recorded-push case is the time-integrated correlation with the current, not a conditional static score. Flagged only.

---

## Appendix A: `check_avg.py` (Passage 1)
```python
# Passage 1 check: averaged reduced effect at eps=0 vs direct d/dh of slow stationary law
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
def stationary(xg, zg, F, gradzU, Dx, invbeta, eps):
    nx, nz = len(xg), len(zg); dx = xg[1]-xg[0]; dz = zg[1]-zg[0]
    X, Z = np.meshgrid(xg, zg, indexing='ij')
    idx = np.arange(nx*nz).reshape(nx, nz)
    rows=[];cols=[];vals=[]
    def add(mask, src, dst, rate):
        r = rate[mask]; rows.append(src[mask]); cols.append(dst[mask]); vals.append(r)
    # x moves
    f = F(X, Z)
    for sgn in (+1,-1):
        rate = Dx/dx**2 + sgn*f/(2*dx)
        rate = np.where(rate<0, Dx/dx**2 + np.maximum(sgn*f,0)/dx, rate)  # upwind fallback
        m = np.zeros_like(X,bool); 
        if sgn>0: m[:-1,:]=True; dst=np.roll(idx,-1,0)
        else: m[1:,:]=True; dst=np.roll(idx,1,0)
        add(m, idx, dst, rate)
    g = -gradzU(X, Z)/eps; Dz = invbeta/eps
    for sgn in (+1,-1):
        rate = Dz/dz**2 + sgn*g/(2*dz)
        rate = np.where(rate<0, Dz/dz**2 + np.maximum(sgn*g,0)/dz, rate)
        m = np.zeros_like(X,bool)
        if sgn>0: m[:,:-1]=True; dst=np.roll(idx,-1,1)
        else: m[:,1:]=True; dst=np.roll(idx,1,1)
        add(m, idx, dst, rate)
    r=np.concatenate(rows).ravel(); c=np.concatenate(cols).ravel(); v=np.concatenate(vals).ravel()
    N=nx*nz; Q=sp.csr_matrix((v,(r,c)),shape=(N,N)); Q=Q-sp.diags(np.asarray(Q.sum(1)).ravel())
    QT=Q.T.tolil(); QT[0,:]=np.ones(N); b=np.zeros(N); b[0]=1
    p=spl.spsolve(QT.tocsc(), b)
    return p.reshape(nx,nz)
def slow1d(xg, Fbar, Dx):
    nx=len(xg); dx=xg[1]-xg[0]; f=Fbar(xg)
    up=Dx/dx**2+f/(2*dx); dn=Dx/dx**2-f/(2*dx)
    assert (up>=0).all() and (dn>=0).all()
    Q=np.diag(up[:-1],1)+np.diag(dn[1:],-1); Q-=np.diag(Q.sum(1))
    QT=Q.T.copy(); QT[0,:]=1; b=np.zeros(nx); b[0]=1
    return np.linalg.solve(QT,b)

def run(name, xg, zg, F, gradzU, V_gradz, Dx, invbeta, eps_list, Fbar_h, h=1e-3):
    print("==",name)
    pred = (slow1d(xg, lambda x: Fbar_h(x,h), Dx)-slow1d(xg, lambda x: Fbar_h(x,-h), Dx))/(2*h)
    for eps in eps_list:
        pp = stationary(xg,zg,F,lambda X,Z: gradzU(X,Z)-h*V_gradz(X,Z),Dx,invbeta,eps).sum(1)
        pm = stationary(xg,zg,F,lambda X,Z: gradzU(X,Z)+h*V_gradz(X,Z),Dx,invbeta,eps).sum(1)
        direct=(pp-pm)/(2*h)
        err=np.abs(direct-pred).max()/np.abs(pred).max()
        print(f"eps={eps:g}: max|direct-pred|/max|pred| = {err:.4f};  <x^2>-response direct {np.sum(xg**2*direct):.5f} pred {np.sum(xg**2*pred):.5f}")

# --- Case 1: Example A with noisy fast sector. F = e0 x - b x y; U=(y-a x^2)^2/2 at temperature s^2; push moves rest by h: V = y - a x^2.
e0,a,b,sig,s = 1.0,1.0,1.0,1.0,0.5
Dx=sig**2/2
xg=np.linspace(-2.4,2.4,97); zg=np.linspace(-1.6,7.4,181)
run("Example A, noisy fast sector, push on y's rest position", xg, zg,
    lambda X,Z: e0*X-b*X*Z, lambda X,Z: Z-a*X**2, lambda X,Z: np.ones_like(Z), Dx, s**2,
    [1e-1,3e-2,1e-2,3e-3],
    lambda x,h: e0*x - b*x*(a*x**2+h))
# prediction check of formula: beta*Cov(F,V) = (1/s^2)*(-b x)*s^2 = -b x  == d/dh Fbar_h

# --- Case 2: non-Gaussian fast well. F = x - x^3 + b z ; U = z^4/4 + k (z - x)^2/2 ; beta=1 ; V = z
bb,k,beta=1.0,0.5,1.0
zq=np.linspace(-6,6,4001)
def nu_moments(x,h):
    w=np.exp(-beta*(zq**4/4+k*(zq-x)**2/2 - h*zq)); w/=w.sum(); m=(zq*w).sum(); return m, ((zq-m)**2*w).sum()
def Fbar_h2(x,h): return np.array([xi-xi**3+bb*nu_moments(xi,h)[0] for xi in np.atleast_1d(x)])
xg2=np.linspace(-2.4,2.4,97); zg2=np.linspace(-3.5,3.5,141)
run("non-Gaussian fast well, V=z", xg2, zg2,
    lambda X,Z: X-X**3+bb*Z, lambda X,Z: Z**3+k*(Z-X), lambda X,Z: np.ones_like(Z), 0.5, 1/beta,
    [1e-1,3e-2,1e-2,3e-3], Fbar_h2)
# compare covariance formula vs stiff-well formula for dFbar/dh at a few x
for x in (0.0,1.0,2.0):
    fd=(Fbar_h2(x,1e-4)-Fbar_h2(x,-1e-4))[0]/2e-4
    cov=beta*bb*nu_moments(x,0)[1]
    # stiff: z* solves z^3+k(z-x)=0
    zs=np.roots([1,0,k,-k*x]); zs=zs[np.abs(zs.imag)<1e-9].real[0]
    stiff=bb/(3*zs**2+k)
    print(f"x={x}: dFbar/dh finite diff {fd:.5f}, beta*Cov {cov:.5f}, stiff-well {stiff:.5f}")

# --- (b) what is the conditional static score at eps -> 0 ? Example A: compare E[s_d|x] = (dpi_x/dh)/pi_x with
#     beta*Cov(F,V) = -b x  and with  (1/Dx) int^x beta Cov - const = -b x^2/(2Dx) + c
print("== (b) conditional static score, Example A, eps=0.003")
h=1e-3; eps=3e-3
p0=stationary(xg,zg,lambda X,Z: e0*X-b*X*Z, lambda X,Z: Z-a*X**2, Dx, s**2, eps).sum(1)
pp=stationary(xg,zg,lambda X,Z: e0*X-b*X*Z, lambda X,Z: Z-a*X**2-h, Dx, s**2, eps).sum(1)
pm=stationary(xg,zg,lambda X,Z: e0*X-b*X*Z, lambda X,Z: Z-a*X**2+h, Dx, s**2, eps).sum(1)
cs=(pp-pm)/(2*h)/p0
pred_int=-b*xg**2/(2*Dx); pred_int-= np.sum(p0*pred_int)
for x in (-1.5,-0.5,0.0,0.5,1.5):
    i=np.argmin(abs(xg-x)); print(f"x={xg[i]:+.2f}: E[s_d|x] direct {cs[i]:+.4f};  int-of-Cov/Dx {pred_int[i]:+.4f};  beta*Cov(F,V) {-b*xg[i]:+.4f}")

# --- stiff-well limit at large beta (case 2 fast law, quadrature only)
print("== stiff-well limit, case 2 fast law")
for beta_ in (1.0,10.0,100.0,1000.0):
    zq2=np.linspace(-6,6,200001)
    for x in (0.0,1.0):
        w=np.exp(-beta_*(zq2**4/4+k*(zq2-x)**2/2 - (zq2**4/4+k*(zq2-x)**2/2).min())); w/=w.sum()
        m=(zq2*w).sum(); var=((zq2-m)**2*w).sum()
        zs=np.roots([1,0,k,-k*x]); zs=zs[np.abs(zs.imag)<1e-9].real[0]
        print(f"beta={beta_:g} x={x}: beta*Cov(bz,z)={beta_*bb*var:.5f}  stiff F_z U_zz^-1 V_z={bb/(3*zs**2+k):.5f}")
```
Output:
```
== Example A, noisy fast sector, push on y's rest position
eps=0.1: max|direct-pred|/max|pred| = 0.2680;  <x^2>-response direct -0.59625 pred -0.59497
eps=0.03: max|direct-pred|/max|pred| = 0.1029;  <x^2>-response direct -0.59399 pred -0.59497
eps=0.01: max|direct-pred|/max|pred| = 0.0375;  <x^2>-response direct -0.59438 pred -0.59497
eps=0.003: max|direct-pred|/max|pred| = 0.0117;  <x^2>-response direct -0.59468 pred -0.59497
== non-Gaussian fast well, V=z
eps=0.1: max|direct-pred|/max|pred| = 0.0418;  <x^2>-response direct 0.00000 pred -0.00000
eps=0.03: max|direct-pred|/max|pred| = 0.0136;  <x^2>-response direct -0.00000 pred -0.00000
eps=0.01: max|direct-pred|/max|pred| = 0.0047;  <x^2>-response direct -0.00000 pred -0.00000
eps=0.003: max|direct-pred|/max|pred| = 0.0015;  <x^2>-response direct -0.00000 pred -0.00000
x=0.0: dFbar/dh finite diff 0.55769, beta*Cov 0.55769, stiff-well 2.00000
x=1.0: dFbar/dh finite diff 0.53241, beta*Cov 0.53241, stiff-well 0.64791
x=2.0: dFbar/dh finite diff 0.46891, beta*Cov 0.46891, stiff-well 0.38576
== (b) conditional static score, Example A, eps=0.003
x=-1.50: E[s_d|x] direct -1.3379;  int-of-Cov/Dx -1.3550;  beta*Cov(F,V) +1.5000
x=-0.50: E[s_d|x] direct +0.6393;  int-of-Cov/Dx +0.6450;  beta*Cov(F,V) +0.5000
x=+0.00: E[s_d|x] direct +0.8888;  int-of-Cov/Dx +0.8950;  beta*Cov(F,V) -0.0000
x=+0.50: E[s_d|x] direct +0.6393;  int-of-Cov/Dx +0.6450;  beta*Cov(F,V) -0.5000
x=+1.50: E[s_d|x] direct -1.3379;  int-of-Cov/Dx -1.3550;  beta*Cov(F,V) -1.5000
== stiff-well limit, case 2 fast law
beta=1 x=0.0: beta*Cov(bz,z)=0.55769  stiff F_z U_zz^-1 V_z=2.00000
beta=1 x=1.0: beta*Cov(bz,z)=0.53241  stiff F_z U_zz^-1 V_z=0.64791
beta=10 x=0.0: beta*Cov(bz,z)=1.23105  stiff F_z U_zz^-1 V_z=2.00000
beta=10 x=1.0: beta*Cov(bz,z)=0.75040  stiff F_z U_zz^-1 V_z=0.64791
beta=100 x=0.0: beta*Cov(bz,z)=1.81307  stiff F_z U_zz^-1 V_z=2.00000
beta=100 x=1.0: beta*Cov(bz,z)=0.66186  stiff F_z U_zz^-1 V_z=0.64791
beta=1000 x=0.0: beta*Cov(bz,z)=1.97673  stiff F_z U_zz^-1 V_z=2.00000
beta=1000 x=1.0: beta*Cov(bz,z)=0.64930  stiff F_z U_zz^-1 V_z=0.64791
```

## Appendix B: `check_push.py` (Passage 2)
```python
# Passage 2 check: recorded push on x in Example C (2-d OU), generator b.grad + D:grad^2, b=-A X, D=diag(sx^2,sy^2)/2
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap, expm
from scipy.integrate import quad
def check(al,de,ka,kp,sx,sy,label):
    A=np.array([[al,ka],[kp,de]]); S=np.diag([sx**2,sy**2]); D=S/2
    P=lyap(A,S)            # A P + P A^T = S
    Pi=np.linalg.inv(P)
    M=-A+D@Pi              # nu_s = M X  (current velocity j/p = b - D grad log p)
    D1=D[0,0]
    direct=np.linalg.inv(A)[0,0]
    # (i) B_d = -d1 log p = (Pi X)_1 ; check identity B_d = (nu_1 - b_1)/D1 coefficientwise
    Bcoef=Pi[0]; alt=(M[0]-(-A[0]))/D1
    # (ii) eq. velocitysplit with A_obs = x
    cov=P[0,0]; cur=(np.linalg.inv(A)@P@M.T)[0,0]
    chi=(cov-cur)/D1
    # (iii) sign test: note's line 651 wording 'plus the projected current'
    chi_plus=(cov+cur)/D1
    # (iv) Agarwal with literal score: int E[x_t B_d(X0)] dt = int (e^{-At} P Pi)_11 = (A^-1)_11
    agar=quad(lambda t: (expm(-A*t)@P@Pi)[0,0],0,60,limit=200)[0]
    # (v) pointwise correlation functions for t>0: literal score vs velocity-form functional
    #   literal: E[x_t B_d(X_0)] = (e^{-At})_11
    #   velocity form: (1/D1)[ d/ds E[x_t x_s]|_{s=0} - E[x_t nu_1(X_0)] ] = (1/D1)[(A e^{-At} P)_11 - (e^{-At} P M^T)_11]
    diffs=[]
    for t in (0.1,0.5,1.0,2.0):
        E=expm(-A*t); lit=E[0,0]; vel=((A@E@P)[0,0]-(E@P@M.T)[0,0])/D1; diffs.append(lit-vel)
    # (vi) equal-time (t=0) correlations with x_0: literal E[x0 B_d]=1; velocity form (Stratonovich xdot: E[x0 o xdot0]=0)
    lit0=(P@Pi)[0,0]; vel0_strat=(0-(P@M.T)[0,0])/D1; vel0_ito=((-A@P)[0,0]-(P@M.T)[0,0])/D1
    rev=np.allclose(A@P,D,atol=1e-12)
    print(f"--{label}: theta={al,de,ka,kp,sx,sy}, reversible(AP=D)={rev}, max|nu coeff|={np.abs(M).max():.4f}")
    print(f"   B_d coef {Bcoef} vs (nu_1-b_1)/D1 coef {alt}")
    print(f"   direct (A^-1)_11={direct:.6f}  eq.velocitysplit={chi:.6f}  [with '+current' sign: {chi_plus:.6f}]  Agarwal literal score={agar:.6f}  2P11/sx^2={2*P[0,0]/sx**2:.6f}")
    print(f"   pointwise R(t) literal - velocity-form, t=.1,.5,1,2: {np.array(diffs)}")
    print(f"   t=0 corr with x0: literal {lit0:.4f}, velocity form Strat {vel0_strat:.4f}, Ito-forward {vel0_ito:.4f}")
    # (vii) literal projection E[B_d(X0,Y0)|x path] vs. xdot: E[B_d|path] = Pi11 x0 + Pi12 E[y0|x path] is a finite-variance r.v.
    return P,M
check(1,2,1,0.5,1,1,"base point (non-reversible)")
check(1.5,1.5,1,0.75,1,np.sqrt(2.75),"trade mate (non-reversible)")
# reversible: need A P = D sym. choose A symmetric-in-metric: A = D Q with Q sym pos def
D=np.diag([0.5,0.5]); Q=np.array([[2.0,0.6],[0.6,1.5]]); A=D@Q
check(A[0,0],A[1,1],A[0,1],A[1,0],1,1,"reversible")

# --- sense of 'xdot': Nelson backward mean velocity b* = 2 nu - b = -L~ x is a STATE function with
#     E[x_t b*_1(X_0)] = d/ds E[x_t x_s]|_{s=0} for t>0 and B_d = (b*_1 - nu_1)/D1 identically.
print("== backward velocity check (base point)")
A=np.array([[1,1],[0.5,2.]]); S=np.eye(2); D=S/2; P=lyap(A,S); Pi=np.linalg.inv(P); M=-A+D@Pi
Bstar=2*M+A     # b* = 2 nu - b = (2M + A) X
print("  B_d coef", Pi[0], " (b*_1 - nu_1)/D1 coef", (Bstar[0]-M[0])/D[0,0])
for t in (0.0,0.5,1.0):
    E=expm(-A*t)
    print(f"  t={t}: E[x_t b*_1(X_0)]={(E@P@Bstar.T)[0,0]:.6f}   -dC/dt={(A@E@P)[0,0]:.6f}")
# t=0 increment conventions: backward increment x0-x_{-dt} gives (AP)_11 = D1 -> velocity form value +1 = literal
print("  backward-increment equal-time velocity-form value:", ((A@P)[0,0]-(P@M.T)[0,0])/D[0,0])
# Var of literal B_hat <= Var B_d = Pi_11/D1? (E[(Pi X)_1^2] = Pi_11)
print("  Var B_d =", Pi[0,0], "(finite; B_hat is its L2 projection, so finite variance; xdot is not in L2)")
```
Output:
```
--base point (non-reversible): theta=(1, 2, 1, 0.5, 1, 1), reversible(AP=D)=False, max|nu coeff|=0.3514
   B_d coef [1.78378378 1.2972973 ] vs (nu_1-b_1)/D1 coef [1.78378378 1.2972973 ]
   direct (A^-1)_11=1.333333  eq.velocitysplit=1.333333  [with '+current' sign: 1.555556]  Agarwal literal score=1.333333  2P11/sx^2=1.444444
   pointwise R(t) literal - velocity-form, t=.1,.5,1,2: [2.22044605e-16 3.33066907e-16 1.66533454e-16 2.77555756e-17]
   t=0 corr with x0: literal 1.0000, velocity form Strat -0.0000, Ito-forward -1.0000
--trade mate (non-reversible): theta=(1.5, 1.5, 1, 0.75, 1, 1.6583123951777), reversible(AP=D)=False, max|nu coeff|=0.7565
   B_d coef [2.26956522 1.09565217] vs (nu_1-b_1)/D1 coef [2.26956522 1.09565217]
   direct (A^-1)_11=1.000000  eq.velocitysplit=1.000000  [with '+current' sign: 1.888889]  Agarwal literal score=1.000000  2P11/sx^2=1.444444
   pointwise R(t) literal - velocity-form, t=.1,.5,1,2: [-1.33226763e-15 -6.66133815e-16 -2.77555756e-16 -1.94289029e-16]
   t=0 corr with x0: literal 1.0000, velocity form Strat 0.0000, Ito-forward -1.0000
--reversible: theta=(1.0, 0.75, 0.3, 0.3, 1, 1), reversible(AP=D)=True, max|nu coeff|=0.0000
   B_d coef [2.  0.6] vs (nu_1-b_1)/D1 coef [2.  0.6]
   direct (A^-1)_11=1.136364  eq.velocitysplit=1.136364  [with '+current' sign: 1.136364]  Agarwal literal score=1.136364  2P11/sx^2=1.136364
   pointwise R(t) literal - velocity-form, t=.1,.5,1,2: [9.99200722e-16 6.66133815e-16 3.33066907e-16 1.38777878e-16]
   t=0 corr with x0: literal 1.0000, velocity form Strat -0.0000, Ito-forward -1.0000
== backward velocity check (base point)
  B_d coef [1.78378378 1.2972973 ]  (b*_1 - nu_1)/D1 coef [1.78378378 1.2972973 ]
  t=0.0: E[x_t b*_1(X_0)]=0.500000   -dC/dt=0.500000
  t=0.5: E[x_t b*_1(X_0)]=0.339885   -dC/dt=0.339885
  t=1.0: E[x_t b*_1(X_0)]=0.240112   -dC/dt=0.240112
  backward-increment equal-time velocity-form value: 0.9999999999999997
  Var B_d = 1.783783783783784 (finite; B_hat is its L2 projection, so finite variance; xdot is not in L2)
```
