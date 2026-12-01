#!/usr/bin/env python3
"""Exact finite arithmetic for the cubic cyclotomic tower.

Field identifications, Stark theorems and Iwasawa theory are mathematical
inputs from the note and its cited sources. This script certifies only the
listed finite arithmetic; it makes no RH or ERH assertion.
"""

import json
from math import gcd, isqrt
from pathlib import Path


def main():
    p = 101
    assert all(p % d for d in range(2, isqrt(p) + 1))
    # A rational root of a monic cubic with constant -1 must be +/-1.
    assert all(x**3 - x - 1 != 0 for x in (-1, 1))
    discriminant = -4 * (-1)**3 - 27 * (-1)**2
    assert discriminant == -23
    roots = [x for x in range(p) if (x**3 - x - 1) % p == 0]
    assert roots == [20, 89, 93]
    assert all((3*x*x - 1) % p != 0 for x in roots)
    residue = pow(23, p-1, p*p)
    assert residue == 3132 == 1 + 31*p
    assert residue != 1
    levels = []
    for n in range(5):
        degree = p**n
        assert gcd(6, degree) == 1
        levels.append({
            "n": n,
            "degree_real_cyclotomic_base": degree,
            "degree_E": 3*degree,
            "signature_E": [degree, degree],
            "degree_H": 6*degree,
            "signature_H": [0, 3*degree],
            "odd_and_prime_to_three_relative_degree": degree % 2 == 1 and degree % 3 != 0,
        })
    assert levels[3]["degree_E"] == 3090903
    assert levels[3]["degree_H"] == 6181806
    data = {
        "status": "exact integer arithmetic; no global zero statement",
        "cubic_polynomial": "X^3-X-1",
        "cubic_discriminant": discriminant,
        "cyclotomic_prime": p,
        "cubic_roots_mod_101": roots,
        "23_to_100_mod_101_squared": residue,
        "valuation_of_23_to_100_minus_1_at_101": 1,
        "levels": levels,
        "external_result": "Robin Zhang, arXiv:2611.33349v1 (24 November 2026), Theorems A, B, E; not proved by this script.",
        "theory_boundary": "The field degrees use coprime-degree disjointness. The pro-101 generation assertion uses the usual odd-prime cyclotomic logarithm or binomial lifting argument. The cited Stark and Iwasawa theorems are not computationally certified here.",
    }
    path = Path(__file__).resolve().parent.parent / "cubic-cyclotomic-checks.json"
    path.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"path": str(path), "roots_mod_101": roots,
                      "pro_101_generator_residue": residue, "level_3": levels[3]}, indent=2))


if __name__ == "__main__":
    main()
