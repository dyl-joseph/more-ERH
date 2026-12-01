# Large non-CM fields: research continuation and verification record

Prepared 30 November 2026. The main new document is
**erh-large-fields-note.pdf** (23 pages, with 22 cited references).

## What is established

For k = Q(sqrt(-5879)), the exact class-group computation gives a cyclic
group of order 101. Let H be its Hilbert class field and E the fixed field
of a complex conjugation. Then [E:Q]=101, signature(E)=(1,50), and
[H:Q]=202, signature(H)=(0,101). Both fields are non-CM.

Theorem 1.3 of the note proves that every nontrivial zero of zeta_E and
zeta_H through height 1/2 lies on Re(s)=1/2. There are exactly eight
distinct positive-height zeros. Each is simple for zeta_E and double for
zeta_H. Their open rational height brackets, in increasing order, are:

| Character j | Lower endpoint | Upper endpoint |
|---|---:|---:|
| 40 | 0.250 | 0.260 |
| 24 | 0.310 | 0.318 |
| 23 | 0.318 | 0.323 |
| 11 | 0.323 | 0.330 |
| 33 | 0.350 | 0.360 |
| 43 | 0.360 | 0.370 |
| 31 | 0.430 | 0.440 |
| 48 | 0.440 | 0.450 |

These decimals are exact rationals, not rounded zero ordinates. Conjugate
negative-height zeros have the same multiplicities. The proof excludes
off-critical zeros uniformly, rather than relying only on sign changes or
on sampled zero searches. A separate certificate proves no zeros through
height 1/5. The quadratic and Riemann base factors are checked separately.

The note also constructs unbounded pure-prime families Q(2^(1/p)) and
their cyclotomic Kummer closures, including closure degree 1,017,072 at
p=1009. A third family, a cyclotomic tower over the discriminant -23
cubic, reaches degrees 3,090,903 and 6,181,806 at level three. Exact
factorizations identify the additional entire Hecke factors. Neither
the degree-101 pure field nor these larger examples inherit the class-field
pair's bounded-height certificate merely from their degree.

Further deductions include an elliptic-unit logarithm determinant and the
exact index [O_H^*: mu_H U] = 24^100 h_H for the specified degree-202 field.
The class number h_H itself is not numerically evaluated. The cubic tower
has applicable integral Stark and Iwasawa inputs from Robin Zhang's recent
arXiv:2611.33349v1 preprint; these remain attributed external results.

**No global ERH theorem for a new field is proved.** Theorem 1.9 identifies
the sufficient one-sided prime-remainder estimate at all scales. Its
required bound remains unproved. Increasing a field's degree alone does
not prove anything about its zeros. Novelty and author endorsement are
not claimed; classical inputs and deductions are distinguished in the note.

## Contents

- `erh-large-fields-note.pdf`: complete new research note and bibliography.
- `erh-cubic23-note.pdf`, `erh-general-fields-note.pdf`: earlier complete notes.
- `manuscript-additions/`: editable LaTeX, all cited bibliographic records,
  exact certificate programs and JSON witnesses, logs, figure and its script.
- `lean-changes/`: all added formal sources, audit roots, checkers, completed
  logs, dependency pins, attribution and license notices.
- `erh-preprint-v3.patch`, `erh-totally-real-v3.patch`: cumulative integration
  patches against the exact upstream commits below.
- `verification/`: independent mathematical/source audits, integration status.
- `SHA256.json`: hashes of every other file in this bundle.

The two source directories are review copies of the additions. In particular,
`lean-changes` is not a complete standalone Lean repository. The manuscript
patch builds the integrated review PDF from the original source checkout;
the standalone notes contain the complete added arguments.

## Reproduce the exact computation

From `manuscript-additions`, run:

```sh
python3 scripts/check_larger_fields.py
```

This sequential runner needs only Python's standard library. Do not use
`python -O`: mathematical assertions must be enabled. All ten checks passed
in the recorded run. Each exact script has its full output JSON beside it;
`certificates/logs/summary.json` records the source/artifact hashes and logs.

The finite-region programs use integer intervals of denominator 10^80,
with explicit errors for 10^30-scaled Horner evaluation. The written proof
accounts for every Fourier, quadrature and infinite Mellin tail. Floating
point is used only for timing metadata and for the illustrative plot.
The mathematical identification with the class field and Hecke functions,
and the analytic error inequalities, are separate proof inputs in the PDF.
This is a computer-assisted proof, not a full Lean verification of the theorem.

The earlier `scripts/check_cubic23.py` uses SymPy and mpmath and includes
approximate consistency checks. It is not part of the ten exact certificates
and is not used to claim the new bounded-height zero theorem.

## Formal verification

The completed audits cover 146 new declarations: 47 from the earlier work,
plus 99 in this continuation. The six continuation modules are:

| Module | Audited declarations |
|---|---:|
| DihedralFamily | 24 |
| AffineFamily | 26 |
| PureField | 17 |
| CyclotomicKummerField | 18 |
| SignedKernel | 6 |
| FiniteHeight | 8 |

The actual pure and Kummer number fields, degrees, signatures, splitting-field
properties, Galois properties and non-CM assertions are proved in Lean.
The group modules concern actual groups but do not yet identify the Kummer
Galois action with the affine permutation model. The analytic modules prove
actual integral comparisons and zero-classification arguments with explicit
hypotheses. They do not identify a particular Hecke function with the Mellin
integral or import the Python certificate as a Lean theorem. Complex analytic
zero multiplicity is proved in the paper, not in the generic Lean interface.

All audited declarations use only `propext`, `Classical.choice`, and
`Quot.sound`, or no axioms. No new literature axiom or admitted proof is used.
The original whole ERH development and optional HeckeTransfer adapter were
not rebuilt. The new work does not certify the original global ERH argument.

Lean is 4.36.0; Mathlib is pinned to
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
`lean-changes/docs/audited-declarations-manifest.json` contains all declaration
names and source, checker, root and log hashes. It excludes the separately
audited pre-existing `New.IsPolar.landau` from the 146 new declarations.

With the repository's toolchain and cache installed, run its checkers:

```sh
python3 scripts/check_general_number_fields_core.py
python3 scripts/check_conditional_landau.py
python3 scripts/check_dihedral_family.py
python3 scripts/check_affine_family.py
python3 scripts/check_pure_field.py
python3 scripts/check_cyclotomic_kummer_field.py
python3 scripts/check_signed_kernel.py
python3 scripts/check_finite_height.py
```

## Apply the cumulative patches

Use fresh checkouts at these exact revisions:

- https://github.com/AxiomMath/erh-preprint
  `529cccf451fbbf53b29e4b93b6ef904cb2327567`
- https://github.com/AxiomMath/erh-totally-real
  `c578e9b1b80b7d649bde82eb8f0ff02d176ae301`

From the manuscript checkout:

```sh
git apply --unidiff-zero --check /path/to/erh-preprint-v3.patch
git apply --unidiff-zero /path/to/erh-preprint-v3.patch
```

From the Lean checkout:

```sh
git apply --check /path/to/erh-totally-real-v3.patch
git apply /path/to/erh-totally-real-v3.patch
```

Both checks passed on clean local checkouts of the pinned revisions. These
patches include the earlier general-field and cubic changes; apply them to
the original revisions, not on top of previous review patches. Nothing was
pushed or merged upstream; the connected account had no push permission.

## Rebuild the PDFs

From `manuscript-additions`, with a standard TeX Live installation:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error larger-fields-note.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error cubic-field-note.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error general-fields-note.tex
```

The figure is already included. To redraw it from the exact bracket JSON,
install Matplotlib and run `python3 scripts/plot_certified_region.py`.
No plotted floating-point value is part of a proof assertion.
From the patched original manuscript checkout, the same latexmk command on
`paper.tex` builds the integrated review manuscript, which was also built
locally (109 pages). The delivered new note has no undefined references or
overfull boxes and was rendered for visual review.

## Sources and scope

The PDF cites all used papers and notes, with URLs/DOIs and source versions.
The added literature includes Duke–Friedlander–Iwaniec on class-group
L-functions, Darmon–Harris–Rotger–Venkatesh on derived Hecke operators,
Holmes on pure prime-degree fields, Zhang on unified Stark and cubic
cyclotomic Iwasawa theory, Rivero's p-adic results, and classical class-field,
regulator and analytic sources. The original supplied articles remain cited.
The recent Zhang preprint is an external input whose entire proof was not
independently rechecked. Its application does not imply the missing global
prime-remainder estimate.
