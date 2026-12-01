# Conditional finite-height zero classification

Prepared 30 November 2026. This module formalizes the analytic closing argument
used by the finite-height certificate, with all number-theoretic inputs explicit.
It does not itself assert a zero theorem for any particular number field.

## Actual functions and hypotheses

`point delta tau` is the complex number `1/2 + delta + i*tau`.
`criticalValue F tau` is the actual real part of `F (1/2+i*tau)`.
No substitute predicate for RH or named number-field label is introduced.

`zero_on_critical_line` assumes the actual identity

    Im(F(1/2+delta+i*tau)) = delta*tau*Q(delta,tau)

and strict positivity of Q throughout the closed parameter rectangle. It also
assumes nonvanishing of F on the real segment [0,1]. It concludes that every
zero of F in `0 <= Re(s) <= 1`, `|Im(s)| <= T` has `Re(s)=1/2`.
The proof handles the real axis separately, so it does not divide by a possibly
zero height or silently omit the axis.

The critical-line results assume `HasDerivAt f (-t*q(t)) t` at every point
of [0,T], and `q(t)>0` at every positive height up to T. Continuity follows
from these actual derivative statements. The mean value theorem proves strict
decrease on the closed interval. The intermediate value theorem and injectivity
then prove that positive value at 0 and negative value at T give exactly one
zero in (0,T). A positive value at T gives positivity throughout [0,T].

The corresponding theorems for `criticalValue F` identify real critical values
with actual complex zeros when the imaginary part vanishes. That vanishing is
an explicit hypothesis of the unique-zero theorem; in the Mellin application
it follows immediately by setting delta=0 in the displayed quotient identity.

## Eight checked theorems

1. `zero_on_critical_line`
2. `strictAntiOn_of_quotient_derivative`
3. `derivative_neg_at_positive_height`
4. `exists_unique_zero_of_endpoint_signs`
5. `positive_of_positive_endpoint`
6. `critical_zero_iff`
7. `exists_unique_critical_zero`
8. `critical_nonzero_of_positive_endpoint`

These are eight supporting analytic theorems, not eight independently
formalized L-functions or a formal enumeration of eight number-field zeros.

## Verification and boundaries

Run `python3 scripts/check_finite_height.py` from the repository root with
the pinned Lean toolchain on PATH. The checker verifies Lean 4.36.0 and
Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, compiles the source,
and independently prints and checks all eight axiom reports. Completed output
is in `finite-height-check.txt`. Only `propext`, `Classical.choice`, and
`Quot.sound` occur. No custom axiom, admitted proof, interval arithmetic oracle,
or ERH assumption is used.

The class-group/theta identity, differentiation of the Mellin integral,
positivity of the quotient, central and endpoint signs, and the finite
interval certificates are not instantiated in Lean here. The real derivative
is proved strictly negative. An assertion that an individual critical zero
has complex analytic multiplicity one additionally uses the holomorphy of the
specific completed L-function; that analytic-order conclusion is not formalized
by this module. Distinct factors are not proved to have distinct zero heights
in Lean. The later exact zero-bracket certificate separates the eight heights
in pairwise disjoint open rational intervals in the mathematical note; it is
not a Lean instantiation of these generic theorems.

This module is included in the optional `LargerNumberFields` Lake target.
Its eight declarations contribute to 99 declarations in this continuation and
146 cumulative additions. The counts, completed log hashes, declaration names,
and toolchain/dependency pins are recorded in
[audited-declarations-manifest.json](audited-declarations-manifest.json).
