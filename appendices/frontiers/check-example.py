from math import factorial
from sympy import Poly, discriminant, factor_list, symbols

x = symbols("x")
f = x**8 + x + 2
for p, pattern in [(17, [8]), (23, [1, 7]), (641, [1]*6 + [2])]:
    factors = factor_list(Poly(f, x, modulus=p))[1]
    assert all(multiplicity == 1 for _, multiplicity in factors)
    assert sorted(poly.degree() for poly, _ in factors) == pattern
assert discriminant(f, x) == 2146660105
assert factorial(8) // 4 == 10080
assert 2 * (2**3 * factorial(4)) * 3 // 4 == 288
print("Galois cycle-pattern and signature fixture verified")
