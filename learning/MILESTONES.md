# Thirty milestones

The first twelve milestones build the model from photon occupations through the loss channel and the information measure. The next eighteen develop the receiver, match it to a converse and connect fixed loss to the weak-loss regime. Dependencies below identify earlier ideas used in each step. For review sections and project notation, see the [source bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md).

## Background and preliminaries

### M01 · One photon in two paths

How can two paths have the same occupation probabilities and different phases? Identify the single-photon rails and the off-diagonal term that changes as the phase varies. This distinction supplies the signal model for the rest of the route. [Model](../science/model.md)

### M02 · Visibility and the ideal benchmark

What does a loss of signal visibility change? Use M01 to distinguish the known visibility factor from the unknown phase, and explain why an unrestricted receiver on the signal alone gets local Fisher information $`v^2`$. [Model](../science/model.md)

### M03 · Fixed total number and variable allocation

What can vary when the source launches exactly $`N`$ reference photons? Distinguish total number from the allocation $`n`$ between labs and from degeneracy within one allocation. With M01, identify the two systems whose photon numbers the receiver adds. [Review §VI.D](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#read-the-review-selectively) · [Model](../science/model.md)

### M04 · Local phase rotations

Which photon numbers generate the two unknown phase rotations? Use M01 and M03 to identify the total number at each lab and explain why the phase factors of a bra and ket cancel only when both local charges agree. [Review §§II.B–II.C](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#read-the-review-selectively) · [Model](../science/model.md)

### M05 · The charge-sector state

What information survives an independent average over the two laboratory phases? Use M04 to describe the block-diagonal state and explain why measurement of its block label preserves coherence inside the block. [Model](../science/model.md)

### M06 · A local logical qubit at fixed number

How can an experiment mix two occupation states while conserving photon number? Use M03–M05 to compare swapping a photon between signal and reference with changing total local photon number. Identify the two basis states available when the local charge is positive. [Review §IV.A.1](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#read-the-review-selectively) · [Receiver](../science/receiver.md)

### M07 · Pure loss from a vacuum port

How do launched photons become a distribution of survivor and loss counts? Use M03 to connect a fixed input number and a beamsplitter with vacuum to the conditional binomial distribution. Identify the environment as a quantum output that the receiver cannot inspect. [Model](../science/model.md)

### M08 · Hidden loss splits

When can two paths with the same received counts still leave distinguishable environmental records? Combine M05 and M07 to distinguish the observable charge-sector label from the hidden counts in the two loss ports. [Model](../science/model.md) · [Receiver](../science/receiver.md)

### M09 · Uniform loss across modes of one arm

Why does conditional total photon survival depend only on the arm's total launched number? Extend M07 to any degeneracy inside a fixed local-number subspace. Explain why the converse can admit arbitrary modes without counting the arrangement of photons within an arm. [Converse](../science/converse.md)

### M10 · Fisher information from an outcome record

How does a small shift of phase change what can be inferred from repeated outcomes? Extend M02 by comparing the slopes of outcome probabilities with their probabilities at the operating point. Explain why a phase-independent outcome can have nonzero probability and zero information. [Receiver](../science/receiver.md)

### M11 · Conditional and per-launch information

What happens to precision accounting when the measurement identifies a favorable sector? Combine M05 and M10 to weight each sector by its probability. Identify the resources charged per launch and the role of a separately supplied signal photon. For a vacuum-plus-photon slot, identify the slot occupancy probability and the separate probability of a usable tag record. [Worked example](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#worked-example-with-one-launched-reference-photon) · [Unheralded weak light](../science/unheralded-weak-light.md)

### M12 · The complete estimation interface

Which phase, systems and data are available to the receiver? Combine M01–M11 into one experiment with a fresh signal, a fresh fixed-number reference, arm-dependent vacuum loss, local number-conserving operations and classical communication. Place the estimate near its operating point and identify the unit in which its information deficit is measured. [Model](../science/model.md)

## Narrative and innovation

### M13 · Adjacent allocations in a common sector

Why is one photon of allocation difference special? Use M05, M06 and M12 to trace the paths with the signal at Alice or at Bob and determine the compensating one-photon change in the reference. [Receiver](../science/receiver.md)

### M14 · Adding the surviving coherences

Which reference terms add after the environment is traced out? Combine M08 and M13 to explain why each hidden split contributes its own paired amplitude product, and identify the two population sums in the physical block. [Receiver](../science/receiver.md)

### M15 · Local measurements of parity

How can two local outcomes read the phase stored jointly in the paired rails? Use M06 and M14 to follow the local equatorial rotations and the parity computed from their two classical signs. Explain which operations the ideal receiver needs within each charge sector. [Receiver](../science/receiver.md)

### M16 · Quadrature and block information

Why set the measurement at a zero of the cosine fringe? Apply M10 to M15 to obtain the phase derivative and the information of the parity bit. Compare the physical weight of the whole block with the squared coherence responsible for that information. [Receiver](../science/receiver.md)

### M17 · One launched reference photon

How does asymmetrical transmission change the optimal one-photon reference? Use M11 and M16 to identify the sole informative sector and predict the optimal allocation by minimizing the reciprocal of its information. [Worked example](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#worked-example-with-one-launched-reference-photon) · [Verification](../verification/README.md)

### M18 · Giving the converse more data

Why can a mathematical receiver that knows the loss split establish a bound for the actual receiver? Apply M08 and M14 to the loss-flag extension and explain why discarding fictitious records cannot increase quantum Fisher information. [Converse](../science/converse.md)

### M19 · Two weights and triangular discrimination

How does imbalance between the two alternatives cost phase information? Use M16 and M18 to rewrite the extended receiver's deficit as a weighted square of the difference of its two alternatives. Recognize that matching the two probability laws is the relevant objective. [Converse](../science/converse.md)

### M20 · Centered binomial scores

Which statistic detects the mismatch even when the input allocation is unknown? Use M07, M09 and M19 to build a score with zero conditional mean under one alternative and a constant shift under the neighboring alternative. Connect its variance to the mean photon count in the arm. [Converse](../science/converse.md)

### M21 · Combining the two arms in the bound

How can two score directions yield one lower bound on the deficit? Use M20 and independence of the two arm losses conditional on the launched allocation to combine the scores via Cauchy–Schwarz. Identify the separate loss-to-transmission ratios and the single allocation mean. [Converse](../science/converse.md)

### M22 · Optimal allocation for fixed loss

What mean split of the launched photons makes the converse weakest? Apply M21 to derive the proportion set by the square roots of the two loss-to-transmission ratios. Explain the endpoint when one arm is ideal. [Converse](../science/converse.md)

### M23 · Why a smooth number profile is needed

Why do most reference photons concentrate near the optimal split while the amplitudes extend over many allocations? Combine M13 and M22 to distinguish matching the mean split from keeping neighboring amplitudes close. Identify what the width and location of the sine band each achieve. [Asymptotics](../science/asymptotics.md)

### M24 · Comparing neighboring binomial records

How much does exchanging a single launched photon change the loss record? Use M20 and M23 to relate adjacent binomial weights by a square-root likelihood ratio. Explain why a loss-to-transmission ratio appears divided by the arm's launched count. [Asymptotics](../science/asymptotics.md)

### M25 · From record overlap to attainable information

How does the smooth profile compete with loss-induced distinguishability? Use M14, M16 and M23–M24 to connect the squared difference of two amplitude vectors to the physical parity information. Compare its leading loss term with the smaller cost of shifting the profile by one. [Asymptotics](../science/asymptotics.md)

### M26 · The matched fixed-loss theorem

Which resources are sufficient to attain the optimal coefficient, and which broaden only the converse? Combine M09, M18, M22 and M25. State the limiting order, the scope of the multimode bound and the actual measurement that achieves the same coefficient. [Model](../science/model.md) · [Asymptotics](../science/asymptotics.md)

### M27 · An exact finite optimum with one imperfect arm

When does the observed total reveal the full photon-loss split? Use M08, M16 and M18 to explain why one-sided loss makes the two-mode reference optimization exact at finite $`N`$. Trace the difference from two lossy arms. [Receiver](../science/receiver.md) · [Converse](../science/converse.md)

### M28 · The lossless finite-reference cost

Why is a finite reference imperfect even at unit transmission? Use M13, M23 and M27 to connect finite support and neighboring-amplitude mismatch to the lossless $`N^{-2}`$ deficit. Compare the roles of the boundary and the interior of the allocation profile. [Asymptotics](../science/asymptotics.md)

### M29 · Weak loss and joint scaling

What changes when transmissivities approach one as $`N`$ grows? Combine M21, M25 and M28 to see why loss probabilities $`\lambda_i/N`$ make the profile's gradient cost and the loss penalty comparable. Identify the limiting Dirichlet energy, including the potential from Poisson loss records and its lossless value $`\pi^2`$. [Weak loss](../science/weak-loss.md)

### M30 · Read the result as a receiver specification

What information can the experiment promise from a stated optical budget? Bring M12, M17 and M26–M29 together to choose the applicable theorem, count launched photons and all outcomes, and identify the required charge-preserving controls. Trace any finite-size numerical comparison back to its actual theorem or construction. For an unheralded slot, compare the probability that a balanced tag allocation loses all tags in one arm with the order of the fixed-loss deficit. Identify the charge-sector constraint that extends the threshold to coherent arm allocations. [Model](../science/model.md) · [Verification](../verification/README.md) · [Unheralded weak light](../science/unheralded-weak-light.md)
