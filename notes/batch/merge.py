import re, json, builtins
N='/Users/pmahon/Research/Statistics/identification-through-reduction/notes/'
CORE='/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex'
src=open('/tmp/gap_recount/build.py').read()
src=src.replace("open(OUT, 'w').write('\\n'.join(L))","pass")
g={}; exec(compile(src,'build','exec'),g)
items=[]
for r in g['rows']:
    if r['status']=='OPEN' and r['group'] in 'abcd':
        for i,(o,n) in enumerate(r['pairs']):
            items.append(dict(id=r['id']+(f'.{i+1}' if len(r['pairs'])>1 else ''),src='GAP',group=r['group'],where=r['sec'],defect=r['defect'],note=r['note'],old=o,new=n))
def reads(fn,tag,skip_bib=True):
    t=open(N+'literature/'+fn).read()
    out=[]
    for m in re.finditer(r"- old: `(.+?)`\n- new: `(.+?)`\n",t):
        out.append((m.start(),m.group(1),m.group(2)))
    for m in re.finditer(r"```latex\n(.+?)\n```\n\n```latex\n(.+?)\n```",t,re.S):
        out.append((m.start(),m.group(1),m.group(2)))
    out.sort()
    return out
core=open(CORE).read()
for fn,tag in [('READS_A_2026-12-03.md','RA'),('READS_B_2026-12-03.md','RB')]:
    k=0
    for pos,o,n in reads(fn,tag):
        if core.count(o)!=1: print('skip (not in core.tex once):',tag,o[:70]); continue
        k+=1; items.append(dict(id=f'{tag}{k}',src=tag,group='cite',where='',defect='',note='',old=o,new=n))
json.dump(items,open('batch.json','w'),indent=1,ensure_ascii=False)
print(len(items),'pairs')
# sequential application test
t=core; bad=[]
for it in items:
    c=t.count(it['old'])
    if c!=1: bad.append((it['id'],c)); continue
    t=t.replace(it['old'],it['new'])
print('conflicts:',bad)
open('core_all.tex','w').write(t)
