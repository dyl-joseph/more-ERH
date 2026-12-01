"""Exact structural checks for the scalar theta row calculation; no prime sweep."""

from itertools import combinations

import sympy as sp


def coupled_rows(v, w):
    """Coefficient map Sym^2(source) -> image(v) tensor image(w)."""
    return sp.Matrix(
        [
            [
                2 * v[i, 0] * w[j, 0],
                v[i, 0] * w[j, 1] + v[i, 1] * w[j, 0],
                2 * v[i, 1] * w[j, 1],
            ]
            for i in range(3)
            for j in range(3)
        ]
    )


a, b, c, d, uniformizer = sp.symbols("a b c d uniformizer")
generic_minor = sp.Matrix(
    [
        [2 * a * a, 2 * a * b, 2 * b * b],
        [2 * a * c, a * d + b * c, 2 * b * d],
        [2 * c * c, 2 * c * d, 2 * d * d],
    ]
)
assert sp.expand(generic_minor.det() - 4 * (a * d - b * c) ** 3) == 0

v = sp.Matrix([[1, 0], [0, 1], [-1, -1]])
for permutation, expected in [
    ((0, 1, 2), 3),
    ((1, 0, 2), 1),
    ((1, 2, 0), 0),
]:
    permuted_v = sp.Matrix([list(v.row(i)) for i in permutation])
    difference = v - permuted_v
    block_model = (6 * uniformizer * coupled_rows(v, v)).col_join(
        coupled_rows(v, difference)
    )
    valuations = []
    for rows in combinations(range(18), 3):
        determinant = sp.Poly(block_model[list(rows), :].det(), uniformizer)
        if not determinant.is_zero:
            valuations.append(min(term[0][0] for term in determinant.terms()))
    assert min(valuations) == expected

print("PASS: generic scalar three-minor is 4 det(V)^3.")
print("PASS: exact Frobenius block models have maximal-minor valuations 3, 1, 0.")
