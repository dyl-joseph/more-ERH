#!/usr/bin/env python3
"""Exact positive-real-part certificate for chi_-5879 up to height 1/2.

The odd quadratic theta kernel is positive by 200 weighted Legendre
prefix sums and a Gaussian tail bound. A signed cosine envelope then
controls Re Lambda_chi uniformly on 0<=Re(s)<=1, |Im(s)|<=1/2.
All mathematical computations use outward integer intervals.
"""
import json
import time
from pathlib import Path

from arithmetic import prime_trial
from intervals import I, S, ceildiv, atan_inv, cosine
from real_axis import (
    sqrt_interval, exp_negative_any, log_one_plus_small)


def gaussian_series(q, coefficients):
    """Return sum c_n*q^(n^2), using exact outward recurrences."""
    result = I.ratio(0)
    power = q
    square = q*q
    step = q*square
    for c in coefficients:
        result = result+I.ratio(c)*power
        power = power*step
        step = step*square
    return result


def main():
    started = time.monotonic()
    p, N, m = 5879, 200, 100
    assert prime_trial(p) and p % 4 == 3
    coefficients = []
    prefix_values = []
    partial = 0
    for n in range(1, N+1):
        symbol = pow(n, (p-1)//2, p)
        assert symbol in [1, p-1]
        chi = 1 if symbol == 1 else -1
        coefficients.append(n*chi)
        partial += n*chi
        assert partial >= 1
        prefix_values.append(partial)
    pi = I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    a = pi.div_int(p)
    ainv = a.reciprocal()
    # theta(t)>=exp(-a*t)*(1-delta)>0, t>=1, by Abel summation.
    assert (I.ratio(2*N*N)*a).lo > S
    delta = exp_negative_any(I.ratio(N*N-1)*a)*ainv.div_int(2)
    assert delta.hi < S//10**6

    # For both envelope weights, |w|<=2 and t*|w'|<=1.
    # Integrated variation for the truncated theta series is
    # sum exp(-a*n^2)*(2*n+3/(a*n)), 1<=n<=N.
    q0 = exp_negative_any(a)
    variation = I.ratio(0)
    power = q0
    square = q0*q0
    step = q0*square
    for n in range(1, N+1):
        variation = variation+power*(I.ratio(2*n)+I.ratio(3)*ainv.div_int(n))
        power = power*step
        step = step*square
    quadrature_error = I(0, ceildiv(variation.hi, 2*m))
    # (2/a)*sum_{n>N} exp(-a*n^2)/n
    # <= exp(-a*N^2)/(a^2*N^2), by a decreasing integral comparison.
    fourier_error = exp_negative_any(I.ratio(N*N)*a)*ainv*ainv.div_int(N*N)

    ratio = I.ratio(m+1, m)
    midratio = I.ratio(2*m+1, 2*m)
    logratio = log_one_plus_small(I.ratio(1, m))
    logmidratio = log_one_plus_small(I.ratio(1, 2*m))
    left, cells = I.ratio(1), 0
    total = I.ratio(0)
    while left.lo < 2**16*S:
        midpoint = left*midratio
        width = left.div_int(m)
        u = I.ratio(cells)*logratio+logmidratio
        c = cosine(u.div_int(4))
        root = sqrt_interval(midpoint)
        quarter_root = sqrt_interval(root)
        weight0 = I.ratio(2)*quarter_root.reciprocal()*c
        weight1 = (I.ratio(1)+root.reciprocal())*c
        weight = I(min(weight0.lo, weight1.lo), min(weight0.hi, weight1.hi))
        q = exp_negative_any(a*midpoint)
        thetaN = gaussian_series(q, coefficients)
        total = total+weight*thetaN*width
        left = left*ratio
        cells += 1
    logend = I.ratio(cells)*logratio
    # On [1,T], cos(v*log(t)/2) >= cos(log(t)/4), since
    # |v|<=1/2 and log(T)/4<pi. The extremal cosh factors give
    # min(weight0,weight1), handling either cosine sign.
    assert logend.hi < 4*pi.lo
    qend = exp_negative_any(a*left)
    tail = I.ratio(2)*ainv*qend*(I.ratio(1)-qend).reciprocal()
    lower = total.lo-quadrature_error.hi-fourier_error.hi-tail.hi
    assert lower > 2400*S
    out = {
        'claim': 'For all s with 0<=Re(s)<=1 and |Im(s)|<=1/2, Re Lambda_chi_-5879(s)>2400.',
        'status': 'Exact integer-interval certificate with the stated classical theta/Mellin identities and proved error bounds; not global RH and not a complete Lean formalization.',
        'D': -p, 'N': N, 'mesh_ratio': '101/100', 'cells': cells,
        'endpoint': left.json(), 'log_endpoint': logend.json(),
        'interval_scale': str(S),
        'completion': 'Lambda_chi(s)=(5879/pi)^((s+1)/2)*Gamma((s+1)/2)*L(s,chi)',
        'theta': 'Theta(t)=sum_{n>=1} n*(n/5879)*exp(-pi*n^2*t/5879)',
        'Mellin_identity': 'Lambda_chi(s)=integral_1^infinity Theta(t)*(t^((s-1)/2)+t^(-s/2))dt',
        'lower_envelope': 'Theta(t)*min(2*t^(-1/4)*cos(log(t)/4),(1+t^(-1/2))*cos(log(t)/4))',
        'weighted_Legendre_prefix_values': prefix_values,
        'theta_positivity_tail_ratio_upper': delta.json(),
        'weighted_variation_upper': variation.json(),
        'quadrature_error_upper': quadrature_error.json(),
        'integrated_Fourier_error_upper': fourier_error.json(),
        'absolute_Mellin_tail_upper': tail.json(),
        'midpoint_sum': total.json(),
        'uniform_real_part_lower': I(lower).json(),
        'source': 'J. Shurman, Continuations and functional equations, sections 7--12; https://people.reed.edu/~jerry/311/feqn.pdf. See also NIST DLMF 25.15.',
        'theory_boundary': 'Quadratic reciprocity, the odd Dirichlet theta transformation with root number +1, and the Mellin identification are mathematical inputs; the exact finite inequalities and rounding enclosures are computed here.',
        'elapsed_seconds': round(time.monotonic()-started, 3),
    }
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'path': str(path), 'cells': cells,
        'uniform_lower': I.decimal(lower),
        'quadrature_error': I.decimal(quadrature_error.hi),
        'Fourier_error': I.decimal(fourier_error.hi),
        'tail_error': I.decimal(tail.hi),
        'elapsed_seconds': out['elapsed_seconds']}, indent=2), flush=True)


if __name__ == '__main__':
    main()
