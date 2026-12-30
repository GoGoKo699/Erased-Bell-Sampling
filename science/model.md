# A Bell detector with missing sites

The source emits independent copies of an unknown, possibly mixed, $`n`$-qubit state $`\rho`$. A shot measures each pair of corresponding sites of two copies in the ordinary Bell basis. Each site independently reports its full two-bit label with fixed probability $`p`$ strictly between zero and one. Otherwise it reports an erasure flag. Masks are independent of all outcomes and independent across shots. There is no preprocessing, encoded readout, adaptive choice of physical measurement or access to the original copies once a shot has been taken.

Label unsigned Hermitian Pauli words by $`u\in\mathbb F_2^{2n}`$, with local bits specifying X and Z exponents and the phase chosen to obtain I, X, Y or Z. Let

```math
L=\{u: |\mathrm{Tr}(\rho P_u)|=1\}.
```

For every word outside $`L`$ assume $`|\mathrm{Tr}(\rho P_u)|\le1-\epsilon`$, with $`0\lt\epsilon\le1`$. The exact symmetry space has dimension $`n-k`$. Both the deficit $`k`$ and gap bound are supplied. The learner must output a basis of $`L`$, with no signs requested.

## Result

For $`1\le k\le n-1`$ and error probability $`0\lt\delta\le1/4`$, the minimax number of shots is

```math
\Theta_p\!\left(\frac{k+\log(1/\delta)}{\epsilon\, p^n}\right).
```

For $`k=0`$ and $`n\ge1`$, the cost is $`\Theta_p(p^{-n}\log(1/\delta))`$. The gap in that case is automatically one. For $`k=n`$ the answer is given by the promise. Constants can depend on the fixed yield. The theorem does not give a uniform transition to perfect detection as $`p\to1`$.

The exponential factor survives because some sources hide every distinguishing feature in a correlation spanning the entire register. Yet most shots can still help find the many common directions. The [nested reconstruction](result.md) uses shorter prefixes to recover those directions before spending the rare complete outcomes on the last uncertainty. Applying a linear-cost intact reconstruction only to complete shots would instead charge order $`n`$ in the numerator at constant confidence and fixed gap.

Each shot costs two preparations, $`n`$ local Bell measurements and an erasure mask. Classical postprocessing is linear algebra over the binary field. The bound concerns shots. No speedup for classical computation or other measurement interfaces is inferred.

[Reading route](README.md) · [Earlier results](../references/README.md)
