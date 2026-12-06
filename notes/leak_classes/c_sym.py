# Independent check of Example C: spectral density, partial fractions, series in 1/delta.
import sympy as sp
w,s=sp.symbols('omega s',real=True)
a,d,mu,mup,sx,sz=sp.symbols('alpha delta mu muprime sigma_x sigma_z',real=True)
# transfer-function route: X = (i w I + B)^{-1} N dW ; S = G Sigma G^*
B=sp.Matrix([[a,mu],[mup,d]]); Sig=sp.diag(sx**2,sz**2)
G=(sp.I*w*sp.eye(2)+B).inv()
Sfull=sp.simplify((G*Sig*G.conjugate().T)[0,0])
Spaper=(sx**2*w**2+(d**2*sx**2+mu**2*sz**2))/((a*d-mu*mup-w**2)**2+w**2*(a+d)**2)
print('eq:sxx matches G Sigma G*:',sp.simplify(sp.expand_complex(Sfull-Spaper))==0)
# eigenvalues of B are the poles
tr=a+d; D=a*d-mu*mup
den=sp.expand((D-s)**2+s*tr**2)
l1,l2=sp.symbols('l1 l2',positive=True)
print('denominator = (s+l1^2)(s+l2^2) with l1+l2=tr, l1 l2=D:',
      sp.simplify(sp.expand((s+l1**2)*(s+l2**2)).subs({l1**2+l2**2:tr**2-2*D}) ) )
print('disc tr^2-4D - ((a-d)^2+4 mu mu\'):',sp.expand(tr**2-4*D-((a-d)**2+4*mu*mup)))
K=d**2*sx**2+mu**2*sz**2
A1=(K-sx**2*l1**2)/(l2**2-l1**2); A2=(sx**2*l2**2-K)/(l2**2-l1**2)
pf=A1/(s+l1**2)+A2/(s+l2**2)-(sx**2*s+K)/((s+l1**2)*(s+l2**2))
print('partial fractions residual:',sp.simplify(pf), ' A1+A2-sx^2:',sp.simplify(A1+A2-sx**2))
# series of slow pole in eps=1/delta (delta alone growing)
e=sp.symbols('epsilon',positive=True)
disc=sp.sqrt(((a-d)**2+4*mu*mup))
lam1=(tr-disc)/2; lam2=(tr+disc)/2
sub={d:1/e}
L1=sp.series(sp.simplify(lam1.subs(sub)),e,0,4).removeO()
L2=sp.series(sp.simplify(lam2.subs(sub)),e,0,3).removeO()
print('lambda1 =',sp.expand(L1)); print('lambda2 =',sp.expand(L2))
A1s=((K-sx**2*lam1**2)/(lam2**2-lam1**2)).subs(sub)
A2s=((sx**2*lam2**2-K)/(lam2**2-lam1**2)).subs(sub)
print('A1 =',sp.expand(sp.series(sp.simplify(A1s),e,0,4).removeO()))
print('A2 =',sp.expand(sp.series(sp.simplify(A2s),e,0,4).removeO()))
r=a-mu*mup/d; q=sx**2+mu**2*sz**2/d**2
print('printed S_M(0)-S(0):',sp.simplify(q/r**2-K/D**2))
# fast scaling: delta=dd/e, mup=m/e, sz=ss/sqrt(e)
dd,m,ss=sp.symbols('d m s_',positive=True)
fs={d:dd/e,mup:m/e,sz:ss/sp.sqrt(e)}
for name,expr,n in [('lambda1',lam1,3),('A1',(K-sx**2*lam1**2)/(lam2**2-lam1**2),3),('A2',(sx**2*lam2**2-K)/(lam2**2-lam1**2),3),('r',r,2),('q',q,2)]:
    print('fast',name,'=',sp.expand(sp.series(sp.simplify(expr.subs(fs)),e,0,n).removeO()))
