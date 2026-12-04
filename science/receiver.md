# A receiver using the two local photon totals

Take a two-mode reference with nonnegative amplitudes $`a_n`$ as in the [model](model.md). A local nondemolition charge measurement reports the received totals $`(x,y)`$. In a sector where both alternatives exist, the two joint rails are

```math
|0,x\rangle_A|1,y-1\rangle_B,\qquad
|1,x-1\rangle_A|0,y\rangle_B .
```

In each local ket the first entry is the signal occupancy and the second is the reference occupancy. Every compatible loss split produces the same two rail vectors. Loss splits label orthogonal environment states and must be traced out.

For each observed sector define the block weights and coherence by

```math
S_{xy}=\sum_\ell(P+Q),\qquad M_{xy}=\sum_\ell\sqrt{PQ}.
```

The unnormalized density matrix in the displayed basis is

```math
\frac12
\begin{pmatrix}
\sum_\ell P & v e^{-i\theta}M_{xy}\\
v e^{i\theta}M_{xy} & \sum_\ell Q
\end{pmatrix}.
```

The sector weight $`S_{xy}/2`$ is phase-independent. The normalized Bloch vector has a constant longitudinal component and a transverse radius $`2vM_{xy}/S_{xy}`$. Its derivative is perpendicular to that vector. Thus the block quantum Fisher information is the squared radius, multiplied by the sector weight when averaging. An empty sector contributes zero.

## Readout at a specified phase

Alice and Bob each measure an equatorial basis of their two rails within the received charge sector. This uses a charge-preserving rotation and a local rail readout. They multiply the two signs. The two parity probabilities, conditional on the sector, are

```math
\Pr(\pm\mid x,y)=\frac12
\left[1\pm\frac{2vM_{xy}}{S_{xy}}\cos(\theta-\alpha)\right],
```

where $`\alpha`$ is determined by the two local basis phases. At the operating point choose quadrature, $`\theta-\alpha=\pi/2\bmod\pi`$. Then parity attains the block quantum Fisher information. A one-rail sector produces a phase-independent record. The total information fraction, scored over every supplied trial, is

```math
h_{\mathrm{two\,mode}}=\sum_{x,y}\frac{2M_{xy}^2}{S_{xy}}.
```

The station operations act only within the two designated local Fock states of a fixed total charge, with arbitrary charge-preserving action on their orthogonal complement. One ideal implementation transfers the signal mode's zero or one excitation to a local matter qubit, then uses a number-conditioned local interaction to mix $`|0,x\rangle`$ and $`|1,x-1\rangle`$. Selecting an appropriate rotation in each occupied sector is part of the assumed controls. A general passive beam splitter mixes the full fixed-charge Fock manifold and does not implement this prescribed measurement just by being balanced.

## An exact one-arm optimization

If only one arm can lose photons, the two local totals determine the only possible loss split. The [general converse](converse.md) then equals the physical readout for any profile. Hence the exact optimum at a fixed input photon count is the maximum over probabilities $`p_n=a_n^2`$ of

```math
\sum_{x,y,\ell}\frac{2P Q}{P+Q}.
```

This is a concave maximization on the probability simplex. The harmonic mean term is jointly concave on nonnegative arguments, and both arguments are linear in $`p`$. The two-mode receiver attains the maximum even when competing reference designs may be mixed and multimode. The same characterization holds in the lossless limit, with its single deterministic loss split.

For two imperfect arms at finite $`N`$, the actual mixed-block formula and the bound with a revealed split can differ. They nevertheless give the same leading asymptotics in both [fixed loss](asymptotics.md) and the [weak-loss regime](weak-loss.md).

## One supplied reference photon

When $`N=1`$, the sole informative sector is $`(1,1)`$, and the reference must survive. Write $`p=a_1^2`$. Then

```math
h(p)=
\frac{2\eta_B(1-p)\eta_Ap}{\eta_B(1-p)+\eta_Ap},
\qquad
h_1^\star=\frac{2\eta_A\eta_B}{(\sqrt{\eta_A}+\sqrt{\eta_B})^2},
\qquad
p^\star=\frac{\sqrt{\eta_B}}{\sqrt{\eta_A}+\sqrt{\eta_B}}.
```

Conditioning on joint sector $`(1,1)`$ in the calculation accounts for its probability through the unnormalized block. For equal transmission $`\eta`$, the resulting all-trial information fraction is $`\eta/2`$. The [worked example](../learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#worked-example-with-one-launched-reference-photon) goes through the asymmetric case.
