# Reproducing checks

## Global determinant continuation

The 1 December 2026 [determinant notes](research/global-determinant-bounds.md) include three exact algebraic checks. From the repository root, with Python 3 and SymPy installed:

```sh
python -B research/global-frame-check.py
python -B research/global-metric-transport-check.py
python -B research/global-determinant-prime-gap-check.py
```

The first checks the integral normal frame, determinant, spectrum, discriminant, and relative Frobenius matrices. The second checks squared-volume conventions, a nonorthogonal complementary determinant identity, imaginary-quadratic minor norms, and denominator factors. The third checks the cubic's arithmetic data, a concrete ideal inclusion, finite character averages, and the coefficient of the prime-square term. [Recorded output](research/global-determinant-checks.txt) accompanies the written proofs.

These checks perform no prime or zero survey. They do not certify the analytic asymptotic estimates, construct the missing theta row map, prove the prime inequality, or provide new Lean theorems.

## Earlier checks

From the repository root, the following checks reproduce existing evidence, rather than extend any numerical survey. Python 3 and Node.js with BigInt support are needed; the Bernstein contraction check and some legacy tests also use SymPy.

```sh
cd research
node level23-height500.js
node level23-height513-cubic.js
node level23-heat-wall.js
python level23-exterior-small.py
python level23-heat-contraction.py
python fixed-prime-riesz-certificate.py
python fixed-prime-650-check.py
```

For older proofs and Lean, follow the [earlier Lean instructions](appendices/erh-large-fields-progress/lean-changes/README.md) and the [three focused addenda](appendices/next/README.md), [real-place companion](appendices/real-place/README.md), and [symmetric transfer companion](appendices/continuation/README.md). This archive includes the source but not a vendored Lean toolchain or caches. Lean checked selected algebra/arithmetic implications; most analytic identities and all newly discussed global theta comparisons remain written mathematics, not new Lean theorems.

In the checksum manifest, filenames and digests correspond to this curated snapshot. Older manifests in the appendices are historical and may refer to their original archive layouts.

