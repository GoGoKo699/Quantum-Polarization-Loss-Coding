"""Check the three-slot branch effects against explicit three-qubit matrices."""

from itertools import combinations, product
from math import sqrt

import numpy as np


BASIS = list(product(range(2), repeat=3))
LOGICAL_IDENTITY = np.eye(2)


def gauge_embeddings():
    """Columns are the logical pair-singlet and pair-triplet states."""
    return (
        np.column_stack((
            computational_ket("010", "100", weights=(1, -1)) / sqrt(2),
            computational_ket("001", "010", "100", weights=(2, -1, -1)) / sqrt(6),
        )),
        np.column_stack((
            computational_ket("011", "101", weights=(1, -1)) / sqrt(2),
            computational_ket("110", "011", "101", weights=(-2, 1, 1)) / sqrt(6),
        )),
    )


def computational_ket(*terms, weights):
    ket = np.zeros(8)
    for bit_string, weight in zip(terms, weights, strict=True):
        ket[int(bit_string, 2)] = weight
    return ket


def singlet_projector(pair):
    first, second = pair
    swap = np.zeros((8, 8))
    for column, bits in enumerate(BASIS):
        swapped = list(bits)
        swapped[first], swapped[second] = swapped[second], swapped[first]
        swap[BASIS.index(tuple(swapped)), column] = 1
    return (np.eye(8) - swap) / 2


def compress(effect, embeddings):
    return sum(matrix.T @ effect @ matrix for matrix in embeddings) / 2


def physical_effect(x, y, survivors):
    transmission = (x, y)
    weights = [
        np.prod([
            transmission[bit] if slot in survivors else 1 - transmission[bit]
            for slot, bit in enumerate(bits)
        ])
        for bits in BASIS
    ]
    return np.diag(weights)


def assert_close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-14, rtol=2e-14)


def check_spectrum(x, y, embeddings, pair_projectors):
    a, b = 1 - x, 1 - y
    transmitted = x * y * (x + y) / 2
    lost = a * b * (a + b) / 2
    one_survivor_singlet = a * b * (x + y) / 2
    two_survivor_singlet = x * y * (a + b) / 2
    excess_triplet = (x - y) ** 2 / 3
    assert_close(transmitted + lost + 3 * (
        one_survivor_singlet + two_survivor_singlet + excess_triplet
    ), 1)

    assert_close(compress(physical_effect(x, y, ()), embeddings), lost * LOGICAL_IDENTITY)
    assert_close(compress(physical_effect(x, y, (0, 1, 2)), embeddings),
                 transmitted * LOGICAL_IDENTITY)
    for pair, projector in pair_projectors.items():
        remaining = tuple(set(range(3)) - set(pair))
        logical_singlet = compress(projector, embeddings)
        logical_triplet = LOGICAL_IDENTITY - logical_singlet
        for survivors, singlet_weight in (
            (remaining, one_survivor_singlet), (pair, two_survivor_singlet)
        ):
            physical = physical_effect(x, y, survivors)
            assert_close(compress(physical @ projector, embeddings),
                         singlet_weight * logical_singlet)
            assert_close(compress(physical @ (np.eye(8) - projector), embeddings),
                         (singlet_weight + excess_triplet) * logical_triplet)

    if x == y:
        scalar_weight = lost + 3 * one_survivor_singlet
        assert_close(transmitted - scalar_weight, 3 * x**2 - x**3 - 1)


def main():
    embeddings = gauge_embeddings()
    pair_projectors = {pair: singlet_projector(pair) for pair in combinations(range(3), 2)}
    logical_singlets = [compress(projector, embeddings) for projector in pair_projectors.values()]
    for projector in logical_singlets:
        assert_close(projector @ projector, projector)
        assert_close(np.trace(projector), 1)
    for left, right in combinations(logical_singlets, 2):
        assert_close(np.trace(left @ right), 1 / 4)
    assert_close(sum(logical_singlets), 1.5 * LOGICAL_IDENTITY)

    grid = np.linspace(0, 1, 21)
    for x, y in product(grid, repeat=2):
        check_spectrum(x, y, embeddings, pair_projectors)
    print(f"Verified three-carrier branch effects at {len(grid) ** 2} spectra.")


if __name__ == "__main__":
    main()
