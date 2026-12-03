# Linear pair through Khasminskii-Yin's recipe (3.34),(3.40)-(3.42), n=1, generic parameters.
# KY notation: fast X (here z), slow Y (here x). L1 = fast generator at frozen x (times 1/eps in the system),
# L2 = slow generator. Here L1 = -(z - a x) d/dz + (s/2) d^2/dz^2 ; L2 = (-k x + b z) d/dx + D d^2/dx^2.
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm, solve_continuous_lyapunov
x,z,t=sp.symbols('x z t',real=True)
k,a,b,D,s=sp.Rational(23,10),sp.Rational(7,10),sp.Rational(13,10),sp.Rational(3,5),sp.Rational(9,10)
F=-k*x+b*z
L1=lambda g: -(z-a*x)*sp.diff(g,z)+s/2*sp.diff(g,z,2)
L2=lambda g: F*sp.diff(g,x)+D*sp.diff(g,x,2)
def avg(g):  # average over nu_x = N(a x, s/2): substitute z = a x + w, Gaussian moments of w
    w=sp.symbols('w'); g=sp.expand(g.subs(z,a*x+w)); var=s/2
    poly=sp.Poly(g,w); out=0
    for (p,),c in poly.terms():
        out+=c*(0 if p%2 else sp.factorial2(p-1)*var**(p//2) if p>0 else 1)
    return sp.expand(out)
# generic slow test function u0 as a polynomial with symbolic coefficients (degree 3)
c0,c1,c2,c3=sp.symbols('c0:4')
u0=c0+c1*x+c2*x**2+c3*x**3
L2bar=lambda g: avg(L2(g))
# (3.34): L1 u1t = (L2bar - L2) u0 ; try u1t = Phi * u0' with Phi = b(z - a x); verify and check centring (3.36)
Phi=b*(z-a*x)
u1t=Phi*sp.diff(u0,x)
print("(3.34) residual:", sp.simplify(L1(u1t)-(L2bar(u0)-L2(u0))))
print("(3.36) <u1t> =", avg(u1t))
Psi1=avg(L2(u1t))            # (3.41) with c = 0
# conjecture's operator A u0 = [<F Phi_x> + D<Phi_xx>] u0' + [<F Phi> + 2 D <Phi_x>] u0''
Aconj=(avg(F*sp.diff(Phi,x))+D*avg(sp.diff(Phi,x,2)))*sp.diff(u0,x)+(avg(F*Phi)+2*D*avg(sp.diff(Phi,x)))*sp.diff(u0,x,2)
print("Psi1 - A_conj u0 =", sp.simplify(Psi1-Aconj))
print("drift coefficient of A:", sp.simplify(avg(F*sp.diff(Phi,x))/x), "* x ;  diffusion coefficient of A:", avg(F*Phi)+2*D*avg(sp.diff(Phi,x)))
# Numerical: u0 + eps*U1 (Duhamel form, U1(0)=0 since phi depends on x only) vs exact, phi = x^2, z0 ~ nu_{x0}
kf,af,bf,Df,sf=[float(v) for v in (k,a,b,D,s)]
lam0=kf-af*bf
# write u0(t,x)=p2 x^2+p0, U1(t,x)=q2 x^2+q0 (odd parts vanish for phi=x^2).
Ad=float(sp.simplify(avg(F*sp.diff(Phi,x))/x)); Ac=float(avg(F*Phi)+2*D*avg(sp.diff(Phi,x)))
def rhs(t,y):
    p2,p0,q2,q0=y
    # Lbar g = -lam0 x g' + D g''
    dp2=-2*lam0*p2; dp0=2*Df*p2
    # A g = Ad x g' + Ac g''  applied to u0
    dq2=-2*lam0*q2+2*Ad*p2; dq0=2*Df*q2+2*Ac*p2
    return [dp2,dp0,dq2,dq0]
T=1.3; x0=0.8
sol=solve_ivp(rhs,[0,T],[1,0,0,0],rtol=1e-12,atol=1e-14); p2,p0,q2,q0=sol.y[:,-1]
def exact_m2(eps):
    M=np.array([[-kf,bf],[af/eps,-1/eps]]); Q=np.diag([2*Df,sf/eps])
    Pinf=solve_continuous_lyapunov(M,-Q); Ph=expm(M*T)
    m=Ph@np.array([x0,af*x0]); P=Pinf+Ph@(np.diag([0,sf/2])-Pinf)@Ph.T
    return P[0,0]+m[0]**2
print("eps     err(averaging)   err(KY n=1, Duhamel form)")
for eps in [0.02,0.01,0.005,0.0025]:
    ex=exact_m2(eps); u0v=p2*x0**2+p0; U1v=q2*x0**2+q0
    print(f"{eps:.4f}  {u0v-ex:+.3e}   {u0v+eps*U1v-ex:+.3e}")
# off-nu start, generic values: E x_T with z0 = a x0 + d; KY: u0 + eps*(U1 + u1t) (layer ~ e^{-T/eps})
d=0.37
print("off-nu start, phi=x:  eps   err(u0+eps U1)   err(u0+eps(U1+u1t))")
for eps in [0.02,0.01,0.005,0.0025]:
    M=np.array([[-kf,bf],[af/eps,-1/eps]]); me=(expm(M*T)@np.array([x0,af*x0+d]))[0]
    u0v=x0*np.exp(-lam0*T); U1v=Ad*T*x0*np.exp(-lam0*T)  # dq1=-lam0 q1 + Ad p1, p1=e^{-lam0 t}
    u1tv=bf*d*np.exp(-lam0*T)
    print(f"      {eps:.4f}  {u0v+eps*U1v-me:+.3e}   {u0v+eps*(U1v+u1tv)-me:+.3e}")
