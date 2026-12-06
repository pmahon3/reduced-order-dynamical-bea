import sympy as sp
al,de,mu,mup,sx,sz,w=sp.symbols('alpha delta mu muprime sigma_x sigma_z omega',real=True)
s=sp.symbols('s')  # s = omega^2
tr=al+de; D=al*de-mu*mup; K=de**2*sx**2+mu**2*sz**2
S=(sx**2*w**2+K)/((D-w**2)**2+w**2*tr**2)
# 1. check S against direct transfer-function computation: x(i w) from OU
M=sp.Matrix([[al,mu],[mup,de]]); I=sp.eye(2)
G=(sp.I*w*I+M).inv()
Sig=sp.diag(sx**2,sz**2)
Sfull=sp.simplify((G*Sig*G.H)[0,0])
print('eq:sxx matches transfer function:', sp.simplify(sp.expand_complex(Sfull)-S)==0)
# 2. partial fractions in s with roots l1^2, l2^2, l1+l2=tr, l1*l2=D
l1,l2=sp.symbols('l1 l2',positive=True)
den_check=sp.expand((D-w**2)**2+w**2*tr**2 - (w**2+l1**2)*(w**2+l2**2))
den_check=sp.simplify(den_check.subs({al+de:l1+l2}))
# substitute tr and D in terms of l1,l2 symbolically
expr=sp.expand((s**2+s*(tr**2-2*D)+D**2))
expr2=sp.expand((s+l1**2)*(s+l2**2))
print('denominator = (s+l1^2)(s+l2^2) when tr=l1+l2, D=l1*l2:', sp.simplify(sp.expand(expr.subs({})) - expr2.subs({})) )
T,Dd=sp.symbols('T Dd')
print(sp.simplify(sp.expand((s**2+s*(T**2-2*Dd)+Dd**2).subs({T:l1+l2,Dd:l1*l2}))-expr2))
Ks=sp.symbols('K')
A1=(Ks-sx**2*l1**2)/(l2**2-l1**2); A2=(sx**2*l2**2-Ks)/(l2**2-l1**2)
print('PF identity:', sp.simplify(A1/(s+l1**2)+A2/(s+l2**2)-(sx**2*s+Ks)/((s+l1**2)*(s+l2**2))))
print('A1+A2 =', sp.simplify(A1+A2))
# 3. numeric example with a negative weight
import math
vals={al:1.0,de:0.2,mu:0.3,mup:-0.3,sx:1.0,sz:0.1}
trv=float(tr.subs(vals)); Dv=float(D.subs(vals)); Kv=float(K.subs(vals))
disc=trv**2-4*Dv; L1=(trv-math.sqrt(disc))/2; L2=(trv+math.sqrt(disc))/2
a1=(Kv-1.0*L1**2)/(L2**2-L1**2); a2=(1.0*L2**2-Kv)/(L2**2-L1**2)
print('example: l1,l2=',L1,L2,' A1=',a1,' A2=',a2, ' S(0)=',float(S.subs(vals).subs(w,0)), ' A1/l1^2+A2/l2^2=',a1/L1**2+a2/L2**2)
# check Sfull at random omega equals PF
for wv in [0.0,0.5,2.0,10.0]:
    print(wv, float(S.subs(vals).subs(w,wv)), a1/(wv**2+L1**2)+a2/(wv**2+L2**2))
# 4. asymptotics as delta->oo of exact slow pole (l1, A1) vs Markov coefficients
e=sp.symbols('epsilon',positive=True)  # e=1/delta
sub={de:1/e}
L1e=(tr-sp.sqrt(tr**2-4*D))/2; L2e=(tr+sp.sqrt(tr**2-4*D))/2
l1ser=sp.series(L1e.subs(sub),e,0,3).removeO()
print('l1 =', sp.simplify(l1ser), '; Markov rate alpha-mu mu\'/delta =', (al-mu*mup*e))
A1e=(K-sx**2*L1e**2)/(L2e**2-L1e**2)
A1ser=sp.series(A1e.subs(sub),e,0,3).removeO()
print('A1 =', sp.expand(sp.simplify(A1ser)), '; Markov noise =', sx**2+mu**2*sz**2*e**2)
A2e=(sx**2*L2e**2-K)/(L2e**2-L1e**2)
print('A2 =', sp.expand(sp.simplify(sp.series(A2e.subs(sub),e,0,3).removeO())))
