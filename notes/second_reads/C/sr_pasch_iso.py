# Are R2.2b's Pasch family and K17's Pasch family the same up to relabelling (S4 on 1..4) and bit flips per quantity?
import itertools
Q = [(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]            # quantity index -> label pair
REC = {i: [q for q in Q if i in q] for i in range(1,5)}  # record i reads its three pairs in this order
def fam(d):  # d: record -> list of bitstrings in REC order -> set of (record, frozenset of {quantity: bit})
    return {(i, frozenset(frozenset(zip(REC[i], map(int, p))) for p in ps)) for i, ps in d.items()}
r22b = fam({1: ["000","010","110","011"], 2: ["000","100","110","101"], 3: ["000","010","110","011"], 4: ["011","101","110","111"]})
k17 = fam({1: ["001","010","100"], 2: ["011","101","110","111"], 3: ["000","101","110"], 4: ["001","100","111"]})
def apply(F, perm, flip):
    out = set()
    for i, pts in F:
        newpts = frozenset(frozenset((tuple(sorted((perm[a], perm[b]))), bit ^ flip[tuple(sorted((perm[a], perm[b])))]) for (a, b), bit in pt) for pt in pts)
        out.add((perm[i], newpts))
    return out
hits = 0
for p in itertools.permutations(range(1,5)):
    perm = dict(zip(range(1,5), p))
    for bits in itertools.product([0,1], repeat=6):
        flip = dict(zip(Q, bits))
        if apply(r22b, perm, flip) == k17: hits += 1
print("maps taking R2.2b's vertex family to K17's:", hits)
print("sizes:", sorted(len(p) for _, p in r22b), sorted(len(p) for _, p in k17))
