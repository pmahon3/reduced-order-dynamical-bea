reviewed: false

# Reversal check: `prop:projection` and its glosses (`paper/core.tex`), 2026-11-21

Hostile check of the three claims in `notes/AUDIT_projection_2026-11-21.md` §2d, §2e, §2f. I did the algebra myself
and wrote my own scripts. The inputs of (a) are the audit's (base point, mate, E = diag(1, 5/8)). Every output was
recomputed by my code, not taken from the audit. Scripts are reproduced in full in the appendix. All runs used
`python3 -I` with a 300 s alarm. Peak resident memory was 110 MB (`/usr/bin/time -l`).

Verdicts: **(a) CONFIRMED. (b) CONFIRMED, with one wording correction. (c) CONFIRMED, under stated hypotheses.**

---

## (a) The "only if" in l. 553 is false: CONFIRMED

**Setup (Example C, l. 115).** dw = −A w dt + Σ^{1/2} dW, w = (x, y), Σ = diag(σx², σy²), stationary covariance P
with AP + PAᵀ = Σ. The intervention is A → A + hE, so K f = −(Ew)·∇f. Then
K*π = ∇·(Ewπ) = π[tr E − wᵀEᵀP⁻¹w], so **B = tr E − wᵀ Eᵀ P⁻¹ w**. I checked this by finite-differencing the
divergence at a random w: 0.6159459 = 0.6159459. The record is the stationary Gaussian x-path. So P_θ d is the
h-derivative of N(0, P₁₁(h)), and it is fixed by P₁₁ and dP₁₁/dh. Here P′ solves AP′ + P′Aᵀ = −(EP + PEᵀ).

**Moment test for B̂.** Let c_s = Cov(w₀, x_s) = P e^{−Aᵀs} e₁ and M_s = sym(EᵀP⁻¹). Gaussian moments, using
tr(EᵀP⁻¹P) = tr E, give E[B x_s x_u] = −2 c_sᵀ M_s c_u =: −2k(s,u). I confirmed this by Monte Carlo
(2·10⁵ draws): −1.017 ± 0.021 against −1.011, and −0.979 ± 0.021 against −0.978.

The tower property gives E[B̂ x_s x_u] = E[B x_s x_u] for s, u ≥ 0. So if B̂ were the same functional of the path at
two points with the same path law, k(s,u) would agree at those points. This holds whether the conditioning is on the
one-sided or the two-sided path.

**Numbers.** Base (1, 2, 1, 0.5, 1, 1). Mate (1.5, 1.5, 1, 0.75, 1, √2.75). Covariant E = diag(1, 5/8): diagonal, so it
commutes with y ↦ λy.

| | ρ | P₁₁ | dP₁₁/dh (Lyapunov / finite diff. / Agarwal ∫ for A = x²) | k(0.5,0) | k(1,1) | k(2,0.3) |
|---|---|---|---|---|---|---|
| base | (3, 1.5, 1, 5) | 0.722222222 | −1.085648148 / −1.085648148 / −1.085648148 | 0.505608 | 0.190713 | 0.157308 |
| mate | (3, 1.5, 1, 5) | 0.722222222 | −1.085648148 / −1.085648148 / −1.085648148 | 0.489112 | 0.192965 | 0.154567 |

- The x-autocovariances agree at lags 0, 0.5, …, 5 to 8 digits. They agree exactly, since ρ is equal and the spectrum is a function of ρ.
- Along the whole trade (κ = 1, α = 3 − δ, κ′ = αδ − 1.5, σy² = 5 − δ², δ ∈ {2.0, 1.9, 1.75, 1.6, 1.5, 1.3, 1.1}), ρ and P₁₁ stay fixed and dP₁₁/dh = −1.085648148 at every point. Meanwhile k(0.5,0) moves linearly from 0.505608 to 0.475915.
- So the recorded path law and P_θ d (for every recorded A) are constant on the trade, but B̂ is not. The audit's numbers are reproduced exactly.
- Hidden rescaling (λ = 2) leaves dP₁₁/dh and k(0.5,0) = 0.505608 unchanged. This is consistent with the last clause of the proposition.

**My own construction (how special E is).** Among drift perturbations E ∈ ℝ^{2×2}, the ones whose response is constant
along the trade form a 2-dimensional subspace. I found it from the null space over 9 values of δ: it is
span{diag(1, 5/8), e₂e₁ᵀ}.
- For e₂e₁ᵀ (κ′ → κ′ + h, not covariant), the response is 0.370370 and k is identical at four trade points (k(0.5,0) = −0.087979, k(1,1) = −0.093903). It is not a counterexample, and this holds for all (s, u) by hand:
  - Here c_sᵀEᵀP⁻¹c_u = C(s)·(e^{−Au})₁₂.
  - By Cayley–Hamilton, e^{−Au} = a(u)I + b(u)A, where a and b depend only on tr A and det A, so (e^{−Au})₁₂ = b(u)κ.
  - Then k(s,u) = ½κ[C(s)b(u) + C(u)b(s)].
  - C, tr A, det A and κ are all fixed on the trade, so k is constant. This also explains the computed k(0,0) = 0.
- So within drift perturbations the counterexamples are exactly c·diag(1, 5/8) + t·e₂e₁ᵀ with c ≠ 0. They are fine-tuned, since a generic E has a response that varies (e₁e₁ᵀ: −0.981 against −0.796). But one is enough to refute "only if".

**Scope of the reading.** If "the projection" in l. 553 is read as the linear functional A ↦ ∫₀^∞ E[A(X_t) B̂] dt, the
sentence is a tautology. Under the note's own definition (B̂ = E[B_d | X_{[0,∞)}], eq. projection) it is false. The
sufficiency stated in the proposition (l. 548) survives.

## (b) Equilibrium score: B_d = −βLV, not β(V − EV); same response: CONFIRMED (wording corrected)

**Algebra.** In overdamped Langevin, L = −∇U·∇ + β⁻¹Δ and π ∝ e^{−βU}. The perturbation U → U − hV gives K = ∇V·∇.
Then K*π = −∇·(π∇V) = π(β∇U·∇V − ΔV) = −βπ LV. Sympy confirms that K*π/π + βLV simplifies to 0 for generic U(x,y)
and V(x,y).

**General form.** The static score is s = ∂_h log π_h = β(V − EV). Stationarity at first order gives K*π = −L*(πs).
Since L*(πf) = π L̃f, with L̃ the π-adjoint (time-reversed) generator, B = −L̃s. When L is reversible this is −βLV.
This holds for any dynamics reversible with respect to π whose perturbed stationary law is ∝ e^{−β(U−hV)}. A 6-state
Metropolis chain gives max|B + βLV| = 2·10⁻¹⁰ and max|s − β(V − EV)| = 2·10⁻⁹. At the first three states, B = (−0.770,
0.231, −0.319) against β(V − EV) = (−0.207, 0.347, −0.168).

**Same response.** Reversibility gives ∫₀^∞⟨e^{tL}A, −βLV⟩_π dt = −β[⟨e^{tL}A, V⟩]₀^∞ = β Cov(A, V), which is the
one-time pairing E[A s]. On the chain, with a random A: ∫E[A(t)B(0)]dt = −0.22813452 = β Cov(A, V).

**Correction to the caller's wording.** β(V − EV) gives the response through a one-time covariance, with no time
integral. Only B = −βLV is time-integrated. Integrating β(V − EV) over time would give a different quantity (it carries
units of time).

**The note's B̂ is not E[B | path].** Take a reversible OU process with H = [[2, .7], [.7, 1.5]], β = 1.3, record x,
and V = y. Then B = β(Hw)₂ and P = (βH)⁻¹.
- E[B̂ x₀] = E[B x₀] = β(HP)₂₁ = 0.000000.
- The note's β(E[y|x₀] − Ey) has E[· x₀] = βP₂₁ = −0.278884.
- So they are different random variables.
- ∫ E[x_t B] dt = −0.278884 = β Cov(x, y), so the response agrees.

## (c) Sharper exact statement via Fisher's identity: CONFIRMED (with hypotheses)

**Statement.** P_θ d = Π_x(π s) = π_x(x)·E_θ[s(X, Z) | X = x], with s = ∂_h log π_{θ,h}|₀. The same quantity can be
written as π_x·∫₀^∞ E[B_d(W₀) | X_t = x] dt, because s = (−L̃)⁻¹B = ∫₀^∞ e^{tL̃}B dt and
(e^{tL̃}B)(w) = E[B(W₀) | W_t = w].

On a fibre where π_x is fixed, P_θ d ∈ 𝒜_ρ iff x ↦ E_θ[s | X = x] is constant on the fibre (π_x-a.e.). This needs only
the one-time record of the definition, not the path law.

**Checks.**
- On a random non-reversible 9-state chain (x ∈ {0, 1, 2}), P d = μ·E[s|x] = (−0.01733581, −0.06298641, 0.08032222) in both columns.
- −L̃s = B to 3·10⁻⁹.
- ∫E[B(W₀)|X_t = x] dt = E[s|x] = (−0.045907, −0.154415, 0.374517).
- ⟨A, Pd⟩ = E[A s] = Agarwal = 0.23102739.
- On Example C at the base and at the mate, E[s|x] equals ∂_h log N(0, P₁₁(h))(x) and is identical at both points: 0.751603, 0.491432 and −1.007147 at x = 0, 0.5, 1.3. So (c)'s criterion classifies (a)'s example correctly, while the path criterion does not.

**Hypotheses.**
- **H1.** h ↦ π_{θ,h} is differentiable at 0 in total variation, with derivative ≪ π_θ, so that s ∈ L¹(π). This holds, for example, if π_h ≪ π for small h. Π_x is a TV contraction, so it commutes with d/dh. Positive densities suffice.
- **H2.** π_x > 0, or statements are taken π_x-a.e.
- **H3.** The record fixes the stationary one-time law of x on the fibre. It does, by the note's definition of the record.
- **H4.** Only the time-integral form needs dynamics: the Hairer–Majda linear response P d = Π_x(−L*)⁻¹K*π, B ∈ L¹ or L²(π), and solvability of −L̃s = B with integrable decay of e^{tL̃}B. The Fisher form itself uses no dynamics.
- 𝒜_ρ membership is local or global as in Proposition 2.

The iff is close to a restatement of the definition (P d = Π_x ∂_hπ_h). That supports the audit's point that the
class-free content is a representation.

## Other sentences made false

- **l. 52**, "The record fixes the response exactly as far as it fixes that projection." False by (a). "In equilibrium the projection is a conditional mean, the identification content of the fluctuation–dissipation theorem." False by (b) for the path projection of B_d. It is true for the projection of the static score onto X₀, which is (c).
- **l. 553**, "The record fixes the response to $d$ exactly to the extent that it fixes the projection of $d$'s score onto the recorded path." False by (a).
- **l. 567**, "the score is $\beta_{\mathrm{th}}(V-\mathbb{E}V)$ … $\hat B_d=\beta_{\mathrm{th}}(\mathbb{E}_\theta[V\mid X_0]-\mathbb{E}V)$". False by (b) under the definition B_d = K_d*π/π. It is correct for the static score s.
- **l. 649**, "One is about what an intervention adds through the fibre dependence of the projected score \eqref{eq:projection}: the conditional law of the hidden coordinates in equilibrium, the projected current for a recorded push." By (a), fibre dependence of B̂ is not what decides: it varies on C's trade while the response does not. By (b), the equilibrium object is not eq. (projection)'s B̂.
- **l. 652**, "Proposition~\ref{prop:projection} is as detailed as a class-free statement gets, and each proved case specialises it with no slack." False by (c): there is a sharper exact iff. Also false by (b): the equilibrium case runs through the static score and is not an instance of B̂. "…and whether the projected score is constant on it" names the wrong criterion. By (a) and (c), the right one is the conditional static score.
- **l. 722**, "The record fixes the response exactly to the extent that it fixes that projection. The projection is a conditional mean in equilibrium, …". The same two failures as l. 52.
- **Not decided by (a)–(c), and not checked:** the clause of ll. 52 and 722 that at the limit of a time-scale separation the projection "is a conditional covariance" (l. 611, audit §2f third bullet). My silence on it is not a pass.
- Not falsified: l. 548 (sufficiency, modulo the hypotheses in audit §2a, which I did not re-check) and table row l. 672 ("fixed iff E[V|x] is", consistent with (c)).
- **Side check, outside (a)–(c)** (l. 52's third clause, l. 644). At C's base point, with D₁ = ½: response 1.3333 = (ν-part 0.0556 + 0.6111)/D₁. The literal −∫⟨x b₁⟩/D₁ = 1.2222, not Cov/D₁ = 1.4444. This reproduces the audit's §2f: the "b₁ part → Cov" step holds only after moving a current term. χ itself is right.

## Appendix: scripts as run

### `check_a.py`

```python
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov as lyap
from scipy.integrate import quad
np.set_printoptions(precision=8, suppress=True)
e1=np.array([1.0,0.0])
def model(al,de,ka,kp,sx,sy):
    A=np.array([[al,ka],[kp,de]]); S=np.diag([sx**2,sy**2]); return A,S
def stat(A,S): return lyap(A,S)            # A P + P A^T = S
def dstat(A,S,E):
    P=stat(A,S); return P, lyap(A,-(E@P+P@E.T))   # drift -(A+hE)w
def rho(al,de,ka,kp,sx,sy): return (al+de, al*de-ka*kp, sx**2, de**2*sx**2+ka**2*sy**2)
def acov(A,P,t): return (expm(-A*t)@P)[0,0]
def kern(A,P,E,s,u):
    M=E.T@np.linalg.inv(P); Ms=(M+M.T)/2
    c=lambda t: P@expm(-A.T*t)@e1
    return c(s)@Ms@c(u)
base=(1.,2.,1.,0.5,1.,1.); mate=(1.5,1.5,1.,0.75,1.,np.sqrt(2.75))
E=np.diag([1.0,0.625])
print("rho base",rho(*base)," rho mate",rho(*mate))
for name,th in [("base",base),("mate",mate)]:
    A,S=model(*th); P,dP=dstat(A,S,E)
    # finite-difference cross-check of dP
    h=1e-6; fd=(stat(A+h*E,S)-stat(A-h*E,S))[0,0]/(2*h)
    # Agarwal/time-integrated check for A_obs = x^2: E[(x_t^2-P11) B(w0)] = -2 k(t,t)
    ag=quad(lambda t: -2*kern(A,P,E,t,t),0,60,limit=400)[0]
    print(name,"P11=%.9f dP11/dh=%.9f fd=%.9f agarwal(x^2)=%.9f"%(P[0,0],dP[0,0],fd,ag))
    print("   acov t=0..5:",np.array([acov(A,P,t) for t in np.arange(0,5.01,0.5)]))
    print("   k(0,0)=%.6f k(0.5,0)=%.6f k(1,1)=%.6f k(2,0.3)=%.6f"%(kern(A,P,E,0,0),kern(A,P,E,.5,0),kern(A,P,E,1,1),kern(A,P,E,2,.3)))
# Monte-Carlo-free direct check of E[B x_s x_u] = -2k via Gaussian moments of the joint vector (w0, x_s, x_u)
def direct(A,S,P,E,s,u):
    # joint cov of z=(w0, x_s, x_u), s,u>=0
    c_s=P@expm(-A.T*s)@e1; c_u=P@expm(-A.T*u)@e1
    Cxx=lambda a,b: (expm(-A*abs(a-b))@P)[0,0]
    C=np.zeros((4,4)); C[:2,:2]=P; C[:2,2]=c_s; C[2,:2]=c_s; C[:2,3]=c_u; C[3,:2]=c_u
    C[2,2]=P[0,0]; C[3,3]=P[0,0]; C[2,3]=C[3,2]=Cxx(s,u)
    rng=np.random.default_rng(7); n=2_000_00
    Z=rng.multivariate_normal(np.zeros(4),C,size=n)
    w=Z[:,:2]; M=E.T@np.linalg.inv(P)
    B=np.trace(E)-np.einsum('ni,ij,nj->n',w,M,w)
    return np.mean(B*Z[:,2]*Z[:,3]), 2*np.std(B*Z[:,2]*Z[:,3])/np.sqrt(n)
for name,th in [("base",base),("mate",mate)]:
    A,S=model(*th); P=stat(A,S)
    m,se=direct(A,S,P,E,0.5,0.0)
    print(name,"MC E[B x_.5 x_0]=%.4f +- %.4f  vs -2k=%.4f"%(m,se,-2*kern(A,P,E,.5,0)))
# check K* pi / pi = trE - w^T E^T P^{-1} w symbolically-by-finite-difference at random w
A,S=model(*base); P=stat(A,S); Pi=np.linalg.inv(P)
dens=lambda w: np.exp(-0.5*w@Pi@w)
w=np.array([0.3,-0.7]); hh=1e-5
div=0
for i in range(2):
    ei=np.eye(2)[i]
    f=lambda v: (E@v)[i]*dens(v)
    div+=(f(w+hh*ei)-f(w-hh*ei))/(2*hh)
print("K*pi/pi numeric=%.7f formula=%.7f"%(div/dens(w), np.trace(E)-w@E.T@Pi@w))
# whole trade
print("trade: delta, P11, dP11/dh, k(.5,0), k(1,1)")
for d in [2.0,1.9,1.75,1.6,1.5,1.3,1.1]:
    al=3-d; kp=al*d-1.5; sy=np.sqrt(5-d*d); th=(al,d,1.,kp,1.,sy)
    A,S=model(*th); P,dP=dstat(A,S,E)
    print("  %.2f rho=%s P11=%.9f dP11=%.9f k=%.6f %.6f"%(d,np.round(rho(*th),12),P[0,0],dP[0,0],kern(A,P,E,.5,0),kern(A,P,E,1,1)))
# hidden rescaling y -> 2y : (ka,kp,sy)->(2ka,kp/2,sy/2)? psi(y)=y/lam gives (lam ka, kp/lam, sy/lam)
lam=2.; th=(1.,2.,lam*1.,0.5/lam,1.,1./lam); A,S=model(*th); P,dP=dstat(A,S,E)
print("rescaled: dP11=%.9f k(.5,0)=%.6f"%(dP[0,0],kern(A,P,E,.5,0)))
```

### `check_c.py`

```python
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov as lyap, null_space
e1=np.array([1.,0.])
def pt(d): al=3-d; kp=al*d-1.5; return np.array([[al,1.],[kp,d]]), np.diag([1.,5-d*d])
def dP11(A,S,E): P=lyap(A,S); return lyap(A,-(E@P+P@E.T))[0,0]
ds=np.linspace(1.1,2.1,9)
basis=[np.eye(2)[:,[i]]@np.eye(2)[[j],:] for i in range(2) for j in range(2)]
R=np.array([[dP11(*pt(d),Eb) for Eb in basis] for d in ds])   # 9x4
# E with response constant along the trade: R c = const*1  -> null space of (R - R[0])
N=null_space(R-R[0]); print("dim of {E: response const on trade} =",N.shape[1]); print(np.round(N.T,6))
for col in N.T:
    E=sum(c*b for c,b in zip(col,basis)); print(" E=",np.round(E.ravel()/ (col[np.argmax(abs(col))]),6))
# own counterexample: E0 = e1 e1^T + e2 e1^T component? pick E in N not proportional to diag(1,.625)
# -- also (c): conditional static score at base/mate for E=diag(1,.625)
E=np.diag([1.,.625])
def cond_static(A,S,E,x):
    P=lyap(A,S); dP=lyap(A,-(E@P+P@E.T)); Pi=np.linalg.inv(P); N_=Pi@dP@Pi
    m=P[:,0]/P[0,0]; Cc=P-np.outer(P[:,0],P[0,:])/P[0,0]
    Es=-0.5*np.trace(Pi@dP)+0.5*(x**2*(m@N_@m)+np.trace(N_@Cc))
    marg=-0.5*dP[0,0]/P[0,0]+0.5*x**2*dP[0,0]/P[0,0]**2
    return Es,marg
xs=np.array([0.,0.5,1.3])
for d in [2.0,1.5]:
    A,S=pt(d); print("delta",d,"E[s|x], d/dh log N(0,P11(h))(x) at x=",xs,":",[tuple(np.round(cond_static(A,S,E,x),9)) for x in xs])
# non-covariant E where response varies: E=e1e1^T only (push-rate on x)
for d in [2.0,1.5]:
    A,S=pt(d); print("E=e11: delta",d,"dP11=%.6f"%dP11(A,S,basis[0]))
```

### `check_c2.py`

```python
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov as lyap
e1=np.array([1.,0.])
def pt(d): al=3-d; kp=al*d-1.5; return np.array([[al,1.],[kp,d]]), np.diag([1.,5-d*d])
E=np.array([[0.,0.],[1.,0.]])   # kappa' -> kappa' + h
for d in [2.0,1.75,1.5,1.3]:
    A,S=pt(d); P=lyap(A,S); dP=lyap(A,-(E@P+P@E.T)); M=E.T@np.linalg.inv(P); Ms=(M+M.T)/2
    c=lambda t: P@expm(-A.T*t)@e1
    print("delta %.2f dP11/dh=%.9f k(0,0)=%.6f k(.5,0)=%.6f k(1,1)=%.6f"%(d,dP[0,0],c(0)@Ms@c(0),c(.5)@Ms@c(0),c(1)@Ms@c(1)))
```

### `check_b.py`

```python
import numpy as np, sympy as sp
from scipy.linalg import expm, null_space, solve_continuous_lyapunov as lyap
from scipy.integrate import quad
# (b1) symbolic: overdamped Langevin dW = -grad U dt + sqrt(2/beta) dB, tilt U -> U - hV
x,y,b=sp.symbols('x y beta',positive=True)
U=sp.Function('U')(x,y); V=sp.Function('V')(x,y); pi=sp.exp(-b*U)
L=lambda f: -sp.diff(U,x)*sp.diff(f,x)-sp.diff(U,y)*sp.diff(f,y)+(sp.diff(f,x,2)+sp.diff(f,y,2))/b
# K f = grad V . grad f ; K* g = -div(g grad V)
Kstar_pi=-(sp.diff(pi*sp.diff(V,x),x)+sp.diff(pi*sp.diff(V,y),y))
print("(b1) K*pi/pi + beta L V simplifies to:",sp.simplify(Kstar_pi/pi + b*L(V)))
# (b2) reversible OU, V = y (hidden): B = -beta L V = beta (H w)_2
beta=1.3; H=np.array([[2.0,0.7],[0.7,1.5]]); P=np.linalg.inv(beta*H)
print("(b2) check Lyapunov:",np.allclose(H@P+P@H.T,(2/beta)*np.eye(2)))
EB_x0=beta*(H@P)[1,0]                       # E[B x0]
Es_x0=beta*P[1,0]                           # E[beta(E[y|x0]-Ey) x0] = beta Cov(x,y)
integ=quad(lambda t: beta*(expm(-H*t)@P@H)[0,1],0,80,limit=200)[0]  # int E[x_t B(w0)] dt
print("     E[Bhat x0]=E[B x0]=%.6f ; E[beta E[y|x0] x0]=%.6f ; int_0^inf E[x_t B]dt=%.6f ; beta Cov(x,y)=%.6f"%(EB_x0,Es_x0,integ,beta*P[0,1]))
# (b3) Metropolis chain with tilt U -> U - hV on 6 states (x in {0,1}, z in {0,1,2})
rng=np.random.default_rng(2026); n=6; Ug=rng.normal(size=n); Vg=rng.normal(size=n); beta=0.9
adj=rng.random((n,n))<0.7; adj=np.triu(adj,1); adj=adj|adj.T
def gen(h):
    Ue=Ug-h*Vg; G=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            if adj[i,j]: G[i,j]=min(1,np.exp(-beta*(Ue[j]-Ue[i])))
    np.fill_diagonal(G,-G.sum(1)); return G
def stat(G): w=null_space(G.T)[:,0]; return w/w.sum()
G=gen(0); p=stat(G); hh=1e-6
K=(gen(hh)-gen(-hh))/(2*hh)       # Metropolis min() is non-smooth only at ties; random U avoids ties
B=(K.T@p)/p; s=((stat(gen(hh))-stat(gen(-hh)))/(2*hh))/p
print("(b3) Metropolis: max|B+beta L V|=%.2e ; max|s-beta(V-EV)|=%.2e"%(np.max(abs(B+beta*G@Vg)),np.max(abs(s-beta*(Vg-p@Vg)))))
print("     B[:3]=",np.round(B[:3],4)," beta(V-EV)[:3]=",np.round(beta*(Vg-p@Vg)[:3],4))
A_=rng.normal(size=n); Ac=A_-p@A_
integ=quad(lambda t: p@(B*(expm(G*t)@Ac)),0,300,limit=500)[0]
print("     int E[A(t)B(0)]dt=%.8f  beta Cov(A,V)=%.8f"%(integ,beta*p@(Ac*Vg)))
```

### `check_cc.py`

```python
import numpy as np
from scipy.linalg import expm, null_space
from scipy.integrate import quad
rng=np.random.default_rng(31); S=[(x,z) for x in range(3) for z in range(3)]; n=9
X=np.array([s[0] for s in S]); Px=np.array([[1.0*(X[i]==a) for a in range(3)] for i in range(n)])  # n x 3
def stat(G): w=null_space(G.T)[:,0]; return w/w.sum()
G=rng.random((n,n))*(rng.random((n,n))<0.8); np.fill_diagonal(G,0); np.fill_diagonal(G,-G.sum(1))
K=rng.random((n,n))-0.4; np.fill_diagonal(K,0); np.fill_diagonal(K,-K.sum(1))
p=stat(G); h=1e-6; dp=(stat(G+h*K)-stat(G-h*K))/(2*h)
B=(K.T@p)/p; s=dp/p
Pd=dp@Px                          # reduced effect: d/dh of marginal of x
mux=p@Px; Es_x=((p*s)@Px)/mux     # E[s|X=x]
print("P d          =",Pd); print("mu_x*E[s|x]  =",mux*Es_x)
Lt=np.diag(1/p)@G.T@np.diag(p)    # time reversal (pi-adjoint) generator
print("check s = (-Lt)^{-1} B :",np.max(abs(-Lt@s - B)),"  E_pi[s]=%.1e E_pi[B]=%.1e"%(p@s,p@B))
# E[s|X0=x] = int_0^inf E[B(W_0)|X_t=x] dt
def condB(t):  # vector over x
    Pt=expm(G*t); return ((p*B)@Pt@Px)/mux
vals=[quad(lambda t: condB(t)[a],0,400,limit=500)[0] for a in range(3)]
print("int E[B(W0)|X_t=x]dt =",np.array(vals)," E[s|x]=",Es_x)
# contrast: path-projected-score route still gives same response for A(x)
A=np.array([0.3,-1.2,2.0])[X]; Ac=A-p@A
print("<A,Pd>=%.8f  E[A(X0)s]=%.8f  agarwal=%.8f"%(A@dp, p@(Ac*s), quad(lambda t: p@(B*(expm(G*t)@Ac)),0,400,limit=500)[0]))
```

