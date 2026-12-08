# Example C: orders of the Markov reduction's leak relative to S_xx (hand check of l.867)
import math
def S(w, al, de, mu, mup, sx, sz):
    num = sx**2*w**2 + de**2*sx**2 + mu**2*sz**2
    den = (al*de - mu*mup - w**2)**2 + w**2*(al+de)**2
    return num/den
def poles(al, de, mu, mup):
    tr = al+de; det = al*de-mu*mup
    disc = math.sqrt(tr*tr-4*det)
    return (tr-disc)/2, (tr+disc)/2
al, mu, mup, sx, sz = 1.0, 0.7, 0.5, 1.0, 0.8
print("delta  w  rel(gap+pole: S_M-S)/S   rel(slow pole term - S)/S  rel(S_M - slowpole)/S  rate_M-rate_slow")
for de in (10., 20., 40., 80., 160.):
    r = al - mu*mup/de; n2 = sx**2 + mu**2*sz**2/de**2
    ls, lf = poles(al, de, mu, mup)
    N0 = de**2*sx**2 + mu**2*sz**2
    # partial fractions in w^2: S = Ws/(w^2+ls^2) + Wf/(w^2+lf^2)
    Ws = (N0 - sx**2*ls**2)/(lf**2-ls**2)
    Wf = (N0 - sx**2*lf**2)/(ls**2-lf**2)
    for w in (0.0, 1.0):
        s = S(w, al, de, mu, mup, sx, sz)
        sM = n2/(w*w + r*r)
        slow = Ws/(w*w+ls*ls); fast = Wf/(w*w+lf*lf)
        assert abs(slow+fast-s) < 1e-12*abs(s)
        print(f"{de:6.0f} {w:3.1f}  {(sM-s)/s: .3e}   dropped pole {fast/s: .3e}   gap {(sM-slow)/s: .3e}   {r-ls: .3e}")
