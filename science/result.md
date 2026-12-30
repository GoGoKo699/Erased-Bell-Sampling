# Saving complete reports for the last directions

[Detector model](model.md) · [Three-qubit check](../verification/README.md)

## A parity test on any visible subset

A Pauli with expectation of magnitude one acts as a scalar on the support of $`\rho`$. Two such Paulis must commute, and their product is another such Pauli up to phase. Thus $`L`$ is isotropic under the binary symplectic pairing $`[u,v]`$. A full Bell outcome $`b`$ labels $`(I\otimes P_b)|\Phi\rangle`$ for the normalized maximally entangled state of the two registers. As $`P_u^T=(-1)^{y(u)}P_u`$ with $`y(u)`$ the number of Y factors, the Bell eigenvalue of $`P_u\otimes P_u`$ gives

```math
\mathbb E(-1)^{[u,b]}=(-1)^{y(u)}
       \big(\mathrm{Tr}(\rho P_u)\big)^2 .
```

The pairing depends only on sites in the support of $`u`$. Condition on observing those sites. Two independent reports then give a **linear** test $`[u,b+b']=0`$ with failure probability $`(1-(\mathrm{Tr}(\rho P_u))^4)/2`$. It always passes on $`L`$ and fails with probability at least $`\epsilon/2`$ elsewhere. Pair successful reports **after** collecting them. Requiring two masks to succeed on a predetermined pair would waste another factor exponential in support.

## Prefix reconstruction

Let $`V_t`$ contain all words supported on the first $`t`$ sites. At step $`t`$, suppose the known subspace is $`W=L\cap V_{t-1}`$. Start with zero. Candidates for $`L\cap V_t`$ lie in $`C=V_t\cap W^\perp`$ by commutativity. The symplectic form on $`V_t`$ is nondegenerate and $`W\subset C`$. With $`s=n-t`$,

```math
\dim W\ge n-k-2(s+1),\qquad
\dim(C/W)=2t-2\dim W\le 2k+2s+4 .
```

Discarding the last $`s+1`$ sites imposes at most two independent linear constraints per site on $`L`$ when requiring their labels to vanish. This proves the first inequality even when its right side is negative.

Allocate independent batches. At step $`t`$ use only reports containing the entire first $`t`$ sites. Intersect $`C`$ with the kernels of the difference tests on disjoint pairs of these reports. The tests vanish identically on $`W`$, so a union bound needs only one representative per coset. Given all earlier successes, with

```math
m_t=\left\lceil\frac{2}{\epsilon}
\left[(2k+2s+4)\log 2+\log(2^{s+2}/\delta)\right]\right\rceil
```

pairs the conditional probability of retaining a false coset is at most $`\delta/2^{s+2}`$. The true subspace is never lost. Only Gaussian elimination is required. There is no enumeration of the candidate cosets.

Budget $`\lceil 8m_t/p^t\rceil`$ shots for this step. A binomial lower-tail bound gives probability at most $`e^{-2m_t}`$ of collecting fewer than $`2m_t`$ usable reports. On shortage return a declared failure. Summing both error budgets over the steps costs at most $`\delta`$. The shot count follows by factoring out $`p^{-n}/\epsilon`$ and summing $`p^s(k+s+1+\log(1/\delta))`$. For fixed $`p`$ the geometric sums and their first moment are finite. With full stabilizer dimension the state is the pure common eigenvector of a maximal commuting group, and all other Pauli expectations vanish. Use gap one in this case.

## A family invisible to every incomplete mask

For $`1\le k\le n-1`$ start with the positive-phase GHZ vector $`g=(|0^n\rangle+|1^n\rangle)/\sqrt2`$. Its unsigned group has an even-Z subspace $`E`$ of dimension $`n-1`$ and the other coset $`X^{\otimes n}+E`$ in binary label notation. Every member of this coset has full support. Choose any $`W\subset E`$ of dimension $`n-k-1`$. For each of the $`2^k`$ cosets $`a\in E/W`$ put

```math
L_a=W+\mathrm{span}\{X^{\otimes n}+a\},
\qquad
\rho_a=(1-\epsilon)|g\rangle\langle g|+\epsilon\,\tau_a .
```

Here $`\tau_a`$ is the normalized projector onto the eigenspace of $`L_a`$ with signs inherited from $`g`$. These signs mean the word with the phase that stabilizes $`g`$, including negative signs for appropriate Y strings. The product of the commuting one-generator projectors expands as the signed group average. It follows that the Pauli expectations of $`\tau_a`$ are zero off $`L_a`$ and exactly the inherited signs on it. Thus $`\rho_a`$ has precisely $`L_a`$ as its unsigned symmetry group, with the promised gap.

All terms in the expansion of $`\tau_a`$ depending on $`a`$ have full support. Tracing out even one site kills them. Every incomplete Bell report is therefore identically distributed for all alternatives, including conditional on the erasure mask. This fact also holds after revealing which mixture component supplied each copy.

## How many bits can one complete shot tell us?

Take the hidden coset uniform. Give the learner the two component flags of every shot. They are independent of the coset. Even a complete report is useless if both flags select $`g`$. Each copy from $`\tau_a`$ conveys at most one bit. Indeed its rank is $`2^k`$ inside the common $`W`$ eigenspace of dimension $`2^{k+1}`$. Its entropy is $`k`$ bits and the mixture entropy is at most $`k+1`$ bits. The Holevo bound and entropy subadditivity yield the same additive bound over any pattern of flags. Alternatively all these states commute in the signed GHZ basis, so measuring that basis first gives a purely classical one-bit entropy difference per informative copy.

Consequently $`M`$ shots convey at most $`2M\epsilon p^n`$ bits. Fano's inequality for error at most $`1/4`$ demands order $`k`$ bits. For $`k=1`$ use the binary inequality $`1-h_2(1/4)\gt0`$. For $`k\ge2`$ the bound $`k-1-k/4`$ suffices. This proves the deficit term.

For any two alternatives, with probability $`(1-p^n(2\epsilon-\epsilon^2))^M`$ there is no complete shot with an informative flag. Conditional on this event the data distributions coincide, giving at least half that probability as binary error. Since $`p^n\le p\lt1`$, taking logarithms yields the confidence term with a constant depending on $`p`$. The maximum of both bounds is at least half their sum.

Finally for $`k=0`$ compare GHZ phases zero and $`\pi/2`$. Their unsigned groups differ by an odd number of Y factors in the full-support coset, and every proper marginal is identical. With no complete report the observations agree, which gives the required bound. For a single qubit these are simply the X and Y eigenstates.

[Back to the result](model.md) · [Learning map](../learning/README.md)
