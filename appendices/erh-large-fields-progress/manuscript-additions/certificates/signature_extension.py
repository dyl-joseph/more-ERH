"""Outward-rounded class-character certificates at height 3/5."""
import argparse
import json
import time
from pathlib import Path

from arithmetic import powers_of_two_prime, reduced_forms
from math import isqrt
from intervals import (
    I, S, ceildiv, atan_inv, cosine, form_coefficients)
from real_axis import (
    sqrt_interval, exp_negative_any, log_one_plus_small,
    divisor_counts, tail_sums)


def main(d):
    if not __debug__:
        raise RuntimeError("do not run this verifier with -O")
    started = time.monotonic()
    assert d % 8 == 7 and all(d % (k*k) for k in range(2, isqrt(d)+1))
    D = -d
    reduced = reduced_forms(D)
    h = len(reduced)
    forms, _ = powers_of_two_prime(D, h)
    assert forms[-1] == forms[0] and set(forms[:-1]) == set(reduced)
    forms = forms[:-1]
    N, m = (256, 4000) if d >= 1000 else (100, 2000)
    cutoff = 100 if d >= 1000 else 24
    B = 10**30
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

    # On 1<=t<=T, log(T)<5, 0<=A<=B<=10,
    # t*|A'|<=113 and t*|B'|<=12, with A,B defined below.
    quotient_variation = I.ratio(10)*moment0+I.ratio(123)*ainv*moment1
    quotient_quadrature = I(0, ceildiv(quotient_variation.hi, 2*m))
    quotient_fourier = (I.ratio(2)*ainv*ainv*geometric).div_int(N+1)

    # For w(t)=2*t^(-1/2)*cos(3*log(t)/5), the absolute
    # derivatives of orders 0, 1, 2 are bounded by 2, 8/5, 13/5
    # times t^(-1/2), t^(-3/2), t^(-5/2), respectively.
    qden = (I.ratio(1)-q0).reciprocal()
    moment_plus = q0*(I.ratio(1)+q0)*qden*qden*qden
    endpoint_variation = (I.ratio(2)*a*moment_plus+I.ratio(8)*moment0
                          +I.ratio(10)*ainv*moment1)
    endpoint_quadrature = I(0, ceildiv(endpoint_variation.hi, 8*m*m))
    endpoint_fourier = I.ratio(2)*ainv*geometric
    axis_variation = I.ratio(2)*moment0+I.ratio(2)*ainv*moment1
    axis_quadrature = I(0, ceildiv(axis_variation.hi, 2*m))

    horner_error_units = 3*(N+1)+2*N*(N+1)*(2*N+1)//6+1
    horner_error_scaled = ceildiv(horner_error_units*S, B)
    logratio = log_one_plus_small(I.ratio(1, m))
    logmidratio = log_one_plus_small(I.ratio(1, 2*m))
    ratio = I.ratio(m+1, m)
    midratio = I.ratio(2*m+1, 2*m)
    quotient_sums = [I.ratio(0) for _ in coefficients]
    endpoint_sums = [I.ratio(0) for _ in coefficients]
    left, cells = I.ratio(1), 0

    axis_sums = [I.ratio(0) for _ in coefficients]
    while left.lo < cutoff*S:
        midpoint = left*midratio
        width = left.div_int(m)
        q = exp_negative_any(a*midpoint)
        qint = q.lo*B//S
        assert 0 <= qint < B and q.hi*B <= (qint+2)*S
        u = I.ratio(cells)*logratio+logmidratio
        base = I.ratio(2)*sqrt_interval(midpoint).reciprocal()
        x2 = (u*I.ratio(3, 5))**2
        p6 = I.ratio(1)-x2.div_int(6)+(x2**2).div_int(120)-(x2**3).div_int(5040)
        positive_weight = base*u*u*p6
        negative_weight = I.ratio(2)*u*(I.ratio(1)-midpoint.reciprocal())
        assert positive_weight.lo >= 0
        endpoint_weight = base*cosine(u*I.ratio(3, 5))
        axis_upper = I.ratio(1)+midpoint.reciprocal()
        for j, row in enumerate(coefficients):
            value = 0
            for c in reversed(row):
                value = value*qint//B+c
            f = I(value*S//B-horner_error_scaled,
                  ceildiv(value*S, B)+horner_error_scaled)
            fw = f*width
            axis_sums[j] = axis_sums[j]+I(min((base*fw).lo, (axis_upper*fw).lo))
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
    assert logend.hi < 5*S and (logend*I.ratio(3, 5)).hi < 28*S//10
    qend = exp_negative_any(a*left)
    assert qend.hi < S//4  # all class kernels positive in the remaining real-axis tail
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
    for j, (qsum, esum, asum) in enumerate(zip(quotient_sums, endpoint_sums, axis_sums), 1):
        axis_lower = asum.lo-axis_quadrature.hi-endpoint_fourier.hi
        assert axis_lower > 0, (j, I.decimal(axis_lower))
        qlower = qsum.lo-quotient_error.hi
        assert qlower > 0, (j, I.decimal(qlower))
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
            'axis_lower_bound': I(axis_lower).json(),
            'quotient_lower_bound': I(qlower).json(),
            'critical_endpoint_interval': endpoint.json(),
            'positive_critical_zeros_through_three_fifths': 1 if endpoint.hi < 0 else 0})
    if d == 5879:
        assert set([11, 23, 24, 31, 33, 40, 43, 48]) <= set(negative_characters)
    out = {
        'claim': 'For every non-self-inverse character, each zero of Lambda_j in the closed rectangle lies on the critical line. Each listed factor has one simple positive-height zero and the other factors have none.',
        'status': 'Exact integer interval certificate, conditional only on the stated classical theta/Mellin identities and separately certified positive central values; not global RH and not a complete Lean formalization.',
        'D': D, 'class_number': h, 'reduced_forms': reduced, 'generator_form': list(forms[1]),
        'normalization': 'Lambda_j(s)=(sqrt(abs(D))/(2*pi))^s*Gamma(s)*L_k(s,psi_j)',
        'source': 'Duke--Friedlander--Iwaniec, Class group L-functions, Duke Math. J. 79 (1995), equations 1.5--1.8; https://www.math.ucla.edu/~wdduke/preprints/classgroup.pdf',
        'quotient': 'Im Lambda_j(1/2+delta+i*tau)/(delta*tau), extended continuously where delta*tau=0',
        'parameter_rectangle': '|delta|<=1/2 and |tau|<=3/5',
        'finite_integrand_lower_envelope': 'min(2*t^(-1/2)*(log(t))^2*P6(3*log(t)/5)*F_j(t), 2*log(t)*(1-1/t)*F_j(t))',
        'mesh_ratio': f'{m+1}/{m}', 'cells': cells, 'endpoint': left.json(),
        'log_endpoint': logend.json(), 'fourier_truncation_N': N,
        'Horner_scale': str(B), 'interval_scale': str(S),
        'quotient_weighted_variation_bound': quotient_variation.json(),
        'quotient_quadrature_error': quotient_quadrature.json(),
        'quotient_Fourier_error': quotient_fourier.json(),
        'quotient_tail_error': quotient_tail.json(),
        'endpoint_weighted_second_derivative_bound': endpoint_variation.json(),
        'axis_weighted_variation_bound': axis_variation.json(),
        'axis_quadrature_error': axis_quadrature.json(),
        'endpoint_quadrature_error': endpoint_quadrature.json(),
        'endpoint_Fourier_error': endpoint_fourier.json(),
        'endpoint_tail_error': endpoint_tail.json(),
        'minimum_quotient': {'character_exponent': minimum['character'],
            'lower_bound': I(minimum['lower']).json(), 'midpoint_sum': minimum['sum']},
        'minimum_endpoint_separation': {'character_exponent': endpoint_separation['character'],
            'lower_bound': I(endpoint_separation['bound']).json()},
        'characters_with_one_positive_critical_zero': negative_characters,
        'all_factor_certificates': bounds,
        'central_value_certificate_dependency': 'Included real-axis envelope in this checker.',
        'theory_boundary': 'Class group/form identification and the Hecke theta/Mellin formula are classical mathematical inputs. The quotient argument and analytic error inequalities must be checked mathematically. All finite inequalities and rounding enclosures are exact integer checks.',
        'elapsed_seconds': round(time.monotonic()-started, 3),
    }
    path = Path(__file__).with_name(f'signature_extension_{d}.json')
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
    parser = argparse.ArgumentParser()
    parser.add_argument("discriminant_abs", type=int, choices=(39,87,95,335,3863,5879))
    main(parser.parse_args().discriminant_abs)
