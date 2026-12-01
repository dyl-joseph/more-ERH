# Source and verifiers for the December 1 addendum

The added pages 48–50 are typeset from quadratic-heat-addendum.tex
(run pdflatex twice in a standard TeX Live installation). The previous
appendix source is retained in previous-addendum-source.zip.

Proof references: alternating-lie-detectors.md proves the prescribed
involution detector; rank-one-prime-detectors.md and
quadratic-compression-unitary.md give exact compression mechanisms.
The alternate group fixture x^8+x+2 is checked by check-example.py.

Run the following from the extracted directory (Node.js with BigInt
support; Python 3 with SymPy for the force check and concrete fixture):

    node level23-height500.js
    node level23-height513-cubic.js
    node level23-heat-wall.js
    python level23-exterior-small.py
    python level23-heat-contraction.py
    python check-example.py

The wall and full-cubic scripts intentionally use the same unchanged
primitive base verifier level23-height500.js. The companion notes give
the analytic error arguments and the source of the ordinary zeta data.
The exact heat result concerns the primitive factor only. Neither the
finite certificate nor the positive-heat estimate proves unheated RH.
No new Lean analytic theorem is claimed.

Additional work-in-progress notes on the fixed prime estimate, the
positive-heat tail and conductor descent are kept separate from these
three manuscript pages. No unconditional all-height zero-location
result is claimed for a new fixed mixed field.
