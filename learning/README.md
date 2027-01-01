# Learning route

Can partial detections reduce the number of shots needed to identify every exact Pauli symmetry?

## Start with one source

[John Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 prepublication edition. Use §§2.1 and 2.3 for density operators and measurement probabilities, then §§5.1 and 5.2 for classical and quantum entropy.

## Connect it to the experiment

Start with one Bell pair. Measuring X on both halves and multiplying the results gives a parity. The Y relation changes sign because the standard maximally entangled vector transposes an operator moved between halves. The Bell label records the parities simultaneously, and two independent labels remove that sign.

Replace a perfect report by its visible coordinates. The linear tests supported there remain valid. The central question is how many directions still require a complete label. The lower-bound construction uses commuting projectors, so a classical entropy count in their common basis already limits what any readout could reveal.

Start the [30 milestones](milestones.md) with these ideas in hand. The first ten establish the physical and mathematical inputs. The rest follow the proof and its limits. Each row uses the preceding milestone unless a more specific prerequisite is listed.

[Physical model](../science/model.md) · [Full proof](../science/result.md) · [Overview](../README.md)

<a name="bank-outages"></a>

## When an entire detector bank drops out

Suppose one bank contains 12 of 1,000 detectors, is live in one shot per thousand and the stabilizer deficit is three. Which part of the data should be processed before waiting for that bank?

**Solution.** Use the 988 reliable sites to learn the symmetries supported there. At most 2(12+3) binary dimensions remain in the commuting quotient. Waiting for the rare bank before learning the reliable part could instead charge for all 1,000 sites at the slow rate.

[Full argument](../science/bank-outages.md) · [Check the calculation](../verification/check_bank_outages.py)
