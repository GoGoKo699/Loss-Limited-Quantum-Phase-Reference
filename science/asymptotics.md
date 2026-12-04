# Sharp information loss at fixed transmission

For $`\eta_A,\eta_B\in(0,1]`$ fixed with at least one imperfect link, the optimal all-trial deficit in the [model](model.md) satisfies

```math
\lim_{N\to\infty}N(1-h_N^\star)
=C,\qquad
C=\frac14\left(
\sqrt{\frac{1-\eta_A}{\eta_A}}+
\sqrt{\frac{1-\eta_B}{\eta_B}}\right)^2.
```

The [arbitrary-mode converse](converse.md) gives the finite lower bound $`C/(N+C)`$ on the deficit. The proof below constructs a two-mode reference that attains the coefficient with the [local receiver](receiver.md).

| Transmissivities | Leading fractional deficit |
| --- | --- |
| $`\eta_A=\eta_B=\eta\lt1`$ | $`(1-\eta)/(\eta N)`$ |
| $`\eta_B=1,\ \eta_A\lt1`$ | $`(1-\eta_A)/(4\eta_A N)`$ |
| $`\eta_A=\eta_B=1`$ | $`\pi^2/N^2`$ from the [zero-loss limit](weak-loss.md) |

The same loss factors occur in [directly encoded interferometer probes](../references/RELATED_WORK.md). Here the independent signal has ideal information $`v^2`$, and the coefficient measures its fractional information deficit under the local charge restriction.

## Deficit bound without a loss record

For each observed sector collect the vectors of the square roots of the two branch probabilities over hidden splits. Call them $`u_{xy},w_{xy}`$. Put $`s=\|u_{xy}\|^2+\|w_{xy}\|^2`$ and $`d=\|u_{xy}-w_{xy}\|^2`$. The sector has probability $`s/2`$, and the [parity information](receiver.md#readout-at-a-specified-phase) is $`2\langle u_{xy},w_{xy}\rangle^2/s`$ in units of $`v^2`$. Since $`2\langle u_{xy},w_{xy}\rangle=s-d`$, the deficit contribution is $`d-d^2/(2s)\leq d`$. Summing this bound gives

```math
1-h_{\rm two\,mode}\leq\sum_n
\left\| a_n e_n-a_{n-1} e_{n-1}\right\|_2^2,
```

where $`e_n`$ is the unit vector of square roots of the joint loss distribution for the allocation $`(n,N-n)`$. With amplitudes extended by zero outside their support, the summand equals

```math
(a_n-a_{n-1})^2+
a_n a_{n-1}\|e_n-e_{n-1}\|_2^2.
```

At the extreme allocation indices only the first term contributes. The square-root loss distributions are used in the proof. The receiver measures only the sector and the two local outcomes.

## Adjacent binomial laws

Let $`L\sim\mathrm{Bin}(k,q)`$ with fixed $`q=1-\eta`$. The probability ratio of the $`k-1`$-trial law to the $`k`$-trial law, with the same loss probability $`q`$, is $`R=(k-L)/(\eta k)`$. The squared distance of the two square-root laws is $`\mathbb E[(1-\sqrt R)^2]`$. Since $`\mathbb E R=1`$ and $`\operatorname{Var}R=q/(\eta k)`$,

```math
\mathbb E[(1-\sqrt R)^2]=\frac{q}{4\eta k}+O_\eta(k^{-3/2}).
```

On $`|R-1|\leq1/2`$, expand to second order with error bounded by a constant times $`|R-1|^3`$. Its expectation is $`O_\eta(k^{-3/2})`$ by the fourth centered binomial moment. The complementary event has probability $`O_\eta(k^{-2})`$ by the same moment and the integrand is bounded at fixed $`\eta`$. For $`\eta=1`$ the distance is identically zero.

For the adjacent two-arm allocations, use $`k=n`$ at Alice and $`k=N-n+1`$ at Bob. Their individual affinities multiply, so the squared distance of the joint square-root laws is the sum of the individual squared distances to leading order.

## Choosing the source allocation

Write $`c_i=\sqrt{(1-\eta_i)/\eta_i}`$. When both arms are imperfect, center a band of consecutive allocations at the nearest integer to $`N c_A/(c_A+c_B)`$, taking a band of length $`m=\lfloor N^{3/4}\rfloor`$. On the band choose the positive normalized sine amplitudes

```math
a_{n_{\min}+j-1}
=\sqrt{\frac{2}{m+1}}\sin\!\left(\frac{\pi j}{m+1}\right),
\qquad j=1,\ldots,m.
```

The first-difference energy, including the zero boundaries, is $`2[1-\cos(\pi/(m+1))]=o(1/N)`$. Over successive allocations with both amplitudes positive, the environmental term is uniformly $`C/N+o(1/N)`$ by the adjacent-binomial expansion. Since $`\sum_n a_na_{n-1}=\cos(\pi/(m+1))\to1`$, the all-trial receiver has deficit at most $`C/N+o(1/N)`$.

When one link is perfect, place the band against the endpoint assigning the most photons to the lossy link. That link has $`N-o(N)`$ input photons uniformly on the band. The perfect link contributes zero environmental term, yielding the same expression for $`C`$. The constructive allocation rule uses the two calibrated efficiencies.

## Uniform order through the crossover

For any fixed positive lower bound on both transmissivities, one also has uniformly

```math
1-h_N^\star
=\Theta\!\left(N^{-2}+\frac{q_A+q_B}{N}\right).
```

For the lower bound, simulation of local losses from the lossless input shows that loss cannot increase the optimum. The lossless adjacent-amplitude bound $`h\leq\sum_n a_na_{n-1}\leq\cos(\pi/(N+2))`$ gives the $`N^{-2}`$ term even for multimode references, by the [flagged converse](converse.md). The finite score bound gives order $`(q_A+q_B)/N`$. The maximum of these lower bounds is at least half their sum. For the upper bound use a broad sine band inside the middle half of the allocation interval. Its profile energy is $`O(N^{-2})`$. The inequality $`(1-\sqrt R)^2\leq(1-R)^2`$ gives environmental energy $`O((q_A+q_B)/N)`$ directly from the binomial variance. The [weak-loss theorem](weak-loss.md) determines the sharp coefficient when the two loss probabilities are of order $`1/N`$.
