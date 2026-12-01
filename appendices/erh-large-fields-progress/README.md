# ERH research continuation: mixed signatures through height 3/5

Start with Theorem 1.4 of **erh-large-fields-note.pdf**, beginning on page 13.
The revised PDF has 26 pages and preserves the previous material.

The new result verifies bounded-height RH for six class-field pairs
(discriminants -39, -87, -95, -335, -3863, -5879), including five more
pairs than the previous note. The first four reflection-fixed fields
have two real embeddings and complex pairs. For the degree-101/202 pair,
the bound rises from 1/2 to 3/5 and the positive-height count rises from
8 to 12 distinct locations. The degree-61/122 pair has 4 distinct
positive-height locations. The four even-degree pairs have no zeros in
the certified region.

## Reproduce
- In `manuscript-additions`: `python3 scripts/check_mixed_signature.py`.
  This reruns the exact interval computations and checks combined coverage
  and all root brackets. Use `--check-existing` for a quick check of the
  bundled JSON. The verifier uses the Python standard library.
- In `lean-changes`: `lake build MixedSignatureHeightReview`.
  Verified with Lean 4.36.0 and the pinned Mathlib. The target checks twelve
  theorems; its axiom report is in `docs/mixed-signature-height-check.txt`.
- In `manuscript-additions`: `latexmk -pdf larger-fields-note.tex`.
- The two v4 delta patches apply **after** the corresponding v3 patches.
  They were checked against the v3 trees in the original research archive.
  No repository was pushed or merged.

The concrete number-field result is unconditional and computer-assisted.
Lean checks the reduction, the polynomial bound, and the form-count
enumeration, but not the field-specific analytic inputs or interval
certificates. No global ERH result is claimed.

The v3 patches, older documents and verification records are retained for
provenance. Their page counts and theorem totals describe v3 only.
