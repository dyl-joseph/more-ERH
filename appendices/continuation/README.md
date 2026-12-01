# All-height ERH transfer: addendum source and checks

The revised PDF appends the November 30 addendum as pages 27–29 to the prior 26-page PDF. The theorem is an all-height implication, not a proof of a new mixed-signature case of ERH. It uses pointwise Artin order formalism but does not assume Artin holomorphy for symmetric groups. Sources and the limitations of the result appear in the addendum.

- `erh-all-height-transfer.tex`: source for the three appended pages. Build with two passes of pdflatex (AMS packages, geometry, Latin Modern and hyperref).
- `SymmetricTransfer.lean`: abstract integer-order and sign-parity checks. Run `lean SymmetricTransfer.lean` with Lean 4.36.0. The proof's analytic identifications and general group arguments are not formalized here.
- `verify_permutations.py`: independent finite check of the constructive permutations for degrees 2–16. Run `python verify_permutations.py`. The manuscript proves the constructions for unbounded degree, so no claim relies on extrapolation from this test.
- `lean-check.txt` and `permutation-check.txt`: actual output from the two checks.
