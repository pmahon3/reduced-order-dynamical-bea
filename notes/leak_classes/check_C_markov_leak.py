# Example C: size of the dropped pole against the coefficient mismatch of the printed Markov reduction
import math
def parts(al,de,mu,mup,sx,sz):
    tr=al+de; D=al*de-mu*mup; K=de**2*sx**2+mu**2*sz**2
    disc=tr**2-4*D
    assert disc>0
    l1=(tr-math.sqrt(disc))/2; l2=(tr+math.sqrt(disc))/2
    A1=(K-sx**2*l1**2)/(l2**2-l1**2); A2=(sx**2*l2**2-K)/(l2**2-l1**2)
    S=lambda w:(sx**2*w**2+K)/((D-w**2)**2+w**2*tr**2)
    rate=al-mu*mup/de; q=sx**2+mu**2*sz**2/de**2
    M=lambda w:q/(w**2+rate**2)
    P1=lambda w:A1/(w**2+l1**2)
    P2=lambda w:A2/(w**2+l2**2)
    return S,M,P1,P2,A1,A2,l1,l2
for de in [10.,100.,1000.]:
    S,M,P1,P2,A1,A2,l1,l2=parts(1.0,de,0.5,0.7,1.0,1.0)
    print(f"delta={de:6.0f} A1={A1:.6f} A2={A2:.3e} l2={l2:.2f}")
    for w in [0.0,0.5,2.0,de]:
        print(f"   w={w:8.1f} S={S(w):.6e} |S-Markov|/S={abs(S(w)-M(w))/S(w):.2e} |second pole|/S={abs(P2(w))/S(w):.2e} |S-P1|/S={abs(S(w)-P1(w))/S(w):.2e}")
# fast regime with negative second weight
S,M,P1,P2,A1,A2,l1,l2=parts(1.0,50.,0.5,-0.7,1.0,1.0)
print('mu mu\'<0, delta=50: A1=',A1,' A2=',A2)
