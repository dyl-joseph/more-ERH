# Exact certificates for the larger-field revision

Run the entire suite sequentially from the repository root:

```sh
python scripts/check_larger_fields.py
```

The runner uses only the Python standard library. It rejects optimized
Python execution because the mathematical assertions must remain enabled.
Each certificate writes its complete JSON witness beside the source.
Concise per-script output is archived in `logs/`, and `logs/summary.json`
records exit status and SHA-256 hashes for every source and generated
artifact. The final two existing arithmetic scripts retain their original
JSON output locations in the repository root.

## Certificate scope

| Script | Exact finite result |
|---|---|
| `arithmetic.py` | Reduced forms, class number 101, and the complete generator cycle for discriminant −5879. |
| `intervals.py` | Outward interval arithmetic primitives and the certified negative theta value (f_{11}(i/75)<-3). |
| `real_axis.py` | Positive completed class-group factors on the real axis and on the rectangle of height 1/10. |
| `rectangle.py` | All 800 parameter-box lower bounds for positive real part up to height 1/5. |
| `quadratic.py` | Positive quadratic theta kernel and the quadratic completion bounds at heights 1/10 and 1/5. |
| `finite_height.py` | Positive imaginary-part quotient, exclusion of off-critical zeros up to height 1/2, and all 50 critical endpoint signs. |
| `quadratic_half.py` | Positive real part of the quadratic completion throughout the rectangle of height 1/2. |
| `zero_brackets.py` | Sixteen endpoint signs isolating the eight positive-height zeros in disjoint rational intervals. |

The runner also executes `scripts/check_large_kummer.py` and
`scripts/check_cubic_cyclotomic.py` for their separate exact arithmetic
claims. They do not assert RH for those additional fields.

The class-field and theta/Mellin identifications and the analytic error
bounds are mathematical inputs proved or cited in the manuscript. The
finite calculations use exact integers, including outward rounding for
every interval operation. Elapsed times are informational metadata.
These certificates support the stated finite-height theorem; they are not
a proof of global ERH or a full Lean formalization of the analytic inputs.

## Source mapping

Only import names, output filenames, and dependency/provenance strings
were changed when packaging the successful research scripts. Mathematical
formulas, precision, truncation parameters, meshes, and assertions were
preserved. `source-map.json` records hashes of the original and packaged
sources.

| Original research filename | Packaged filename |
|---|---|
| `large_dihedral_exact.py` | `arithmetic.py` |
| `large_dihedral_theta_certificate.py` | `intervals.py` |
| `analytic_methods_real_axis_certificate.py` | `real_axis.py` |
| `analytic_methods_rectangle_certificate.py` | `rectangle.py` |
| `analytic_methods_quadratic_certificate.py` | `quadratic.py` |
| `analytic_methods_finite_rh_certificate.py` | `finite_height.py` |
| `analytic_methods_quadratic_half_certificate.py` | `quadratic_half.py` |
| `analytic_methods_zero_brackets_certificate.py` | `zero_brackets.py` |
