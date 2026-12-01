# Reproducing checks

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
