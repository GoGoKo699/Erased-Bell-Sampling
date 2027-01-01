# When an entire detector bank drops out

Use the [two-copy Bell model](model.md) with fixed positive expectation gap and failure at most one quarter. Keep the deficit k between one and n−1. Replace independent site erasures by one known bank of b sites, 1 ≤ b ≤ n, whose reports all arrive with probability q in (0,1]. Otherwise this bank is entirely missing. All other sites always report. The bank events are independent across shots and independent of the quantum data. The minimax number of shots is

```math
\Theta\big(n+(k+b)/q\big).
```

In particular two detector arrays with the same complete-report probability can have parametrically different costs. The physical measurement stays the ordinary Bell measurement, as in [Montanaro's intact setting](https://arxiv.org/abs/1707.04012).

## Two passes

Write L for the unknown stabilizer space. In order n shots, use the reliable positions to learn W, the intersection of L with words supported there. Apply the [difference tests](result.md) to independent pairs of reports and solve for their common kernel on the reliable positions. True symmetries always pass and every other candidate fails with probability at least half the fixed gap, so the union bound over at most 4 to power n candidates suffices. With no reliable sites W is zero.

Since restriction to the bank has rank at most 2b, W has dimension at least n−k−2b. True candidates commute with W. The quotient of its symplectic orthogonal complement by W has dimension at most 2k+4b. A fresh batch of order (k+b)/q shots contains order k+b complete reports with high constant probability by a binomial tail bound. Pair those reports after collection and repeat the kernel test, now in the quotient. Allocate failure at most 1/12 each to stage one, complete count and stage two. Linear elimination implements both tests without enumerating the candidates.

## Three separate obstructions

First, the [full-support GHZ alternatives](result.md) remain indistinguishable on every outage. The same one-bit-per-informative-copy bound requires order k/q shots. This includes k = 1 by binary testing.

Second, if k < b/2 take r = b−k pure qubits in the bank and k maximally mixed ones, with a fixed pure stabilizer state on all reliable sites. Vary a simple graph on the r pure qubits. The generator matrix in binary X,Z coordinates is the identity alongside its symmetric adjacency matrix. Commutation follows by symmetry and row reduction recovers the graph uniquely. Thus the sources have the required dimension, gap one and r(r−1)/2 independent graph bits. An outage reveals nothing about them and even a complete report reveals at most 2b bits from the bank. Fano's bound gives order b/q for growing b, and the first obstruction covers bounded b and k ≥ b/2.

Finally write r = n−k. For r ≥ n/2 the same graph family on r sites requires order n shots even without any erasures. For r < n/2 vary the rank-r Z-only check space over matrices consisting of the identity followed by any r by k binary matrix. Supply the normalized common positive projector. There are rk free bits and a complete shot conveys at most 2r bits about them. Indeed each copy has entropy k bits and the average state has entropy at most n, so the Holevo bound and subadditivity apply even to all copies together. This also gives order n. The maximum of the three bounds suffices. Correlated intermittent losses and independent losses thus require different accounting even at matched complete yield.

## Check the example

Run `python3 verification/check_bank_outages.py` from the repository root using Python 3.10 or later. The test enumerates a graph-state family and checks that its full Bell distributions differ while deleting the faulty bank removes all information about the graph. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#bank-outages) · [Code](../verification/check_bank_outages.py)
