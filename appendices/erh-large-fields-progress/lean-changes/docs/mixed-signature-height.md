# Mixed signatures through height 3/5

Build from this directory with pinned Lean 4.36.0 and the existing Lake manifest:

```sh
lake build MixedSignatureHeightReview
```

The target checks the bounded-strip finite-product equivalence, transfer
from completed to uncompleted factors, Taylor's sinc lower bound, the
absolute bound on the first coordinate of a reduced form, and the six
explicit enumeration counts. The counts use kernel reduction, not native
evaluation. The audit prints the dependencies of all twelve theorems.

The field-specific Hecke factorizations, the analytic quadrature estimates,
and the integer-interval certificates are not connected to Lean's kernel.
The project does not claim global ERH or full Lean verification of the
finite-height theorem for the named fields. Lean's factor transfer is stated
on actual complex-valued functions with the factorizations as explicit
hypotheses. Do not substitute a Dirichlet series defined only in its
convergence region for the analytically continued Dedekind zeta function.
