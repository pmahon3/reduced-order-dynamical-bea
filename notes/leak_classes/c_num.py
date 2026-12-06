# Example C numerics, own code. Convention: S(w)=sum A_i/(w^2+l_i^2); one-pole OU dx=-r x dt+sqrt(q) dW has S=q/(w^2+r^2).
import numpy as np
def poles(al,de,mu,mup,sx,sz):
    tr=al+de; D=al*de-mu*mup; disc=(al-de)**2+4*mu*mup
    sq=np.sqrt(complex(disc)); l1=(tr-sq)/2; l2=(tr+sq)/2
    K=de**2*sx**2+mu**2*sz**2
    A1=(K-sx**2*l1**2)/(l2**2-l1**2); A2=(sx**2*l2**2-K)/(l2**2-l1**2)
    return l1,l2,A1,A2,disc
def S(w,al,de,mu,mup,sx,sz):
    return (sx**2*w**2+de**2*sx**2+mu**2*sz**2)/((al*de-mu*mup-w**2)**2+w**2*(al+de)**2)
def printed(al,de,mu,mup,sx,sz): return al-mu*mup/de, sx**2+mu**2*sz**2/de**2
print('== (a) pole reality and weights ==')
for th in [(1,0.2,0.3,-0.3,1,0.1),(1,50,0.5,-0.7,1,1),(1,1,1,-1,1,1),(1,10,0.5,0.7,1,1)]:
    l1,l2,A1,A2,disc=poles(*th); w=np.array([0.,0.7,3.,40.])
    pf=A1/(w**2+l1**2)+A2/(w**2+l2**2)
    print(th,'disc=%.3g'%disc,'l1=%s l2=%s'%(np.round(l1,4),np.round(l2,4)),'A1=%s A2=%s'%(np.round(A1,5),np.round(A2,6)),
          'max|pf-S|=%.1e'%np.max(np.abs(pf-S(w,*th))))
def split(th,w):
    l1,l2,A1,A2,_=poles(*th); l1,l2,A1,A2=[np.real(x) for x in (l1,l2,A1,A2)]
    r,q=printed(*th); St=S(w,*th)
    gap=A1/(w**2+l1**2)-q/(w**2+r**2); pole2=A2/(w**2+l2**2)
    return St,gap,pole2
print('\n== (b) delta alone growing: alpha=1,mu=0.5,mu\'=0.7,sx=sz=1 (and mu\'=-0.7) ==')
for mup in [0.7,-0.7]:
  for w0 in ['0','0.5','2','delta']:
    row=[]
    for de in [10,20,40,80,160]:
        th=(1,de,0.5,mup,1,1); w=de if w0=='delta' else float(w0)
        St,g,p=split(th,w); row.append((de,abs(g)/St,abs(p)/St))
    de=np.array([x[0] for x in row]); G=np.array([x[1] for x in row]); P=np.array([x[2] for x in row])
    sl=lambda y: np.polyfit(np.log(de),np.log(np.maximum(y,1e-300)),1)[0]
    print("mu'=%4.1f w=%-6s gap/S: %s slope %.2f | pole2/S: %s slope %.2f"%(mup,w0,' '.join('%.2e'%x for x in G),sl(G),' '.join('%.2e'%x for x in P),sl(P)))
print('\n== (b) fast scaling delta=d/e, mu\'=m/e, sigma_z=s/sqrt(e): alpha=1,mu=0.5,d=1,m=0.7,sx=s=1 ==')
for w0 in ['0','0.5','1/e']:
    row=[]
    for e in [0.1,0.03,0.01,0.003,0.001]:
        th=(1,1/e,0.5,0.7/e,1,1/np.sqrt(e)); w=1/e if w0=='1/e' else float(w0)
        St,g,p=split(th,w); row.append((e,abs(g)/St,abs(p)/St))
    E=np.array([x[0] for x in row]); G=np.array([x[1] for x in row]); P=np.array([x[2] for x in row])
    sl=lambda y: np.polyfit(np.log(E),np.log(np.maximum(y,1e-300)),1)[0]
    print("w=%-4s gap/S: %s slope %.2f | pole2/S: %s slope %.2f"%(w0,' '.join('%.2e'%x for x in G),sl(G),' '.join('%.2e'%x for x in P),sl(P)))
print('\n== (b) total leak (S - S_M)/S, sup over w and L2(dw/S^2) ==')
for de in [10,40,160]:
    th=(1,de,0.5,0.7,1,1); r,q=printed(*th); w=np.linspace(0,20*de,400001)
    St=S(w,*th); SM=q/(w**2+r**2); rel=(St-SM)/St
    print('delta=%4d sup|rel|=%.2e at w=%.3g ; rel at w=0: %.1e ; rel at w=20 delta: %.2e (vs -mu^2 sz^2/(delta^2 sx^2)=%.2e)'%(de,np.max(np.abs(rel)),w[np.argmax(np.abs(rel))],rel[0],rel[-1],-0.25/de**2))
print('\n== (c) 2(C(0)-C(tau))/tau as tau->0 ==')
for th in [(1,10,0.5,0.7,1,1),(1,50,0.5,-0.7,1,1)]:
    l1,l2,A1,A2,_=poles(*th); l1,l2,A1,A2=[np.real(x) for x in (l1,l2,A1,A2)]; r,q=printed(*th)
    C=lambda t: A1*np.exp(-l1*t)/(2*l1)+A2*np.exp(-l2*t)/(2*l2)
    CM=lambda t: q*np.exp(-r*t)/(2*r)
    for tau in [1e-2,1e-4,1e-6]:
        print(th,'tau=%.0e true %.8f  one-pole(printed) %.8f  one-pole(exact slow pole) %.8f'%(tau,2*(C(0)-C(tau))/tau,2*(CM(0)-CM(tau))/tau,A1*(1-np.exp(-l1*tau))/(l1*tau)))
    print('   sigma_x^2=%.8f q=%.8f A1=%.8f'%(th[4]**2,q,A1))
