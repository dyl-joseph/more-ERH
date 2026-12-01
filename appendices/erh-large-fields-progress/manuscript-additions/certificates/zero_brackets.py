#!/usr/bin/env python3
"""Exact disjoint rational brackets for the eight low critical zeros.

The existing finite-RH certificate proves strict decrease and uniqueness
for each factor up to height 1/2. This script proves opposite signs at
two rational heights for each of those eight factors. Smooth midpoint
quadrature uses a second derivative bound; the Fourier and Mellin tails
are bounded separately. All mathematical arithmetic is integer interval
arithmetic, and the root locations are open rational intervals.
"""
import json
import time
from pathlib import Path

from arithmetic import powers_of_two_prime
from intervals import (
    I, S, ceildiv, atan_inv, cosine, form_coefficients)
from real_axis import (
    sqrt_interval, exp_negative_any, log_one_plus_small,
    divisor_counts, tail_sums)


BRACKETS = [
    (40, (1, 4), (13, 50)),
    (24, (31, 100), (159, 500)),
    (23, (159, 500), (323, 1000)),
    (11, (323, 1000), (33, 100)),
    (33, (35, 100), (36, 100)),
    (43, (36, 100), (37, 100)),
    (31, (43, 100), (44, 100)),
    (48, (44, 100), (45, 100)),
]


def main():
    started = time.monotonic()
    D, h, N, m, B = -5879, 101, 256, 2000, 10**30
    forms, _ = powers_of_two_prime(D, h)
    forms = forms[:h]
    pi = I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    a = I.ratio(2)*pi*sqrt_interval(I.ratio(-D)).reciprocal()
    ainv = a.reciprocal()
    q0 = exp_negative_any(a)
    cos_values = [cosine((I.ratio(2*r)*pi).div_int(h))
                  for r in range(h//2+1)]
    counts = [form_coefficients(f, N, D) for f in forms]
    assert all(c % 2 == 0 for row in counts for c in row)
    coefficients = []
    for j, _, _ in BRACKETS:
        row = [I.ratio(0) for _ in range(N+1)]
        for r in range(h):
            k = (j*r) % h
            k = min(k, h-k)
            for n, count in enumerate(counts[r]):
                if count:
                    row[n] = row[n]+I.ratio(count//2)*cos_values[k]
        ir = []
        for value in row:
            low = value.lo*B//S
            assert value.hi*B <= (low+2)*S
            ir.append(low)
        coefficients.append(ir)

    ds = divisor_counts(N)
    moment0, moment1 = I.ratio(0), I.ratio(0)
    power = I.ratio(1)
    for n in range(1, N+1):
        power = power*q0
        moment0 = moment0+I.ratio(ds[n])*power
        moment1 = moment1+I.ratio(ds[n])*power.div_int(n)
    geometric, weighted = tail_sums(q0, N)
    moment0 = moment0+weighted
    moment1 = moment1+geometric
    # sum n*d(n)*q^n <= sum n^2*q^n = q*(1+q)/(1-q)^3.
    qden = (I.ratio(1)-q0).reciprocal()
    moment_plus = q0*(I.ratio(1)+q0)*qden*qden*qden
    # For w=2*t^(-1/2)*cos(tau*log(t)), |tau|<=1/2:
    # |w|<=2*t^(-1/2), |w'|<3/2*t^(-3/2),
    # |w''|<5/2*t^(-5/2). Integration gives the bound below.
    second_variation = (I.ratio(2)*a*moment_plus+I.ratio(7)*moment0
                        +I.ratio(19, 2)*ainv*moment1)
    quadrature_error = I(0, ceildiv(second_variation.hi, 8*m*m))
    fourier_error = I.ratio(2)*ainv*geometric
    horner_units = 3*(N+1)+2*N*(N+1)*(2*N+1)//6+1
    horner_scaled = ceildiv(horner_units*S, B)
    logratio = log_one_plus_small(I.ratio(1, m))
    logmidratio = log_one_plus_small(I.ratio(1, 2*m))
    ratio, midratio = I.ratio(m+1, m), I.ratio(2*m+1, 2*m)
    sums = [[I.ratio(0), I.ratio(0)] for _ in BRACKETS]
    heights = [[I.ratio(*left), I.ratio(*right)]
               for _, left, right in BRACKETS]
    left, cells = I.ratio(1), 0
    while left.lo < 100*S:
        midpoint, width = left*midratio, left.div_int(m)
        q = exp_negative_any(a*midpoint)
        qint = q.lo*B//S
        assert 0 <= qint < B and q.hi*B <= (qint+2)*S
        u = I.ratio(cells)*logratio+logmidratio
        base = I.ratio(2)*sqrt_interval(midpoint).reciprocal()
        for j, row in enumerate(coefficients):
            value = 0
            for c in reversed(row):
                value = value*qint//B+c
            f = I(value*S//B-horner_scaled,
                  ceildiv(value*S, B)+horner_scaled)
            fw = f*width
            for k in range(2):
                sums[j][k] = sums[j][k]+base*cosine(heights[j][k]*u)*fw
        left = left*ratio
        cells += 1
        if cells % 2000 == 0:
            print(json.dumps({'cells': cells,
                'elapsed_seconds': round(time.monotonic()-started, 1)}), flush=True)
    qend = exp_negative_any(a*left)
    tail = (I.ratio(1)+left.reciprocal())*ainv*qend*(I.ratio(1)-qend).reciprocal()
    error = quadrature_error+fourier_error+tail
    certificates = []
    minimum_margin = None
    for (j, low, high), (lsum, rsum) in zip(BRACKETS, sums):
        lvalue = I(lsum.lo-error.hi, lsum.hi+error.hi)
        rvalue = I(rsum.lo-error.hi, rsum.hi+error.hi)
        assert lvalue.lo > 0 and rvalue.hi < 0
        margin = min(lvalue.lo, -rvalue.hi)
        if minimum_margin is None or margin < minimum_margin:
            minimum_margin = margin
        certificates.append({'character_exponent': j,
            'open_height_interval': [f'{low[0]}/{low[1]}', f'{high[0]}/{high[1]}'],
            'left_endpoint_value': lvalue.json(),
            'right_endpoint_value': rvalue.json()})
    for (_, _, high), (_, low, _) in zip(BRACKETS[:-1], BRACKETS[1:]):
        assert high[0]*low[1] <= low[0]*high[1]
    out = {
        'claim': 'The eight positive-height critical zeros below 1/2 lie in the listed pairwise disjoint open rational intervals. They are distinct and simple in zeta_E, and have multiplicity exactly two in zeta_H.',
        'dependencies': [
            'finite_height.py/json: no off-line zeros and strict critical-line decrease for every factor.',
            'quadratic_half.py/json: nonvanishing quadratic base up to height 1/2.',
            'Elementary Euler-summation bound for the Riemann zeta factor up to height 1/2.',
            'Class-field factorization zeta_E=zeta*product L_j; zeta_H=zeta*L_chi*(product L_j)^2.'
        ],
        'status': 'Exact integer interval certificate, with classical arithmetic/theta inputs and analytic error inequalities; finite-height verification, not global RH or a full Lean formalization.',
        'D': D, 'class_number': h, 'fourier_truncation_N': N,
        'mesh_ratio': '2001/2000', 'cells': cells, 'endpoint': left.json(),
        'interval_scale': str(S), 'Horner_scale': str(B),
        'weighted_second_derivative_integral_bound': second_variation.json(),
        'midpoint_quadrature_error_upper': quadrature_error.json(),
        'Fourier_error_upper': fourier_error.json(),
        'Mellin_tail_upper': tail.json(),
        'minimum_endpoint_sign_margin': I(minimum_margin).json(),
        'zero_brackets': certificates,
        'source': 'Duke--Friedlander--Iwaniec, Class group L-functions, Duke Math. J. 79 (1995), equations 1.5--1.8; https://www.math.ucla.edu/~wdduke/preprints/classgroup.pdf',
        'elapsed_seconds': round(time.monotonic()-started, 3),
    }
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'path': str(path), 'cells': cells,
        'quadrature_error': I.decimal(quadrature_error.hi),
        'minimum_endpoint_margin': I.decimal(minimum_margin),
        'brackets': [c['open_height_interval'] for c in certificates],
        'elapsed_seconds': out['elapsed_seconds']}, indent=2), flush=True)


if __name__ == '__main__':
    main()
