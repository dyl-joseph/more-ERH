#!/usr/bin/env python3
"""Exact finite checks for Q(2^(1/p)) and its affine normal closure.

The field-theoretic conclusions use the proved arguments in the note.
These checks do not assert RH, compute zeros, or certify class field theory.
Only Python integer arithmetic is used; no numerical approximation is needed.
"""

import json
from math import comb, isqrt
from pathlib import Path


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def primes_up_to(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p:n+1:p] = b"\x00" * ((n-p*p)//p + 1)
    return [p for p in range(2, n+1) if flags[p]]


def multiplicative_order(a, p):
    assert a % p
    x = 1
    for d in range(1, p):
        x = x * a % p
        if x == 1:
            return d
    raise AssertionError("Fermat order not found")


def eisenstein_checks(p):
    assert is_prime(p) and p % 2 == 1
    # X^p - 2 is Eisenstein at 2. The shifted polynomial is
    # (X+2)^p - 2; its nonleading coefficients are all divisible by p.
    residue = pow(2, p-1, p*p)
    assert residue != 1
    assert all(comb(p, k) % p == 0 for k in range(1, p))
    constant = pow(2, p) - 2
    assert constant % p == 0 and constant % (p*p) != 0
    return {
        "p": p,
        "prime_trial_division": True,
        "two_power_p_minus_one_mod_p_squared": residue,
        "original_eisenstein_prime": 2,
        "shifted_eisenstein_prime": p,
        "shifted_constant_valuation": 1,
        "degree_F": p,
        "signature_F": [1, (p-1)//2],
        "degree_normal_closure": p*(p-1),
        "signature_normal_closure": [0, p*(p-1)//2],
        "discriminant_F": f"{'-' if (p-1)//2 % 2 else ''}2^{p-1} * {p}^{p}",
        "new_Artin_factor_degree": p-1,
        "normal_closure_factor_multiplicity": p-1,
    }


def frobenius_type(ell, p):
    assert ell not in (2, p)
    a = ell % p
    if a != 1:
        d = multiplicative_order(a, p)
        return {"kind": "nontrivial_linear_part", "order": d,
                "cycle_lengths": [1] + [d]*((p-1)//d),
                "roots": 1, "representative": [a, 0]}
    if pow(2, (ell-1)//p, ell) == 1:
        return {"kind": "identity", "order": 1,
                "cycle_lengths": [1]*p,
                "roots": p, "representative": [1, 0]}
    return {"kind": "nonzero_translation", "order": p,
            "cycle_lengths": [p], "roots": 0,
            "representative": [1, 1]}


def permutation_cycles(a, b, p):
    remaining = set(range(p))
    lengths = []
    while remaining:
        start = min(remaining)
        x, length = start, 0
        while x in remaining:
            remaining.remove(x)
            length += 1
            x = (a*x + b) % p
        assert x == start
        lengths.append(length)
    return sorted(lengths)


def main():
    examples = [eisenstein_checks(p) for p in (101, 1009)]
    p = 101
    all_primes = primes_up_to(1_000_000)
    representatives = {}
    for ell in all_primes:
        if ell in (2, p):
            continue
        data = frobenius_type(ell, p)
        key = (data["kind"], data["order"])
        if key not in representatives:
            a, b = data["representative"]
            # Independent finite evaluations of the actual polynomial roots
            # and the actual affine permutation on F_p.
            roots = sum(pow(x, p, ell) == 2 for x in range(ell))
            assert roots == data["roots"]
            cycles = permutation_cycles(a, b, p)
            assert cycles == sorted(data["cycle_lengths"])
            for m in (1, 2, 4, 5, 10, 20, 25, 50, 100, 101, 202):
                actual = sum(d for d in cycles if m % d == 0) - 1
                if data["kind"] == "identity":
                    expected = p-1
                elif data["kind"] == "nonzero_translation":
                    expected = p-1 if m % p == 0 else -1
                else:
                    expected = p-1 if m % data["order"] == 0 else 0
                assert actual == expected
            representatives[key] = {"prime": ell, **data,
                                    "independent_root_count": roots,
                                    "independent_cycle_lengths": cycles}
    orders = {d for (kind,d) in representatives if kind == "nontrivial_linear_part"}
    assert orders == {2,4,5,10,20,25,50,100}
    assert ("identity",1) in representatives
    assert ("nonzero_translation",101) in representatives
    out = {
        "status": "exact integer consistency checks; no RH or ERH conclusion",
        "field_examples": examples,
        "frobenius_representatives_for_degree_101": list(representatives.values()),
        "prime_search_limit": 1_000_000,
        "prime_power_trace_exponents_checked": [1,2,4,5,10,20,25,50,100,101,202],
        "ramified_augmentation_factors": {"2": "1", "101": "1"},
        "theory_boundary": "Eisenstein, the local integral basis theorem, Kummer theory, Artin formalism, and Hecke holomorphy are proved/cited in the note, not certified by this Python script.",
    }
    path = Path(__file__).resolve().parent.parent / "large-kummer-checks.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"path":str(path), "examples":examples,
                      "representative_primes": {str(k):v["prime"] for k,v in representatives.items()}},indent=2))


if __name__ == "__main__":
    main()
