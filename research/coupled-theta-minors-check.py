#!/usr/bin/env python3
"""Exact coupled-theta pivot and determinantal-ideal checks; no prime sweep."""

from itertools import combinations, permutations

import sympy as sp


t = sp.symbols('t0:4')
u = sp.symbols('u')
common = t[0]**6 * sp.prod(t[i]**10 for i in range(1, 4))
q = [sp.Poly(common * sp.prod((t[0] - t[h])**2
                             for h in range(1, 4) if h != i), *t)
     for i in range(1, 4)]
multiindices = [tuple(6 if h == 0 else 10 if h == i else 12
                     for h in range(4)) for i in range(1, 4)]
pivot = sp.Matrix(3, 3, lambda i, j: q[j].coeff_monomial(multiindices[i]))
assert pivot == sp.eye(3)
derivative_pivot = sp.Matrix(3, 3, lambda i, j:
    q[j].diff(t[0]).coeff_monomial(tuple(
        exponent - (h == 0) for h, exponent in enumerate(multiindices[i])
    )))
assert derivative_pivot == 6 * sp.eye(3)
assert all(polynomial.total_degree() == 40 for polynomial in q)
print('PASS: degree-40 theta pivots are I_3 and intermediate derivative pivots are 6 I_3')

a, b = sp.symbols('a b')
c = -a - b
relations = sp.groebner([a**3-a-1, b**2+a*b+a**2-1], b, a, domain=sp.QQ)


def reduce(expression):
    return relations.reduce(sp.expand(expression))[1]


roots = [a, b, c]
v = sp.Matrix([[root, 3*root**2-2] for root in roots])
delta = (a-b)*(a-c)*(b-c)
assert reduce(delta**2 + 23) == 0
assert [reduce(v.extract(rows, [0, 1]).det())
        for rows in combinations(range(3), 2)] == [reduce(-delta), reduce(delta), reduce(-delta)]
assert all(reduce(entry) == 0 for entry in sp.ones(1, 3)*v)
print('PASS: trace-zero coefficient minors are exactly (-delta, delta, -delta), delta^2=-23')


def maximal_minor_gcd(matrix):
    result = sp.Poly(0, u, domain=sp.QQ)
    k = matrix.cols
    for rows in combinations(range(matrix.rows), k):
        minor = matrix.extract(rows, range(k))
        if k == 2:
            determinant = minor[0, 0]*minor[1, 1]-minor[0, 1]*minor[1, 0]
        else:
            determinant = (minor[0, 0]*(minor[1, 1]*minor[2, 2]-minor[1, 2]*minor[2, 1])
                           -minor[0, 1]*(minor[1, 0]*minor[2, 2]-minor[1, 2]*minor[2, 0])
                           +minor[0, 2]*(minor[1, 0]*minor[2, 1]-minor[1, 1]*minor[2, 0]))
        result = sp.gcd(result, sp.Poly(sp.expand(determinant), u, domain=sp.QQ))
    return result.monic().as_expr()


augmentation = sp.Matrix([[1, 0], [-1, 1], [0, -1]])
for perm in permutations(range(3)):
    pg = sp.zeros(3)
    for i, j in enumerate(perm):
        pg[i, j] = 1
    rank = ((sp.eye(3)-pg)*augmentation).rank()
    core = (6*u*augmentation).col_join((sp.eye(3)-pg)*augmentation)
    assert maximal_minor_gcd(core) == u**(2-rank)
    first, second = core[:, 0], core[:, 1]
    zero = sp.zeros(core.rows, 1)
    symmetric = sp.Matrix.hstack(2*first, second, zero).col_join(
        sp.Matrix.hstack(zero, first, 2*second))
    fixed_points = sum(i == j for i, j in enumerate(perm))
    assert maximal_minor_gcd(symmetric) == u**fixed_points
print('PASS: all six S_3 elements give exact coupled maximal-minor powers u^r(g)')

# Dyadic scalar factor for a split injection: maximal minors of delta(I_2).
split = sp.Matrix([[2, 0, 0], [0, 1, 0], [0, 1, 0], [0, 0, 2]])
integer_minors = [abs(int(split.extract(rows, range(3)).det()))
                  for rows in combinations(range(4), 3)]
assert sp.gcd_list(integer_minors) == 4
print('PASS: the integral symmetric coupling has the exact dyadic ideal (4)')
print('Scope: finite polynomial and representation calculations only; no prime cancellation or RH test.')
