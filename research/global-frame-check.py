"""Exact algebraic checks for global-frame-determinants.md; not an RH test."""

import json

import sympy as sp


a, b, z = sp.symbols("a b z")
c = -a - b
relations = sp.groebner(
    [a**3 - a - 1, b**2 + a*b + a**2 - 1], b, a, domain=sp.QQ
)


def reduce(value):
    return relations.reduce(sp.expand(value))[1]


def check_zero(value):
    remainder = reduce(value)
    if remainder != 0:
        raise AssertionError(f"Nonzero remainder: {remainder}")


def check_matrix(left, right):
    if left.shape != right.shape:
        raise AssertionError("Matrix shape mismatch")
    for entry in left - right:
        check_zero(entry)


def conjugate(value):
    # The chosen complex conjugation fixes a and swaps b with c=-a-b.
    return reduce(value.subs(b, c, simultaneous=True))


roots = [a, b, c]
normal = [1-root**2 for root in roots]
for root, n in zip(roots, normal):
    check_zero(root**3 - root - 1)
    check_zero(root*n + 1)
    check_zero(n**3 - n**2 + 1)
check_zero(sum(normal) - 1)
check_zero(sum(normal[i]*normal[j] for i in range(3) for j in range(i+1, 3)))
check_zero(sp.prod(normal) + 1)

delta = (a-b)*(a-c)*(b-c)
check_zero(delta**2 + 23)

U = sp.Matrix([
    [normal[0], normal[1], normal[2]],
    [normal[2], normal[0], normal[1]],
    [normal[1], normal[2], normal[0]],
])
identity = sp.eye(3)
check_matrix(U.T*U, identity)
check_zero(U.det() - 1)
Ustar = U.applyfunc(conjugate).T
check_matrix(Ustar, U)
H = (Ustar*U).applyfunc(reduce)
check_zero(H.det() - 1)

spectral_c = 3*a**2 - 2
expected_U = sp.expand((z-1)*(z**2 + spectral_c*z + 1))
expected_H = sp.expand((z-1)*(z**2 - (spectral_c**2-2)*z + 1))
for polynomial in [U.charpoly(z).as_expr()-expected_U,
                   H.charpoly(z).as_expr()-expected_H]:
    for coefficient in sp.Poly(polynomial, z).all_coeffs():
        check_zero(coefficient)

quadratic_gram = sp.Matrix([[2, 1], [1, -11]])
absolute_gram = sp.kronecker_product(sp.eye(3), quadratic_gram)
if absolute_gram.det() != -(23**3):
    raise AssertionError("Absolute discriminant normalization failed")

R = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
frobenius_traces = []
for j in range(3):
    # Each relative trace is the sum over the three cyclic root permutations.
    B = sp.Matrix(3, 3, lambda i, k: reduce(sum(
        normal[(i+t) % 3]*normal[(k+j+t) % 3] for t in range(3)
    )))
    check_matrix(B, R**j)
    if B.det() != 1:
        raise AssertionError("Frobenius determinant is not one")
    frobenius_traces.append(int(sp.trace(B)))
if frobenius_traces != [3, 0, 0]:
    raise AssertionError("Frobenius traces lost the cubic information")

print(json.dumps({
    "status": "passed exact symbolic checks",
    "relative_trace_gram": "I_3",
    "embedding_determinant": 1,
    "hermitian_gram_determinant": 1,
    "embedding_characteristic_polynomial": "(z-1)(z^2+(3a^2-2)z+1)",
    "gram_characteristic_polynomial": "(z-1)(z^2-((3a^2-2)^2-2)z+1)",
    "absolute_discriminant": -(23**3),
    "relative_frobenius_traces": frobenius_traces,
    "relative_frobenius_determinants": [1, 1, 1],
    "scope": "Algebraic identities only; no prime cancellation or RH conclusion",
}, indent=2))
