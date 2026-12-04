# Upper bounds for arbitrary fixed-number references

The [receiver](receiver.md) uses one reference mode at each station. The bounds here permit an arbitrary mixed reference with exactly $`N`$ photons and any finite number of modes per arm. Let $`p_n`$ be the source distribution of the total number of reference photons in Alice's arm.

## A useful extension of the observed state

Purify the input reference and represent uniform pure loss in each arm by mode-matched beam splitters into vacuum. Decompose each arm by received and lost photon numbers. On any $`n`$-photon input in that arm, the probability of loss count $`\ell`$ is binomial. In a Fock basis this follows by summing independent binomial counts over all modes in the arm, giving a binomial with total size $`n`$. The same probability holds for a superposition or mixed state in the sector because projection on total loss followed by the environmental trace gives a scalar effect on that sector. In particular, the probability contains no information about occupation degeneracies within the arm.

Because the receiver conserves both local charges, twirl by the two received totals $`(x,y)`$. For the upper bound keep the reference purifying register, and dephase the two environmental totals $`(\ell_A,\ell_B)`$ while keeping their flags. Tracing these extra registers recovers the observed twirled state. For a common label, the two possible source allocations are $`n=x+\ell_A`$ and $`n-1`$ at Alice. Their block norms are the [model probabilities](model.md) with $`p_n`$ in place of $`a_n^2`$. The signal occupancy makes the two resulting global vectors orthogonal even if their internal mode states overlap.

After normalization, each nontrivial extended block is therefore a qubit with trace weight $`(P+Q)/2`$, transverse Bloch radius $`2v\sqrt{PQ}/(P+Q)`$, and a constant longitudinal component. Quantum Fisher information is monotone under discarding the added registers and upper-bounds any allowed classical receiver. Thus

```math
h\leq h_{\rm flag}:=\sum_{x,y,\ell}\frac{2PQ}{P+Q},
\qquad
1-h_{\rm flag}=\frac12\sum_{x,y,\ell}\frac{(P-Q)^2}{P+Q}.
```

Both $`P`$ and $`Q`$ normalize to one, and a term with vanishing denominator is zero. This expression grants access to the loss split only for the proof.

## A bound from the loss scores

Use coordinates $`r_A=x, r_B=y-1`$ for the reference survivors under $`P`$ and write

```math
X_A=q_A r_A-\eta_A\ell_A,\qquad
X_B=q_B r_B-\eta_B\ell_B.
```

Conditional on the input allocation, the two scores under $`P`$ have mean zero and are independent. Their variances after averaging are $`\eta_Aq_A\bar n`$ and $`\eta_Bq_B(N-\bar n)`$, with $`\bar n=\sum_n n p_n`$. Under $`Q`$, the physical reference survivor counts are $`(r_A-1,r_B+1)`$, so the same coordinate scores have mean shifts $`(q_A,-q_B)`$ and the same covariance as under $`P`$. The extreme observed sectors are included by using these expressions algebraically on the union of supports.

Let $`T=\alpha X_A+\beta X_B`$, with variance $`V`$ under either branch and shift of mean $`\mu`$ between branches. Center at the midpoint of its two means. The weighted Cauchy–Schwarz inequality yields

```math
\mu^2\leq \bigl[2(1-h_{\rm flag})\bigr]\left(2V+\frac{\mu^2}{2}\right).
```

Optimizing $`\mu^2/V`$ over the linear score coefficients gives

```math
1-h\ \geq\ \frac{J}{4+J},\qquad
J=\frac{q_A}{\eta_A\bar n}+
  \frac{q_B}{\eta_B(N-\bar n)} .
```

Omit a score for a perfect arm. If $`\bar n`$ is an endpoint, the reference has no adjacent occupied input allocations and $`h=0`$. For all interior allocations, the Cauchy–Schwarz inequality on the two terms gives $`J\geq 4C/N`$ with the [constant](model.md#performance-measures) $`C`$. The resulting finite bound is

```math
1-h_N^\star\geq\frac{C}{N+C}.
```

This bounds any distributed fixed-number reference, including mode structure chosen to help diagnose its losses. The sharp coefficient is attained by the [two-mode construction](asymptotics.md).
