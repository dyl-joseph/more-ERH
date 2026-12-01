#!/usr/bin/env python3
"""Exact finite certificates for the discriminant -5879 class field target.

The finite computations use Python integers only. The passage from reduced
forms to the class group and then to a Hilbert class field is mathematical
class-field theory, not certified by this script or by Lean.
"""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import json


def prime_trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def reduced_forms(D):
    assert D < 0 and D % 4 in (0, 1)
    ans = []
    for a in range(1, isqrt((-D) // 3) + 1):
        for b in range(-a, a + 1):
            if (b*b-D) % (4*a):
                continue
            c = (b*b-D) // (4*a)
            if a > c or gcd(gcd(a, b), c) != 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            ans.append((a, b, c))
    return ans


def reduce_form(a, b, c):
    D = b*b-4*a*c
    assert D < 0 and a > 0
    while True:
        q = (a-b) // (2*a)
        b, c = b+2*a*q, c+b*q+a*q*q
        if a > c:
            a, b, c = c, -b, a
            continue
        if (abs(b) == a or a == c) and b < 0:
            b = -b
        assert b*b-4*a*c == D
        assert -a <= b <= a <= c
        return (a, b, c)


def powers_of_two_prime(D, h):
    """Reduce forms of norm 2^i with coherent square-root Hensel lifts."""
    assert D % 8 == 1
    a, b = 2, 1
    forms = [(1, 1, (1-D)//4)]
    lifts = []
    for i in range(1, h+1):
        assert (b*b-D) % (4*a) == 0
        c = (b*b-D)//(4*a)
        f = reduce_form(a, b, c)
        forms.append(f)
        lifts.append({"exponent": i, "norm": a, "lift_b": b, "reduced": f})
        if (b*b-D) % (8*a):
            b += 2*a
        a *= 2
    return forms, lifts


def main():
    examples = []
    for d in [23, 47, 71, 167, 647, 719, 3023, 3863, 5879]:
        fs = reduced_forms(-d)
        examples.append({"D": -d, "abs_D_prime": prime_trial(d),
                         "class_number": len(fs), "h_prime": prime_trial(len(fs)),
                         "signature": [1, (len(fs)-1)//2]})
    D = -5879
    fs = reduced_forms(D)
    h = len(fs)
    assert h == 101 and prime_trial(-D) and prime_trial(h)
    powers, lifts = powers_of_two_prime(D, h)
    assert len(set(powers[:h])) == h
    assert set(powers[:h]) == set(fs)
    assert powers[h] == powers[0]
    assert all(powers[h-i] == (f[0], -f[1], f[2])
               for i, f in enumerate(powers[:h]) if i)
    data = {
        "status": "exact integer arithmetic; no RH/ERH assertion",
        "D": D,
        "D_is_negative_fundamental_discriminant": True,
        "proof_of_fundamental_status": "5879 prime by trial division and -5879 = 1 mod 4",
        "prime_trial_max_divisor": isqrt(-D),
        "max_reduced_a": isqrt((-D)//3),
        "reduced_form_count": h,
        "counts_by_a": dict(sorted(Counter(a for a,b,c in fs).items())),
        "reduced_forms": fs,
        "generator_form": [2,1,735],
        "generator_power_lifts": lifts,
        "all_generator_powers_cover_forms": True,
        "examples": examples,
        "field_properties_using_class_field_theory": {
            "degree_E": h, "signature_E": [1,(h-1)//2],
            "discriminant_E_expression": "5879^50",
            "degree_H": 2*h, "signature_H": [0,h],
            "discriminant_H_expression": "-5879^101",
            "Galois_group_H_over_Q": "C101 semidirect C2, inversion action",
            "new_entire_degree_two_factors": (h-1)//2,
        },
    }
    path = Path(__file__).with_name("arithmetic.json")
    path.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({"certificate": str(path), "h": h,
                      "max_a": data["max_reduced_a"],
                      "generator_cycle": len(set(powers[:h])),
                      "examples": examples}, indent=2))


if __name__ == "__main__":
    main()
