# K6: record events of the triangle design inside P({0,1}^3).
# (a) disjoint pairs from different records: least upper bound among record events?
# (b) Dynkin closure (complement + disjoint union): size, intersection-closed, = box-balanced family?
import itertools
pts = list(itertools.product((0, 1), repeat=3)); idx = {p: n for n, p in enumerate(pts)}
FULL = 255
ctx = {"AB": (0, 1), "BC": (1, 2), "CA": (2, 0)}
loc = list(itertools.product((0, 1), repeat=2))
blocks = {}
for k, (i, j) in ctx.items():
    B = set()
    for r in range(1 << 4):
        S = {loc[t] for t in range(4) if (r >> t) & 1}
        B.add(sum(1 << idx[p] for p in pts if (p[i], p[j]) in S))
    blocks[k] = B
R = set().union(*blocks.values())
print("record events:", len(R))
home = {e: {k for k in blocks if e in blocks[k]} for e in R}
fail = 0; total = 0; example = None
for x, y in itertools.combinations(R, 2):
    if x & y or not x or not y: continue
    if home[x] & home[y]: continue          # commeasurable: join exists inside a block
    total += 1
    ub = [z for z in R if (z & (x | y)) == (x | y)]
    least = [z for z in ub if all((z & w) == z for w in ub)]
    if not least:
        fail += 1
        if example is None:
            mins = [z for z in ub if not any(w != z and (w & z) == w for w in ub)]
            example = (x, y, mins)
def show(m): return "{" + ",".join("".join(map(str, p)) for p in pts if (m >> idx[p]) & 1) + "}"
print("disjoint cross-record pairs:", total, " without a least upper bound:", fail)
x, y, mins = example
print("example x =", show(x), " y =", show(y), " minimal upper bounds:", [show(m) for m in mins])
# the pair named in the note: x={a=1,b=0}, y={b=1,c=0}
xn = sum(1 << idx[p] for p in pts if p[0] == 1 and p[1] == 0)
yn = sum(1 << idx[p] for p in pts if p[1] == 1 and p[2] == 0)
ub = [z for z in R if (z & (xn | yn)) == (xn | yn)]
mins = [z for z in ub if not any(w != z and (w & z) == w for w in ub)]
print("note's pair: x =", show(xn), " y =", show(yn), " minimal upper bounds:", [show(m) for m in mins])
# (b) Dynkin closure
D = set(R) | {0, FULL}
while True:
    new = {FULL ^ a for a in D} | {a | b for a in D for b in D if not (a & b)}
    if new <= D: break
    D |= new
inter_closed = all((a & b) in D for a in D for b in D)
def parity_balanced(m):
    return sum(1 for p in pts if (m >> idx[p]) & 1 and sum(p) % 2 == 0) == sum(1 for p in pts if (m >> idx[p]) & 1 and sum(p) % 2 == 1)
bal = {m for m in range(256) if parity_balanced(m)}
print("Dynkin closure size:", len(D), " intersection-closed:", inter_closed,
      " box-balanced family size:", len(bal), " closure == balanced:", D == bal)
