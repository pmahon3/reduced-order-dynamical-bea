import numpy as np, time
from scipy.linalg import solve_discrete_are
import kalman as km
th=np.array([1,1,np.log(40),1.0])
for D in [0.5,0.1/40]:
  Phi,Q=km.system(th,D,0.0)
  t=time.time(); 
  try:
    P=solve_discrete_are(Phi.T,km.H.T,Q,np.array([[0.0]])); F=P[0,0]; print('dare R=0',D,F,time.time()-t)
  except Exception as e: print('fail',e)
  for r in [1e-14,1e-12]:
    P=solve_discrete_are(Phi.T,km.H.T,Q,np.array([[r]])); print('dare R',r,P[0,0])
  t=time.time(); _,K,F=km.steady(th,D,0.0); print('iter',F,time.time()-t)
