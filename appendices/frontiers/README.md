# December 1 ERH addendum sources

The revised manuscript keeps pages 1–41 unchanged. Pages 42–44 prove the
signature-filter result and give an explicit (S_5) zero multiplicity test.
Pages 45–47 give the finite height-500 proof and its degree-250,000 Jensen
consequence, with no assumption about larger ordinates.

- signature-filter.tex compiles as a standalone article with pdfLaTeX.
- signature-filter-check.py checks the finite group and signature arithmetic
  using Python and SymPy. It does not formalize the general theorem.
- height500/ contains the TeX paper source, proofs, fixed-point JavaScript
  checkers, and results. Run the checkers from that directory with Node.js.
- previous-addendum-source.zip contains the preceding prime-lift source and
  the previously checked small Lean layer; it does not formalize the new
  number-field arithmetic or analytic estimates.

The two addenda prove a sharp limitation of the transfer method and a
finite-height certificate. Neither proves a new all-height RH result.
