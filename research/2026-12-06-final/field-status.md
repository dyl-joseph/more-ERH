# Fields and exact status

## All-height results

**New fields proved unconditionally by this project: none.**

**External reported result:** [Axiom Math, v1](https://hexagonmath.org/2611.01389v1), Theorems 1.1 and 1.4 and §6.4, claims all-height Dedekind RH for every totally real field and every CM field. The [Lean repository](https://github.com/AxiomMath/erh-totally-real) imports three named results from the literature as external statements. We neither claim the external theorem as a project result nor certify all its inputs independently. Examples in its stated scope include ℚ, ℚ(√2), ℚ(i), all other quadratic fields, and every cyclotomic field. Totally imaginary is broader than CM. One real embedding is weaker than totally real.

## Exact finite certificates already recorded

These are not new computations. Open critical strip means 0 < Re s < 1. The height is an absolute ordinate bound, not an assertion above that height.

| Field | Window | Scope within the window |
|---|---:|---|
| ℚ[x]/(x³−x−1), discriminant −23, signature (1,1) | 8207/16 = 512.9375 | All 1,091 positive-ordinate strip zeros are simple and on the line; conjugates account for the negative ones; no real strip zero. |
| E₋₃₉ (reflection-fixed quartic), signature (2,1) | 5/2 | No strip zeros. |
| E₋₃₉ and H₋₃₉ of degrees 4 and 8 | 3/5 | All strip zeros on the line; no positive-height zero. |
| E₋₈₇ and H₋₈₇ of degrees 6 and 12 | 3/5 | Same; no positive-height zero. |
| E₋₉₅ and H₋₉₅ of degrees 8 and 16 | 3/5 | Same; no positive-height zero. |
| E₋₃₃₅ and H₋₃₃₅ of degrees 18 and 36 | 3/5 | Same; no positive-height zero. |
| E₋₃₈₆₃ and H₋₃₈₆₃ of degrees 61 and 122 | 3/5 | All strip zeros on the line; four distinct positive-ordinate zeros in each field. |
| E₋₅₈₇₉ and H₋₅₈₇₉ of degrees 101 and 202 | 3/5 | All strip zeros on the line; twelve distinct positive-ordinate zeros in each field. |

Here H_D is the Hilbert class field of ℚ(√D) and E_D is H_D fixed by a chosen complex conjugation. At height 3/5 the positive-ordinate zeros in the table are simple for E_D and double for H_D; there is no real strip zero for those pairs. The E_D signatures in order are (2,1), (2,2), (2,3), (2,8), (1,30), (1,50); H_D is totally imaginary with the number of complex pairs equal to the degree of E_D. The independent degree-10 Gaussian ray field note supplies a narrower nonvanishing window for its specified Hecke factor, not a Dedekind RH theorem. Further varying-field windows do not give any fixed field at every height.

Original evidence: [cubic certificate](../height-513-cubic.md), [quartic certificate](../mixed39-window.json), [six pairs in the manuscript source](../../appendices/erh-large-fields-progress/manuscript-additions/sections/mixed-signature-extension.tex), [verification guide](../../VERIFY.md), and [earlier frontier notes](../2026-12-06/frontier.md). The benchmark quartics of discriminants −283 and −6687 identify exact factors, not new all-height results.
