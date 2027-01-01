# Learning Pauli symmetries from incomplete Bell reports

**Can partial detections reduce the number of shots needed to identify every exact Pauli symmetry?**

Yes. If only a fixed number of independent symmetries is missing from a full stabilizer group, the need to see **one complete report** sets the order of the cost at fixed detector yield, gap and confidence. Waiting to collect a full linear-sized batch of complete reports wastes a factor proportional to the number of sites.

[Science](science/README.md) · [Model and result](science/model.md) · [Proof](science/result.md) · [Study guide](learning/README.md)

## [Learning prime symmetries with shared erasures](science/shared-erasures.md)

For fixed detection yield 0 < p < 1, the shot cost has order p^(−n) ln(ℓ/δ)/ε. All prime factors share the very same site mask. The [joint analysis](science/shared-erasures.md) connects this model with [Qudit-Stabilizer-Learning-Cost](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost).

## How the result works

First use short prefixes of the detector array. Learn all exact symmetries they support, then add one site at a time. Commutation with the known symmetries drastically reduces the number of possible extensions. The longest prefixes are expensive but have the fewest directions left to decide.

The input may be mixed. Each detector independently reports both Bell bits or flags an erasure. The result concerns exact unsigned symmetries of this input, with known dimension and an expectation gap. It does not recover a clean state before preparation noise. See the [comparison with earlier work](references/README.md).

## Reproduce the examples

Run `python3 verification/verify.py` with NumPy installed. A three-qubit witness computes probabilities directly in the Bell basis and checks that the full distribution changes while every incomplete marginal agrees. The [verification notes](verification/README.md) give the expected result and scope.

## When an entire detector bank drops out

With a shared outage of b detectors and full-bank availability q, the fixed-gap fixed-confidence shot cost has order n+(k+b)/q for stabilizer codimension k between one and n−1.

[Derivation and scope](science/bank-outages.md) · [Worked example](learning/README.md#bank-outages) · [Finite check](verification/check_bank_outages.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
