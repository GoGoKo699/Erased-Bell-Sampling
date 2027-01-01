# Scientific route

Can partial detections reduce the number of shots needed to identify every exact Pauli symmetry? Start with the [assumptions and exact guarantee](model.md).

First use short prefixes of the detector array. Learn all exact symmetries they support, then add one site at a time. Commutation with the known symmetries drastically reduces the number of possible extensions. The longest prefixes are expensive but have the fewest directions left to decide.

## Proof sequence

1. [A parity test on any visible subset](result.md#a-parity-test-on-any-visible-subset)
2. [Prefix reconstruction](result.md#prefix-reconstruction)
3. [A family invisible to every incomplete mask](result.md#a-family-invisible-to-every-incomplete-mask)
4. [How many bits can one complete shot tell us?](result.md#how-many-bits-can-one-complete-shot-tell-us)

The input may be mixed. Each detector independently reports both Bell bits or flags an erasure. The result concerns exact unsigned symmetries of this input, with known dimension and an expectation gap. It does not recover a clean state before preparation noise.

[Sources](../references/README.md) · [Numerical checks](../verification/README.md) · [Project overview](../README.md)

## [When an entire detector bank drops out](bank-outages.md)

With a shared outage of b detectors and full-bank availability q, the fixed-gap fixed-confidence shot cost has order n+(k+b)/q for stabilizer codimension k between one and n−1.
