#!/usr/bin/env python3
"""Exact algebraic checks for global-determinant-prime-gap.md; no prime sweep."""

from itertools import permutations

import sympy as sp

x = sp.symbols("x")
f = x**3 - x - 1
assert sp.discriminant(f, x) == -23
assert sp.rem((x**2 - 1) * x - 1, f, x) == 0
assert sp.Poly(f - (x - 10) ** 2 * (x - 3), x, modulus=23).is_zero
assert [sum(int(f.subs(x, a)) % p == 0 for a in range(p)) for p in (2, 3, 5)] == [0, 0, 1]

basis = [sp.Integer(1), x, x**2]
columns = []
for term in basis:
    product = sp.Poly(sp.rem((x - 2) * term, f, x), x)
    columns.append(sp.Matrix([product.nth(i) for i in range(3)]))
inclusion = sp.Matrix.hstack(*columns)
assert inclusion == sp.Matrix([[-2, 0, 1], [1, -2, 1], [0, 1, -2]])
assert inclusion.det() == -5

first_trace_sum = 0
square_trace_sum = 0
for perm in permutations(range(3)):
    first_trace_sum += sum(perm[i] == i for i in range(3))
    square_trace_sum += sum(perm[perm[i]] == i for i in range(3))
assert first_trace_sum == 6
assert square_trace_sum == 12
square_mean = sp.Rational(square_trace_sum, 6)
assert square_mean * sp.integrate(1 - x**2, (x, 0, 1)) == sp.Rational(4, 3)

print("PASS: discriminant −23 and explicit unit inverse")
print("PASS: exact ramified factorization at 23")
print("PASS: the n=6 ideal inclusion has determinant −5")
print("PASS: S3 first/squared-Frobenius means are 1 and 2")
print("PASS: first-Riesz square-bias coefficient is exactly 4/3")
print("Scope: finite algebra only; no analytic prime estimate is certified.")
