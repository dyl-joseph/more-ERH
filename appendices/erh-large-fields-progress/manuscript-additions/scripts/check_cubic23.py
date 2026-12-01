#!/usr/bin/env python3
"""Reproducible exact and numerical checks for the discriminant -23 candidate.

Requires sympy and mpmath. This checks finite identities and numerical constants;
it is not a zero-counting certificate and does not prove ERH.
"""
import json
import mpmath as mp
import sympy as sp

LIMIT = 1000
mp.mp.dps = 50
x = sp.Symbol('x')
p = sp.Poly(x**3 - x - 1, x)
assert p.is_irreducible
assert p.discriminant() == -23
assert len(sp.polys.polytools.intervals(p, eps=sp.Rational(1, 10**12))) == 1

# Every coefficient up to q^LIMIT is exact: higher factors cannot contribute.
coefficients = [1] + [0] * (LIMIT - 1)
for step in (1, 23):
    for k in range(step, LIMIT, step):
        for n in range(LIMIT - 1, k - 1, -1):
            coefficients[n] -= coefficients[n - k]
a = [0] + coefficients
primes = list(sp.primerange(2, LIMIT + 1))
for prime in primes:
    root_count = sum((pow(t, 3, prime) - t - 1) % prime == 0
                     for t in range(prime))
    assert a[prime] == root_count - 1, (prime, a[prime], root_count)

forms = []
for aa in range(1, 3):
    for bb in range(-aa, aa + 1):
        if (bb * bb + 23) % (4 * aa):
            continue
        cc = (bb * bb + 23) // (4 * aa)
        if aa > cc or ((abs(bb) == aa or aa == cc) and bb < 0):
            continue
        forms.append([aa, bb, cc])
assert forms == [[1, 1, 6], [2, -1, 3], [2, 1, 3]]

trace_gram = sp.Matrix([[3, 0, 2], [0, 2, 3], [2, 3, 2]])
v = sp.Matrix([-1, -1, 1])
assert trace_gram.det() == -23
assert (v.T * trace_gram * v)[0] == -3

def form_on_imaginary_axis(y):
    q = mp.exp(-2 * mp.pi * y)
    return q * mp.qp(q) * mp.qp(q**23)

def centered_kernel(u):
    return mp.exp(u / 2) * form_on_imaginary_axis(mp.exp(u) / mp.sqrt(23))

fricke_errors = []
for y in map(mp.mpf, ['0.03', '0.1', '0.5', '2']):
    left = form_on_imaginary_axis(1 / (23 * y))
    right = mp.sqrt(23) * y * form_on_imaginary_axis(y)
    fricke_errors.append(abs(left / right - 1))

alpha = mp.findroot(lambda t: t**3 - t - 1, (mp.mpf('1.3'), mp.mpf('1.4')))
cutoff = mp.mpf(5)
lambda_one = 2 * mp.quad(lambda u: centered_kernel(u) * mp.cosh(u / 2),
                         [0, 1, 2, 3, cutoff])
lambda_one_derivative = 2 * mp.quad(
    lambda u: centered_kernel(u) * u * mp.sinh(u / 2), [0, 1, 2, 3, cutoff])
conductor_scale = mp.sqrt(23) / (2 * mp.pi)
log_derivative_at_one = (lambda_one_derivative / lambda_one
                         - mp.log(conductor_scale) + mp.euler)
expected_lambda_one = mp.log(alpha)
assert abs(lambda_one - expected_lambda_one) < mp.mpf('1e-40')
assert max(fricke_errors) < mp.mpf('1e-40')
tail_bound = (2 / (2 * mp.pi / mp.sqrt(23)) *
              mp.exp(-(2 * mp.pi / mp.sqrt(23)) * mp.exp(cutoff)))

print(json.dumps({
    'status': 'Finite exact checks and numerical consistency only; no ERH certificate.',
    'polynomial': str(p.as_expr()),
    'irreducible_over_Q': True,
    'discriminant': -23,
    'signature': [1, 1],
    'reduced_positive_definite_forms_discriminant_minus_23': forms,
    'eta_coefficients_match_root_count_minus_one': {
        'prime_bound': LIMIT, 'primes_checked': len(primes),
        'includes_ramified_prime_23': True},
    'trace_gram_determinant': -23,
    'trace_gram_value_at_minus1_minus1_1': -3,
    'decimal_working_precision': mp.mp.dps,
    'alpha': mp.nstr(alpha, 45),
    'Lambda_1_from_Mellin_quadrature': mp.nstr(lambda_one, 45),
    'log_alpha': mp.nstr(expected_lambda_one, 45),
    'absolute_discrepancy': mp.nstr(abs(lambda_one - expected_lambda_one), 5),
    'largest_relative_Fricke_discrepancy': mp.nstr(max(fricke_errors), 5),
    'quadrature_upper_limit': str(cutoff),
    'analytic_upper_bound_for_omitted_Lambda_1_tail': mp.nstr(tail_bound, 5),
    'L_log_derivative_at_1_numerical': mp.nstr(log_derivative_at_one, 40),
    'numerical_qualification': 'mpmath quadrature, not interval arithmetic; '
        'the analytic tail bound does not certify quadrature or rounding error.'
}, indent=2))
