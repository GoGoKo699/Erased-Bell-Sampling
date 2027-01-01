# Reproduce the finite checks

From the repository root, use Python 3.10 or newer with NumPy 1.24 or newer. Leave assertions enabled.

```sh
python3 verification/verify.py
```

Expected output

```text
Two different exact groups. Every singly erased marginal agrees at all three gaps.
```

A three-qubit witness computes probabilities directly in the Bell basis and checks that the full distribution changes while every incomplete marginal agrees. These checks address the stated finite cases and numerical tolerances. The [proof](../science/result.md) establishes the full result.

[Source code](verify.py) · [Overview](../README.md)

## When an entire detector bank drops out

[Proof](../science/bank-outages.md)

Run `python3 verification/check_bank_outages.py` from the repository root using Python 3.10 or later. The test enumerates a graph-state family and checks that its full Bell distributions differ while deleting the faulty bank removes all information about the graph. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
