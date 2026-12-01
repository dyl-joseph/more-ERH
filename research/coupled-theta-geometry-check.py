#!/usr/bin/env python3
"""Exact finite checks of the coupled theta row formulas; no prime sweep."""

from math import comb

import sympy as sp


t0, t1, t2, t3 = sp.symbols('t0 t1 t2 t3')
variables = (t0, t1, t2, t3)
transverse = (t1, t2, t3)

for i in range(1, 4):
    polarization = 2 * sp.eye(4)
    polarization[0, i] = polarization[i, 0] = -1
    assert polarization.det() == 12
    assert sorted(polarization.eigenvals().items()) == [(1, 1), (2, 2), (3, 1)]

# The differences of corrected diagonals have negative degree on an
# explicitly specified elliptic curve, so the bundles cannot map to each other.
di = sp.zeros(4)
dj = sp.zeros(4)
di[0, 1] = di[1, 0] = -1
dj[0, 2] = dj[2, 0] = -1
curve = sp.Matrix([1, 1, 0, 0])
assert (curve.T * (di - dj) * curve)[0] == -2

for degree in range(1, 4):
    multiindices = [(a, b, degree-a-b)
                    for a in range(degree+1)
                    for b in range(degree-a+1)]
    assert len(multiindices) == comb(degree+2, 2)
    selected = [tuple([0] + [2*degree-2*a for a in nu]) for nu in multiindices]
    rows = []
    for nu in multiindices:
        # Remove the shared monomial C^degree; it does not affect coefficients.
        polynomial = sp.Poly(sp.prod((t0-transverse[i])**(2*(degree-nu[i]))
                                    for i in range(3)), *variables)
        rows.append([polynomial.coeff_monomial(monomial) for monomial in selected])
        assert sum(abs(c) for c in polynomial.coeffs()) <= 16**degree
    assert sp.Matrix(rows) == sp.eye(len(multiindices))

t = sp.symbols('t')
x_unit = sp.series((1 + sp.sqrt(1 + 4*t**4))/2, t, 0, 17).removeO()
assert x_unit == 1+t**4-t**8+2*t**12-5*t**16
assert sp.series(x_unit*x_unit-x_unit-t**4, t, 0, 17).removeO() == 0

print('PASS: each labelled polarization has spectrum 1,2,2,3 and determinant 12')
print('PASS: a corrected-diagonal difference has degree -2 on the stated elliptic curve')
print('PASS: selected first-jet matrices are identity for symmetric degrees 1,2,3')
print('PASS: corresponding coefficient norms are bounded by 16^degree')
print('PASS: the formal x-coordinate unit has integral displayed coefficients')
print('Scope: exact convention checks only; general rank and norm proofs are in the note.')
