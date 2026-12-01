# Formal results for larger fields

Prepared 30 November 2026. These additions prove arithmetic and group-theoretic
results for explicit fields of degree 101 and 1009, with related Galois splitting
fields of degrees 10100 and 1017072, uniformly generalized to prime degrees.
They do not prove ERH for these fields.

## Checked modules

| Module | Audited theorems | Mathematical objects and result |
| --- | ---: | --- |
| `DihedralFamily` | 24 | Mathlib's `DihedralGroup n`, a proved homomorphism to actual permutations of `ZMod n`, fixed-point counts and augmentation traces, prime-power traces, character-span obstruction, and the quotient obstruction caused by centralizing a reflection. |
| `AffineFamily` | 26 | Mathlib's actual `AffineEquiv K K K` over every finite field. Slope/intercept formula, group cardinality `q(q-1)`, reflection/translation conjugation, fixed-point counts, and obstruction to factoring the permutation or augmentation character through its linear part. |
| `PureField` | 17 | The actual field `AdjoinRoot (X^p - 2)` over `Q`, for every prime `p`. Irreducibility, degree `p`, the root relation, an explicit real embedding, unique real embedding for odd `p`, signature `(1,(p-1)/2)`, non-totally-real and non-CM assertions using Mathlib's own predicates, concrete degree/signature specializations at p=101 and p=1009, and unbounded degrees in this explicit family. |
| `CyclotomicKummerField` | 18 | A general norm/valuation obstruction; the actual tower adjoining a p-th root of 2 to `CyclotomicField p Q`; irreducibility, relative degree `p`, absolute degree `p(p-1)`, concrete degrees 10100 and 1017072; the splitting-field property over Q, Galois property and automorphism-group order; signature `(0,p(p-1)/2)` for p>2; a general obstruction to odd prime roots of 2 in CM fields, and consequent non-CM status of the tower. |

The total is **85 audited theorem declarations across these four modules**. Counts include elementary
supporting lemmas and concrete specializations; they do not count definitions
and instances as additional theorem results. The theorem `arbitrarily_large_nonCM_fields`
asserts existence of larger fields in this family, not ERH for them.

`SignedKernel` adds six generic integral-comparison theorems, and
`FiniteHeight` adds eight generic finite-height closing theorems, for **99 new
audited declarations in this continuation**. Together with the previous 44
core and three conditional Landau declarations, the cumulative total is **146**.
The pre-existing `New.IsPolar.landau` theorem is also audited as a dependency;
it is not counted as a new declaration. Exact counts and declaration names are
recorded in [audited-declarations-manifest.json](audited-declarations-manifest.json).

Every listed theorem was elaborated and checked with Lean 4.36.0 and the pinned
Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The axiom reports contain
only `propext`, `Classical.choice`, and `Quot.sound`. No `sorry`, `admit`, custom
axiom, ERH assumption, or extra literature axiom is used in these four modules.

## Main mathematical statements

For every odd `n > 1`, the degree-`n` dihedral action has fixed-point counts
`n`, `0`, `1` at the identity, a nonidentity rotation, and a reflection. Removing
the constant summand gives traces `n-1`, `-1`, `0`. For prime `n`, powers of a
nonidentity rotation have trace `n-1` exactly when `n` divides the exponent,
and trace `-1` otherwise. Even reflection powers have trace `n-1`, and odd
reflection powers have trace `0`.

For a finite field `K` with `q` elements, every actual affine equivalence acts
as `x -> a*x + b`, where `a` is nonzero. The number of affine equivalences is
`q(q-1)`. A nonidentity translation has no fixed point; an affine equivalence
with `a != 1` has exactly one. Consequently, no nonzero rational multiple of
the permutation or augmentation character can be any function of its linear
part alone. This covers any finite linear combination of characters inflated
from the multiplicative quotient.

For `E_p = Q(2^(1/p))`, irreducibility is proved from the exact identity
`v_2(x^p) = p*v_2(x)` for rational `x`. Equality `x^p = 2` would force `p` to
divide 1. The actual quotient field is then constructed, and its degree and
signature follow from its power basis and uniqueness of an odd real root.
For every bound `N`, Euclid's theorem supplies an odd prime `p > N`, and the
constructed `E_p` has degree above `N` and is neither totally real nor CM.

For `C_p = Q(zeta_p)` and `L_p = C_p(2^(1/p))`, a hypothetical p-th root of 2
in `C_p` would give

    p * v_2(Norm_{C_p/Q}(b)) = [C_p : Q] = p - 1.

The integer divisibility contradiction proves the binomial irreducible over
`C_p`. The constructed tower therefore has relative degree `p` and absolute
degree `p(p-1)`.

The tower is formally proved to be a splitting field of `X^p - 2` over `Q`.
First, the relative Kummer splitting-field theorem and the cyclotomic base
produce a splitting field of `(X^p - 1)(X^p - 2)`. Every p-th root of unity
`zeta` is the ratio `(zeta*alpha)/alpha` of two roots of `X^p - 2`, so the
field generated by the latter roots already contains all the former roots.
It follows that the tower is Galois over `Q`, and its actual automorphism
group has order `p(p-1)`. A primitive p-th root of unity excludes real places
when `p>2`, giving its totally complex signature. For `p=1009` this signature
is `(0,508536)`.

A separate proof establishes non-CM status without assuming that the Galois
group is affine. In any hypothetical CM field containing `alpha^p=2`, let
`p=2k+1` and `beta=alpha*conj(alpha)`. The canonical CM conjugation fixes beta,
so beta belongs to the maximal totally real subfield, and `beta^p=4`.
Then `gamma=beta^(k+1)/2` lies in that totally real subfield and satisfies
`gamma^p=2`. Evaluation at gamma embeds the already constructed pure field
into a totally real field, contradicting its proved mixed signature.
This is formalized for any CM number field, and then specialized to the
Kummer splitting field.

## Boundaries

The dihedral action is not formally identified with the Galois action of the
Hilbert class field of `Q(sqrt(-5879))`. The degree-101 class-field construction,
quadratic-form certificate, theta coefficients, and analytic estimates in the
manuscript remain separate from that group module.

The pure field and cyclotomic Kummer tower are actual number fields in Lean.
The splitting-field property over `Q`, the Galois property, the actual Galois
group's order, signatures, and non-CM status are proved. The affine group is
also an actual group, but an isomorphism identifying it with this Galois group
is not proved. No Dedekind-zeta or Artin/Hecke factorization is proved by these
four modules.

No conclusion about nonreal zeta zeros follows from these four modules.
`SignedKernel` proves integral comparisons with integrability and positivity
as hypotheses. `FiniteHeight` proves the generic closing argument for actual
complex functions, with a positive imaginary-part quotient and actual real
derivative identities as hypotheses. Its mean-value and intermediate-value
arguments prove critical-line classification and uniqueness or absence of a
positive-height zero. See [finite-height-formalization.md](finite-height-formalization.md).
Neither module instantiates the degree-101 class field, its Hecke functions,
or the Python interval and zero-bracket certificates. The full original ERH
target has not been rebuilt as part of this extension.

## Reproduction

With the repository's pinned toolchain on `PATH` and pinned Mathlib cache
available, run from the repository root:

```sh
python3 scripts/check_dihedral_family.py
python3 scripts/check_affine_family.py
python3 scripts/check_pure_field.py
python3 scripts/check_cyclotomic_kummer_field.py
python3 scripts/check_signed_kernel.py
python3 scripts/check_finite_height.py
```

Each script checks the Lean version and Mathlib revision, compiles the relevant
new source, and runs an independent `#print axioms` audit. The Kummer checker
also freshly compiles its `PureField` dependency. Each script rejects missing
audit reports and axioms outside the standard three listed above.

Completed output is recorded in `dihedral-family-check.txt`,
`affine-family-check.txt`, `pure-field-check.txt`, and
`cyclotomic-kummer-field-check.txt`, `signed-kernel-check.txt`, and
`finite-height-check.txt` in this directory. The optional `LargerNumberFields`
Lake target includes all six corresponding audit roots. The completed checks
recorded here used the independent checkers; changing the optional target's
root list does not claim a fresh full Lake build.
