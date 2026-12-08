# Turn the saved outputs (l1_*.out) into markdown tables for the report. No computation beyond 2*K*U = diam/rV.
import sys, re, glob

def blocks(path):
    out, title, sub, hdr, rows = [], "", "", None, []
    def flush():
        nonlocal hdr, rows
        if hdr and rows:
            out.append((title, sub, hdr, rows))
        hdr, rows = None, []
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("## "):
            flush(); title, sub = line[3:], ""
        elif line.startswith("# "):
            flush(); sub = line[2:]
        elif line.startswith("U, "):
            flush(); hdr = [c.strip() for c in line.replace("|", "").split(",")]
        elif hdr and re.match(r"^\d+\.\d+,", line):
            rows.append([c.strip() for c in line.replace("|", "").split(",")])
        elif line.strip() == "":
            flush()
    flush()
    return out

if sys.argv[1] == "list":
    for p in sorted(glob.glob("l1_*.out")):
        for i, (t, s, h, r) in enumerate(blocks(p)):
            print(f"{p} [{i}] {t[:90]} | {s[:70]} | cols={h} | rows={len(r)}")
else:
    # args: file index caption
    p, i, cap = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    t, s, h, r = blocks(p)[i]
    add = "rV" in h and "diam" in h
    hh = list(h)
    if add:
        k = hh.index("rV"); hh.insert(k, "2KU")
    print(f"\n{cap}\n")
    print("| " + " | ".join(hh) + " |")
    print("|" + "|".join(["---:"] * len(hh)) + "|")
    for row in r:
        row = list(row)
        if add:
            k = h.index("rV")
            try:
                v = float(row[h.index("diam")]) / float(row[k]); row.insert(k, f"{v:.5f}")
            except Exception:
                row.insert(k, "-")
        print("| " + " | ".join(row) + " |")
