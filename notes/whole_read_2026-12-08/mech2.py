#!/usr/bin/env python3
"""Mechanical check, snapshot against new. Counts (multisets), not sets.
usage: mech2.py OLD NEW"""
import re, sys
from collections import Counter
old_full=open(sys.argv[1]).read(); new_full=open(sys.argv[2]).read()
def body(s): return s[s.index(r'\begin{document}'):]
old,new=body(old_full),body(new_full)
print('preamble identical:', old_full[:old_full.index(r'\begin{document}')]==new_full[:new_full.index(r'\begin{document}')])

def braced(s,tag):
    out=[];i=0
    while True:
        j=s.find(tag,i)
        if j<0: break
        k=j+len(tag);d=1
        while d:
            c=s[k]; d+=(c=='{')-(c=='}'); k+=1
        out.append(s[j:k]); i=k
    return out
def diff(name,co,cn,show=True):
    lost={k:(co[k],cn[k]) for k in co if cn[k]<co[k]}
    gained={k:(co[k],cn[k]) for k in cn if cn[k]>co[k]}
    print(f'{name}: total {sum(co.values())} -> {sum(cn.values())}; lost {lost if lost else "none"}; gained {gained if gained else "none"}')
    return lost,gained

# 1. footnotes as printed: \footnote{ and \CHECK{ in the body (the \CHECKin marks sit inside footnotes)
fo=braced(old,r'\footnote{')+braced(old,r'\CHECK{'); fn=braced(new,r'\footnote{')+braced(new,r'\CHECK{')
bs=chr(92); print('footnotes as printed: %d -> %d  (footnote %d -> %d, CHECK %d -> %d, CHECKin %d -> %d)'%(len(fo),len(fn),len(braced(old,bs+'footnote{')),len(braced(new,bs+'footnote{')),len(braced(old,bs+'CHECK{')),len(braced(new,bs+'CHECK{')),len(braced(old,bs+'CHECKin{')),len(braced(new,bs+'CHECKin{'))))
co,cn=Counter(fo),Counter(fn)
ch_old=[f for f in co if cn[f]<co[f]]; ch_new=[f for f in cn if co[f]<cn[f]]
print(f'footnote bodies byte-identical: {not ch_old and not ch_new}; changed old {len(ch_old)}, new {len(ch_new)}')
for f in ch_old: print('   OLD:',f[:110].replace('\n',' '),'...')
for f in ch_new: print('   NEW:',f[:110].replace('\n',' '),'...')

# 2. citations: command + all optional args + key group, whole
cite_pat=r'\\(?:paren|text|foot|auto)?cites?\*?(?:(?:\[[^\]]*\])*\{[^}]*\})+'
diff('cite (command+locators+keys)',Counter(re.findall(cite_pat,old)),Counter(re.findall(cite_pat,new)))
def keys(s):
    c=Counter()
    for m in re.finditer(cite_pat,s):
        for g in re.findall(r'\{([^}]*)\}',m.group(0)):
            for k in g.split(','): c[k.strip()]+=1
    return c
diff('cite keys',keys(old),keys(new))
def locs(s):
    c=Counter()
    for m in re.finditer(cite_pat,s):
        for g in re.findall(r'\[([^\]]*)\]',m.group(0)): c[g]+=1
    return c
diff('optional locator arguments',locs(old),locs(new))

# 3. labels, refs, paths
diff('label',Counter(re.findall(r'\\label\{[^}]*\}',old)),Counter(re.findall(r'\\label\{[^}]*\}',new)))
ro,rn=Counter(re.findall(r'\\(?:eq)?ref\{[^}]*\}',old)),Counter(re.findall(r'\\(?:eq)?ref\{[^}]*\}',new))
diff('ref/eqref (counts)',ro,rn)
to=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',old)); tn=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',new))
print('ref targets no longer referred to:',sorted(to-tn) or 'none','; new targets:',sorted(tn-to) or 'none')
labs=set(re.findall(r'\\label\{([^}]*)\}',new)); print('ref targets without a label:',sorted(tn-labs) or 'none')
diff('path',Counter(re.findall(r'\\path\{[^}]*\}',old)),Counter(re.findall(r'\\path\{[^}]*\}',new)))

# 4. numbers: (a) the regex of the earlier passes; (b) every digit string, whatever precedes it
numA=r'(?<![A-Za-z\\{_^])\d+(?:\.\d+)?(?:\\%)?'
diff('number (earlier passes\' regex)',Counter(re.findall(numA,old)),Counter(re.findall(numA,new)))
numB=r'\d+(?:[.,]\d+)*(?:\\%)?'
diff('number (every digit string)',Counter(re.findall(numB,old)),Counter(re.findall(numB,new)))

# 5. locators written in prose
pats={
 'section locators (\\S..)': r'\\S(?:\\S)?\s?[0-9IVX][0-9IVX.]*(?:--[0-9.]+)?',
 'named locators (Thm, Cor., Def., Remark, Lemma, Prop., Assumptions, Table, Fig., ch., clauses, eqs.)': r'(?:Thm|Theorems?|Cor\.|Def\.|Remark|Lemma|Prop\.|Assumptions?|Table|Fig\.|ch\.|clauses?|eqs?\.|Result|Ch\.)~?\s?[A-Za-z]{0,3}[\dIVX][\w.()\-]*(?:--[\w.()]+)?',
 'page locators (p., pp.)': r'pp?\.~\d+(?:--\d+)?',
 'equation-number locators ((n.m))': r'\(\d+(?:\.\d+)*[a-z]?\)(?:--\(\d+(?:\.\d+)*\))?',
 'CHECK marks': r'\\CHECK(?:in)?\{',
}
for n,p in pats.items(): diff(n,Counter(re.findall(p,old)),Counter(re.findall(p,new)))

# 6. qualifier phrases and hypothesis keywords (counts in the body)
phr=['to first order','first order','to leading order','leading order','\\epsilon=0','\\epsilon>0','positive definite','checked numerically','as checked numerically',
 'checked symbolically','assumed expansion','assumed and not derived','stated without proof','need not be','which it need not be','held fixed','at this order','same check','roughly','only shifts',
 'if and only if','exactly when','at least','with equality','enters only through','for a slow--fast reduction','whole of a','blocks fixed','efficient information','limiting risk',
 'returns no value','injective','constant rank','stationary','ergodic','independent','coarse','continuous','nonsingular','singular','at the stated level of confidence','locally or globally',
 'on a neighbourhood','near $\\theta$','not decided here','conjecture','Conjecture','by my reading','not read','unread','working-paper version','preprint','arXiv','without proof','Monte Carlo',
 'under that hypothesis','chain rule','vanishes on','up to the leak','by hand','pre-registered','scalar','differentiable','smooth','Lipschitz','bounded','open','compact','in general','at a point']
print('phrase counts (old -> new), changed only:')
same=[]
for k in phr:
    a,b=old.count(k),new.count(k)
    if a!=b: print(f'   {k!r}: {a} -> {b}' + ('   <-- FEWER' if b<a else '   (more)'))
    else: same.append(f'{k} {a}')
print('   unchanged:', '; '.join(same))

# 7. protected regions, byte for byte
def between(s,a,b):
    if a not in s or b not in s[s.index(a):]: return 'ANCHOR MISSING: '+a[:40]
    i=s.index(a); j=s.index(b,i); return s[i:j]
prot={
 'Opening': (r'\section*{Opening}', r'\section{Backward error}'),
 'Definition 3 and the paragraph with the results array': (r'\begin{definition}[classes of reduction', 'Examples (Appendix'),
 'Figure 2 (environment, with caption)': (r'\begin{figure}[htbp]\centering'+'\n'+r'\resizebox', r'\subsection{The kernel of the reduction'),
 'the diagram of \\S2.2 (tikzcd)': (r'\begin{tikzcd}', r'\end{tikzcd}'),
 'Figure 1 (environment, with caption)': (r'\begin{figure}[htbp]\centering'+'\n'+r'\begin{tikzpicture}', 'With noise the model is'),
 'Figure 3 (environment, with caption)': (r'\begin{figure}[htbp]\centering'+'\n'+r'\includegraphics', r'\subsection{Example B'),
 'the sentence of \\S2.6 on the details and its display': ('With no leak and $\\Lambda$ injective the fibre is', r'\section{Several conditions}'),
}
for n,(a,b) in prot.items():
    print(f'protected, {n}: identical = {between(old,a,b)==between(new,a,b)}')
caps_o=braced(old,r'\caption{'); caps_n=braced(new,r'\caption{'); print('captions identical:',caps_o==caps_n, len(caps_o))
# theorem-like statements: which changed
for env in ['definition','lemma','proposition','conjecture','remark']:
    eo=re.findall(r'\\begin\{%s\}.*?\\end\{%s\}'%(env,env),old,flags=re.S); en=re.findall(r'\\begin\{%s\}.*?\\end\{%s\}'%(env,env),new,flags=re.S)
    chg=[i for i,(x,y) in enumerate(zip(eo,en),1) if x!=y]
    print(f'{env}: {len(eo)} -> {len(en)}; changed (by order of appearance): {chg or "none"}')
# displays: count
for env in ['equation','gather','gather*','align','alignedat','array','cases','itemize','enumerate','tikzcd']:
    pe=r'\\begin\{'+re.escape(env)+r'\}'; print('env %s: %d -> %d'%(env,len(re.findall(pe,old)),len(re.findall(pe,new))),end='; ')
bs=chr(92); print(); print('unnumbered displays: %d -> %d'%(old.count(bs+'[')-old.count(bs*2+'['), new.count(bs+'[')-new.count(bs*2+'[')))
# words
import subprocess
print('wc -w:', len(old_full.split()), '->', len(new_full.split()), '; source lines:', old_full.count('\n'), '->', new_full.count('\n'))
