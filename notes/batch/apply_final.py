import json, runpy
B='/Users/pmahon/Research/Statistics/identification-through-reduction/'
P=json.load(open(B+'notes/batch/PAIRS_ALL.json'))
f1=runpy.run_path('v1/fixes.py'); f2=runpy.run_path('v2/fixes.py')
FIX={**f1['FIX'],**f2['F']}; REJ=f1['REJECT']
t=open(B+'paper/core.tex').read(); log=[]
for p in P:
    if p['id'] in REJ: log.append((p['id'],'rejected')); continue
    new=FIX.get(p['id'],p['new'])
    assert t.count(p['old'])==1,(p['id'],t.count(p['old']))
    t=t.replace(p['old'],new); log.append((p['id'],'fixed' if p['id'] in FIX else 'as proposed'))
assert set(FIX)-{p['id'] for p in P}==set(), set(FIX)-{p['id'] for p in P}
open(B+'paper/core.tex','w').write(t)
from collections import Counter; print(Counter(s for _,s in log)); json.dump(log,open(B+'notes/batch/APPLIED_2026-12-03.json','w'),indent=0)
