# Learning all prime symmetries under a common erasure mask

An incomplete report can locate the common part of many candidate symmetry groups. A complete report may still be the *only* way to tell them apart. We show that the same exponential waiting time multiplies the logarithmic cost of learning all prime components, even though they arrive together.

## Statement

Take independent copies of an unknown mixed state on $`n\ge2`$ sites of squarefree dimension $`d`$ with $`\ell`$ prime factors. Write $`P_x=X^vZ^w`$ for a shift followed in operator notation by a phase, with $`x=(v,w)`$. The unsigned subgroup $`L`$ consists of labels with $`|\mathrm{Tr}(\rho P_x)|=1`$. In every prime component it has dimension $`n-1`$. Outside it the magnitude is at most $`1-\epsilon`$, where $`0\lt\epsilon\le1/16`$.

Each shot measures the same sitewise tensor character on $`k\le5`$ fresh copies, with $`\gcd(a_1,\ldots,a_k,d)=1`$ and $`\sum_i a_i^2=0\bmod d`$. Each site independently returns its full character label with fixed probability $`0\lt p\lt1`$, or a flag. The masks are independent of outcomes and across shots. For error $`0\lt\delta\le1/4`$, the minimax number of shots to output generators of the entire unsigned subgroup is

```math
\Theta_p\!\left(p^{-n}\frac{\ln(\ell/\delta)}{\epsilon}\right).
```

This is a fixed measurement statement. It charges $`k`$ preparations per shot and assumes known arithmetic of the dimension. The constants need not stay bounded as detection becomes perfect.

## The visible linear test

Under the Chinese remainder basis change on each site, $`X`$ becomes a product of prime shifts. For prime $`r\mid d`$, the corresponding phase exponent of $`Z`$ is the unit $`(d/r)^{-1}\bmod r`$, by the Chinese remainder idempotent formula. Use the dual coordinate change on character labels. In these coordinates the symplectic commutation forms are the ordinary prime forms. A unit-modulus expectation means that the Weyl operator acts as a scalar throughout the support of the density matrix. Thus the subgroup is isotropic and, like any subgroup here, splits by prime via those idempotents. No product promise on the input state is used.

In the tensor product $`U_x=\bigotimes_i P_{a_i x}`$, the multiplier in the Weyl product cancels by the square-sum condition. Its joint character label $`Y`$ has

```math
\mathbb E\,e^{2\pi i x\cdot Y/d}=\prod_i\mathrm{Tr}(\rho P_{a_i x}).
```

This follows by taking the trace of the spectral decomposition of $`U_x`$. Each label supported on a visible prefix uses only that prefix. Its character is constant on a symmetry and has mean of modulus at most $`1-\epsilon`$ otherwise, because for any false prime component at least one coefficient is nonzero in that field, preserving falsity in that factor. For a false direction supported in one prime field, every nonzero field multiple is also false. Subtract a fixed observed baseline from an independent visible report. Conditional on the baseline, its difference annihilates every prefix symmetry. The probability that it annihilates a particular false direction is at most

```math
r^{-1}\big[1+(r-1)(1-\epsilon)\big]\le1-\epsilon/2.
```

Indeed the zero-test indicator averages all powers of the character, and subtracting the baseline only changes their phases.

## Shrinking the candidates before the rarest reports

Process successive prefixes of length $`t=1,\ldots,n`$ with disjoint shot batches. In each field write $`V_t`$ for labels supported there and $`W=L_r\cap V_{t-1}`$ for the previously recovered space, initially zero. Conditional on earlier success the new answer is in $`C=V_t\cap W^\perp`$, where orthogonality here is symplectic. For $`s=n-t`$ we have

```math
\dim W\ge n-1-2(s+1),\qquad
\dim(C/W)=2t-2\dim W\le 2s+6.
```

The first bound counts coordinates set to zero. The second uses nondegeneracy on the prefix. Intersect $`C`$ with the dot-product kernels of successive differences from one baseline. Whenever a false direction remains, choose one from the current space for the analysis. The next independent difference cuts dimension with probability at least $`\epsilon/2`$. True directions are never cut. Count each draw after completion as a success. Coupling to independent uniforms shows that the number of successes dominates a binomial with that parameter. This avoids enumerating cosets, whose count depends on the prime.

Use $`m+1`$ visible reports including the baseline, where

```math
m=\left\lceil \frac{\max\{4(2s+6),16\ln(2^{s+2}\ell/\delta)\}}{\epsilon}\right\rceil .
```

A binomial lower tail at half its mean bounds failure for each prime by $`e^{-m\epsilon/16}`$. Allocate $`\lceil8(m+1)p^{-t}\rceil`$ shots, taking the first reports with all prefix sites visible. A second binomial tail bounds shortage by $`e^{-(m+1)}`$. Selection uses masks only. Union bounds over primes and prefixes cost at most $`\delta`$ even with dependent prime labels. At the last prefix combine the field bases by the Chinese remainder map. The shot count follows from summability of $`p^s(s+1+\ln(\ell/\delta))`$ for fixed yield.

## Independent secrets, synchronized arrivals

In each prime $`r`$ use $`|G\rangle=r^{-1/2}\sum_j|j\rangle^{\otimes n}`$. Let $`E`$ be the zero-sum phase labels, choose a codimension-one subspace $`W\subset E`$, and fix $`z\in E\setminus W`$. Hide a fair bit $`b`$ by taking

```math
L_b=W+\mathrm{span}\{(\mathbf1,bz)\},\qquad
\rho_b=(1-\epsilon)|G\rangle\langle G|+\epsilon\,\tau_b ,
```

with $`W`$ embedded as phase labels and $`\tau_b`$ the normalized common positive eigenspace projector for $`L_b`$. These raw Weyls multiply without phase and stabilize the common vector. Their group average is the projector, of rank $`r`$. Trace orthogonality gives expectation zero on every off-group Weyl for $`\tau_b`$, proving the claimed gap and exact group for the mixture. All terms depending on the bit have a nonzero shift on every site, so every proper marginal agrees, even with the mixture flags revealed. Use independent bits and the tensor product of these states across primes. The expectations multiply, preserving the promises.

For $`d=6,n=2`$, the coefficients $`(1,1,2)`$ satisfy the condition. Choose $`W=0`$ and $`z=(1,-1)`$ in each field. A full report has different laws under either bit choice in either factor. For example the character of the all-shift generator has modulus-one mean for bit zero and smaller modulus for bit one. One site alone has identical laws. A single full report need not identify the bits without error.

With $`N`$ shots let $`K`$ count complete masks, of mean $`\mu=Np^n`$. Reveal all masks and mixture flags. Conditional on the masks, each prime independently has probability $`u=(1-\epsilon)^{kK}`$ of never receiving its projector component on a complete shot. The corresponding bits remain independent fair coins given the observations and flags. Thus conditional average success, integrating the flags, is at most $`(1-u/2)^\ell`$. This argument conditions on **one** count shared across the primes.

For any one bit, the error is at least $`\mathbb E[u]/2\ge (1-\epsilon)^{k\mu}/2`$ by convexity. Also $`K\le2\mu`$ with probability at least half, so error is at least

```math
\tfrac12\left[1-\exp\!\left(-\tfrac{\ell}{2}(1-\epsilon)^{2k\mu}\right)\right].
```

At error at most a quarter this forces $`\ell(1-\epsilon)^{2k\mu}\le2\ln2`$. Combining with the one-bit bound and $`-\ln(1-\epsilon)\le2\epsilon`$ gives the lower bound, including $`\ell=1`$. Worst-case error dominates this prior average.

## Relation to earlier work

The prefix method comes from [Erased Bell Sampling](https://github.com/GoGoKo699/Erased-Bell-Sampling/blob/16159db1f283f88d26c640d4406523f579a5de58/science/result.md). The prime rank argument and phase cancellation come from [Qudit Stabilizer Learning Cost](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost/blob/3b328d54e73be794c61cba83ffa0c17cf839923b/science/copy_upper.md). [Allcock et al.](https://arxiv.org/abs/2510.06848) develop qudit Bell techniques after [identifying the failure of a direct two-copy extension](https://arxiv.org/abs/2405.06357). Here the additional issue is how the same incomplete detector masks affect all prime factors of a mixed source.

## Reproducing the example

Run `python3 verification/check_shared_erasures.py` from the repository root. The [check](../verification/check_shared_erasures.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Erased-Bell-Sampling/tree/16159db1f283f88d26c640d4406523f579a5de58/science) and the [second model](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost/tree/3b328d54e73be794c61cba83ffa0c17cf839923b/science). See the [guided application](../learning/milestones.md) and [overview](../README.md).
