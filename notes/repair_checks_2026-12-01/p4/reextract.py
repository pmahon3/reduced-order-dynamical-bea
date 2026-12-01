import re
md = open('/Users/pmahon/Research/Statistics/identification-through-reduction/notes/PROP4_CONCLUSION_REPAIRS_2026-12-01.md').read()
olds = dict(re.findall(r"\*\*(R\d+): old\*\* \(occurs once in core.tex\)\n\n````latex\n(.*?)\n````", md, re.S))
news = dict(re.findall(r"\*\*(R\d+): new\*\*\n\n````latex\n(.*?)\n````", md, re.S))
with open('/tmp/p4_repairs/pairs_from_md.py', 'w') as f:
    f.write('PAIRS = ' + repr([(k, olds[k], news[k]) for k in olds]) + '\n')
import sys; sys.path.insert(0, '/tmp/p4_repairs'); from pairs import PAIRS
print('extracted', len(olds), 'identical to pairs.py:', [(k, o, n) for k, o, n in PAIRS] == [(k, olds[k], news[k]) for k in olds])
