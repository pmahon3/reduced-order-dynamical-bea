import sys, re, importlib.util
src = open('/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex').read()
if len(sys.argv) > 1:   # pairs re-extracted from the .md
    spec = importlib.util.spec_from_file_location('p', sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); PAIRS = m.PAIRS
else:
    sys.path.insert(0, '/tmp/p4_repairs'); from pairs import PAIRS
spans = []
ok = True
for pid, old, new in PAIRS:
    n = src.count(old)
    i = src.find(old)
    spans.append((i, i + len(old), pid))
    print(pid, 'count', n, 'at char', i)
    ok &= (n == 1)
spans.sort()
for (a0, a1, p), (b0, b1, q) in zip(spans, spans[1:]):
    if b0 < a1: print('OVERLAP', p, q); ok = False
out = src
for pid, old, new in sorted(PAIRS, key=lambda t: -src.find(t[1])):
    out = out.replace(old, new, 1)
open('/tmp/p4_repairs/core_patched.tex', 'w').write(out)
print('all count==1 and disjoint:', ok, '| pairs:', len(PAIRS))
