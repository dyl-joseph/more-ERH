"""Re-run the exact mixed-signature certificates and check their combined result."""

import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

CERT = Path(__file__).resolve().parents[1] / "certificates"
EXPECTED = {39:(4, []), 87:(6, []), 95:(8, []), 335:(18, []),
            3863:(61, [9,16,24,27]),
            5879:(101, [11,18,23,24,26,31,33,39,40,41,43,48])}

def run(script, *args):
    subprocess.run([sys.executable, str(CERT / script), *map(str, args)], check=True)

def data(path):
    return json.loads((CERT / path).read_text())

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def bounds(entry):
    denominator = int(entry["denominator"])
    return (Fraction(int(entry["lower_numerator"]), denominator),
            Fraction(int(entry["upper_numerator"]), denominator))

def check_results():
    for d, (h, indices) in EXPECTED.items():
        c = data(f"signature_extension_{d}.json")
        factors = c["all_factor_certificates"]
        require(c["D"] == -d and c["class_number"] == h and len(c["reduced_forms"]) == h,
                f"bad form count for {-d}")
        require([row["character_exponent"] for row in factors] == list(range(1,(h+1)//2)),
                f"bad character coverage for {-d}")
        require(all(bounds(x["axis_lower_bound"])[0] > 0 and
                    bounds(x["quotient_lower_bound"])[0] > 0 for x in factors),
                f"non-strict bound for {-d}")
        signs = []
        for row in factors:
            lo, hi = bounds(row["critical_endpoint_interval"])
            require(lo > 0 or hi < 0, f"unknown endpoint sign for {-d}")
            if hi < 0:
                signs.append(row["character_exponent"])
        require(signs == indices, f"wrong negative endpoints for {-d}")

    base = data("quadratic_base_extension.json")
    require({row["D"] for row in base} ==
            {-3, -19, -39, -67, -87, -95, -335, -3863, -5879, 5, 13, 29},
            "bad quadratic character coverage")
    require(all(bounds(row["positive_real_part"])[0] > 0 for row in base),
            "non-strict base bound")
    for d in (3863, 5879):
        brackets = data(f"extension_zero_brackets_{d}.json")["zero_brackets"]
        if d == 5879:
            brackets += data("zero_brackets.json")["zero_brackets"]
        require(sorted(row["character_exponent"] for row in brackets) == EXPECTED[d][1],
                f"bad bracket indices for {-d}")
        intervals = sorted(tuple(map(Fraction, row["open_height_interval"])) for row in brackets)
        require(all(0 < a < b <= Fraction(3,5) for a,b in intervals) and
                all(b <= c for (_,b),(c,_) in zip(intervals, intervals[1:])),
                f"bad bracket bounds for {-d}")
        require(all(bounds(row["left_endpoint_value"])[0] > 0 >
                    bounds(row["right_endpoint_value"])[1] for row in brackets),
                f"bad bracket signs for {-d}")
    print("Mixed-signature certificate coverage, strict margins, and disjoint brackets: passed.")

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check-existing"]):
        raise SystemExit("usage: check_mixed_signature.py [--check-existing]")
    if not sys.argv[1:]:
        for d in EXPECTED:
            run("signature_extension.py", d)
        run("quadratic_base_extension.py")
        run("extension_zero_brackets.py")
        run("zero_brackets.py")
    check_results()
