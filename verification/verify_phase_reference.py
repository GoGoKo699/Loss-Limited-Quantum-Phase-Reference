"""Check the two-mode phase receiver against a direct finite Fock model."""

import argparse
from itertools import product
from math import comb, sqrt

import numpy as np


def loss_kraus(photon_number, lost, eta):
    """Build the pure-loss Kraus matrix for a specified number of lost photons."""
    matrix = np.zeros((photon_number + 1, photon_number + 1))
    for initial in range(lost, photon_number + 1):
        remaining = initial - lost
        matrix[remaining, initial] = sqrt(
            comb(initial, lost) * eta**remaining * (1 - eta)**lost
        )
    return matrix


def fock_model(amplitudes, eta_a, eta_b, visibility=0.73):
    """Build each output from Kraus matrices and compute the block SLD and parity FI."""
    photon_number = len(amplitudes) - 1
    fock_dimension = photon_number + 1
    input_reference = np.zeros(fock_dimension**2)
    charge_indices = {}
    for a, b in product(range(fock_dimension), repeat=2):
        reference_index = a * fock_dimension + b
        if a + b == photon_number:
            input_reference[reference_index] = amplitudes[a]
        for rail, charge in enumerate(((a + 1, b), (a, b + 1))):
            charge_indices.setdefault(charge, []).append(2 * reference_index + rail)

    # The local parity axes are real in this basis. At quadrature the
    # off-diagonal signal entry is imaginary and its derivative is real.
    signal = 0.5 * np.array([[1, -1j * visibility], [1j * visibility, 1]])
    signal_derivative = -0.5 * visibility * np.array([[0, 1], [1, 0]])

    def phase_information(reference, check_parity=False):
        output = np.kron(reference, signal)
        derivative = np.kron(reference, signal_derivative)
        qfi = 0.0
        parity_fi = 0.0
        for indices in charge_indices.values():
            block = output[np.ix_(indices, indices)]
            diff = derivative[np.ix_(indices, indices)]
            eigenvalues, eigenvectors = np.linalg.eigh(block)
            sld_numerator = np.abs(eigenvectors.conj().T @ diff @ eigenvectors) ** 2
            denominator = eigenvalues[:, None] + eigenvalues[None, :]
            qfi += np.divide(
                2 * sld_numerator,
                denominator,
                out=np.zeros_like(denominator),
                where=denominator > 1e-14,
            ).sum()
            if check_parity and len(indices) == 2:
                for sign in (-1, 1):
                    axis = np.array([1, sign]) / sqrt(2)
                    probability = (axis @ block @ axis).real
                    if probability > 1e-14:
                        slope = (axis @ diff @ axis).real
                        parity_fi += slope**2 / probability
        return qfi / visibility**2, parity_fi / visibility**2

    states_by_loss = []
    for lost_a, lost_b in product(range(fock_dimension), repeat=2):
        channel_branch = np.kron(
            loss_kraus(photon_number, lost_a, eta_a),
            loss_kraus(photon_number, lost_b, eta_b),
        )
        state = channel_branch @ input_reference
        if np.any(state):
            states_by_loss.append(np.outer(state, state))
    physical_reference = sum(states_by_loss)
    np.testing.assert_allclose(np.trace(physical_reference), 1, atol=1e-13)
    qfi, parity_fi = phase_information(physical_reference, check_parity=True)
    exposed_qfi = sum(phase_information(branch)[0] for branch in states_by_loss)
    return qfi, parity_fi, exposed_qfi


def binomial_survival(photon_number, input_counts, eta):
    """Produce stable survivor probabilities, using a recurrence from each mode."""
    result = np.zeros((photon_number + 1, len(input_counts)))
    for column, count in enumerate(input_counts):
        if eta == 1:
            result[count, column] = 1
            continue
        mode = int((count + 1) * eta)
        result[mode, column] = 1
        for r in range(mode, 0, -1):
            result[r - 1, column] = result[r, column] * r / (count - r + 1) * (1 - eta) / eta
        for r in range(mode, count):
            result[r + 1, column] = result[r, column] * (count - r) / (r + 1) * eta / (1 - eta)
        result[:, column] /= result[:, column].sum()
    return result


def receiver(photon_number, first_allocation, amplitudes, eta_a, eta_b):
    """Evaluate the physical receiver from its marginalized charge-block array."""
    counts = first_allocation + np.arange(len(amplitudes))
    a = binomial_survival(photon_number, counts, eta_a)
    b = binomial_survival(photon_number, photon_number - counts, eta_b)
    diagonal = (a * amplitudes**2) @ b.T
    a_pair = np.sqrt(a[:-1, :-1] * a[1:, 1:])
    b_pair = np.sqrt(b[1:, :-1] * b[:-1, 1:])
    coherence = (a_pair * (amplitudes[:-1] * amplitudes[1:])) @ b_pair.T
    trace = diagonal[:-1, 1:] + diagonal[1:, :-1]
    information = np.divide(
        2 * coherence**2, trace, out=np.zeros_like(trace), where=trace > 0
    ).sum()
    mean_a = amplitudes**2 @ counts
    mean_b = photon_number - mean_a
    score_terms = []
    for eta, mean in ((eta_a, mean_a), (eta_b, mean_b)):
        if eta < 1:
            score_terms.append((1 - eta) / (eta * mean) if mean > 0 else np.inf)
    # 1/(1+J/4) remains defined when a lossy arm has zero mean population.
    score_max_information = 1 / (1 + sum(score_terms) / 4)
    return information, score_max_information


def exact_one_photon(eta_a, eta_b):
    """Return the optimizing A-arm input probability and resulting FI fraction."""
    probability_a = sqrt(eta_b) / (sqrt(eta_a) + sqrt(eta_b))
    information = 2 * eta_a * eta_b / (sqrt(eta_a) + sqrt(eta_b)) ** 2
    return probability_a, information


def check_score_moments(amplitudes, eta_a, eta_b):
    """Enumerate the common charge/loss coordinates and check score identities."""
    photon_number = len(amplitudes) - 1
    allocations = np.arange(photon_number + 1)
    probs_a = binomial_survival(photon_number, allocations, eta_a)
    probs_b = binomial_survival(photon_number, photon_number - allocations, eta_b)
    distributions = ({}, {})
    for n, probability in enumerate(amplitudes**2):
        for r_a, r_b in product(range(n + 1), range(photon_number - n + 1)):
            loss_a, loss_b = n - r_a, photon_number - n - r_b
            weight = probability * probs_a[r_a, n] * probs_b[r_b, n]
            distributions[0][r_a + 1, r_b, loss_a, loss_b] = weight
            distributions[1][r_a, r_b + 1, loss_a, loss_b] = weight

    keys = list(set(distributions[0]) | set(distributions[1]))
    p, q = (np.array([law.get(key, 0) for key in keys]) for law in distributions)
    np.testing.assert_allclose([p.sum(), q.sum()], [1, 1], atol=1e-13)
    charge_a, charge_b, loss_a, loss_b = np.array(keys).T
    score = np.vstack(
        ((1 - eta_a) * (charge_a - 1) - eta_a * loss_a,
         (1 - eta_b) * charge_b - eta_b * loss_b)
    )
    shift = np.array([-(1 - eta_a), 1 - eta_b])
    mean_a = amplitudes**2 @ allocations
    variance = np.diag(
        [eta_a * (1 - eta_a) * mean_a,
         eta_b * (1 - eta_b) * (photon_number - mean_a)]
    )
    np.testing.assert_allclose(score @ p, [0, 0], atol=1e-13)
    np.testing.assert_allclose(score @ q, shift, atol=1e-13)
    np.testing.assert_allclose((score * p) @ score.T, variance, atol=1e-13)
    centered_q = score - shift[:, None]
    np.testing.assert_allclose((centered_q * q) @ centered_q.T, variance, atol=1e-13)
    denominator = p + q
    exposed_information = np.divide(
        2 * p * q, denominator, out=np.zeros_like(denominator), where=denominator > 0
    ).sum()
    return exposed_information


def check_small_instances():
    rng = np.random.default_rng(699)
    for eta_a, eta_b in ((1, 1), (0.81, 1), (1, 0.66), (0.81, 0.66)):
        for photon_number in range(1, 7):
            amplitudes = rng.uniform(0, 1, photon_number + 1)
            amplitudes /= np.linalg.norm(amplitudes)
            qfi, parity, exposed = fock_model(amplitudes, eta_a, eta_b)
            calculated, score_upper = receiver(photon_number, 0, amplitudes, eta_a, eta_b)
            exposed_from_counts = check_score_moments(amplitudes, eta_a, eta_b)
            np.testing.assert_allclose([qfi, parity], calculated, atol=1e-12, rtol=0)
            np.testing.assert_allclose(exposed_from_counts, exposed, atol=1e-12, rtol=0)
            assert calculated <= exposed + 1e-12 <= score_upper + 2e-12
            if max(eta_a, eta_b) == 1:
                np.testing.assert_allclose(calculated, exposed, atol=1e-12, rtol=0)

        a, exact = exact_one_photon(eta_a, eta_b)
        actual, _, exposed = fock_model(np.sqrt([1 - a, a]), eta_a, eta_b)
        np.testing.assert_allclose([actual, exposed], exact, atol=1e-12, rtol=0)
        grid = np.linspace(0, 1, 1001)
        profile = 2 * eta_a * grid * eta_b * (1 - grid) / (eta_a * grid + eta_b * (1 - grid))
        assert max(profile) <= exact + 1e-12
        print(f"eta=({eta_a:.2f},{eta_b:.2f})  N=1 optimum={exact:.9f}  p_A={a:.9f}")

    # A strict gap between the actual receiver and the loss-labeled bound occurs
    # even with a positive profile and equivalent losses on both arms.
    amplitudes = np.ones(4) / 2
    actual, _, exposed = fock_model(amplitudes, 0.5, 0.5)
    assert actual < exposed - 1e-4
    print(f"N=3 uniform, eta=(0.5,0.5)  actual={actual:.9f}  exposed={exposed:.9f}")
    print("Direct Fock, parity, loss-label and score checks passed.")


def show_asymptotics(sizes):
    for eta_a, eta_b in ((0.5, 0.5), (0.8, 0.5), (0.8, 1)):
        c_a, c_b = sqrt((1 - eta_a) / eta_a), sqrt((1 - eta_b) / eta_b)
        constant = (c_a + c_b) ** 2 / 4
        print(f"\neta=({eta_a},{eta_b})  predicted limit={constant:.6f}")
        print("    N      N * receiver deficit     N * score lower bound")
        for size in sizes:
            width = int(size**0.75)
            center = size * c_a / (c_a + c_b)
            start = max(0, min(size - width, round(center - width / 2)))
            angles = np.pi * np.arange(1, width + 2) / (width + 2)
            amplitudes = np.sin(angles) * sqrt(2 / (width + 2))
            value, score_upper = receiver(size, start, amplitudes, eta_a, eta_b)
            assert value <= score_upper + 1e-10
            print(f"{size:5d}      {size * (1 - value):.9f}             {size * (1 - score_upper):.9f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--asymptotic", type=int, metavar="N", nargs="+")
    args = parser.parse_args()
    if args.asymptotic and min(args.asymptotic) < 2:
        parser.error("--asymptotic requires photon numbers of at least two")
    check_small_instances()
    if args.asymptotic:
        show_asymptotics(args.asymptotic)


if __name__ == "__main__":
    main()
