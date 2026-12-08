import re,sys
s=open(sys.argv[1]).read()
lines=s.split('\n')
# map offsets to line numbers
offs=[0]
for l in lines: offs.append(offs[-1]+len(l)+1)
import bisect
def ln(i): return bisect.bisect_right(offs,i)
def grab(tag):
    out=[];i=0
    while True:
        j=s.find(tag,i)
        if j<0: break
        k=j+len(tag);d=1
        while d:
            c=s[k]; d+=(c=='{')-(c=='}'); k+=1
        out.append((ln(j),s[j:k])); i=k
    return out
fs=grab(r'\footnote{')[1:]+grab(r'\CHECK{')[1:]
fs.sort()
for n,(l,t) in enumerate(fs,1):
    print(f'--- [{n}] line {l}, {len(t.split())} words')
    print(t)
