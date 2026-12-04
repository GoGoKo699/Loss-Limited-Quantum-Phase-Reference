# Verification

Run from the repository root with Python 3.10 or newer and NumPy 1.24 or newer.

```sh
python -m pip install numpy
python verification/verify_phase_reference.py
python verification/verify_phase_reference.py --asymptotic 100 400 1600
```

The default run checks two-mode references with one through six input photons. It constructs each loss Kraus matrix in the Fock basis, applies the channel to the reference, forms the joint signal and reference state, and resolves actual local number sectors. It computes the quantum Fisher information from the symmetric logarithmic derivative and the receiver Fisher information from the parity probabilities at quadrature. Both calculations use the total probability of each sector, so every trial counts.

The verifier also keeps the loss branches separate to check the environment-assisted upper bound. It compares that result with the binomial count formula and verifies the two score means, variances, and zero covariance. It checks both choices of a single lossy arm, as well as two lossy arms and ideal links.

| Check | Expected result |
| --- | --- |
| One photon, both links ideal | Optimal Fisher information fraction `0.500000000` |
| One photon, transmissivities `0.81` and `0.66` | Optimal Fisher information fraction `0.364625102` with A-arm input probability `0.474423043` |
| Three photons, uniform profile, both transmissivities `0.5` | Physical fraction `0.482505292` and loss-labeled fraction `0.483333333` |

The optional run evaluates discrete sine profiles on growing photon-number bands and reports the achieved deficit multiplied by the input photon number. For two links with transmissivity `0.5`, the displayed values at `N = 100, 400, 1600` are approximately `1.889005`, `1.480248`, and `1.247874`. The fixed-loss theorem gives the limiting value `1`. Convergence is slower in the one-sided examples. The finite checks use two reference modes, and the analytic converse covers arbitrary mode counts. The finite-size optimization with two lossy arms remains open.

For the [weak-loss crossover](../science/weak-loss.md), install SciPy and compare the detector with a finite-difference approximation to the Dirichlet coefficient:

    python -m pip install scipy
    python verification/check_weak_loss.py

At loss parameters `(2, 3)`, the fine grid gives `12.903576` and the sampled reference gives `12.882013` at `N = 800`, to the precision shown. The check compares a constructed finite reference with a numerical approximation to the limiting operator. The asymptotic proof establishes the exact limiting equality.
