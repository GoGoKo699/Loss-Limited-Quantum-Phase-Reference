# The weak-loss crossover

Consider the two-receiver model with exactly one independent signal quantum on each trial. The shared reference has exactly $`N`$ quanta before transmission, and the independent pure-loss channels have losses $`q_A=\lambda_A/N`$ and $`q_B=\lambda_B/N`$ for fixed $`\lambda_A,\lambda_B\geq 0`$. The loss rates are uniform across the reference modes at each receiver. Keep every trial, and let $`h_N^\star`$ be the optimal phase Fisher information divided by the ideal signal Fisher information. The optimization permits arbitrary multimode reference states and local number-conserving operations with classical communication. The signal visibility can be any fixed $`v\gt0`$.

The crossover coefficient is the ground-state energy of a one-dimensional Dirichlet operator:

```math
\begin{aligned}
\lim_{N\to\infty} N^2(1-h_N^\star)&=E(\lambda_A,\lambda_B),\\
E(\lambda_A,\lambda_B)
&=\inf_{\substack{u\in H_0^1(0,1)\\\int_0^1 |u|^2=1}}
\int_0^1 \left[|u'(x)|^2+
\left(\frac{\lambda_A}{4x}+\frac{\lambda_B}{4(1-x)}\right)|u(x)|^2\right]dx .
\end{aligned}
```

For $`\lambda_A=\lambda_B=0`$ the coefficient is the lossless value $`\pi^2`$. For nonzero $`\lambda_A+\lambda_B`$ the potential describes the additional information about the reference's allocation carried away by the lost quanta. In this regime the optimal deficit still scales as $`N^{-2}`$.

The same inverse-distance potential appears in the continuum treatment of directly phase-encoded interferometer probes by Knysh, Chen, and Durkin. Here the phase is carried by an independent signal, and the variational value governs the information deficit under local number-conserving readout of a lossy reference. [Knysh, Chen, and Durkin, Eq. (9)](https://arxiv.org/abs/1402.0495)

## A bound for arbitrary references

Let $`a_n^2`$ be the probability that the source allocation to receiver A is $`n`$, with $`a_n\geq 0`$ and $`a_n=0`$ outside $`\{0,\ldots,N\}`$. Let $`e_{n,k}`$ be the square root of the conditional probability of losing $`k=(\ell_A,\ell_B)`$, given $`n`$. For $`0\leq n\leq N`$ it is the square root of the product of the $`\mathrm{Bin}(n,\lambda_A/N)`$ and $`\mathrm{Bin}(N-n,\lambda_B/N)`$ probabilities. Write $`z_{n,k}=a_ne_{n,k}`$ and extend $`z`$ by zero in $`n`$.

For a converse, retain a purification and expose the hidden loss split after twirling by surviving local charges. Given those charges and the split, the two signal rails correspond to neighboring source allocations $`n`$ and $`n-1`$. Their reference weights are $`z_{n,k}^2`$ and $`z_{n-1,k}^2`$. The signal rails are orthogonal, and the sector Fisher-information ratio is the harmonic mean of the two weights. Discarding the purification and loss split can only decrease the quantum Fisher information. Thus every actual deficit is at least

```math
D_N=\sum_{n,k}(z_{n,k}-z_{n-1,k})^2
\left[1-\frac{(z_{n,k}-z_{n-1,k})^2}{2(z_{n,k}^2+z_{n-1,k}^2)}\right].
```

Zero-denominator terms contribute zero. For nonnegative entries the factor in brackets lies in $`[1/2,1]`$. Also $`\|z_{n,\cdot}\|_2=a_n`$, so the squared differences of the $`a_n`$ are bounded by the sum of squared differences of the $`z_{n,k}`$. Consequently, if the scaled deficit stays bounded, the piecewise linear interpolants of $`\sqrt N a_n`$ and, for each fixed $`k`$, $`\sqrt N z_{n,k}`$ are bounded in $`H^1`$. Use mesh $`1/N`$, extend by zero past the zero nodes at $`-1/N`$ and $`1+1/N`$, and observe that the derivative integral of an interpolant is $`N^2`$ times the corresponding sum of squared differences. The squared norm of the first interpolant is $`1-\tfrac16\sum_n(a_n-a_{n-1})^2`$.

Pass to a subsequence with uniform convergence and weak convergence of the derivatives on a fixed interval containing $`[0,1]`$. The first limit is a nonnegative unit-norm function $`u\in H_0^1(0,1)`$. At the nodes the fixed-split binomial probabilities converge uniformly to those of independent Poisson variables of means $`\lambda_A x`$ and $`\lambda_B(1-x)`$. For each fixed integer $`\ell\geq0`$, the binomial probability factors into a finite product from $`\binom{n}{\ell}(\lambda/N)^\ell`$ and the factor $`(1-\lambda/N)^{n-\ell}`$. These converge uniformly over $`0\leq n\leq N`$ to $`(\lambda n/N)^\ell/\ell!`$ and $`\exp(-\lambda n/N)`$, respectively. For $`n\lt\ell`$ the first product is zero. Thus the second limit for each fixed $`k`$ is $`f_k(x)=u(x)e_k(x)`$, where $`e_k`$ denotes the square root of the limiting Poisson probability.

On any compact subinterval of $`\{x:f_k(x)\gt0\}`$, the bracket in the deficit tends uniformly to one. The scaled node values there are bounded away from zero by uniform convergence, and their largest adjacent difference is $`O(N^{-1/2})`$ from the derivative bound. Restrict the sum to a finite union of such subintervals and use weak lower semicontinuity of the derivative norm. Exhaust the open set and then take all fixed splits. Since a Sobolev function's derivative vanishes almost everywhere on its zero set, this gives

```math
\liminf_{N\to\infty}N^2D_N\ \,\geq\,\,\sum_k\int_0^1 |(u e_k)'|^2\,dx .
```

The vector $`(e_k)`$ has unit squared norm, its inner product with its derivative is zero, and its squared derivative norm is one quarter of the Fisher information of the two independent Poisson counts with respect to $`x`$. More explicitly, on $`0\lt x\lt1`$ their centered logarithmic derivatives are $`\ell_A/x-\lambda_A`$ and $`\lambda_B-\ell_B/(1-x)`$. The sum of their variances is $`\lambda_A/x+\lambda_B/(1-x)`$. A receiver with $`\lambda_i=0`$ has a deterministic zero loss count and contributes zero. Expanding $`\sum_k |(u e_k)'|^2`$ gives the displayed Dirichlet form and proves the converse.

## A reference and readout attaining the coefficient

Take a smooth, nonnegative, compactly supported unit-norm function $`u`$ on $`(0,1)`$. Prepare the two-mode reference with number amplitudes proportional to $`u(n/N)`$. Each receiver measures its surviving local charge, including the signal rail, and measures in the equatorial basis of that charge sector. The relative equatorial angle is set to the phase quadrature at the local operating point. Neither receiver needs the hidden loss split. Record all charge sectors and the parity of the two equatorial outcomes in every sector with two available rails.

In one surviving-charge sector, collect the amplitudes of the two source allocations over the possible hidden splits into vectors $`a`$ and $`b`$. The reduced two-rail density matrix has diagonals proportional to $`\|a\|^2`$ and $`\|b\|^2`$ and unnormalized coherence proportional to $`v\langle a,b\rangle`$. With $`s=\|a\|^2+\|b\|^2`$ and $`d=\|a-b\|^2`$, the parity readout contributes $`2\langle a,b\rangle^2/s`$ to the Fisher-information ratio. The sector contributes $`s/2`$ to total probability. The deficit contribution is $`d-d^2/(2s)\leq d`$, with zero contribution if $`s=0`$. It follows that the actual deficit is at most the sum of squared neighboring amplitude distances, even though the split is hidden:

```math
\begin{aligned}
1-h_{mathrm{readout}}&\leq\sum_n\left\|a_n e_{n,\cdot}-a_{n-1}e_{n-1,\cdot}\right\|_2^2,\\
\left\|a_ne_n-a_{n-1}e_{n-1}\right\|_2^2
&=(a_n-a_{n-1})^2+a_na_{n-1}\|e_n-e_{n-1}\|_2^2.
\end{aligned}
```

In the second equation the $`e_n`$ are unit vectors at valid allocations. At the zero-amplitude boundary, interpret the expression by its first term. On any compact subinterval of $`(0,1)`$, the adjacent binomial factors give the uniform limit

```math
N^2\|e_n-e_{n-1}\|_2^2
=\frac{\lambda_A}{4(n/N)}+\frac{\lambda_B}{4(1-n/N)}+o(1).
```

To see this, compare $`n`$ and $`n-1`$ binomial trials at the same loss parameter $`q=\lambda/N`$. The squared distance of the square-root probabilities is $`\mathbb E[(1-\sqrt R)^2]`$ under $`L\sim\mathrm{Bin}(n,q)`$, where $`R=(n-L)/[(1-q)n]`$. Here $`\mathbb E R=1`$ and $`\operatorname{Var}R=q/[(1-q)n]`$. The central third and fourth absolute moments of $`L`$ are uniformly bounded because its mean is bounded. Expanding at $`R=1`$ and bounding the complement of $`|R-1|\leq 1/2`$ by the fourth moment give the squared distance $`q/[4(1-q)n]+O(N^{-3})`$ when $`n/N`$ stays in the compact interval. For the B factor use $`N-n+1`$ and $`N-n`$ trials. Square-root overlaps multiply for independent loss counts, so their leading squared distances add.

With the sampled amplitudes, multiplying the resulting bound by $`N^2`$ gives the Dirichlet form by Riemann sums. Smooth nonnegative compactly supported functions suffice for its infimum. In particular, the singular weight $`1/x`$ is continuous as a quadratic form on $`H_0^1(0,1)`$, since $`|u(x)|^2/x\leq\int_0^x|u'(t)|^2dt`$, and the same bound holds at the other endpoint after reflection. The usual smooth approximation in $`H_0^1`$ therefore controls both the derivative and potential. Taking the infimum proves achievability.
