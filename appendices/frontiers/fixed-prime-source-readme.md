# Sources and checks for pages 51–52

The supplied LaTeX file fixed-prime-addendum.tex produces the newest
two pages, numbered 51–52. Build it with pdflatex in a normal TeX Live
installation. The prior 50-page revision's source and exact checks
are retained intact inside previous-addendum-source.zip.

From this extracted directory run:

    python fixed-prime-riesz-certificate.py 200000
    python fixed-prime-650-check.py

The first verifier uses rational intervals for Euler-side numerics
and for the first 200,000 integer sign tests. The second checks explicit
numerical margins used in the finite-contour proof; it does not replace
that proof. The four mathematical notes supply the sign equivalences,
the sparse-grid theorem, the finite Mellin contour, and the stronger
prime-square correction. The supporting height and auxiliary
splitting-field notes are supplied in the prior source archive.
The independent algebra supplement gives additional exact
zero-support compression identities; these are not zero locations.

No infinite eventual inequality has been proved. This addition supplies
written analytic arguments and reproducible arithmetic verification,
not a Lean-checked analytic result.
