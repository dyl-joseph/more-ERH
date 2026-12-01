#!/usr/bin/env python3
"""Exact finite-height RH certificate for the 50 class L-functions at -5879.

For |delta|, |tau| <= 1/2 the continuous quotient
  Im Lambda_j(1/2+delta+i*tau)/(delta*tau)
is certified positive. This excludes off-line zeros and forces strict
decrease of Lambda_j(1/2+i*tau) for 0<tau<=1/2. The additional endpoint
sign intervals, together with the separately certified positive central
values, count all critical zeros in this rectangle. No floating point
enters any mathematical assertion; elapsed time is informational.

The analytic identities and error bounds are proved in the accompanying
research note. This is finite-height verification, not global RH, and
is not a Lean formalization of the analytic inputs.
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
    for j in range(1, (h+1)//2):
        row = [I.ratio(0) for _ in range(N+1)]
        for r in range(h):
            k = (j*r) % h
            k = min(k, h-k)
            for n, count in enumerate(counts[r]):
                if count:
                    row[n] = row[n]+I.ratio(count//2)*cos_values[k]
        assert row[1].lo <= S <= row[1].hi
        ir = []
        for value in row:
            low = value.lo*B//S
            assert value.hi*B <= (low+2)*S
            ir.append(low)
        coefficients.append(ir)

    ds = divisor_counts(N)
    moment0 = I.ratio(0)
    moment1 = I.ratio(0)
    power = I.ratio(1)
    for n in range(1, N+1):
        power = power*q0
        moment0 = moment0+I.ratio(ds[n])*power
        moment1 = moment1+I.ratio(ds[n])*power.div_int(n)
    geometric, weighted = tail_sums(q0, N)
    moment0 = moment0+weighted
    moment1 = moment1+geometric

    # On 1<=t<=T, log(T)<5, |A|<=B<=10,
    # t*|A'|<=113 and t*|B'|<=12, with A,B defined below.
    quotient_variation = I.ratio(10)*moment0+I.ratio(123)*ainv*moment1
    quotient_quadrature = I(0, ceildiv(quotient_variation.hi, 2*m))
    quotient_fourier = (I.ratio(2)*ainv*ainv*geometric).div_int(N+1)

    # For w(t)=2*t^(-1/2)*cos(log(t)/2), t*|w'|<=2 and
    # |w|<=1+1/t; integration gives 2*moment0+3/a*moment1.
    endpoint_variation = I.ratio(2)*moment0+I.ratio(3)*ainv*moment1
    endpoint_quadrature = I(0, ceildiv(endpoint_variation.hi, 2*m))
    endpoint_fourier = I.ratio(2)*ainv*geometric

    horner_error_units = 3*(N+1)+2*N*(N+1)*(2*N+1)//6+1
    horner_error_scaled = ceildiv(horner_error_units*S, B)
    logratio = log_one_plus_small(I.ratio(1, m))
    logmidratio = log_one_plus_small(I.ratio(1, 2*m))
    ratio = I.ratio(m+1, m)
    midratio = I.ratio(2*m+1, 2*m)
    quotient_sums = [I.ratio(0) for _ in coefficients]
    endpoint_sums = [I.ratio(0) for _ in coefficients]
    left, cells = I.ratio(1), 0

    while left.lo < 100*S:
        midpoint = left*midratio
        width = left.div_int(m)
        q = exp_negative_any(a*midpoint)
        qint = q.lo*B//S
        assert 0 <= qint < B and q.hi*B <= (qint+2)*S
        u = I.ratio(cells)*logratio+logmidratio
        base = I.ratio(2)*sqrt_interval(midpoint).reciprocal()
        positive_weight = base*u*u*(I.ratio(1)-(u*u).div_int(24))
        negative_weight = I.ratio(2)*u*(I.ratio(1)-midpoint.reciprocal())
        assert positive_weight.lo >= 0
        endpoint_weight = base*cosine(u.div_int(2))
        for j, row in enumerate(coefficients):
            value = 0
            for c in reversed(row):
                value = value*qint//B+c
            f = I(value*S//B-horner_error_scaled,
                  ceildiv(value*S, B)+horner_error_scaled)
            fw = f*width
            if f.lo >= 0:
                lower = positive_weight*fw
            elif f.hi <= 0:
                lower = negative_weight*fw
            else:
                ppart, npart = positive_weight*fw, negative_weight*fw
                lower = I(min(ppart.lo, npart.lo), min(ppart.hi, npart.hi))
            quotient_sums[j] = quotient_sums[j]+lower
            endpoint_sums[j] = endpoint_sums[j]+endpoint_weight*fw
        left = left*ratio
        cells += 1
        if cells % 2000 == 0:
            print(json.dumps({'cells': cells,
                'elapsed_seconds': round(time.monotonic()-started, 1)}), flush=True)

    logend = I.ratio(cells)*logratio
    assert logend.hi < 5*S and (logend*logend).hi < 24*S
    qend = exp_negative_any(a*left)
    tail_geometric = qend*(I.ratio(1)-qend).reciprocal()
    # Uniform through delta*tau=0: the absolute quotient weight is
    # <=2*log(t), by monotonicity of sinh(x)/x and |sin(x)|<=|x|.
    quotient_tail = I.ratio(2)*(logend*ainv+ainv*ainv*left.reciprocal())*tail_geometric
    endpoint_tail = (I.ratio(1)+left.reciprocal())*ainv*tail_geometric
    quotient_error = quotient_quadrature+quotient_fourier+quotient_tail
    endpoint_error = endpoint_quadrature+endpoint_fourier+endpoint_tail
    bounds = []
    negative_characters = []
    minimum = None
    endpoint_separation = None
    for j, (qsum, esum) in enumerate(zip(quotient_sums, endpoint_sums), 1):
        qlower = qsum.lo-quotient_error.hi
        assert qlower > 2*S
        endpoint = I(esum.lo-endpoint_error.hi, esum.hi+endpoint_error.hi)
        assert endpoint.lo > 0 or endpoint.hi < 0
        if endpoint.hi < 0:
            negative_characters.append(j)
        separation = min(abs(endpoint.lo), abs(endpoint.hi))
        if endpoint_separation is None or separation < endpoint_separation['bound']:
            endpoint_separation = {'bound': separation, 'character': j}
        if minimum is None or qlower < minimum['lower']:
            minimum = {'lower': qlower, 'character': j, 'sum': qsum.json()}
        bounds.append({'character_exponent': j,
            'quotient_lower_bound': I(qlower).json(),
            'critical_endpoint_interval': endpoint.json(),
            'positive_critical_zeros_below_half': 1 if endpoint.hi < 0 else 0})
    assert negative_characters == [11, 23, 24, 31, 33, 40, 43, 48]
    out = {
        'claim': 'For each j=1,...,50, every zero of Lambda_j with 0<=Re(s)<=1 and |Im(s)|<=1/2 lies on Re(s)=1/2. Exactly eight positive-height zeros occur across these 50 factors, one in each listed factor; they are simple.',
        'status': 'Exact integer interval certificate, conditional only on the stated classical theta/Mellin identities and separately certified positive central values; not global RH and not a complete Lean formalization.',
        'D': D, 'class_number': h, 'generator_form': [2, 1, 735],
        'normalization': 'Lambda_j(s)=(sqrt(5879)/(2*pi))^s*Gamma(s)*L_k(s,psi_j)',
        'source': 'Duke--Friedlander--Iwaniec, Class group L-functions, Duke Math. J. 79 (1995), equations 1.5--1.8; https://www.math.ucla.edu/~wdduke/preprints/classgroup.pdf',
        'quotient': 'Im Lambda_j(1/2+delta+i*tau)/(delta*tau), extended continuously where delta*tau=0',
        'parameter_rectangle': '|delta|<=1/2 and |tau|<=1/2',
        'finite_integrand_lower_envelope': 'min(2*t^(-1/2)*(log(t))^2*(1-(log(t))^2/24)*F_j(t), 2*log(t)*(1-1/t)*F_j(t))',
        'mesh_ratio': '2001/2000', 'cells': cells, 'endpoint': left.json(),
        'log_endpoint': logend.json(), 'fourier_truncation_N': N,
        'Horner_scale': str(B), 'interval_scale': str(S),
        'quotient_weighted_variation_bound': quotient_variation.json(),
        'quotient_quadrature_error': quotient_quadrature.json(),
        'quotient_Fourier_error': quotient_fourier.json(),
        'quotient_tail_error': quotient_tail.json(),
        'endpoint_weighted_variation_bound': endpoint_variation.json(),
        'endpoint_quadrature_error': endpoint_quadrature.json(),
        'endpoint_Fourier_error': endpoint_fourier.json(),
        'endpoint_tail_error': endpoint_tail.json(),
        'minimum_quotient': {'character_exponent': minimum['character'],
            'lower_bound': I(minimum['lower']).json(), 'midpoint_sum': minimum['sum']},
        'minimum_endpoint_separation': {'character_exponent': endpoint_separation['character'],
            'lower_bound': I(endpoint_separation['bound']).json()},
        'characters_with_one_positive_critical_zero': negative_characters,
        'all_factor_certificates': bounds,
        'central_value_certificate_dependency': 'real_axis.py/json: Lambda_j(1/2)>0.1419 for every j.',
        'theory_boundary': 'Class group/form identification and the Hecke theta/Mellin formula are classical mathematical inputs. The quotient argument and analytic error inequalities must be checked mathematically. All finite inequalities and rounding enclosures are exact integer checks.',
        'elapsed_seconds': round(time.monotonic()-started, 3),
    }
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'path': str(path), 'cells': cells,
        'uniform_quotient_lower': I.decimal(minimum['lower']),
        'minimum_character': minimum['character'],
        'quotient_quadrature_error': I.decimal(quotient_quadrature.hi),
        'quotient_tail_error': I.decimal(quotient_tail.hi),
        'endpoint_quadrature_error': I.decimal(endpoint_quadrature.hi),
        'endpoint_tail_error': I.decimal(endpoint_tail.hi),
        'minimum_endpoint_separation': I.decimal(endpoint_separation['bound']),
        'characters_with_one_positive_critical_zero': negative_characters,
        'elapsed_seconds': out['elapsed_seconds']}, indent=2), flush=True)


if __name__ == '__main__':
    main()
