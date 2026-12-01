#!/usr/bin/env python3
"""Exact lattice and jet-rank checks; no prime or zero survey.

The all-degree proofs are in coupled-theta-character-lattice.md.
"""

from itertools import combinations
from math import factorial

import sympy as sp


def cyclic(nu):
    return nu[2], nu[0], nu[1]


def monomials(a):
    return [(i, j, a-i-j) for i in range(a+1) for j in range(a-i+1)]


def check_degree(a):
    labels = monomials(a)
    index = {nu: i for i, nu in enumerate(labels)}
    seen = set()
    orbits = []
    fixed = []
    for nu in labels:
        if nu in seen:
            continue
        orbit = [nu]
        while cyclic(orbit[-1]) != nu:
            orbit.append(cyclic(orbit[-1]))
        seen.update(orbit)
        (fixed if len(orbit) == 1 else orbits).append(orbit)

    n = len(labels)
    epsilon = int(a % 3 == 0)
    q = (n-epsilon)//3
    assert n == (a+1)*(a+2)//2
    assert len(orbits) == q and len(fixed) == epsilon
    basis = sp.eye(n)
    columns = []
    constant_columns = []
    chosen_rows = []
    expected_gram_det = sp.Integer(1)
    for orbit in orbits:
        e0, e1, e2 = [basis[:, index[nu]] for nu in orbit]
        columns.extend([e0-e1, e1-e2])
        constant_columns.append(e0+e1+e2)
        chosen_rows.extend([index[orbit[0]], index[orbit[1]]])
        weights = [sp.Rational(factorial(i)*factorial(j)*factorial(k), factorial(a))
                   for i, j, k in orbit]
        assert len(set(weights)) == 1
        expected_gram_det *= 3*weights[0]**2
    constant_columns.extend(basis[:, index[orb[0]]] for orb in fixed)
    b = sp.Matrix.hstack(*columns) if columns else sp.zeros(n, 0)
    d = sp.diag(*[sp.Rational(factorial(i)*factorial(j)*factorial(k), factorial(a))
                  for i, j, k in labels])
    assert b.rank() == 2*q
    assert b.extract(chosen_rows, list(range(2*q))).det() == 1
    assert (b.T*d*b).det() == expected_gram_det
    decomposition = sp.Matrix.hstack(b, *constant_columns)
    assert abs(decomposition.det()) == 3**q

    r = sp.zeros(n)
    for nu, j in index.items():
        r[index[cyclic(nu)], j] = 1
    norm = sp.eye(n)+r+r**2
    projector = sp.eye(n)-norm/3
    assert norm*b == sp.zeros(n, 2*q)
    assert projector*b == b
    assert projector**2 == projector
    assert projector.rank() == 2*q
    assert all(entry.is_Integer for entry in 3*projector)
    if q:
        assert any(not entry.is_Integer for entry in projector)
    return n, 2*q, 9**q


def check_orbit_projector():
    b = sp.Matrix([[1, 0], [-1, 1], [0, -1]])
    r = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    projector = (2*sp.eye(3)-r-r**2)/3
    image_coordinates = sp.Matrix([[sp.Rational(2, 3), sp.Rational(-1, 3)],
                                   [sp.Rational(1, 3), sp.Rational(1, 3)]])
    assert b*image_coordinates == projector[:, :2]
    assert image_coordinates.det() == sp.Rational(1, 3)
    assert (b.T*b).det() == 3
    assert r*b == b*sp.Matrix([[0, -1], [1, -1]])
    assert sp.Matrix([[1, 1, 1]])*b == sp.zeros(1, 2)
    minors = [b.extract(rows, [0, 1]).det() for rows in combinations(range(3), 2)]
    assert minors == [1, -1, 1]


def check_trace_zero_index():
    a, b = sp.symbols("a b")
    c = -a-b
    relations = sp.groebner([a**3-a-1, b**2+a*b+a**2-1], b, a, domain=sp.QQ)
    reduce = lambda value: relations.reduce(sp.expand(value))[1]
    roots = [a, b, c]
    normal = [1-root**2 for root in roots]
    delta = (a-b)*(a-c)*(b-c)
    coordinates = [reduce(sum(roots[k]*normal[(j+k) % 3] for k in range(3)))
                   for j in range(3)]
    assert coordinates[0] == -3
    assert reduce(coordinates[1]+coordinates[2]-3) == 0
    assert reduce(coordinates[1]-coordinates[2]-delta) == 0
    assert reduce(delta**2+23) == 0
    change = sp.Matrix([[-3, -2], [(delta-3)/2, -1]])
    assert reduce(change.det()-delta) == 0
    for index in range(3):
        expected = (-2, 1, 1)[index]
        value = sum((3*roots[k]**2-2)*normal[(index+k) % 3] for k in range(3))
        assert reduce(value-expected) == 0
    print("PASS: detector trace-zero lattice has relative determinant delta and index 23")


if __name__ == "__main__":
    check_orbit_projector()
    check_trace_zero_index()
    for degree in (0, 1, 2, 3, 5, 6):
        n, w_rank, index = check_degree(degree)
        print(f"PASS: degree {degree}: ambient rank {n}, saturated W rank {w_rank}, projector index {index}")
    print("PASS: factorial Gram blocks, saturated unit minor, and projector denominator 3")
    print("PASS: scalar-axis invariant row kills W; transverse orbit-difference rows have unit maximal minors")
    print("Scope: exact algebraic convention checks; no analytic estimate or RH claim.")
