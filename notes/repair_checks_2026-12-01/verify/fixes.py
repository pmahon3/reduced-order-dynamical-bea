import sys
P=[
("S2-R1","take $\\hat x=x_{\\theta'}$ from the start $x_\\theta(0)$","take for $\\hat x$ the solution of $\\dot x=F_{\\theta'}(x)$ from $x_\\theta(0)$"),
("S2-R2","That solution must be twice continuously differentiable in its start, with bounded moments.","It holds when that solution is twice continuously differentiable in its start, with bounded moments."),
("S2-R3a","With the same noise, path by path:","With the same noise, almost surely:"),
("S2-R3b","and its moment bounds (5)--(6) for some $p>4$","and moment bounds, its (5)--(6) among them, for some $p>4$"),
("S2-R10a","That needs $J$ of constant rank","It holds with the binding function smooth, $J$ of constant rank"),
("P4-R1","and no leak imitates a change of them","and the error of an approximate reduction does not imitate a change of them"),
("S2-R10b","and $\\cond_g$ its largest value there.","and $\\cond_g$ its supremum there."),
("P4-R4","with covariance $I_{\\mathcal{C}}$ as in \\eqref{eq:fisher}","with covariance $I_{\\mathcal{C}}$, the information of \\eqref{eq:fisher} for that length"),
("P4-R8","as \\eqref{eq:pathdistance} gives for a stationary record of the whole state,","as \\eqref{eq:pathdistance} gives for drift parameters and a stationary record of the whole state given $X(0)$,"),
("P4-R17a","Where $\\Theta_{\\tol}(y)$ lies in one neighbourhood of constant rank, a fit","Where $\\Theta_{\\tol}(y)$ lies in one neighbourhood of the kind the constant rank theorem gives, a fit"),
("P4-R17b","Every differentiable $g\\in\\mathcal{A}_\\rho$ has $D_{\\ker}g=0$.","Where $D\\rho$ is onto, every differentiable $g\\in\\mathcal{A}_\\rho$ has $D_{\\ker}g=0$."),
]
s=open('../core_both_repairs.tex').read()
for k,o,n in P:
    c=s.count(o); print(k,c); assert c==1
    s=s.replace(o,n)
open('build/core_fixed.tex','w').write(s)
