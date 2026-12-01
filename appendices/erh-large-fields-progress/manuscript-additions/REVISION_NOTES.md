# General-field analysis: revision and verification

Prepared 30 November 2026 from:

- Manuscript: AxiomMath/erh-preprint at `529cccf451fbbf53b29e4b93b6ef904cb2327567`.
- Lean: AxiomMath/erh-totally-real at `c578e9b1b80b7d649bde82eb8f0ff02d176ae301`.

## Mathematical outcome

No global ERH theorem for a new number-field class was proved. The added section proves
the following reductions and bounds, and records the missing analytic argument:

1. A finite-order Hecke character over a field with a complex place has no
   critical integer in the archimedean gamma-factor sense; integral norm twists
   do not change this obstruction.
2. The exact critical-integer parity criteria over totally real fields and
   the obstruction for mixed real signatures.
3. A denominator-sensitive lower bound for the algebraic norm and the product
   and logarithmic sum over all complex embeddings.
4. The equivalence of ERH for all number fields, ERH for all fields containing
   one fixed imaginary quadratic field, and ERH for all finite-order Hecke
   characters over all number fields. This uses standard class-field and Hecke
   factorization facts and does not establish any of the three equivalent
   general ERH assertions.
5. The non-CM example Q(cuberoot(2), i), and a numerical error-budget lemma
   isolating the exact main-term comparison still needed.

### Continuation: the discriminant -23 cubic

The further investigation fixes F = Q(alpha), alpha^3 - alpha - 1 = 0,
with signature (1,1). This is a concrete target beyond the original scope;
degree three is the first possible degree outside the totally real/CM classes.
The new section proves or derives the following, with no novelty claim for
classical consequences:

1. The classical exact factorization zeta_F = zeta_Q L_f, where
   f(tau) = eta(tau) eta(23 tau), equivalently the unramified order-three
   Hecke character of Q(sqrt(-23)).
2. Strict positivity of L_f on the positive real axis and the classification
   of its real zeros as simple zeros at the nonpositive integers. In
   particular zeta_F has no real zero in its open critical strip. This does
   not exclude nonreal zeros off the critical line.
3. Exact leading terms L_f'(0) = log(alpha) and
   L_f(1) = (2 pi / sqrt(23)) log(alpha), including elementary arithmetic
   justification and the Kronecker period quotient. The logarithmic derivative
   at 1 still involves the next coefficient L_f''(0)/(2 L_f'(0)).
4. A precise sufficient one-sided prime-remainder inequality, with its full
   Landau deduction. The inequality itself has not been established.
5. A finite Artin-factorization obstruction: exact signed products of the
   previously covered zeta and uniform-sign factors cannot introduce a field
   outside the totally real/CM class. This is not an impossibility claim about
   every other analytic or geometric method.

`cubic-field-note.tex` is the standalone continuation; `sections/cubic-field.tex`
is also included in the revised full paper. The exact finite and numerical
checks are reproducible with `scripts/check_cubic23.py`; `cubic23-checks.json`
records the output. These checks do not certify any global zero statement.

The two supplied articles provide arithmetic critical-value input, not that
main-term comparison. Their source editions and hypotheses are distinguished.
The published ScienceDirect full text was inaccessible; the author's versioned
arXiv preprint was used for the theorem-level reading. No published theorem
number is inferred from the preprint's numbering.

## Manuscript changes

### Latest continuation: large fields and a finite-height theorem

`larger-fields-note.tex` and the `sections/larger-*.tex` files add three
explicit non-CM families and a rigorous bounded-height zero theorem.

- For the imaginary quadratic field of discriminant -5879, exact form
  enumeration gives cyclic class number 101. The Hilbert class field H has
  degree 202 and its complex-conjugation fixed field E has degree 101.
- Exact integer interval certificates prove nonvanishing in the strip through
  height 1/5, then prove that all nontrivial zeros through height 1/2 are on the
  critical line. Eight disjoint rational intervals locate eight distinct simple
  positive-height zeros of zeta_E. These same locations have multiplicity two
  for zeta_H. A separate quadratic certificate and an elementary bound for
  Riemann zeta complete the base-factor checks.
- The proof uses a positive quotient of the imaginary part by the displacement
  from the critical line and the height. It does not assume a positive theta
  kernel: a separate exact certificate disproves that positivity for this field.
- An elliptic-unit calculation gives both a nonzero logarithm determinant and
  the exact index `[O_H^*: mu_H U] = 24^100 h_H` for the specified unit subgroup.
  The class number h_H is not numerically computed here.
- Pure fields Q(2^(1/p)) and their cyclotomic Kummer closures have unbounded
  degrees. Examples include closure degree 1,017,072 at p=1009. Their new entire
  Hecke factor is isolated, but no zero theorem for it is established.
- A cyclotomic tower over the discriminant -23 cubic reaches degrees 3,090,903
  and 6,181,806 at level three. Robin Zhang's recent preprint supplies integral
  Stark and Iwasawa-theoretic inputs under explicitly checked hypotheses. These
  are cited external inputs, not independently re-proved or formalized here.
- The common one-sided prime-remainder criterion is proved conditionally.
  Its required bound at arbitrary scale is still unproved for all three families.

All papers used are cited in the standalone PDF, including the additional
Duke–Friedlander–Iwaniec, DHRV, Holmes, Zhang, Rivero, and Lagarias–Odlyzko
sources. Recent preprints are identified by version and date. The supplied
articles remain part of the earlier analysis; none is represented as already
proving the needed global ERH estimate.

`scripts/check_larger_fields.py` reproduces the exact finite certificates and
arithmetic checks. The numerical proof uses outward integer intervals and
proved Fourier, quadrature and Mellin-tail errors. The class-field and theta
identifications remain mathematical inputs. The Python checks are not a Lean
formalization of the complete finite-height theorem.

### Earlier changes

- `paper.tex`: review notice and new section; portable color-driver selection.
- `sections/revision-notice.tex`: provenance, authorship, and outcome notice.
- `sections/general-fields.tex`: new mathematical analysis and formal scope.
- `sections/scope.tex`: qualifies the inference from induced infinity types
  to absence of useful critical values over non-CM extensions of CM fields.
- `sections/certificate.tex`: distinguishes the reproduced upstream certificate
  from the present verification.
- `references.bib`: published and version-specific references for Kings–Sprang
  and Flórez; sources for criticality and Hecke holomorphy.
- `general-fields-note.tex`: standalone version of the added section.
- `Makefile` and `README.md`: note build and review status.

The original author is not represented as endorsing these additions.

## Formal verification

The companion Lean patch adds six independent modules and an optional adapter.
The core modules are `Criticality`, `Transfer`, `ErrorBudget`, `NormBound`,
`S3Obstruction`, and `EtaPositivity` in `lean/New/GeneralNumberFields/`.
All 44 audited declarations compiled under
Lean 4.36.0 with Mathlib at the repository's pinned revision
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Their axiom reports contain only the standard logical axioms `propext`,
`Classical.choice`, and `Quot.sound`, or no axioms. The six files do not import
the original external literature assumptions. The check creates fresh
`.olean` files and rejects an unexpected axiom in its reports.

`NormBound` concerns actual number fields, integrality, field norms, and complex
embeddings. `Criticality` proves arithmetic facts about explicitly defined pole
sets; it does not formalize their identification with Gamma functions or Hecke
infinity types. `Transfer` proves implications from supplied finite-valued
factorizations. `ErrorBudget` proves the numerical inequality, without asserting
the determinant construction that would supply its hypotheses.

`S3Obstruction` proves exact facts about `Equiv.Perm (Fin 3)`, fixed-point
counts and signs. The field-theoretic/Chebotarev identification is not part of
that formal file. `EtaPositivity` uses the actual Mathlib eta function and
proves the actual real-kernel and Mellin positivity statements, with
integrability supplied explicitly for the latter. The inversion formula,
global integrability and identification with the Hecke L-function have not
been formalized in that file.

The optional `HeckeTransfer` module specializes the transfer statement to the
existing `entireRayHeckeL` definition. It and the full original development
were **not rebuilt**. They are excluded from the 44-declaration verification.
The formal construction of the compositum and its class-field factorization
has not been added. No new ERH theorem, axiom, or admitted proof was introduced;
the upstream `external.lean` and `main.lean` are unchanged.

The companion `docs/general-number-fields.md` gives exact commands and scope;
`docs/general-number-fields-core-check.txt` is the captured verification output.

### Separate analytic closing step

`ConditionalLandau.lean` adds three checked conditional theorems using the
existing `New.IsPolar.landau` and actual `analyticOrderNatAt` multiplicities.
It proves nonvanishing for `Re s > 1/2` from an entire function, a supplied
polar transform with exact zero-count residues, nonvanishing at real x >= 1,
and eventual one-sided bounds of exponent -1/2 + epsilon for every positive
epsilon. It does not assume real-axis nonvanishing inside the critical strip:
the required residue sign there follows from nonnegative multiplicities.
It does not instantiate the polar data or the missing estimate for the cubic.

The 11 original dependencies of the Landau module were compiled from unchanged
source. The existing Landau theorem and all three new theorems passed a
separate four-declaration audit allowing only standard logical axioms. Thus
there are 47 audited new declarations across the core and conditional modules,
with the original Landau theorem separately audited as well. The exact log is
`docs/conditional-landau-check.txt`; `scripts/check_conditional_landau.py`
reproduces the build and audit. The log combines the completed dependency
build with the final recompile and audit of the new module; it does not claim
that an interrupted redundant build completed.

### Large-field and finite-height formalization

Six further modules add 99 audited declarations:
`DihedralFamily` (24), `AffineFamily` (26), `PureField` (17),
`CyclotomicKummerField` (18), `SignedKernel` (6), and `FiniteHeight` (8).
With the earlier 47, the cumulative number is 146. These counts include
supporting lemmas and specializations; they are not counts of independent
research advances.

The pure and Kummer modules construct actual Mathlib number fields and prove
degrees, signatures, splitting-field/Galois properties and non-CM assertions.
The finite-height module proves the actual complex-function closing argument
from explicit imaginary-part, derivative, positivity and endpoint hypotheses.
It is not instantiated with the Hecke functions or integer interval programs.
In particular complex analytic multiplicity one is proved in the paper but
not in that Lean interface. The original whole ERH development has not been
independently certified by this work. No new literature axiom or admitted proof
is introduced in the audited modules; all axiom reports permit only the standard
logical axioms. The companion repository includes the full check logs and
declaration-count manifest.

## Rebuilding the PDFs

With a working TeX Live installation:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error general-fields-note.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error cubic-field-note.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error larger-fields-note.tex
```

The delivered PDFs were built from these sources and visually inspected. This
environment needed a workspace-local format and font-map setup because its
system TeX installation lacked those generated files. That setup did not alter
the mathematical source or weaken any verification.

## Remote status

The connected account had read permission and no push permission for either
upstream repository. Changes were prepared on local `work/general-fields-analysis`
branches, with portable patches for review. Nothing was pushed or merged upstream.
