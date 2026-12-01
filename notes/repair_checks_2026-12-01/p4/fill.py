import sys; sys.path.insert(0, '/tmp/p4_repairs'); from pairs import PAIRS
t = open('template.md').read()
for pid, old, new in PAIRS:
    assert '````' not in old + new
    block = f"**{pid}: old** (occurs once in core.tex)\n\n````latex\n{old}\n````\n\n**{pid}: new**\n\n````latex\n{new}\n````"
    assert t.count('{{' + pid + '}}') == 1, pid
    t = t.replace('{{' + pid + '}}', block)
assert '{{' not in t
open('/Users/pmahon/Research/Statistics/identification-through-reduction/notes/PROP4_CONCLUSION_REPAIRS_2026-12-01.md', 'w').write(t)
