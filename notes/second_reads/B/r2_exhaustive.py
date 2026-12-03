"""Second read of R2 (window lemma), discrete exact instances.
A set of grid cells that is 4-connected and meets every row and column in one run
has an open interior satisfying R2's hypotheses; an open cell-rectangle R gives Omega∩R = interior of
(cells in both). Claim: every such intersection is 4-connected (or empty) and has no hole.
Exhaustive over all such sets on n x m grids (enumeration by row runs), not sampled.
Defeat: one window that is disconnected or has a hole."""
import itertools, sys
def runs(m):
    out=[None]
    for a in range(m):
        for b in range(a,m): out.append((a,b))
    return out
def comps4(cells):
    cells=set(cells); seen=set(); k=0
    for c in cells:
        if c in seen: continue
        k+=1; st=[c]; seen.add(c)
        while st:
            i,j=st.pop()
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(i+d[0],j+d[1])
                if q in cells and q not in seen: seen.add(q); st.append(q)
    return k
def has_hole(cells,n,m):
    # bounded 8-component of complement within padded grid
    cells=set(cells); comp=set((i,j) for i in range(-1,n+1) for j in range(-1,m+1))-cells
    seen=set(); st=[(-1,-1)]; seen.add((-1,-1))
    while st:
        i,j=st.pop()
        for di in (-1,0,1):
            for dj in (-1,0,1):
                q=(i+di,j+dj)
                if q in comp and q not in seen: seen.add(q); st.append(q)
    return len(seen)<len(comp)
n,m=int(sys.argv[1]),int(sys.argv[2])
R=runs(m); nsets=0; nwin=0; bad=0; ctrl_sets=0; ctrl_disc=0
for rows in itertools.product(R,repeat=n):
    cells=[(i,j) for i,r in enumerate(rows) if r for j in range(r[0],r[1]+1)]
    if not cells: continue
    # nonempty rows contiguous handled by connectivity
    if comps4(cells)!=1: continue
    cs=set(cells)
    colconv=True
    for j in range(m):
        col=[i for i in range(n) if (i,j) in cs]
        if col and col[-1]-col[0]+1!=len(col): colconv=False;break
    if not colconv:
        # control arm: row-convex, connected, not column-convex
        ctrl_sets+=1
        for i0 in range(n):
            for i1 in range(i0,n):
                for j0 in range(m):
                    for j1 in range(j0,m):
                        w=[c for c in cells if i0<=c[0]<=i1 and j0<=c[1]<=j1]
                        if w and comps4(w)>1: ctrl_disc+=1
        continue
    nsets+=1
    for i0 in range(n):
        for i1 in range(i0,n):
            for j0 in range(m):
                for j1 in range(j0,m):
                    w=[c for c in cells if i0<=c[0]<=i1 and j0<=c[1]<=j1]
                    if not w: continue
                    nwin+=1
                    if comps4(w)>1 or has_hole(w,n,m): bad+=1
print(f"grid {n}x{m}: hv-convex connected sets {nsets}, windows {nwin}, bad {bad}; control sets {ctrl_sets}, control disconnected windows {ctrl_disc}")
