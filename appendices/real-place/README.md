# From fields with a real place to global ERH

This source packet corresponds to pages 30–38 of the revised manuscript.
Pages 1–29 of the earlier PDF are unchanged. The new result is a reduction,
not an unconditional proof of global ERH or of RH for mixed-signature fields.

* `real-cm-transfer.md`: main pointwise transfer proof, including its finite
  group inputs and the limits of a permutation-only argument.
* `real-cm-lie-type.md`: Lie-type casework for the positivity lemma.
* `alternating-transfer.md`: shorter, exact RH equivalence for alternating
  Galois groups, including the test field’s degree and signature.
* `erh-real-place-addendum.tex`: render with two passes of `pdflatex`.
* `central-covers.g`, `real-cm-sporadics.g`: exact finite checks against
  GAP 4.14.0 and CTblLib 1.3.9. With CTblLib installed, run separately using
  `gap -q -b --quitonbreak central-covers.g` and
  `gap -q -b --quitonbreak real-cm-sporadics.g`. The latter has extra
  exploratory prime tests; the weighted mean alone is used for simple
  sporadics in the proof.
* `RealPlaceKlein.lean`: local permutation identity, block calculation, and
  integer-order conclusion. Run `lean RealPlaceKlein.lean` with Lean 4.36.0.
  Neither the Artin identities nor the global reduction are formalized here.
* Files ending in `-check.txt` contain the corresponding run outputs.

The proof uses Artin formalism, meromorphy, Hecke holomorphy, and finite
simple group classification. It does not assume general Artin holomorphy.
The use of Axiom Math's CM theorem is separate and is referenced in the note.
