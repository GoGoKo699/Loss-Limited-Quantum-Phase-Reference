"""Evaluate the weak-loss theorem using sampled Dirichlet ground states."""

import numpy as np
from scipy.linalg import eigh_tridiagonal

from verify_phase_reference import receiver


def dirichlet_ground_state(subdivisions, loss_a, loss_b):
    """Solve the centered finite-difference Dirichlet problem."""
    x = np.arange(1, subdivisions) / subdivisions
    scale = float(subdivisions**2)
    potential = loss_a / (4 * x) + loss_b / (4 * (1 - x))
    diagonal = 2 * scale + potential
    off_diagonal = np.full(subdivisions - 2, -scale)
    values, vectors = eigh_tridiagonal(
        diagonal, off_diagonal, select="i", select_range=(0, 0)
    )
    return float(values[0]), np.pad(np.abs(vectors[:, 0]), (1, 1))


def main():
    for loss_a, loss_b in ((0, 0), (2, 0), (2, 3), (20, 20)):
        energy, _ = dirichlet_ground_state(5000, loss_a, loss_b)
        if loss_a == loss_b == 0:
            np.testing.assert_allclose(energy, np.pi**2, atol=1e-6, rtol=0)
        print(f"lambda=({loss_a},{loss_b})  Dirichlet approximation {energy:.6f}")
        for photons in (50, 100, 200, 400, 800):
            _, profile = dirichlet_ground_state(photons, loss_a, loss_b)
            eta_a = 1 - loss_a / photons
            eta_b = 1 - loss_b / photons
            information, _ = receiver(photons, 0, profile, eta_a, eta_b)
            assert 0 <= information <= 1
            print(f"  N={photons:3d}  N²(1-h)={photons**2 * (1-information):.6f}")


if __name__ == "__main__":
    main()
