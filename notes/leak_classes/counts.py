import sys
t=open(sys.argv[1]).read()
olds=[
r"An expansion $\Psi=\sum_k\Psi_k$, in signed measures",
r"The results are those of the asymptotic class, with its limits only where the bound tends to zero with $m$; the grade of a direction can change with $m$.",
r"for $\Psi$, \eqref{eq:kernel} and \eqref{eq:fisher} hold up to the leak.",
r"For the whole of a continuous record of a slow--fast system the leak's derivative",
r"the reduction a practitioner would fit; its leak is the second pole of \eqref{eq:sxx}.",
r"The Markov reduction has a leak, the second pole, and that is where any information about the discarded coordinate sits.",
r"The identity with $\Lambda=\Psi$ is always exact, so the class has content only for $\dim\mathcal{C}<\dim\Theta$. ",
r"Sources are the elimination of fast variables",
r"the limits of Proposition~\ref{prop:forward}(ii) a rate.",
r"A~asymptotic in $\epsilon=1/\gamma$, with noise only under Conjecture~\ref{conj:leaky};",
r"A asymptotic in $\epsilon=1/\gamma$, with noise only under Conjecture~\ref{conj:leaky};",
r"such as the Mori--Zwanzig projection with its memory.",
r"with the kept pole to leading order in the fast time scale, so asymptotic too.",
r"C.~Kuehn, arXiv:1505.02190 (2015), \S3.4;",
r"the mean-field approximation of a given finite network.",
r"The grade of \S\ref{sub:grades} is exact along the fibre, and by Proposition~\ref{prop:kernel}(iii) no record carries information along it.",
r"The leak is $\epsilon\Psi^{(1)}$ to leading order. ",
r"The order depends on the metric, so on what is recorded. ",
r"Reductions differ in what controls the leak $\Psi-\Lambda\circ\rho$.",
]
for o in olds: print(t.count(o), '|', o[:90])
