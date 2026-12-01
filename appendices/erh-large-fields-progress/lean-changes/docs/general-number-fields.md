# General number fields: exact scope of the additions

## What is established

The new code supplies arithmetic obstructions and conditional deductions. It
contains no ERH theorem for a new class of number fields. In particular, merely
containing a CM subfield is not a hypothesis under which the existing ERH theorem
has been extended.

The original `external.lean` and `main.lean` are unchanged. The new independent
core does not import either of them.

### Criticality

`Criticality.lean` encodes the integer pole sets as explicit arithmetic
predicates:

* `ComplexGammaPole m` means `m ≤ 0`.
* `RealGammaPole m` means `m ≤ 0` and `m % 2 = 0`.
* `ComplexCriticalInteger m` requires avoidance at `m` and `1 - m`.
* `RealCriticalInteger e m` requires avoidance at `m + e` and `1 - m + e`.

The code proves that the complex criterion is impossible, including after any
integer shift. For parity zero the real criterion holds exactly when `m` is a
positive even integer or a nonpositive odd integer. For parity one it holds
exactly when `m` is a positive odd integer or a nonpositive even integer.
Consequently two real factors with different parities have no common critical
integer. The signature-level corollaries use explicit arithmetic data; they do
not construct the embeddings or infinity type of an actual number field.

The mathematical identification of these predicates with the poles of
`Gamma_C(s) = 2 (2π)^(-s) Gamma(s)` and
`Gamma_R(s) = π^(-s/2) Gamma(s/2)` is not part of this formalization. Neither are
Kings--Sprang's geometric constructions, period normalization, or integrality
statements. This separation prevents the arithmetic check from being mistaken
for a formalization of those results.

### Conditional transfer

`Transfer.lean` defines `ZeroFreeOn D f` as pointwise nonvanishing of `f` on `D`.
The central statement is elementary: if `g(s) = f(s) h(s)` on `D`, and `g` is
nonzero there, then `f` is nonzero there. It also proves the punctured version
with a separately supplied nonzero value at the excluded point, and finite
product and cross-product versions with explicit correction factors.

These statements require finite-valued functions and a valid identity on the
specified domain. A meromorphic quotient is not automatically such an identity
at a pole. No field extension, Artin factorization, class field theory argument,
or analytic continuation identity is constructed by the new code.

`HeckeTransfer.lean` applies the generic deduction to the project's actual
`New.entireRayHeckeL`. Its target field is arbitrary, while source nonvanishing
and the factorization remain theorem arguments. In the punctured version the
existing `entireRayHeckeL_ne_zero_of_re_gt` is used at `s = 1`. The optional
integration import therefore has a much larger upstream dependency closure.

### Determinant error budget

For real numbers `B, H, M, U, V, c, R`, the code proves

```
0 < c,  B ≤ H,  H ≤ M + U,  M + c R - V ≤ B
    imply R ≤ (U + V) / c.
```

It also proves `R ≤ ε` when `U + V ≤ c ε`. These are numerical implications.
They neither construct a nonzero arithmetic determinant nor bound any actual
period, height, valuation, or prime sum. Those are precisely the mathematical
inputs a broader ERH argument would still need.

### Denominator-cleared algebraic norms

`NormBound.lean` uses an actual number field `K`, its rational field norm,
`IsIntegral ℤ`, and all complex embeddings `K →ₐ[ℚ] ℂ`. If `a ≠ 0`, `D` is a
positive integer, and `D * a` is integral over `ℤ`, it proves

```
D^(-[K:ℚ]) ≤ |Norm(K/ℚ)(a)| = ∏_σ ‖σ(a)‖,
-[K:ℚ] * log(D) ≤ ∑_σ log(‖σ(a)‖).
```

The product runs over all complex embeddings, including both members of each
conjugate pair. For a nonzero algebraic integer itself, the absolute rational
norm is at least one. These theorems keep the degree and denominator loss
explicit. They assume integrality and nonvanishing of the chosen algebraic
number; they do not establish those hypotheses for any special value or
determinant.

### Concrete S3 obstruction

`S3Obstruction.lean` uses the actual `Equiv.Perm (Fin 3)`, its fixed-point
counts, and `Equiv.Perm.sign`. It proves that no nonzero rational multiple of
the permutation character or standard character belongs to the span of the
trivial and sign characters. An additional group-homomorphism theorem shows
that making the chosen transposition commute with the three-cycle forces the
image of that three-cycle to be the identity. The link to Galois groups,
Chebotarev, and zeta functions is a mathematical argument in the manuscript;
it is not a formalized bridge in this module.

### Actual eta-kernel positivity

`EtaPositivity.lean` identifies Mathlib's actual Dedekind eta function on the
imaginary axis with a real infinite product and proves strict positivity when
the imaginary part is positive. It defines the actual positive level-23 kernel
`etaReal y * etaReal (23*y)` and a real Mellin integral of that kernel. It proves
the integral is strictly positive and nonzero **given integrability**.

The eta inversion formula, all-parameter integrability, the Mellin/L-series
identification, and the connection to the discriminant -23 cubic are proved or
referenced in the mathematical note. They have not been formalized in this
module. In particular, the Lean result is not a claim to have formally proved
ERH or the full real-axis nonvanishing theorem for that field.

## Verification

Checked toolchain: Lean 4.36.0, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

Checked Mathlib revision:
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, as pinned by the repository.

The six independent core files were compiled into fresh `.olean` files and
`general_number_fields_core.lean` was then elaborated against them. All 44
axiom reports contained only `propext`, `Classical.choice`, and `Quot.sound`,
or no axioms. No `sorryAx` or external literature axiom occurs in those reports.
The captured output is in `general-number-fields-core-check.txt`.

The integration file `HeckeTransfer.lean`, its audit entry point
`general_number_fields.lean`, and the original repository's full target were
not rebuilt during this review. They are excluded from the reported core
verification. A normal full environment can check them with
`lake build GeneralNumberFieldsIntegration`.

The independent checking script verifies the pinned Lean version and Mathlib
revision before compiling. It uses the pinned Mathlib checkout's Lake
environment, without building the original Hecke analytic imports:

```sh
python3 scripts/check_general_number_fields_core.py
```

If the required Mathlib cache is absent, provision it from that checkout with:

```sh
lake exe cache get Mathlib/Algebra/BigOperators/GroupWithZero/Finset.lean \
  Mathlib/Basic/Real/Basic.lean Mathlib/Algebra/Order/Field/Basic.lean \
  Mathlib/Tactic/Linarith.lean \
  Mathlib/NumberTheory/NumberField/InfinitePlace/Basic.lean \
  Mathlib/Analysis/SpecialFunctions/Log/Basic.lean \
  Mathlib/GroupTheory/Perm/Sign.lean \
  Mathlib/NumberTheory/ModularForms/DedekindEta.lean \
  Mathlib/MeasureTheory/Integral/Bochner/Set.lean \
  Mathlib/Analysis/SpecialFunctions/Pow/Real.lean
```

## Separate conditional Landau development

`ConditionalLandau.lean` applies the repository's existing `New.IsPolar.landau`
to genuine analytic multiplicities `analyticOrderNatAt f`. For an entire `f`,
it proves nonvanishing on `Re s > 1/2` from all of the following explicit inputs:

* `New.IsPolar u r`: measurability, a growth bound, and a meromorphic continuation
  of the actual Laplace integral, with the supplied residues.
* `r 1 = 0` and `r s = analyticOrderNatAt f s / (s*(1-s))` away from 1
  in the positive half-plane.
* Nonvanishing of `f` at real `x >= 1`.
* For every positive epsilon, an eventual upper bound
  `u(v) <= C * exp((-1/2 + epsilon)*v)`.

The real residue sign on `(0,1)` follows from the nonnegative multiplicities;
real-axis nonvanishing inside the critical strip is not assumed. This is a
conditional analytic implication. It does not instantiate the inputs with
the cubic Hecke L-function or prove the missing prime-remainder estimate.

Its separate check is:

```sh
python3 scripts/check_conditional_landau.py
```

The script checks the same pinned compiler and Mathlib revision, then compiles
the 11 original local modules needed by `Lib.Analytic.Landau` and the new module
into a separate output root. It audits the existing Landau theorem and all
three new theorems. It requires the full pinned Mathlib cache, obtainable with
`lake exe cache get Mathlib.lean` from that checkout. The reproduction log is
`docs/conditional-landau-check.txt`. This is separate from the 44-declaration
independent core audit and does not rebuild the complete original ERH project.

The audit entry point is `conditional_landau.lean`; the main API has prefix
`GeneralNumberFields.ConditionalLandau`:

* `zero_count_eq_zero_of_polar_bound`
* `nonvanishing_of_polar_bound`
* `nonvanishing_right_half_of_polar_bounds`

## Review boundary

This review does not independently validate the original proof or
its translation of the three cited literature assumptions. Preserving the
original source does not amount to certifying it. The verified new statements
remain useful irrespective of the status of the original ERH argument.
