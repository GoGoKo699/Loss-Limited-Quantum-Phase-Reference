# Loss-Limited Quantum Phase Reference

**How much of a single photon's phase information can two stations recover when their shared quantum reference loses photons in transit?** A two-mode reference with a shaped photon-number distribution and a local parity receiver attain the sharp limit. The stations need their received photon totals to choose the measurement basis. The environment's loss record is inaccessible, and every launched trial counts.

Let $`N`$ be the number of launched reference photons and $`h_N^\star`$ the best fraction of the independent signal's ideal Fisher information. At fixed link transmissivities $`\eta_A,\eta_B`$ with at least one imperfect link,

```math
\lim_{N\to\infty}N(1-h_N^\star)=
\frac14\left(\sqrt{\frac{1-\eta_A}{\eta_A}}+
            \sqrt{\frac{1-\eta_B}{\eta_B}}\right)^2 .
```

| Link loss | Optimal fractional deficit |
| --- | --- |
| Both links transmit one half | $`1/N+o(N^{-1})`$ |
| Only link A has fixed loss | $`(1-\eta_A)/(4\eta_A N)+o(N^{-1})`$ |
| Loss probabilities $`\lambda_A/N,\lambda_B/N`$ | $`E(\lambda_A,\lambda_B)/N^2+o(N^{-2})`$ |
| Ideal links | $`\pi^2/N^2+o(N^{-2})`$ |

The weak-loss coefficient $`E(\lambda_A,\lambda_B)`$ is the Dirichlet ground-state energy with potential $`\lambda_A/(4x)+\lambda_B/[4(1-x)]`$. It determines the precision penalty when the expected number of lost reference photons stays bounded.

The bound allows mixed multimode references of the same launch photon count. The attaining receiver resolves each local photon total and mixes the two signal and reference occupations within that sector. It compares the local outcomes at phase quadrature. This analysis assumes one signal photon in each trial, independent pure loss on the reference, and number-conserving local control. The theorem concerns local phase estimation and the information obtained per trial, with the receiver operating around a specified phase.

## Read the science

| Question | Route |
| --- | --- |
| Which photons are supplied, counted, and lost? | [Model](science/model.md) |
| What does each station measure? | [Receiver and exact one-arm optimization](science/receiver.md) |
| Why can extra modes and an arbitrary local receiver do no better? | [Finite converse](science/converse.md) |
| How should the source allocate photons at fixed loss? | [Fixed-loss theorem](science/asymptotics.md) |
| How does the coefficient change at a fixed expected number of losses? | [Weak-loss crossover](science/weak-loss.md) |
| How can an unheralded weak-light slot attain the same leading deficit? | [Auxiliary-photon threshold](science/unheralded-weak-light.md) |
| Which results and methods carry over from interferometry and quantum telescopy? | [Related work](references/RELATED_WORK.md) |

## Learn the project

The educational anchor is Bartlett, Rudolph, and Spekkens, *Reference frames, superselection rules, and quantum information* (2007). The [learning route](learning/README.md) gives the selected source sections, [30 milestones](learning/MILESTONES.md), and a [worked one-photon example](learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#worked-example-with-one-launched-reference-photon).

## Reproduce the checks

Run `python verification/verify_phase_reference.py` after installing NumPy. The [verification guide](verification/README.md) gives the finite Fock-space tests and commands for numerical comparisons in both asymptotic regimes.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
