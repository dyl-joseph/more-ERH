#!/usr/bin/env python3
"""Exact checks of squared-volume and arithmetic conventions.

Run from the repository root:
    python research/global-metric-transport-check.py

Requires SymPy. All calculations are exact; no prime or zero survey is made.
The general results are proved in global-metric-transport.md.
"""

from itertools import combinations

from sympy import I, Matrix, Rational, conjugate, diag, simplify, sqrt


def gram(matrix, metric=None):
    """Return a column Gram matrix in the specified Hermitian metric."""
    if metric is None:
        metric = Matrix.eye(matrix.rows)
    return (matrix.conjugate().T * metric * matrix).applyfunc(simplify)


def squared_volume(matrix, metric=None):
    return simplify(gram(matrix, metric).det())


def check_complementary_determinant():
    # H is positive definite because it is T* T for invertible T.
    # The columns of A are independent but not orthogonal; their span is
    # not a coordinate subspace. B spans its orthogonal complement.
    t = Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    h = t.T * t
    a = Matrix([[1, 0], [1, 1], [0, 1]])
    b = Matrix([1, -1, 1])
    assert h.det() == 1
    assert a.T * b == Matrix.zeros(2, 1)
    assert gram(a) == Matrix([[2, 1], [1, 2]])
    assert gram(a, h) == Matrix([[5, 4], [4, 6]])
    assert squared_volume(a) == 3
    assert squared_volume(a, h) == 14

    left = squared_volume(a, h) / squared_volume(a)
    # This version cancels the normalization of the complementary basis B.
    right = h.det() * squared_volume(b, h.inv()) / squared_volume(b)
    assert simplify(left - right) == 0
    assert left == Rational(14, 3)
    # A full family has exactly unchanged volume when det H = 1.
    assert squared_volume(t, h) == squared_volume(t) == 1
    print("PASS: nonorthogonal complementary identity; D_H / D_0 = 14/3")


def check_imaginary_quadratic_lattice():
    omega = (1 + I * sqrt(23)) / 2
    assert simplify(omega**2 - omega + 6) == 0
    a = Matrix([[1, omega], [omega, 1 + omega], [2, 1]])
    assert gram(a) == Matrix([[11, 9], [9, 15]])
    minors = [
        simplify(a.extract(rows, [0, 1]).det())
        for rows in combinations(range(3), 2)
    ]
    norms = [simplify(z * conjugate(z)) for z in minors]
    assert norms == [49, 23, 12]
    assert sum(norms) == squared_volume(a) == 84
    assert 1 <= squared_volume(a) <= 11 * 15

    denominator = 5
    scaled = a / denominator
    assert squared_volume(scaled) == Rational(84, 625)
    assert squared_volume(scaled) == squared_volume(a) / denominator**4
    assert squared_volume(scaled) >= Rational(1, denominator**4)
    print("PASS: O_F Gram determinant = 49 + 23 + 12 = 84")
    print("PASS: denominator scaling is q^(-2k), giving 84/625 for q=5, k=2")


def check_proper_ambient_subspace():
    h = diag(4, Rational(1, 4))
    a = Matrix([1, 0])
    assert h.det() == 1
    ratio = squared_volume(a, h) / squared_volume(a)
    assert ratio == 4
    assert squared_volume(Matrix.eye(2), h) == 1
    print("PASS: det H = 1 on dimension 2, but restriction to C e_1 has ratio 4")


def check_maximal_minor_ideal():
    omega = (1 + I * sqrt(23)) / 2
    # The ideal (2, omega) has quotient F_2 and norm 2.
    b = Matrix([[omega, 0], [0, 1], [2, 1]])
    minors = [simplify(b.extract(rows, [0, 1]).det())
              for rows in combinations(range(3), 2)]
    assert minors == [omega, omega, -2]
    norms = [simplify(z * conjugate(z)) for z in minors]
    assert norms == [6, 6, 4]
    assert sum(norms) == squared_volume(b) == 16
    assert all(n % 2 == 0 for n in norms)
    a = b / 3
    h = diag(4, 1, Rational(1, 4))
    assert squared_volume(a) == Rational(16, 81)
    assert squared_volume(a, h) == Rational(31, 81)
    # k=2, N=3, exp(kappa)=4: N(ideal)/(3^(2k)*4) is a lower bound.
    assert squared_volume(a, h) >= Rational(2, 3**4 * 4)
    print("PASS: maximal-minor ideal of norm 2 gives a valid same-determinant lower bound")


if __name__ == "__main__":
    check_complementary_determinant()
    check_imaginary_quadratic_lattice()
    check_proper_ambient_subspace()
    check_maximal_minor_ideal()
    print("All exact convention checks passed. No RH or prime estimate was tested.")
