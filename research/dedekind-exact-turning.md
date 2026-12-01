# An exact turning point for shifted Dedekind Jensen polynomials

**Private technical appendix.** Fix a number field \(K\), and write
\(G(z)=\xi_K(1/2+\sqrt z)=\sum\gamma_j z^j/j!\). There are constants
\(c_K>0,n_K\) such that whenever \(n\ge n_K\) and
\[
        1\le d\le c_K n^2(\log\log n)^2 ,
\]
the polynomial \(\sum_{j=0}^d\binom dj\gamma_{n+j}X^j\) has \(d\)
distinct negative zeros. Every implied constant below may depend on \(K\).
The argument uses the classical critical strip, without a zero-density or
critical-line hypothesis. The conclusion concerns growing Taylor shifts.
At shift zero it gives no unbounded-degree assertion.

## The real turning point and the projected barrier

Put \(m=n+1,\ U=\log n,\ \alpha=[K:\mathbf Q]/2,\ \Delta=1/2\). Up to a
nonzero fixed factor write
\[
 F(p)=G(p^2)=(p^2-1/4)A(p)\zeta_K(1/2+p),\qquad
 A(p)=Q^p\prod_j\Gamma(\kappa_j p+\beta_j),\qquad H=A'/A.
\]
Here \(Q>0,\ \kappa_j,\beta_j>0,\ \sum\kappa_j=\alpha\).
Write \(P(p)=2mp/H(p)-p^2\). Choose the large real critical point \(r\)
of \(P\) in a fixed small relative neighborhood of \(n/(\alpha U)\), and set
\(t_*=\sqrt{P(r)},\ u_*=t_*/r\). For existence and uniqueness in this
neighborhood, the equation is
\(rH(r)^2=m(H(r)-rH'(r))\).
Stirling's formula gives \(H(x)=\alpha\log x+O(1)\),
\(H'(x)=\alpha/x+O(x^{-2})\) and \(H''(x)=O(x^{-2})\).
The difference of the two sides changes sign on
\([(1-\epsilon)n/(\alpha U),(1+\epsilon)n/(\alpha U)]\) for each fixed
small \(\epsilon>0\); its derivative is
\(H^2+2xHH'+mxH''\sim H^2\) there. In particular
\[
 r\sim n/(\alpha U),\quad rH(r)/m=1+O(U^{-1}),\quad
 u_*^2=2m/(rH(r))-1=1+O(U^{-1}).
\]
On a fixed complex disk about 1, \(P(rz)/r^2=2z-z^2+O(U^{-1})\),
with all fixed-order derivatives on smaller disks, by Stirling and Cauchy's
estimates. Its first derivative at 1 vanishes exactly.

The genus-zero product for \(G\) gives the identity
\[
 S=G'(r^2)/G(r^2)=\sum_\rho (r^2-\rho)^{-1}
       =[H(r)+O(1/r)]/(2r).
\]
The error comes from the pole-removing polynomial and
\(\zeta'_K/\zeta_K(1/2+r)=O_K(2^{-r/2})\). All zeros \(\rho\), with
multiplicity including the center, belong to the convex closed parabola
\(\Re\rho\le\Delta^2-(\Im\rho)^2/(4\Delta^2)\); equivalently
\(\rho=(a+it)^2,\ |a|\le\Delta\). Gauss–Lucas for finite products and
local convergence transfer this same parabola to every derivative.

Fix a sufficiently small constant \(c_0>0\), chosen below,
\(M=c_0 U\log U,\ h=M/r,\ B=hr^2\). For each conjugate pair put
\(v=\Im\rho/(r^2-\Re\rho)\). The parabola gives \(|v|\ll1/r\)
by maximizing \(2\Delta t/(r^2-\Delta^2+t^2)\).
All linear projections \(\ell(\rho)=h\Re\rho+\Im\rho\) are below \(B\).
The ratio of the pair's contributions to \(h\sum(B-\ell(\rho))^{-1}\)
and to \(S\) is exactly \((1+v^2)/(1-v^2/h^2)\). Real roots have
ratio 1. Thus \(\Phi=\sum(B-\ell(\rho))^{-1}\le
S(1+O(M^{-2}))/h\). The projected derivative bound is
\(\ell(z)\le B-n/\Phi\) for every zero \(z\) of \(G^{(n)}\).
Indeed, for a conjugation-stable finite partial product the majorization
of the projected derivative by the derivative of the projected polynomial
and the real-root barrier give this bound with the finite potential.
Its terms are positive, and Hurwitz passes the bound to \(G^{(n)}\).
The conjugate projection obeys the same estimate. [Ravichandran,
Theorems 1.4 and 5.3](https://arxiv.org/pdf/1609.04187)

Since \(n/S=2mr/H(r)+O(r/U)\asymp r^2\), a derivative zero
\(z=(a+it)^2,\ t\ge0\), satisfies
\[
  2|a|t\ \le\ h(t^2-t_*^2)+O(r/M+M/U).                 \tag{1}
\]
Thus \(t\le r/2\) is impossible for large \(n\), and for
\(r/2<t\le t_*+r/M^2\) one has \(|a|\ll M^{-1}\). Matching the exact
real turning point in (1) avoids an error of order \(r^2/U\) inside the
parentheses.

## Saddles and the exact contour

Write \(\tau=t/r\). For \(u_*+M^{-2}<\tau\le M\) there is a conjugate
pair \(z_\pm=x\pm i s\) of saddles of the phase
\[
    f(z)=m^{-1}\log A(rz)-\log(z^2+\tau^2)
\]
with \(x\asymp1\) and \(s>0\). Use local branches for the logarithms;
their real parts are unambiguous. The saddle equation is
\(P(rz)/r^2=\tau^2\). Near the merger it reads
\[
 P(rz)/r^2=u_*^2-(z-1)^2 K_n(z),\qquad K_n(z)=1+O(U^{-1})
\]
on a fixed small disk, with derivative estimates on a smaller disk.
This follows from the exact vanishing derivative and the analytic estimate
above. The coordinate \((z-1)\sqrt{K_n(z)}\) has an analytic inverse near
zero on a fixed disk, real on the real axis, differing from the identity
after translation by \(O(|z-1|/U)\). Evaluation at
\(\pm i\sqrt{\tau^2-u_*^2}\) gives \(s\asymp\sqrt{\tau^2-u_*^2}\gg1/M\)
for \(\tau\le1+\eta\), for a fixed sufficiently small \(\eta>0\).
For \(1+\eta\le\tau\le M\), apply Rouché to
\[
 rH(rz)/m-\frac1{z-i\tau}-\frac1{z+i\tau}.
\]
The first term differs from 1 by \(O(\log(2+M)/U)\) on fixed small disks
about \(1\pm i\sqrt{\tau^2-1}\). The limiting equation with first term 1
has a uniformly simple zero there, with derivative of modulus
\(\sqrt{1-\tau^{-2}}\) at the zero and uniformly bounded higher derivatives.
Hence \(x=1+O_\eta(\log(2+M)/U)\),
\(s=\sqrt{\tau^2-1}+O_\eta(\log(2+M)/U)\).
Throughout the full range \(s/\tau\gg1/M\).

Take the vertical lines \(\Re p=\pm rx\) and use the Cauchy integral
of \(2pF(p)/(p^2-w^2)^m\), where \(w=a+it,\ |a|\le\Delta\).
Opposite lines give equal contributions by evenness, and opposite
residues give equal contributions under \(p\mapsto-p\). This expresses
\(G^{(n)}(w^2)\) as a nonzero constant times the integral on the positive
line. Horizontal sides vanish on sending their heights to infinity,
by the functional equation, gamma decay and polynomial growth of
\(\zeta_K\) on fixed strips (here \(n\) is fixed during that limit).
On \(p=r(x+iv)\), after dropping nonzero common constants the integrand is
\[
       e^{m f(x+iv)} C(p) D_a(p),\quad
 C(p)=p(p^2-1/4)\zeta_K(1/2+p),\quad
 D_a(p)=\left(1-\frac{a^2+2iat}{p^2+t^2}\right)^{-m}.
\]
Uniformly on this line \(\zeta_K(1/2+p)=1+O(2^{-rx/2})\).
Since \(|p^2+t^2|\gg r^2(1+\tau)\) there, \(|\log D_a|\ll U\);
this also bounds its inverse. On any fixed small disk about either saddle
the same estimates apply with \(\Re(p/r)\) bounded below; Cauchy's estimate
bounds the scaled log derivative by \(O(U)\).

## Control over the whole vertical line

In the merging range \(\tau\le1+\eta\), set \(q=v^2,\ q_0=\tau^2-x^2\).
The Weierstrass product for each gamma factor gives exactly
\[
 \partial_q\Re f(x+i\sqrt q)
 =\frac{q_0-q}{(q-q_0)^2+4x^2\tau^2}-g(q),\qquad
 g(q)=\frac1{2m}\sum_{j,k\ge0}
 \frac{1}{((\kappa_j r x+\beta_j+k)/(\kappa_j r))^2+q}.
\]
Here the sum over \(j\) runs over the fixed gamma factors. Integral
comparison gives \(0<g\ll U^{-1},\ |g'|\ll U^{-1}\) for \(q\ge0\).
Choose \(\eta\) small enough that \(|q_0|<x\tau/2\).
In \(|q-q_0|\le x\tau\) the displayed derivative is strictly decreasing
with slope bounded above by a negative absolute constant, since the
rational term has derivative
\(((q-q_0)^2-4x^2\tau^2)/((q-q_0)^2+4x^2\tau^2)^2\).
Its zero is \(s^2\) by the saddle equation. For \(q>q_0+x\tau\) the
displayed derivative is negative. This proves unique maximal modulus at
\(|v|=s\). Within that first interval the loss in \(\Re f\) is at least
\(c(q-s^2)^2\), and beyond it monotonicity gives a fixed positive loss.
In particular \(\Re f''(x+is)\gg s^2\).

For \(1+\eta\le\tau\le M\), put \(v_0=\sqrt{\tau^2-x^2}\).
Here \(s,v_0\asymp_\eta\tau\) and
\(|s-v_0|\ll_\eta\log(2+M)/U\).
On \(\big||v|-s\big|\le d_0\), for a sufficiently small fixed \(d_0>0\),
the exact real vertical curvature is at most \(-c_\eta\). Indeed at the
limiting saddle the second complex derivative of \(z-\log(z^2+\tau^2)\)
has real part \(1-\tau^{-2}\), the exact second derivative differs
there by \(o(1)\), and third derivatives are uniformly bounded in these
neighborhoods. The latter follow from Stirling for \(\Re z\gg1\)
and the partial fractions above.

For \(d_0\le D_v=\big||v|-s\big|\) and \(|v|\le4M\), use
\[
 |(x+iv)^2+\tau^2|^2=4x^2\tau^2+(v^2-v_0^2)^2.
\]
The difference in log denominator from its value at \(s\) is at least
\(c_\eta\log(1+c_\eta D_v^2)\). This follows by dividing by
\(4x^2\tau^2\), using \(v_0/\tau\gg_\eta1\),
\(\big||v|-v_0\big|\ge D_v(1-o(1))\), and noting that its corresponding
squared quotient at \(s\) is \(O_\eta((\log(2+M)/U)^2)\).
The log gamma gain is at most \(C_KrD_v\) before division by \(m\),
because \(|\Im\psi(\kappa_j r(x+iv)+\beta_j)|\ll1\) uniformly for
real \(v\), by Stirling in the right half-plane. For \(D_v\le\sqrt U\)
this gain per \(m\) tends uniformly to zero. For larger \(D_v\le5M\)
it is at most \(C'_K c_0\log U\), while the log denominator loss is
at least \(c'_\eta\log U\). Choose \(c_0\) small enough that the net
loss is at least half the denominator loss. This controls the entire
intermediate interval; it does not presume unimodality all the way to
\(v=0\) for very large \(\tau\).

On \(|v|\ge4M\) in either range, the gamma gain relative to \(s\)
is at most \(C_K r M\), by \(|\Gamma(X+iY)|\le\Gamma(X)\) and the
same log gamma Lipschitz bound from 0 to \(s\).
The denominator ratio is at least \(c v^2/M\), as its value at the
saddle is \(O(1+\tau)\).
After reducing \(c_0\) further, \(C_KrM\le (m/4)\log(cM)\).
Integration of \((c v^2/M)^{-m}(1+|v|)^3\) now gives an exponentially
small relative tail. The factors \(D_a,C\) cost at most \(e^{O(U)}\)
and polynomial powers of \(r,M,v\) here. This proves localization to
the two saddles on the full infinite contour.

## Gaussian integrals and separation of their moduli

Set \(l=n^{-2/5}\). Off the two \(l\)-neighborhoods the preceding estimates
give integrated loss at least \(\exp(-c n^{1/5}/M^2)\) up to polynomial
factors relative to the peak height. In the merging range use
\(|q-s^2|\ge s\,\big||v|-s\big|\) and \(s\gg M^{-1}\).
Inside each neighborhood, Taylor expansion of the phase has error
\(O(ml^3)=O(n^{-1/5})\) in the exponent, since the third derivatives
are uniformly bounded. The relative variation of \(C D_a\) is
\(O(Ul+2^{-rx/2})\). The local Gaussian has complex quadratic coefficient
\(f''(z_\pm)\) with \(\Re f''\gg M^{-2}\) and \(|f''|\ll1\).
Its full integral is \(\sqrt{2\pi/(m f''(z_\pm))}\) with the right
half-plane branch, of modulus \(\gg n^{-1/2}\); its absolute integral
is \(O(M n^{-1/2})\). Thus each peak equals its leading Gaussian term
with relative error \(O(n^{-1/5}M^2)\). The preceding outer remainders
are negligible even after division by the smaller of the two leading
terms, since \(|D_a|^{\pm1}\le e^{O(U)}\). These estimates use only
elementary Taylor bounds and Gaussian integration, including the
regime where the individual Gaussian is oscillatory.

At \(a=0\) the two leading terms have identical moduli by conjugation.
Write \(p_s=r(x+is)\). Their log modulus difference for general \(a\) is
\[
 \log\left|D_a(p_s)/D_a(\overline {p_s})\right|
       =2a\,\Re\!\left(\frac{it H(p_s)}{p_s}\right)
          +O_K(m/r^2).
\]
The saddle identity \(p_s^2+t^2=2m p_s/H(p_s)\) gives the displayed
linear term. The \(a^2\) linear-log term has equal real parts at the
conjugates and the quadratic Taylor remainder is \(O(m/r^2)\).
On the saddle disks \(\Re H(p_s)\asymp U\) and
\(|\Im H(p_s)|\ll\min(1,s/x)\). The latter follows from Stirling for
large \(s/x\) and integration of \(rH'\ll1\) along the short vertical
segment for small \(s/x\), using the reality at its base. Consequently
\[
 \Re(it H(p_s)/p_s)
  =\tau\,\frac{s\Re H(p_s)-x\Im H(p_s)}{x^2+s^2}
  \gg U s/\tau\gg U/M .
\]
If \(|a|\ge1/M\), the absolute log modulus difference is therefore
\(\gg U/M^2\). This can tend to zero, but it dominates the relative errors
\(O(n^{-1/5}M^2)\) and the discarded tails. The two peaks cannot cancel.
Every derivative zero with \(t_*+r/M^2<t\le Mr\) consequently has
\(|a|<1/M\).

## Jensen conclusion

For \(r/2<t\le Mr\) we have \(|a|\ll M^{-1}\) by (1) and the saddle
estimate. At \(t>Mr\) the inherited parabola gives \(|a|\le\Delta\).
All zeros of \(G^{(n)}\) therefore lie in the sector about the negative
real axis of half-angle \(C_K/(Mr)\). The function has order at most
\(1/2\), no zero at 0, and infinitely many zeros, so its genus-zero
product normalized at 0 has strictly positive coefficients (group
conjugates). The Chassé sector theorem gives hyperbolicity for degrees
up to the reciprocal squared sine of that angle. In a slightly larger
sector one can vary every coefficient of a finite real subproduct
of degree at least \(d\) in a real neighborhood. Multiplication by the
remaining factor maps the first \(d+1\) coefficients invertibly and
triangularly. The corresponding Jensen polynomial is interior to the
hyperbolic set, hence has simple roots. Its coefficients have one sign,
so the roots are negative. Since \(Mr\asymp_K n\log\log n\), this proves
the assertion. [Griffin et al., Lemmas 5.1–5.2, citing
Chassé](https://arxiv.org/pdf/1910.01227#page=12)

No estimate here excludes off-line zeros of \(G\). In particular, a
stronger estimate for \(t\gg rU\log U\) would require new contour
control or other information to improve this proof's final sector.

## The level-23 relative factor

The same degree bound applies to \(G_{23}(z)=\Lambda_{23}(1/2+\sqrt z)\),
where \(F_0=\mathbf Q(\alpha)\) with \(\alpha^3-\alpha-1=0\) and
\(L_{23}(s)=\zeta_{F_0}(s)/\zeta(s)=L(s,\eta(z)\eta(23z))\).
This is the entire relative factor attached to the dihedral weight-one
form. Its completion is real, even about \(1/2\), of order one, and
has its zeros in the critical strip by its Euler product and functional
equation. Its Dirichlet series and logarithmic derivative on \(\Re s\)
large have the same exponentially small tails used above (the
coefficients are bounded by the divisor function and those of the
logarithmic derivative by \(2\Lambda(n)\)). In the formulas for \(F\)
and \(H\), take \(A(p)=(\sqrt{23}/(2\pi))^p\Gamma(p+1/2)\) and omit
\(p^2-1/4\). Thus \(\alpha=1\); the error \(O(1/r)\) in the formula
for \(S\) is now exponentially small. The Cauchy amplitude is
\(C(p)=pL_{23}(1/2+p)\). The real turning point, the contour arguments
and the sector criterion carry over with these substitutions, giving
\(d\le c_{23}n^2(\log\log n)^2\) for sufficiently large \(n\).
[Level-23 weight-one form and its Artin representation](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/1/b/a/)
