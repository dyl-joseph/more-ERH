# Independent audit of the finite-height certificate

Reviewed 30 November 2026 against
`analytic_methods_finite_rh_certificate.py` and its JSON, together with the
integer interval helpers. The certificate was not rerun during this audit;
the root agent is performing the final rerun of the packaged copy.

## Mathematical identity and consequences

With s=1/2+delta+i*tau and u=log(t), the split Mellin identity gives

    Im Lambda(s) = 2 integral_1^infinity
        t^(-1/2) F(t) sinh(delta*u) sin(tau*u) dt.

Thus the continuous quotient by delta*tau has weight

    W = 2 t^(-1/2) [sinh(delta*u)/delta] [sin(tau*u)/tau].

The limiting values at delta=0 and tau=0 are used. For parameters bounded
in absolute value by 1/2, the uniform absolute bound |W|<=2 log(t) supplies
an integrable majorant against sum n exp(-a*n*t). It justifies continuity
through both axes and all differentiations used on the critical line.

For 1<=t<=T, with (log T)^2<24, the elementary sinh and sinc bounds give

    A = 2 t^(-1/2) u^2 (1-u^2/24) <= W <= 2u(1-1/t) = B.

Both A and B are nonnegative, A<=B, and B<=10 since log T<5. This works
uniformly in both signs of delta and tau. Consequently the signed lower
envelope is min(A*F, B*F), including intervals where F changes sign.

Strict positivity of the integrated quotient H implies that no zero can
have both delta and tau nonzero. The separate real-axis certificate excludes
tau=0. On delta=0 the completed factor is real and

    d/dtau Lambda(1/2+i*tau) = -tau H(0,tau).

Hence it strictly decreases for positive tau<=1/2. Positive central values
and the certified endpoint signs give one zero in each of the eight negative
endpoint factors and none in the other 42. These roots are simple within
their individual holomorphic factors. They need not have distinct heights
across different factors; field-level counts must therefore use multiplicity.

## Error estimates checked independently

Write M0=sum d(n) exp(-a*n) and M1=sum d(n) exp(-a*n)/n.

For the finite envelope g_N=min(A*F_N,B*F_N), its almost-everywhere derivative
has weighted variation bounded by

    integral_1^T t |g_N'(t)| dt <= 10 M0 + (123/a) M1.

Indeed t|A'|<113, t|B'|<12, and A,B<=10. Also
integral|F_N|<=M1/a and integral t|F_N'|<=M0+M1/a.
At a zero or switch of the envelope, continuity and absolute continuity
permit the same almost-everywhere estimate. The midpoint error on the
geometric mesh of ratio 1+1/m is at most this variation divided by 2m.

The finite Fourier comparison is bounded by

    (2/a^2) q0^(N+1) / ((N+1)(1-q0)).

This follows from Lipschitz constant B<=2 log(t), the coefficient bound
|a(n)|<=n, log(t)<=t-1, and exact integration to infinity.

The full quotient tail beyond T has absolute value at most

    2 (log(T)/a + 1/(a^2*T)) qT/(1-qT).

Integration by parts and 1/t<=1/T give this bound term by term; no positivity
or small-angle claim is used beyond T.

For the endpoint critical value, w(t)=2 t^(-1/2) cos(log(t)/2), so
|w|<=1+1/t and t|w'|<=2. Its weighted variation is therefore at most
2 M0+3 M1/a, its Fourier error at most (2/a)q0^(N+1)/(1-q0), and its tail
at most (1+1/T)qT/(a(1-qT)). All three formulas match the implementation.

## Arithmetic enclosure audit

The interval operations round every endpoint outward using integer floor and
ceiling. Machin's formula, alternating arctangent/cosine/exponential series,
square roots, and the small-log series provide valid enclosures. Repeated
squaring extends exp(-x) to positive x. The geometric grid and its logarithms
are enclosed independently, and both contain their exact mathematical values.

The fixed-point coefficient error is at most 2/B, the q error at most 2/B,
and each Horner rounding contributes at most 1/B. The uniform error

    [3(N+1)+2 sum_(n=0)^N n^2+1]/B

is conservative. It also covers negative coefficients, since floor rounding
is downward for both signs. The piecewise choice of envelope branch is safe;
when the F interval crosses zero, the interval minimum encloses both branches.
All Fourier and quadrature errors refer to the true truncated series F_N,
not to its rounded coefficient approximation.

## Recorded numerical margins

The final JSON records 9213 cells, T=100.0178588688..., and N=256.
The smallest quotient lower bound is 2.4114160335... at character48.
The smallest endpoint separation from zero is 0.0769708743..., also at 48.
Negative endpoint characters are 11, 23, 24, 31, 33, 40, 43, 48.

No sign, normalization, tail, convergence, or rounding error was found.
The closed-strip factor assertion is for completed Lambda_j; finite L_j has
its trivial zero at s=0. Dedekind-zeta statements should refer to nontrivial
zeros in the open critical strip and use separately checked base factors.


## Postscript — 30 November 2026: later disjoint zero brackets

The audit above covered the original finite-height quotient and endpoint
certificate. Its caution about potentially coincident heights describes that
audit's scope at the time. A later certificate,
`analytic_methods_zero_brackets_certificate.py/json`, encloses each of the eight
positive-height roots in a separate open rational interval. The root agent
independently audited its second-derivative midpoint error estimate and the
sign/bracket argument; this is a later review, not a claim that the original
quotient audit already checked those brackets.

The recorded intervals are:

| Character | Open height interval |
| --- | --- |
| 40 | (1/4, 13/50) |
| 24 | (31/100, 159/500) |
| 23 | (159/500, 323/1000) |
| 11 | (323/1000, 33/100) |
| 33 | (35/100, 36/100) |
| 43 | (36/100, 37/100) |
| 31 | (43/100, 44/100) |
| 48 | (44/100, 45/100) |

These disjoint open intervals supersede the earlier absence of a height-
separation result. Combined with the already established per-factor simplicity
and the nonvanishing of the base factors in this height range, the paper now
concludes that the eight positive-height zeros are distinct and simple for
zeta_E, and each has multiplicity exactly two for zeta_H. The negative-height
zeros follow by conjugation. These new bracket computations and the field-level
analytic identifications are not instantiated in the Lean `FiniteHeight` module.
