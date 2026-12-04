# Signal, reference, and allowed receiver

Two stations, Alice and Bob, receive one delocalized signal photon on each trial. In the basis $`\{|01\rangle,|10\rangle\}`$, where Alice is first, its state is

```math
\rho_{\theta,v}=\frac12
\begin{pmatrix}
1&v e^{-i\theta}\\
v e^{i\theta}&1
\end{pmatrix},
\qquad 0\lt v\leq1 .
```

The phase $`\theta`$ is the parameter, and the known visibility $`v`$ is fixed. An unrestricted measurement on the signal has local Fisher information $`v^2`$. Its Bloch vector has length $`v`$ and rotates in the equatorial plane at unit angular speed. The receiver can use a previously established operating point.

## Reference and loss

A source independent of the signal distributes a fresh quantum reference with exactly $`N`$ photons in total at launch. It can be mixed and can occupy any finite number of reference modes at each station. Identical vacuum pure-loss channels act on all reference modes sent to a given station. Their transmissivities are $`\eta_A,\eta_B\in(0,1]`$ and the two losses are independent. Write $`q_i=1-\eta_i`$. The environment ports are inaccessible.

A local total charge counts all the received signal and reference photons at that station. The supplied reference is the only shared quantum input besides the signal. Local operations conserve charge, with local invariant ancillas and classical communication allowed. For an upper bound one can twirl the state by the two received charges and bound its quantum Fisher information. Each trial consumes one signal and the received part of one reference. All outcomes count, including those carrying zero phase information. The model concerns a single-trial receiver, with classical adaptation across trials allowed.

An exactly-one-photon signal can be prepared in a controlled experiment. With an unheralded source that can also emit vacuum, reference loss obscures the signal photon number in the measured total-charge record.

## Performance measures

| Symbol | Meaning |
| --- | --- |
| $`F`$ | Classical Fisher information per supplied signal and reference trial |
| $`h=F/v^2`$ | Fraction of the ideal signal Fisher information recovered |
| $`h_N^\star`$ | Supremum of $`h`$ over the reference and receiver class |
| $`1-h_N^\star`$ | Optimal fractional deficit relative to the independent signal |

For fixed transmission and at least one imperfect arm, define

```math
C=\frac14\left(\sqrt{\frac{q_A}{\eta_A}}+
                    \sqrt{\frac{q_B}{\eta_B}}\right)^2 .
```

The [fixed-loss theorem](asymptotics.md) gives $`N(1-h_N^\star)\to C`$. For example, when both links transmit one half, $`C=1`$. The theorem concerns input photon number and Fisher information. Local sector resolution and sector-preserving control are part of the receiver contract.

## Charge-block notation

For a two-mode reference let $`a_n`$ be the real nonnegative amplitude of $`|n,N-n\rangle`$, with $`\sum_n a_n^2=1`$. Write $`b_i(k,\ell)=\binom{k}{\ell}q_i^\ell\eta_i^{k-\ell}`$ for the probability that the arm loses $`\ell`$ of $`k`$ reference photons. It is zero for out-of-range counts, with a deterministic law when $`\eta_i=1`$.

With observed local totals $`(x,y)`$ and a loss split $`\ell=(\ell_A,\ell_B)`$, put $`n=x+\ell_A`$. Define $`P`$ and $`Q`$ as the probabilities of this combined label conditional on the signal on Bob and Alice, respectively. Their input reference allocations are $`n`$ and $`n-1`$ at Alice. On the nonzero support $`x+y=N+1-\ell_A-\ell_B`$, and

```math
P=a_n^2 b_A(n,\ell_A)b_B(N-n,\ell_B),
\qquad
Q=a_{n-1}^2 b_A(n-1,\ell_A)b_B(N-n+1,\ell_B).
```

The physical record gives $`(x,y)`$ and thereby the total number lost. The [receiver](receiver.md) sums over the hidden split. The [converse](converse.md) grants the split in an extended model solely to upper-bound achievable information.
