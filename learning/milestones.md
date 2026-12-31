# Thirty milestones

[Background and notation](README.md) · [Science](../science/README.md)

Read in order. Each target identifies the step that makes the next question possible. The cited sections give the details.

## Physical and mathematical foundations

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M01 | What is a Pauli label? | Use two bits per site to identify the word while discarding its overall sign. | Start | [Model](../science/model.md) |
| M02 | How is the state specified? | Evaluate a Pauli expectation using a density operator, allowing an unknown mixture. | M01 | [Source](README.md#start-with-one-source) |
| M03 | When is a word exact? | Translate unit expectation magnitude into a fixed eigenvalue throughout the support. | M02 | [A parity test on any visible subset](../science/result.md#a-parity-test-on-any-visible-subset) |
| M04 | Why must exact words commute? | Apply both orderings to a support vector and exclude anticommutation. | M03 | [A parity test on any visible subset](../science/result.md#a-parity-test-on-any-visible-subset) |
| M05 | How are signs removed? | Use binary addition for unsigned multiplication and the symplectic form for commutation. | M04 | [Model](../science/model.md) |
| M06 | What does the deficit measure? | Count missing independent generators relative to an n-dimensional isotropic space. | M05 | [Model](../science/model.md) |
| M07 | Which alternative is detectable? | Read the promise gap as a lower bound on the chance to refute a false word. | M06 | [Model](../science/model.md) |
| M08 | What is a Bell label? | Relate a local Pauli on half a maximally entangled vector to the four outcomes. | M07 | [Bridge](README.md#connect-it-to-the-experiment) |
| M09 | What is the detector guaranteed to flag? | Separate independent losses of whole local labels from unflagged bit errors. | M08 | [Model](../science/model.md) |
| M10 | What is the resource unit? | Convert a shot budget into preparations and simultaneous two-copy measurements. | M09 | [Model](../science/model.md) |

## The argument and its consequences

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M11 | Why does a transpose matter? | Compute the opposite Y sign and contrast it with X and Z. | M05, M08 | [A parity test on any visible subset](../science/result.md#a-parity-test-on-any-visible-subset) |
| M12 | What survives in a visible parity? | Restrict the binary pairing to sites where the word acts and condition on their detection. | M11 | [A parity test on any visible subset](../science/result.md#a-parity-test-on-any-visible-subset) |
| M13 | How is the sign canceled? | Pair independent outcomes and square the parity bias to obtain the fourth power. | M12 | [A parity test on any visible subset](../science/result.md#a-parity-test-on-any-visible-subset) |
| M14 | When should reports be paired? | Count retained single reports before forming pairs to avoid squaring the detection cost. | M13 | [A parity test on any visible subset](../science/result.md#a-parity-test-on-any-visible-subset) |
| M15 | Why start with short prefixes? | Identify cheap partial subgroups which constrain later extensions. | M14 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M16 | What is already fixed? | Embed the recovered prefix space into the next symplectic space by appending zeros. | M15 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M17 | Which candidates still commute? | Take the perpendicular space relative to the previously recovered generators. | M16 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M18 | Why count cosets? | Notice that all new tests vanish on the known subspace and act identically on each coset. | M17 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M19 | How large is the unresolved quotient? | Pay at most two constraints per omitted site and subtract the known dimension twice. | M18 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M20 | How many usable pairs suffice? | Union bound over unresolved cosets using the expectation gap. | M19 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M21 | How can the shot budget be fixed? | Use binomial concentration to bound the probability of too few visible prefixes. | M20 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M22 | Where is the linear factor saved? | Sum the stage costs as a geometrically weighted series with a first moment. | M21 | [Prefix reconstruction](../science/result.md#prefix-reconstruction) |
| M23 | How can an alternative hide? | Split the GHZ group into even-Z words and an all-site coset. | M22 | [A family invisible to every incomplete mask](../science/result.md#a-family-invisible-to-every-incomplete-mask) |
| M24 | How many alternatives fit? | Choose a common subspace and count inequivalent full-support extensions. | M23 | [A family invisible to every incomplete mask](../science/result.md#a-family-invisible-to-every-incomplete-mask) |
| M25 | What guarantees the right gap? | Mix the common pure state with a normalized eigenspace projector of the chosen extension. | M24 | [A family invisible to every incomplete mask](../science/result.md#a-family-invisible-to-every-incomplete-mask) |
| M26 | Why is one missing site decisive? | Trace out one coordinate and show that every extension-dependent term vanishes. | M25 | [A family invisible to every incomplete mask](../science/result.md#a-family-invisible-to-every-incomplete-mask) |
| M27 | Does the sign test really work? | Use a phase-rotated witness to detect an omitted Y sign in a direct probability calculation. | M26 | [Test](../verification/README.md) |
| M28 | What can a complete shot tell us? | Even with the mixture flags revealed, compare the common and conditional support entropies. | M25, M26 | [How many bits can one complete shot tell us?](../science/result.md#how-many-bits-can-one-complete-shot-tell-us) |
| M29 | How is high confidence enforced? | Compare two alternatives on the event of receiving no informative complete shot. | M28 | [How many bits can one complete shot tell us?](../science/result.md#how-many-bits-can-one-complete-shot-tell-us) |
| M30 | What changes at the endpoints? | Distinguish full-rank pure stabilizers, positive deficit mixtures and the known trivial group. | M06, M22, M29 | [Model](../science/model.md) |

## Applying the final milestone to [learning prime symmetries with shared erasures](../science/shared-erasures.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (Cambridge, 2018) for the relation between channels, measurement effects and outcome probabilities. Compute the candidate quotient dimension on a visible prefix and sum the geometrically weighted shot allocations. Compare your calculation with the [finite check](../verification/check_shared_erasures.py).
