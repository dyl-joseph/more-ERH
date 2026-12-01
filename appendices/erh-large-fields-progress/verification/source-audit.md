# Final mathematical and source audit

Reviewed 30 November 2026, read-only. Files reviewed:

- `erh-preprint/sections/larger-cubic-cyclotomic.tex`
- `erh-preprint/sections/larger-additional-methods.tex`
- `erh-preprint/sections/larger-unit-index.tex`
- Their dependency `larger-unit-regulator.tex`, the aggregate conditional
  theorem in `larger-fields.tex`, and the relevant bibliography entries.

## Verdict

**No substantive mathematical blockers found.** The new literature is
explicitly identified as external input, and the global ERH conclusion is
still conditional on the stated, unproved prime-remainder bound. Neither
Stark integrality nor an Iwasawa identity has silently replaced that bound.
Two small wording corrections are recommended below.

## Fresh Zhang preprint: applicability checked

Source: Robin Zhang, *Stark units and cyclotomic Iwasawa theory over complex
cubic fields*, arXiv:2611.33349v1, 24 November 2026. The source is accurately
identified as a recent preprint, rather than a theorem proved or formally
verified in this project.

- **Theorem A, printed p. 3:** H_n/F is cyclotomic because
  H_n=F(kT_n), with kT_n/Q abelian. F is complex cubic. The chosen S contains
  its archimedean places and all places above rational primes ramified in
  H_n/Q. The complex place supplies the required w.
- **Theorem B, printed p. 4:** One can take K=E_n directly, with
  K^+=E_n and L^+=T_n, or take K=H_n with the same plus fields. The required
  real and complex places over a common real place of T_n exist by the
  signature calculation. S includes the places above both 23 and 101.
  Since [E_n:F]=101^n is odd and prime to 3, the full integral assertion
  over Z applies; no missing Z[1/6] qualification is needed.
- **Theorem E, printed pp. 8–9:** Its initial abelian field L0 is k,
  its K0 is H, and p=101 is >3, unramified in H, and coprime to
  [k:Q]=2. The set of rational places {infinity,23,101} meets its conditions.
  The theorem supplies the stated norm-compatible unit systems and
  characteristic-ideal comparison, with its omitted-prime module retained.

The degrees, signatures, core calculation, non-CM claim and Artin identities
are correct. The exact congruence 23^100=3132 mod101^2 gives valuation one
for 23^100−1 at 101, so 23 generates the pro-101 cyclotomic quotient.
The nontrivial characters therefore have nonzero omitted factors at 23
when s=0. Their factors at 101 are ramified. The next-coefficient identity
has the correct factor 3 in C'''(0)/(3C''(0)).

## Other source checks

- **Zhang, arXiv:2305.08956v4, 3 June 2024:** Theorem 1 gives the common
  real/finite rational unit, with the finite statement at sufficiently large
  primes. Theorem 4 is the Laurent-coefficient theta-lift identity. Titles,
  author, version and statement numbers match the bibliography.
- **Rivero, Documenta Mathematica 28 (2023), no. 1, 105–131,
  DOI 10.4171/DM/905:** Published Theorem 1.1, printed p. 108, assumes
  H1–H4 as listed. It is a Gross–Stark special-value formula, and its
  equality is only up to multiplication by a nonzero element of the
  coefficient field L. The current paragraph should say this explicitly.
  The title, publication data, author accent and DOI are correct.
- **Milne ANT v3.08, printed p. 94:** Confirms the factor 2 at complex
  places and the unit-index/regulator-ratio convention.
- **Milne CFT v4.03:** Theorem V.2.4 is the residue class number formula;
  the functional equation gives the equivalent zero-point formula used.
  Exercise V.3.14 records the discriminant −23 class-field example.

The adjoint twist identity is correct. At the integral-module level one
may read the comparison after extending to a common coefficient ring;
the rational/complex representation statement used here is exact.

## Unit-index check

For odd h, the maximal abelian subfield of H/Q is k, so its roots of unity
are just ±1 under D<−4. The regulator of the constructed subgroup is
2^(h−1) times the stated cofactor, namely h·24^(h−1)(h_E R_E)^2.
The zero-point class number formula gives h_H R_H=h(h_E R_E)^2.
Division yields the claimed index 24^(h−1)h_H, with no omitted factor 2
or h. This result is a fixed index, and the text correctly avoids treating
it as an integer with the scale-dependent Frobenius divisibility needed
for ERH.

## Small wording corrections

1. In the Rivero paragraph, replace “Rivero's cyclotomic derivative formula”
   by “Rivero's Gross–Stark special-value formula,” and append
   “up to multiplication by a nonzero scalar in its coefficient field.”
   Say “The derivatives used in its proof lie in p-adic families.”
2. In the unit-index proof, write “squaring is an automorphism of the finite
   abelian group Cl(k), whose order is odd.” The current sentence says
   “a finite group of odd order,” which would be false without abelianness,
   although the intended group here is already known to be abelian.

Optional clarity: explicitly specify primitive Artin/Hecke Euler factors
in the tower. In particular the trivial chi factor means zeta_Q, including
the factor at 101, not the imprimitive principal Dirichlet function at
modulus 101^(n+1). The existing statement that all Euler factors are included
already communicates the intended correct convention.

Bibliography-only clarity: the MilneCFT note currently singles out p. 10
from an earlier use; it could also mention Theorem V.2.4 and Exercise
V.3.14. MilneANT's note could add the regulator normalization on p. 94.
Neither is a false citation or a blocker.


## Integration resolution

The final manuscript implements both wording corrections: Rivero's coefficient-field scalar ambiguity is explicit, and the squaring automorphism is stated for the abelian class group. The primitive Euler-factor clarification is included as well.
