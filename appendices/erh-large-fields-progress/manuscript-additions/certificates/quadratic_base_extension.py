"""Outward-rounded nonvanishing checks for the real primitive base characters."""

import json
from pathlib import Path

from arithmetic import prime_trial
from intervals import I, S, atan_inv, ceildiv, cosine
from real_axis import exp_negative_any, log_one_plus_small, sqrt_interval

PRIMES = {
    -3: (3,), -19: (19,), -39: (3, 13), -67: (67,),
    -87: (3, 29), -95: (5, 19), -335: (5, 67), -3863: (3863,),
    -5879: (5879,), 5: (5,), 13: (13,), 29: (29,),
}

def character(n, primes):
    result = 1
    for p in primes:
        symbol = pow(n, (p-1)//2, p)
        if symbol == 0:
            return 0
        assert symbol in (1, p-1)
        result *= 1 if symbol == 1 else -1
    return result

def theta(q, coefficients):
    total = I.ratio(0)
    power, square = q, q*q
    step = q*square
    for coefficient in coefficients:
        if coefficient:
            total = total+I.ratio(coefficient)*power
        power = power*step
        step = step*square
    return total

def certify(D, primes):
    from math import prod
    d = abs(D)
    assert D % 4 == 1 and d == prod(primes)
    assert len(set(primes)) == len(primes) and all(prime_trial(p) for p in primes)
    odd = D < 0
    N, m, cutoff = (200, 400, 32768) if d > 1000 else (64, 400, 4096)
    e_bins = v_bins = 4
    if D == -67:
        m, cutoff, e_bins, v_bins = 4000, 256, 16, 64
    pi = I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    a = pi.div_int(d)
    a_inv = a.reciprocal()
    coefficients = [(n if odd else 1)*character(n, primes) for n in range(1, N+1)]
    q = exp_negative_any(a)
    power, square = q, q*q
    step = q*square
    variation = I.ratio(0)
    for n in range(1, N+1):
        variation = variation + power*(I.ratio(2*n)+I.ratio(5)*a_inv.div_int(n))
        power, step = power*step, step*square
    quad_error = ceildiv(variation.hi, 2*m)
    fourier = exp_negative_any(a*I.ratio(N*N))*a_inv*a_inv.div_int(N*N)

    left = I.ratio(1)
    ratio, midratio = I.ratio(m+1,m), I.ratio(2*m+1,2*m)
    step_log = log_one_plus_small(I.ratio(1,m))
    mid_log = log_one_plus_small(I.ratio(1,2*m))
    totals = [0]*(e_bins*v_bins)
    cells = 0
    while left.lo < cutoff*S:
        t = left*midratio
        u = I.ratio(cells)*step_log + mid_log
        root = sqrt_interval(t)
        base = I.ratio(2)*sqrt_interval(root).reciprocal()
        if not odd:
            base = base*root.reciprocal()
        one = I.ratio(1)
        e = exp_negative_any(u.div_int(4*e_bins))
        en, inv = one, e.reciprocal()
        invn = one
        amplitudes = []
        for j in range(e_bins+1):
            amplitudes.append(base*(en+invn).div_int(2))
            en, invn = en*e, invn*inv
        c = cosine(u*I.ratio(3,10*v_bins))
        phases = [one, c]
        twice = I.ratio(2)*c
        for k in range(2,v_bins+1):
            phases.append(twice*phases[-1]-phases[-2])
        sample = theta(exp_negative_any(a*t), coefficients)*left.div_int(m)
        weighted = [min((sample*phase).lo for phase in phases[k:k+2])
                    for k in range(v_bins)]
        for j in range(e_bins):
            amin, amax = amplitudes[j].lo, amplitudes[j+1].hi
            offset = j*v_bins
            for k, low in enumerate(weighted):
                totals[offset+k] += low*(amin if low >= 0 else amax)//S
        left = left*ratio
        cells += 1
    assert (I.ratio(cells)*step_log*I.ratio(3,10)).hi < pi.lo
    qend = exp_negative_any(a*left)
    tail = I.ratio(2)*a_inv*qend*(I.ratio(1)-qend).reciprocal()
    lower = min(totals)-quad_error-fourier.hi-tail.hi
    assert lower > 0, (D, I.decimal(lower))
    return dict(D=D, conductor=d, parity=int(odd), terms=N, cells=cells,
                mesh_denominator=m, eta_bins=e_bins, height_bins=v_bins, positive_real_part=I(lower).json(),
                quadrature_error=I(0,quad_error).json(), tail=tail.json(),
                Fourier_error=fourier.json())

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("do not run this verifier with -O")
    results = []
    for D, primes in PRIMES.items():
        result = certify(D, primes)
        results.append(result)
        print(D, result["positive_real_part"]["decimal_interval"][0], flush=True)
    Path(__file__).with_suffix(".json").write_text(json.dumps(results, indent=2)+"\n")
