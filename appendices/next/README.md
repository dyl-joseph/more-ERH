# Source for pages 39–41

This packet contains the prime-lift addendum to the ERH manuscript.

- prime-lifts.md: mathematical source with links to the primary references.
- erh-two-real-addendum.tex: standalone LaTeX; compile twice with pdflatex.
  The printed page numbers start at 39 to match the appended manuscript.
- PrimeLiftOrders.lean: signature/relative-rank arithmetic and additivity of
  inherited zero orders. Run with Lean 4.36.0 and the standard library.
- lean-check.txt: output of the successful axioms check.

The Lean code does not prove the ray class, Artin-factorization, or analytic
inputs. Whole-field rectangles use the known Dirichlet result for the
cyclotomic base, and the field varies as the rectangles grow.
