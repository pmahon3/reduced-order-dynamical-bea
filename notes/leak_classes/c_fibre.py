# Example C: printed Markov fibre; exact slow pole along it; dS split; Whittle info by direction; line 803 observables.
import numpy as np
from scipy.linalg import null_space
from scipy.integrate import quad
def poles(t):
    al,de,mu,mup,sx,sz=t; tr=al+de; D=al*de-mu*mup; sq=np.sqrt((al-de)**2+4*mu*mup)
    l1=(tr-sq)/2; l2=(tr+sq)/2; K=de**2*sx**2+mu**2*sz**2
    return l1,l2,(K-sx**2*l1**2)/(l2**2-l1**2),(sx**2*l2**2-K)/(l2**2-l1**2)
def S(w,t):
    al,de,mu,mup,sx,sz=t
    return (sx**2*w**2+de**2*sx**2+mu**2*sz**2)/((al*de-mu*mup-w**2)**2+w**2*(al+de)**2)
def rhoM(t): al,de,mu,mup,sx,sz=t; return np.array([al-mu*mup/de, sx**2+mu**2*sz**2/de**2])
def rho4(t): al,de,mu,mup,sx,sz=t; return np.array([al+de,al*de-mu*mup,sx**2,de**2*sx**2+mu**2*sz**2])
def jac(f,t,h=1e-6):
    t=np.array(t,float); return np.array([(f(t+h*e)-f(t-h*e))/(2*h) for e in np.eye(len(t))]).T
for th in [(1,10,0.5,0.7,1,1),(1,40,0.5,0.7,1,1),(1,40,0.5,-0.7,1,1)]:
    th=np.array(th,float); de=th[1]
    N=null_space(jac(rhoM,th))            # 4-dim fibre tangent of the printed reduction
    # basis vector with sigma_x fixed vs moving sigma_x: pick combos
    # direction moving sigma_x along the fibre: solve with dsx=1
    JM=jac(rhoM,th)
    # v_sx: d sigma_x =1, d sigma_z compensates, others 0
    v_sx=np.zeros(6); v_sx[4]=1; v_sx[5]=-(JM[1,4])/JM[1,5]
    # v_de: d delta =1, d alpha compensates rate, sigma_z compensates noise, sigma_x fixed
    v_de=np.zeros(6); v_de[1]=1; v_de[0]=-JM[0,1]/JM[0,0]; v_de[5]=-JM[1,1]/JM[1,5]
    for name,v in [('v_delta (sx fixed)',v_de),('v_sigx',v_sx)]:
        assert np.allclose(JM@v,0,atol=1e-8)
        pl=lambda t: np.array(poles(t)[0::2])  # (l1,A1)
        dslow=jac(pl,th)@v; d4=jac(rho4,th)@v
        print('delta=%g %-19s D(l1,A1)v=%s  D(rho4)v=%s'%(de,name,np.round(dslow,7),np.round(d4,4)))
        # split dS/dv into slow-pole part and second-pole part
        for w in [0.5,2.0,de]:
            h=1e-6
            def parts(t):
                l1,l2,A1,A2=poles(t); return np.array([A1/(w**2+l1**2),A2/(w**2+l2**2)])
            dp=(parts(th+h*v)-parts(th-h*v))/(2*h)
            print('      w=%-6g dS_slow/S=% .2e  dS_pole2/S=% .2e'%(w,dp[0]/S(w,th),dp[1]/S(w,th)))
        # Whittle information per unit time along v with cutoff Omega
        def integrand(w):
            h=1e-6; return ((np.log(S(w,th+h*v))-np.log(S(w,th-h*v)))/(2*h))**2
        out=[]
        for Om in [10*de,100*de,1000*de]:
            val=quad(integrand,0,Om,limit=2000,points=[1,de])[0]/(2*np.pi)
            out.append(val)
        print('      Whittle I_vv per unit time, cutoff 10,100,1000 x delta: %s'%' '.join('%.3e'%x for x in out))
    # line 803: variance and leading rate
    l1,l2,A1,A2=poles(th); r,q=rhoM(th)
    vt=A1/(2*l1)+A2/(2*l2); vm=q/(2*r)
    print('delta=%g variance true %.6f Markov %.6f rel diff %.1e ; rate l1 %.6f vs r %.6f diff %.1e\n'%(de,vt,vm,(vm-vt)/vt,l1,r,r-l1))
