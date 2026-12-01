[![](https://axiommath.ai/favicon.ico)](https://axiommath.ai/)

# The extended Riemann hypothesis for totally real fields

This is a Lean 4 proof that the Dedekind zeta function of every totally real number field, and more generally the
L-function of every norm-composed Dirichlet character over a totally real or CM field, has no zeros with real part
greater than 1/2. The proof is conditional on three published theorems, which enter as axioms.

## Main results

The theorems are in [main.lean](main.lean). Each conclusion holds in the half-plane `1/2 < Re s`.

| Lean theorem | Statement |
|---|---|
| `totallyReal_normTwist` | `L_k(s, χ ∘ N_{k/ℚ}) ≠ 0` for `k` totally real and `χ` a Dirichlet character |
| `totallyReal_poleRemovedZeta` | `(s - 1) ζ_k(s) ≠ 0` for `k` totally real |
| `totallyReal_uniformSign` | `L_k(s, ξ) ≠ 0` for `ξ` a totally even or totally odd narrow ray-class character of a totally real `k` |
| `cm_normTwist` | `L_K(s, χ ∘ N_{K/ℚ}) ≠ 0` for `K` a CM field |
| `cm_poleRemovedZeta` | `(s - 1) ζ_K(s) ≠ 0` for `K` a CM field |
| `centralConj_normTwist` | the same for number fields with an automorphism acting as complex conjugation under every embedding |
| `centralConj_poleRemovedZeta` | the same for `(s - 1) ζ_K(s)` |

Here `L_K(s, ξ)` is the entire L-function of a ray-class character, with the pole of the principal character removed;
it is not the gamma-completed function.

## Assumptions

The three cited theorems are stated in [external.lean](external.lean), each next to its exact source, theorem number
and specialization. No other file declares an axiom.

* `External.averagedColmez`: X. Yuan and S.-W. Zhang, *On the averaged Colmez conjecture*, Ann. of Math. 187 (2018),
  Theorem 1.1.
* `External.dasguptaKakde`: S. Dasgupta and M. Kakde, *On the Brumer–Stark conjecture*, Ann. of Math. 197 (2023),
  Theorem 1.3.
* `External.dkswDyadicUnits`: S. Dasgupta, M. Kakde, J. Silliman and J. Wang, *The Brumer–Stark conjecture over Z*,
  arXiv:2310.16399v1, Theorem 1.1.

Each ERH conclusion in `main.lean` depends on these three axioms and the standard axioms `propext`, `Classical.choice` and
`Quot.sound`, and on nothing else. The repository does not prove the cited theorems.

## Building

With [elan](https://github.com/leanprover/elan) installed, run `lake build`. The project uses Lean 4.36.0 and depends
on [Mathlib](https://github.com/leanprover-community/mathlib4) and
[DedekindZetaZeroFree](https://github.com/AxiomMath/DedekindZetaZeroFree). To see the axioms of a theorem, add
`#print axioms LiteratureERH.totallyReal_poleRemovedZeta` (or another name from `main.lean`) to a file that
imports `main`.

## General number fields: conditional reductions and obstructions

The optional additions under `lean/New/GeneralNumberFields` formalize arithmetic
obstructions and conditional reductions for investigating wider field classes.
They do **not** prove ERH for arbitrary number fields or add a new literature
axiom. The original results and `external.lean` are unchanged.

* `Criticality.lean` proves the integer pole-set obstruction at a complex place,
  gives the even and odd real criteria, and excludes mixed real parity. It
  formalizes the integer criteria; it does not formalize the Gamma functions or
  the Kings--Sprang theorems.
* `Transfer.lean` proves pointwise nonvanishing transfer from explicitly supplied
  product identities, including a version with one excluded point.
* `ErrorBudget.lean` proves the numerical implication from matching upper and
  lower determinant estimates. Constructing those estimates remains separate.
* `NormBound.lean` proves the actual field-norm, complex-embedding-product, and
  logarithmic lower bounds for a nonzero algebraic number after an explicit
  positive integer denominator has made it integral.
* `S3Obstruction.lean` checks the actual three-letter permutation action and
  proves that its nontrivial standard character cannot be recovered from the
  trivial and sign characters by rational linear combinations.
* `EtaPositivity.lean` proves positivity for Mathlib's actual Dedekind eta on
  the positive imaginary axis and for the level-23 Mellin integral, the latter
  with an explicit integrability hypothesis. The field/L-series bridge is not
  formalized in this module.
* `HeckeTransfer.lean` specializes transfer to the existing `entireRayHeckeL`
  functions, with the factorization and source nonvanishing as hypotheses.

The six independent modules and all 44 declarations in
`general_number_fields_core.lean` were checked with Lean 4.36.0 and the pinned
Mathlib revision. Their axiom reports contain only standard Lean axioms (or no
axioms). The Hecke integration target and the full original ERH project were
**not rebuilt during this review**; the thin integration wrappers are supplied
for the normal project build. See
[the detailed scope and verification record](docs/general-number-fields.md).

To check the optional targets in a fully provisioned checkout:

```sh
lake build GeneralNumberFieldsCore
lake env lean general_number_fields_core.lean
lake build GeneralNumberFieldsIntegration
lake env lean general_number_fields.lean
```

An independent core check, avoiding the original analytic import closure, is
available as `python3 scripts/check_general_number_fields_core.py`. It requires
the pinned Lean/Lake on `PATH` and the pinned Mathlib checkout with its cache.

The separate `ConditionalLandau.lean` addition proves the final analytic
implication for an entire function with actual analytic multiplicities: a
supplied polar transform and one-sided estimates of exponent `-1/2 + epsilon`
imply nonvanishing for `Re s > 1/2`. The transform and estimate remain explicit
hypotheses. Check it with `python3 scripts/check_conditional_landau.py`, which
builds only the 11 original Landau dependencies and the new module. The audit
entry point is `conditional_landau.lean`; this addition does not instantiate
the criterion with the cubic field or prove its missing estimate.

## Larger fields and the finite-height closing argument

The continuation adds **99 audited declarations**, bringing the additions to
**146 audited declarations** when combined with the earlier 44 core declarations
and three `ConditionalLandau` declarations. Counts include supporting lemmas and
concrete specializations. They are not counts of independent advances or proved
ERH cases.

| Module | Audited declarations | Scope |
| --- | ---: | --- |
| `DihedralFamily` | 24 | Actual dihedral permutation actions, fixed-point and character formulas, and quotient obstructions. |
| `AffineFamily` | 26 | Actual affine groups over finite fields, their order, fixed-point counts, and character obstructions. |
| `PureField` | 17 | Actual fields `Q(2^(1/p))`, irreducibility, degrees, mixed signatures, non-CM status, and unbounded degrees. |
| `CyclotomicKummerField` | 18 | Actual splitting fields `Q(zeta_p,2^(1/p))`, their degrees, Galois property and automorphism-group order, totally complex signatures, and non-CM status. |
| `SignedKernel` | 6 | Real and complex integral comparison theorems with integrability and positive lower-envelope integral as hypotheses. |
| `FiniteHeight` | 8 | Critical-line zero classification from a positive imaginary-part quotient, and existence or absence of critical zeros from actual derivative identities and endpoint signs. |

The arithmetic results include `p=1009`: the pure field has degree 1009 and
signature `(1,504)`, and its constructed splitting field has degree 1017072
and signature `(0,508536)`. The latter is proved Galois and non-CM in Lean.
The group identification with the affine group and the Artin/Hecke/Dedekind-zeta
factorizations remain mathematical arguments in the accompanying note.

`FiniteHeight` applies to actual functions on `Complex` and derives strict
monotonicity from `HasDerivAt`, rather than assuming it. Its imaginary-part
identity, positivity, real-axis nonvanishing, derivative identity, and endpoint
signs are explicit hypotheses. The degree-101 class field, its Hecke functions,
and the Python interval and zero-bracket certificates are **not instantiated
in Lean**. The note's finite-height result therefore combines mathematical
arguments and exact interval computations; these Lean modules check the stated
generic closing steps. No global ERH conclusion for either new family is
proved by the additions.

See [the field and group report](docs/larger-fields-formalization.md),
[the finite-height report](docs/finite-height-formalization.md), and
[the declaration manifest](docs/audited-declarations-manifest.json). The manifest
records counts per module and checker from the completed logs, names every
audited declaration, and records the toolchain and dependency pins. It counts
the existing `New.IsPolar.landau` dependency audit separately from the three new
`ConditionalLandau` theorems.

The optional Lake target includes all six new audit roots:

```sh
lake build LargerNumberFields
```

The completed verification used the independent pinned checkers, which avoid
the full original ERH import closure:

```sh
python3 scripts/check_dihedral_family.py
python3 scripts/check_affine_family.py
python3 scripts/check_pure_field.py
python3 scripts/check_cyclotomic_kummer_field.py
python3 scripts/check_signed_kernel.py
python3 scripts/check_finite_height.py
```

Their completed logs are in `docs`. All 99 axiom reports contain only
`propext`, `Classical.choice`, and `Quot.sound`, or subsets of these. No new
axiom or admitted proof is introduced. The optional target does not change the
original default build target, and a full original ERH build is not claimed.

## License

Apache 2.0. The proof builds on the Lean proof of the Generalized Riemann Hypothesis for Dirichlet L-functions by
Levent Alpöge and its readable edition; see [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md).
