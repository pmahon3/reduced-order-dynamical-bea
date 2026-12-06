# Example C under the fast scaling delta=d/e, mu'=m/e, sigma_z=s/sqrt(e): z fast with O(1) variance and O(1) effect on x
import sympy as sp
al,mu,sx,d,m,s,e=sp.symbols('alpha mu sigma_x d m s epsilon',positive=True)
de=d/e; mup=m/e; sz=s/sp.sqrt(e)
tr=al+de; D=al*de-mu*mup; K=de**2*sx**2+mu**2*sz**2
r=sp.sqrt(tr**2-4*D)
l1=(tr-r)/2; l2=(tr+r)/2
A1=(K-sx**2*l1**2)/(l2**2-l1**2); A2=(sx**2*l2**2-K)/(l2**2-l1**2)
rate=al-mu*mup/de; q=sx**2+mu**2*sz**2/de**2
ser=lambda x,n=3: sp.simplify(sp.series(x,e,0,n).removeO())
print('l1 =',ser(l1)); print('Markov rate =',sp.simplify(rate))
print('A1 =',ser(A1)); print('Markov noise q =',sp.simplify(q))
print('A2 =',ser(A2))
import math
def num(ev,w):
    v={al:1.0,mu:0.5,sx:1.0,d:1.0,m:0.7,s:1.0,e:ev}
    S=(sx**2*w**2+K)/((D-w**2)**2+w**2*tr**2)
    M=q/(w**2+rate**2); P2=A2/(w**2+l2**2)
    Sv=float(S.subs(v)); return abs(Sv-float(M.subs(v)))/Sv, abs(float(P2.subs(v)))/Sv, float(A2.subs(v))
for ev in [0.1,0.01,0.001]:
    for w in [0.5]:
        print('eps',ev,'w',w,' |S-Markov|/S, |pole2|/S, A2 =',num(ev,w))
    print('eps',ev,'w=1/eps', num(ev,1/ev))
