import numpy as np
rng=np.random.default_rng(0)
worst=0; n_fin=0; n_inf=0
for trial in range(300):
    n=rng.integers(2,7); k=rng.integers(1,7); r=rng.integers(1,min(n,k)+1)
    J=rng.normal(size=(k,r))@rng.normal(size=(r,n))          # rank r, may be deficient
    if trial%2==0:                                              # claim readable from the data: Dg = J^T w
        Dg=(J.T@rng.normal(size=k))
        # primal sup via: maximise Dg v s.t. ||Jv||<=1. Parametrise v = J^+ u + kernel part (kernel part irrelevant since Dg kills ker J)
        Jp=np.linalg.pinv(J)
        # sup over u in range(J), ||u||<=1 of Dg J^+ u = ||P_range (J^+)^T Dg||
        a=(Jp.T@Dg); U_,s,_=np.linalg.svd(J); Ur=U_[:,:r]; sup=np.linalg.norm(Ur@(Ur.T@a))
        # dual min over w with J^T w = Dg: least-norm solution
        w0=np.linalg.pinv(J.T)@Dg; assert np.allclose(J.T@w0,Dg,atol=1e-8)
        mn=np.linalg.norm(w0)
        # random other solutions are no smaller
        N=np.linalg.svd(J.T)[2][r:].T if r<k else np.zeros((k,0))
        for _ in range(20):
            w=w0+N@rng.normal(size=N.shape[1]) if N.shape[1] else w0
            assert np.linalg.norm(w)>=mn-1e-9
        # brute-force primal sup by sampling v
        best=0
        for _ in range(4000):
            v=rng.normal(size=n); Jv=np.linalg.norm(J@v)
            if Jv>1e-12: best=max(best,abs(Dg@v)/Jv)
        quad=np.sqrt(Dg@np.linalg.pinv(J.T@J)@Dg)
        worst=max(worst,abs(sup-mn),abs(quad-mn)); vstar=np.linalg.pinv(J)@w0/mn; assert np.linalg.norm(J@vstar)<=1+1e-9 and abs(abs(Dg@vstar)-mn)<1e-8, (Dg@vstar,mn); assert best<=mn+1e-8, (best,mn)
        n_fin+=1
    else:                                                       # generic Dg: not in rowspan when J rank-deficient in columns
        Dg=rng.normal(size=n)
        resid=Dg-J.T@np.linalg.lstsq(J.T,Dg,rcond=None)[0]
        if np.linalg.norm(resid)>1e-8:
            # no w: sup must be unbounded; exhibit v in ker J with Dg v != 0
            Kn=np.linalg.svd(J)[2][r:].T
            v=Kn[:,np.argmax(np.abs(Dg@Kn))]; assert np.linalg.norm(J@v)<1e-8 and abs(Dg@v)>1e-8
            n_inf+=1
print('finite cases',n_fin,'max |sup-min|,|quad-min|',worst,'infinite cases',n_inf)
