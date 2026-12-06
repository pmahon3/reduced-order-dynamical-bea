# Where the information along a printed-fibre direction (sigma_x fixed) sits: slow-pole shift vs second pole, by band.
import numpy as np
from scipy.integrate import quad
def poles(t):
    al,de,mu,mup,sx,sz=t; tr=al+de; D=al*de-mu*mup; sq=np.sqrt((al-de)**2+4*mu*mup)
    l1=(tr-sq)/2; l2=(tr+sq)/2; K=de**2*sx**2+mu**2*sz**2
    return l1,l2,(K-sx**2*l1**2)/(l2**2-l1**2),(sx**2*l2**2-K)/(l2**2-l1**2)
def S(w,t): l1,l2,A1,A2=poles(t); return A1/(w**2+l1**2)+A2/(w**2+l2**2)
for th in [(1,10,0.5,0.7,1,1),(1,40,0.5,0.7,1,1),(1,160,0.5,0.7,1,1)]:
    th=np.array(th,float); al,de,mu,mup,sx,sz=th
    # v_delta: d delta=1, alpha keeps r=al-mu mup/de, sigma_z keeps mu^2 sz^2/de^2
    v=np.zeros(6); v[1]=1; v[0]=-mu*mup/de**2; v[5]=sz/de
    h=1e-5
    def d(w,part):
        def f(t):
            l1,l2,A1,A2=poles(t)
            return {'slow':A1/(w**2+l1**2),'pole2':A2/(w**2+l2**2)}[part]
        return (f(th+h*v)-f(th-h*v))/(2*h)/S(w,th)
    res={}
    for band,(lo,hi) in {'w<5':(0,5),'5<w<1000 delta':(5,1000*de)}.items():
        for p in ['slow','pole2','both']:
            g=(lambda w:(d(w,'slow')+d(w,'pole2'))**2) if p=='both' else (lambda w,p=p:d(w,p)**2)
            res[(band,p)]=quad(g,lo,hi,limit=4000,points=[de] if hi>de else None)[0]/(2*np.pi)
    print('delta=%4g'%de+''.join('  %s:%s=%.2e'%(b,p,res[(b,p)]) for (b,p) in res))
