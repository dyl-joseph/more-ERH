# Explicit positive-heat bounds at level 23

Let \(q=2\pi/\sqrt{23}\), \(f(z)=\eta(z)\eta(23z)\), \(\Lambda(s)=q^{-s}\Gamma(s)L(s,f)\), and \(K(u)=e^{u/2}f(ie^u/\sqrt{23})\). For real \(l\) define
\[
 H_l(z)=\int_{\mathbb R}K(u)e^{l u^2} e^{izu}\,du.
\]
The original height is \(z=t\) at \(s=1/2+it\). The explicit conclusions in this convention are

1. For \(0<l\le1/8\), every zero with \(|\Re z|\ge q e^{2/l}+2\) is real and simple.
2. Every zero is real for \(l\ge 1/8-2\cdot10^{-13}\). Thus the level-23 de Bruijn–Newman constant is at most \(1/8-2\cdot10^{-13}\).

The second conclusion uses zero motion on a compact positive-time interval and the first conclusion. The small gain is explicit. Neither statement locates all zeros at time zero. A general effective high-ordinate argument with an unspecified field-dependent constant is also present in [the previous heat-tail note](erh-global-review/frontiers/positive-heat-tail.md).

## Two saddle terms

The real even positive kernel and eta inversion give \(H_0(z)=\Lambda(1/2+iz)\), \(\Lambda(s)=\Lambda(1-s)\), and \(H_l\) is real on the real axis. The initial strip is \(|\Im z|\le1/2\) by the Hecke Euler product. The de Bruijn strip contraction gives \(|\Im z|^2\le\max(1/4-2l,0)\) for forward time, and the same contraction applies starting at any real time with a known strip. This normalization follows directly from \(\partial_l H_l=-\partial_z^2H_l\). [de Bruijn, *The roots of trigonometric integrals*, Theorem 13](https://doi.org/10.1215/S0012-7094-50-01720-0) · [Dobner, extended Selberg class and time conventions](https://arxiv.org/abs/2005.05142)

Write \(z=t+iy\), \(\sigma=1/2-y\), \(s=\sigma+it\). It suffices to consider \(t>0,\ 0\le\sigma\le1\). Let \(d\mu_l(h)=(4\pi l)^{-1/2}e^{-h^2/(4l)}dh\), and
\[
 D_l(s)=\int_0^\infty\Lambda(s+h)\,d\mu_l(h).
\]
Gaussian integration and evenness give \(H_l(z)=D_l(s)+\overline{D_l(1-\sigma+it)}\). All integrals converge absolutely by the double-exponential real tails of \(K\).

Put \(b=\log(t/q)\), \(V=b+i\pi/2\), \(C=q^{-1/2-it}\Gamma(1/2+it)e^{lV^2}\), and assume \(lb\ge2\), hence \(b\ge16\). We prove
\[
 |D_l(s)-C e^{(\sigma-1/2)V}|<0.86|C|e^{(\sigma-1/2)b}. \tag{1}
\]
The reference term is the *whole* Gaussian integral of \(q^{-1/2-it}\Gamma(1/2+it)e^{(\sigma-1/2+h)V}\). Relative to its modulus the integrated absolute magnitude over any \(h\)-set is at most \(e^{l\pi^2/4}<1.37\) times the probability of that set under the normal law of mean \(2lb\) and variance \(2l\).

**The central strip.** The function \(\Lambda(v)e^{-i\pi v/2}/(v+3)\) has modulus at most \(\sqrt{2\pi}q^{-3/2}\zeta(3/2)^2<23\) on both edges of \(-1/2\le\Re v\le3/2\). On the right use the absolutely convergent series, \(\Gamma(3/2+it)=(1/2+it)\Gamma(1/2+it)\) and the exact modulus of \(\Gamma(1/2+it)\). On the left use the functional equation and compare \(|1/2+it|\) with \(|5/2+it|\). Phragmén–Lindelöf gives the same bound throughout: \(\Lambda\) is bounded there by its positive Mellin integral on vertical lines, and the exponential multiplier has only exponential growth in height. Hence for \(0\le h\le3/2-\sigma\), \(|\Lambda(s+h)|\le24t e^{-\pi t/2}\). Since \(1<q<4/3\) and \(|\Gamma(1/2+it)|\ge\sqrt\pi e^{-\pi t/2}\), the integrated contribution in this range, divided by the reference modulus, is at most
\[
 24 q^{3/2}e^{\pi^2/32}/\sqrt\pi\cdot e^{(3/2-lb)b}
  <35 e^{-b/2}<.012 .
\]

**Moderate \(h\).** For \(x\ge0\), \(|\psi(x+it)-\log(x+it)|\le\pi/(2t)\): compare the defining sum for the digamma function with the integral of \(1/(x+it+v)\), bounding the discrepancy by the integral of the absolute first derivative. Also \(|\log(x+it)-\log(it)|\le x/t\). For \(0\le h\le U=t^{1/4}\), integration in \(x\) from \(1/2\) to \(\sigma+h\) therefore gives
\[
 \left|\log\frac{\Gamma(s+h)}{\Gamma(1/2+it)}
       -(\sigma+h-1/2)\log(it)\right|
 \le (h+1)(h+3)/t < 2/\sqrt t .
\]
The multiplicative error is less than \(3/\sqrt t<.0011\). The tilted normal has mean \(2lb\ge4\) and standard deviation \(\sqrt{2l}\le1/2\). Its probabilities below 2.5 and 3 are respectively less than .0015 and .027, by \(\mathbb P(Z<-k)\le e^{-k^2/2}/(k\sqrt{2\pi})\). For \(3/2-\sigma\le h<2.5\) the actual Dirichlet factor has modulus at most \(\zeta(3/2)^2<9\). The relative bound on this range for the actual integral, plus the entire reference integral over \(h<2.5\), is \(1.37(.0015)(1+9(1+.0011))<.021\). For \(2.5\le h<3\), \(|L-1|\le\zeta(5/2)^2-1<1.1\) by the integral test from 2. This range costs at most \(1.37(.027)(1.1+.0011\cdot2.1)<.041\). For \(3\le h\le U\), \(|L-1|\le \zeta(3)^2-1\le(1+1/8+1/8)^2-1=9/16\). This costs at most \(1.37(9/16+.0011\cdot25/16)<.774\).

**Large \(h\).** For \(h\ge U\), \(U\ge e^4\), \(t\le h^4\), and integration of the same digamma bound gives
\[
 |\Gamma(s+h)/\Gamma(1/2+it)|
 \le \exp\{(h+1)(\log(t+h+2)+2/t)\}\le e^{h^2/2}.
\]
The Euler series is bounded by \(3\), and \(q>1\). After division by the reference modulus the tail is bounded by \(10 e^{-U^2/(16l)}\): use \(e^{-h^2/(4l)}e^{h^2/2}\le e^{-h^2/(8l)}\), \(e^{(\sigma-1/2)b+l b^2-l\pi^2/4}>1\), and the Gaussian tail bound. The reference integral itself above \(U\) has relative size at most \(1.37e^{-U^2/(16l)}\), since \(2lb<U/2\). Adding the estimates proves (1).

## Counting a full cell

Let \(\psi_l(t)=\arg C=\Im\log\Gamma(1/2+it)-t\log q+l\pi b\). The digamma estimate gives \(\psi_l'(t)\ge b-3/t>15\). From (1),
\[
 \frac{H_l(t+iy)}{2|C|e^{-i\pi y/2}}
   =\cos(\psi_l(t)+iyb)+E,\qquad |E|<.86\cosh(yb)
\]
uniformly on \(|y|\le1/2\). Consider a complete cell \(n\pi\le\psi_l(t)\le(n+1)\pi,\ |y|\le1/2\) inside \(lb\ge2\). On the vertical sides the comparison cosine has modulus \(\cosh(yb)\), and on the horizontal sides its modulus is at least \(\tanh(b/2)\cosh(yb)>.99\cosh(yb)\). The straight boundary homotopy therefore avoids zero. The nonvanishing normalizing factor has winding zero; the continuous map \((t,y)\mapsto(\psi_l(t),yb)\) is orientation preserving, so the cosine winds once, its simple zero at \((n+1/2)\pi\) lying inside. The argument principle gives exactly one zero counted with multiplicity for \(H_l\), and reality forces it to be real. Each cell has width \(<1\). Every \(t\ge q e^{2/l}+2\) is in such a cell (or a zero-free boundary); de Bruijn's strip rules out any zeros beyond its horizontal edges.

## All heights for a time strictly below \(1/8\)

Set \(l_0=3/25,\ l_1=49/400,\ R=e^{17}\). On this interval \(q e^{2/l}+2<R\). All nonreal zeros have \(|\Re z|<R\), and there are always at least \(4R\) real zeros \(r\in[R,2R]\): there \(\psi_l'(t)>16\), so there are at least \(16R/\pi-2>4R\) complete cells. Let \(W(l)\) be the square of the largest positive imaginary part, with value zero when all zeros are real. The strip contraction gives \(W(l)\le1/4-2l\) and \(W\) is nonincreasing. If \(W(l_1)\le1/400\), every zero is real by time \(l_1+1/800<1/8-2\cdot10^{-13}\).

Otherwise \(W\ge1/400\) throughout \([l_0,l_1]\), and its maximum is realized in a compact set. For a simple zero \(\rho=x+iy\) attaining this maximum, the heat equation and the even Hadamard product give
\[
 \rho'=H_l''(\rho)/H_l'(\rho)
       =2\sum_{\omega\ne\rho}\frac1{\rho-\omega}.
\]
Each \(H_l\) is an even real entire function of order at most one, by its double-exponential Fourier kernel (\(\log\max_{|z|\le v}|H_l(z)|=O_l(v\log(2+v))\)); its symmetric product has no nonconstant exponential factor. The logarithmic derivative sum is taken in opposite-root pairs, and its imaginary parts converge absolutely because the zeros lie in a fixed strip. Every summand has nonpositive imaginary part at a top zero. Keep its conjugate and all the real zeros \(r\in[R,2R]\). This gives
\[
 (y^2)' \le -2-\sum_{r\in[R,2R]}\frac{4y^2}{(x-r)^2+y^2}
 \le -2-\frac4{1000R}.
\]
Indeed \(|x-r|\le3R,\ y^2\le1/4\). The same bound holds for the upper derivative of the maximum whenever all its maximizing branches are simple.

For the integration across collisions, zeros of height at least \(1/40\) in the compact box have only finitely many collision times on the compact time interval. Locally this follows from Weierstrass preparation: at a root of multiplicity \(m\), after spatial scaling by \(\sqrt h\) and normalization by \(h^{m/2}\), the equation at time \(l+h\) has leading polynomial proportional to the Hermite polynomial \(H_m(w/2)\), with simple roots. This follows by substituting the heat equation in the convergent joint Taylor series. The local discriminant is consequently not identically zero. A finite compact subcover proves the assertion; continuity of the maximizing height follows from local continuity of polynomial roots and the uniform high tail. Between collision times the maximum of the finitely many local analytic branches obeys the differential inequality. Integration and continuity yield
\[
 W(l_1)\le 1/4-2l_1-4(l_1-l_0)/(1000R).
\]
A final strip contraction proves reality by time
\[
 l_1+W(l_1)/2\le1/8-\frac4{800000e^{17}}<1/8-2\cdot10^{-13}.
\]
No critical-line zero counts or assumptions about the initial unknown zeros enter this calculation.

## Uniform corollary for the other six eta factors

Both thresholds hold, with the same time constants, for \(f(z)=\eta(az)\eta(bz)\) in the seven cases
\[
 (a,b)=(1,23),(2,22),(3,21),(4,20),(6,18),(8,16),(12,12),
 \qquad q=2\pi/\sqrt{ab}.
\]
In particular this covers the primitive relative factors associated to the mixed quartics at levels \(63,80,128,144\). It gives no bound for additional factors of their full zetas by itself. These forms have the same even real functional equation, positive double-exponential Mellin kernel, Hecke bound \(|a_n|\le d(n)\), and initial zero strip.

Only the numerical conductor rescaling requires a check. In all seven cases \(1/2<q<4/3\). Keep the exact central-strip Phragmén–Lindelöf bound \(9\sqrt{2\pi}q^{-3/2}\) and \(|s+h+3|\le1.01t\) for \(0\le h\le3/2-\sigma\). Upon dividing by the reference modulus, \(t q^{1/2}q^{-3/2}=e^b\); the central error is at most \(1.01\cdot9\sqrt2 e^{\pi^2/32}e^{-b/2}<18 e^{-b/2}<.007\). The range \(b\ge16\) gives \(3/\sqrt t<.0015\). The three moderate errors are now less than \(.021,.042,.775\), respectively, and their sum with the central and large tails is less than \(.86\). In the upper tail \(U=t^{1/4}>45\) and \(q^{-h}\le2^h\). Its extra exponential is absorbed because
\[
 (h+1)(4\log h+\log3+.001)+h\log2<h^2/2\qquad(h\ge45).
\]
The remaining fixed factor \(q^{1/2-\sigma}\le\sqrt2\) fits the displayed tail bound. Thus the cell argument applies without any phase or root-number change. On \([3/25,49/400]\) the same \(R=e^{17}\) works for every conductor, and \(\psi_l'>16\) throughout \([R,2R]\). This proves both conclusions for the seven primitive factors.

## A bound uniform in the conductor

More generally let \(f\) be a normalized primitive holomorphic cuspidal Hecke eigenform of weight one and level \(N\), with real Fourier coefficients satisfying \(|a_n|\le d(n)\) and centered real even completion (root number \(+1\)). This includes the dihedral factors with these hypotheses. Put
\[
 q=2\pi/\sqrt N,\quad M=100+2|\log q|,\quad R_N=e^{19}+10^4M^2+3.
\]
For \(0<l\le1/8\), every zero at \(|\Re z|\ge\max(qe^{2/l},10^4M^2)+2\) is real and simple. At *all* heights the corresponding upper bound is
\[
 \Lambda_{\rm DB}(f)\le\frac18-\frac1{200000 R_N}.
\]
In particular its improvement over \(1/8\) is \(\gg(1+\log N)^{-2}\) with an absolute implied constant.

The Mellin kernel need not be positive. It is real and even, and has double-exponential tails by cuspidality and Fricke inversion, which gives the same absolute convergence and order bounds. The central-strip proof only requires these facts and the absolutely bounded Dirichlet series on the right edge. In particular its normalized central error bound \(18e^{-b/2}\) remains independent of \(q\).

For the gamma approximation set \(U=\sqrt t/100\), assume \(t\ge10^4M^2,\ b=\log(t/q)\ge2/l\), and observe \(U\ge M\ge100\). On \(0\le h\le U\), the logarithmic gamma error is at most \((U+1)(U+3)/t<.00011\). This is smaller than the moderate-range error used above. When \(h\ge U\), \(t\le10^4h^2\) and \(|\log q|\le h/2\); hence
\[
 (h+1)(\log(t+h+2)+2/t)\le h^2/2,\qquad q^{-h}\le e^{h^2/2}.
\]
After multiplying the gamma and conductor bounds by \(e^{-h^2/(4l)}\) one obtains at most \(e^{-h^2/(8l)}\). The extra constant \(q^{1/2-\sigma}\) in the relative bound is at most \(e^{U/4}\), so the large tail still contributes less than .001. Also \(2lb\le(\log t+|\log q|)/4<U/2\), as follows on inserting \(t=10^4U^2\). Thus the total relative error stays below .86 and the full cell proof applies. Finally \(q\le2\pi\), whence \(q e^{2/l}+2<R_N\) throughout the same positive time interval \([3/25,49/400]\), and \(\psi_l'>16\) on \([R_N,2R_N]\). The previous derivative inequality and integration apply with \(R_N\) in place of \(e^{17}\). If a form has a central zero, include it with its multiplicity in the Hadamard product; its contribution to the top-zero inequality is nonpositive. The bound concerns the heat deformation of the primitive factor rather than a heat deformation of a product of completions.

## A vanishing upper bound as the level grows

Under the hypotheses of the preceding section suppose \(A=\log(1/q)=\log(\sqrt N/(2\pi))\ge400\). Then
\[
 \boxed{\quad\Lambda_{\rm DB}(f)\le 50/A
 =100/\log(N/(4\pi^2)).\quad}
\]
At time \(l=50/A\), all zeros are real **and simple**. The strip theorem gives reality thereafter. Dobner's lower bound \(\Lambda_{\rm DB}\ge0\) applies to these primitive nonconstant Selberg-class functions (his positive rescaling of spectral variable changes the time by a positive factor). Thus along each such sequence \(N\to\infty\), the actual heat constants tend to zero. This is a statement about a sequence of functions; it gives no zero-time reality assertion for a fixed member. [Dobner, extended Selberg-class theorem](https://arxiv.org/abs/2005.05142)

**Conductor-dependent saddle.** Keep \(0<l=50/A\le1/8,\ t\ge0\). Solve for \(h_*\ge100\) from
\[
 z_*=1/2+h_*+it,\qquad V=\log(z_*/q)=b+i\omega,\qquad h_*=2lb .
\]
The right-hand side exceeds 100 at \(h_*=100\), grows only logarithmically as \(h_*\to\infty\), and has derivative at most \(2l/(1/2+h_*)<1\). The solution is unique and smooth. In particular \(b\ge400\), and \(0\le\omega<\pi/2\). Define
\[
 C(t)=q^{-1/2-it}\Gamma(z_*)\exp\{-h_*\log z_*+lV^2\}.
\]
The whole Gaussian integral of the tangent model \(q^{-s-h}\Gamma(z_*)z_*^{s+h-z_*}\) equals \(C e^{(\sigma-1/2)V}\). The normalized absolute measure of this tangent model on any \(h\)-set is bounded by \(e^{l\omega^2}<1.37\) times the probability under \(h=h_*+w,\ w\sim N(0,2l)\).

**Error at every ordinate.** For real \(\xi=\sigma-1/2+w\) put \(x_{\min}=\min(\Re z_*,\Re(z_*+\xi))\). When this is positive,
\[
 |\,\log\Gamma(z_*+\xi)-\log\Gamma(z_*)-\xi\log z_*\,|
 \le (|\xi|+\xi^2/2)/x_{\min}. \tag{3}
\]
Indeed the sum-integral comparison bounds \(|\psi(v)-\log v|\) by
\(\int_0^\infty |v+x|^{-2}dx\le1/\Re v\), also at \(t=0\). Integrate this estimate and the derivative of \(\log v\) along the segment.

For \(|w|\le4\), \(x_{\min}\ge96\), \(|\xi|\le4.5\), and (3) is \(<.153\). Here \(\sigma+h\ge96\), so \(|L(s+h)-1|<3\cdot 2^{-94}\) by the divisor bound. Integration against the normalized tangent absolute measure shows this region contributes less than \(.24\) to the relative approximation error.

For \(|w|>4\) and \(\sigma+h\ge3/2\), (3) is at most \((2/3)|\xi|+\xi^2/3\le (2/3)w^2\). The Euler series is bounded by 9. The original integral in this region contributes less than .001 in relative units: for \(Z\sim N(0,2l)\), the quantity \(\mathbb E[e^{(2/3)Z^2}\mathbf1_{|Z|>4}]\) is bounded by \(\sqrt{3/2}\) times the tail beyond 4 of a centered normal of variance \(3/8\). The omitted tangent tail over all \(|w|>4\) contributes less than .001 as well.

The remaining original range is \(0\le h<h_c=3/2-\sigma\). The central-strip bound gives
\[
 |\Lambda(s+h)|\le 120q^{-3/2}|\Gamma(3/2+it)| .
\]
The ratio follows from \(|s+h+3|/|1/2+it|\le9\) and the exact half-integer gamma modulus, and is valid down to \(t=0\). At \(h=h_c\), one has \(\xi=1-h_*\) and (3) is at most \((h_*^2-1)/3\). Comparing this single boundary value with the tangent normalization gives the relative bound on this entire central range
\[
 120 \exp\{l\omega^2+h_cb-lb^2+(h_*^2-1)/3\}<.001.
\]
To check it use \(h_cb-lb^2=-(h_*^2-2h_c h_*)/(4l)\), \(h_c\le1.5,\ h_*\ge100,\ 4l\le1/2\). The original centered Gaussian has mass at most one on this interval. Together the bounds establish (1) for every \(t\ge0,\ 0\le\sigma\le1\), with .25 in place of .86.

**Global winding.** Take the continuous phase \(\psi(t)=\arg C(t)\) with \(\psi(0)=0\). Implicit differentiation gives
\[
 h_*'=\frac{2lt}{|z_*|^2-2l\Re z_*},\qquad |h_*'|<.003.
\]
Since \(2lV-h_*=2il\omega\), differentiating \(\log C\) shows
\[
 |\psi'(t)-b|
 \le |h_*'+i|
   \left(\frac1{\Re z_*}+\frac{2l|\omega|}{|z_*|}\right)<.02 .
\]
Thus \(\psi\) increases to infinity, starting from zero. The sum of the two model terms for \(H_l(t+iy)\) is \(2|C|e^{-iy\omega}\cos(\psi(t)+iyb)\); its relative error envelope is \(.25\cosh(yb)\). Every positive cell starting from \([0,\pi]\) in phase winds once by the earlier argument. The boundary at \(t=0\) is zero-free as well. Conjugation, evenness and the de Bruijn strip exhaust the zeros, proving the stated conductor bound.

**Mixed quartic example.** Let \(p\equiv 7\pmod8\) be prime. Since \(\mathbb Z[i]\) has class number one and \(p\) is inert, the ring class group of conductor \(p\) is the cyclic group
\[
 \mathbb F_{p^2}^{\,*}/(\mathbb F_p^{\,*}\langle i\rangle)\cong C_{(p+1)/2}.
\]
An order-four character exists and has exact conductor \(p\) (the only lower divisor, 1, has trivial class group). Its induction is an irreducible dihedral degree-two Artin representation of conductor \(4p^2\), with real Fourier coefficients and root number \(+1\). The latter also follows from Poisson inversion for the binary quadratic theta series of discriminant \(-4p^2\): the adjugate of each two-dimensional Gram matrix is integrally equivalent to that matrix, giving the same positive inversion sign to all class theta series. Complex conjugation acts by inversion. In the dihedral order-eight quotient, let \(E_p\) be the quartic field fixed by complex conjugation. On its four cosets conjugation fixes two, giving signature \((2,1)\). The permutation representation is the direct sum of the trivial character, a quadratic character trivial on the chosen reflection, and the two-dimensional induction. Thus for the real quadratic subfield \(M_p\) one has \(\zeta_{E_p}/\zeta_{M_p}=L(f_p,s)\), with equality also at ramified primes by the Artin formalism. The relative heat constants satisfy \(0\le\Lambda_{\rm DB}(f_p)\le50/\log(p/\pi)\) as soon as \(\log(p/\pi)\ge400\). These mixed quartics have unbounded conductor.

## Asymptotic coefficient of the large-level bound

For the same family, one can sharpen the asymptotic statement to
\[
 \limsup_{N\to\infty}\Lambda_{\rm DB}(f)\log N\le1 .
\]
Precisely, for each fixed \(c>1/2\) there is an \(N_c\) so that at \(l=c/A\), \(A=\log(\sqrt N/(2\pi))\), every zero is real and simple whenever \(N\ge N_c\). The threshold \(N_c\) here is unspecified; the preceding \(c=50\) result has a stated numerical threshold. All constants in the following argument can depend on \(c\), and are independent of \(t,N,f\).

Choose \(0<\delta<\min(1/4,(c-1/2)/4)\). As before there is a unique smooth saddle \(H\ge2c\) satisfying \(z_*=1/2+H+it\), \(V=\log(z_*/q)=b+i\omega\), \(H=2lb\). Existence and uniqueness on this range hold for large \(A\), by the derivative bound and since \(|z_*|>1\) at the lower endpoint. In particular \(b\ge A\). On \(\Re s\ge 1+\delta\), the Euler product with local roots of modulus at most one bounds \(|L|,|1/L|,|L'/L|\) by constants depending only on \(\delta\). The weight-one Satake bound holds for the forms in question.

Use \(C(t)\) defined in the preceding section with \(h_*=H\). The main term at real abscissa \(\sigma\) now retains the bounded arithmetic factor and the exact change of gamma:
\[
 M_\sigma=C(t)e^{dV}\,B_d(t),\qquad
 B_d(t)=\frac{\Gamma(z_*+d)}{\Gamma(z_*)z_*^d}L(z_*+d),\qquad d=\sigma-1/2 .
\]
For \(|d|\le1/2\) one has \(0<k_c\le|B_d|\le K_c\), and \(B_d/B_0=1+O_c(|d|)\) as \(d\to0\), uniformly in \(t\). This follows from (3), its logarithmic derivative estimate, the absolutely convergent Euler product, and \(\Re(z_*+d)\ge2c>1+\delta\).

We claim, writing \(d_+=|\sigma-1/2|\), that
\[
 D_l(\sigma+it)=M_\sigma+o_c(1)\,|C(t)|e^{d_+ b}, \tag{4}
\]
uniformly on \(0\le\sigma\le1,\ t\ge0\) as \(A\to\infty\). In the region \(h=H+w\), \(|w|\le l^{1/4}\), the gamma ratio after factoring \(z_*^w\) and the Dirichlet ratio to \(L(z_*+d)\) are \(1+O_c(l^{1/4})\); the entire segment lies in \(\Re s\ge1+\delta\). Integrate against the tilted normal. On the remaining region \(\sigma+h\ge1+\delta\), the ratio to the tangent integrand is \(O_c(\exp(C_c(1+w^2)))\) by (3), while the normal probability density is proportional to \(e^{-w^2/(4l)}\). The integrated tail is \(O_c(e^{-1/(10\sqrt l)})\), after increasing \(A\); the same bounds the tangent tail. These errors even have the individual envelope \(|C(t)|e^{db}\).

For the complementary original range \(0\le h<1+\delta-\sigma\), the Phragmén–Lindelöf argument on \(-\delta\le\Re v\le1+\delta\) gives \(|\Lambda(s+h)|\ll_\delta q^{-(1+\delta)}|\Gamma(1+\delta+it)|\). Here divide by \((3+v)^{1/2+\delta}\), using Stirling at both vertical boundaries and bounded-height continuity. Normalize by \(|C|e^{d_+ b}\), corresponding to \(\sigma_+=1/2+d_+\). Applying (3) at \(1+\delta+it\) gives log upper bound
\[
 O_c(1)+(1+\delta-\sigma_+)b-Hb/2+O_c(H^2).
\]
Since \(H^2=2lHb\), \(H\ge2c\), and \(l\to0\), this is \(\le-\epsilon_c b\) uniformly for some \(\epsilon_c>0\). The original Gaussian has mass at most one. This proves (4); using the larger envelope here is essential.

Choose \(K>1\) fixed with \(e^{2K}>4K_c/k_c\). For \(K/b\le |y|\le1/2\), the primary terms at \(\sigma=1/2\pm y\) in (4) have magnitudes differing by a factor of at least \(k_c e^{2K}/K_c>4\), so their sum with the errors cannot vanish for large \(A\). For \(|y|\le K/b\), both \(B_{\pm y}/B_0\) tend uniformly to one. Therefore the normalized transform is
\[
 \frac{H_l(t+iy)}{2|CB_0|e^{-iy\omega}}
 =\cos(\psi(t)+iyb)+o_c(1)\cosh(yb),
 \qquad\psi(t)=\arg(C(t)L(z_*)).
\]
The previous logarithmic differentiation and the uniform Euler bound for \(L'/L\) give \(\psi'=b+O_c(1)>0\). The phase starts at zero because \(L(1/2+H)>0\) on the real Euler-product interval. Use phase cells with top and bottom \(y=\pm K/b(t)\). Their cosine has modulus at least \(\tanh(K)\cosh(yb)\) on those boundaries; the vertical edges have modulus \(\cosh(yb)\). The winding argument gives one real simple zero in every positive cell, hence globally. Letting \(c\downarrow1/2\) proves the limsup statement. This argument does not determine a matching positive lower bound.

## Hybrid subconvexity for the Gaussian quartic family

For the mixed quartics above there is a sharper numerical coefficient:
\[
 \limsup_{\substack{p\to\infty\\p\equiv7\bmod8}}
 \Lambda_{\rm DB}(f_p)\log(4p^2)\ \le\ \frac{128}{153}.
\]
At \(l=c/A,\ A=\log(p/\pi)\), all zeros are real and simple for all sufficiently large \(p\), for each fixed \(c>64/153\). The cutoff in this assertion is unspecified.

The arithmetic input is Han Wu's hybrid estimate for Hecke characters on the fixed field \(\mathbb Q(i)\). Set \(X=q^{-1}(1+t),\ B=\log X,\ t\ge0\). The analytic conductor of the twist by the norm to the power \(it\) is comparable to \(X^2\). Taking \(\theta=7/64\) gives \(|L(1/2+it)|\ll_\epsilon X^{\kappa+\epsilon}\), where \(\kappa=2(1/4-(1-2\theta)/16)=103/256\). [Wu, Theorem 1.1](https://doi.org/10.1112/S0010437X19007309) · [Blomer and Brumley, Theorem 1](https://annals.math.princeton.edu/2011/174-1/p18)

Write \(G_0=q^{-1/2}|\Gamma(1/2+it)|\). For \(0\le r\le1\), interpolation for the entire completion and its functional equation give
\[
 |\Lambda(r+it)|/G_0\ll_\epsilon X^{\kappa+(1-2\kappa)|r-1/2|+\epsilon}.
\]
Indeed at \(r=1+\delta\) and \(r=-\delta\) the Euler bound, functional equation and uniform gamma modulus estimate give \(X^{1/2+\delta}\). At the midpoint we have Wu's bound. Interpolate on each half-strip and make \(\delta\) small relative to \(\epsilon\). For uniformity in height, apply three-lines at the shifted ordinate after multiplying the completion by \(e^{-i\pi s/2}\) and a Gaussian \(e^{(s-r-it)^2}\) to absorb changes of the polynomial height weights on the boundaries. Also \(|L(r+it)|\ll_\epsilon X^\epsilon\) for \(1\le r\le2\) by the same interpolation and absolute convergence beyond \(1+\delta\). Using the entire completion in the inner strip includes \(t=0\).

Along any sequence \(p\to\infty\), write \(a=lB\ge c\). If \(a\to\infty\), the previous two-saddle proof applies locally at these ordinates since \(H\to\infty\). In particular the central-error exponent in its proof is then negative uniformly. Consider \(a\) in a fixed bounded interval and set \(d=|\sigma-1/2|\). Normalize both half integrals by \(G_0e^{dB}\). In the part \(r=1/2\pm d+h\le1\), \(h\ge0\), use \(|r-1/2|\le d+h\). The logarithm of the integrand, including the Gaussian and omitting its prefactor, divided by \(B\), is at most
\[
 \kappa+(1-2\kappa)h-h^2/(4a)+\epsilon
 \ \le\ \kappa+a(1-2\kappa)^2+\epsilon .
\]
In these units the large saddle has exponent \(a+O(1/B)\). To see this use \(b=B+O(1),\,H=2a+O(l)\) at bounded \(a\) and (3) between \(z_*\) and \(1/2+it\). The exponent gap is
\[
 a-\kappa-a(1-2\kappa)^2=\kappa\{4a(1-\kappa)-1\}.
\]
It is uniformly positive for \(a\ge c>1/(4(1-\kappa))=64/153\). The Gaussian prefactor \(O(\sqrt B)\) and interpolation loss are absorbed by the gap.

For completeness, the dominant branch is the one with initial abscissa \(1/2+d\). Its saddle abscissa \(1/2+d+H\) exceeds 1 by a fixed margin because \(2c>1/2\). At \(r\ge1+\delta\) its integral therefore equals \(M_{+d}\) plus \(o(1)\) times its natural envelope, by the concentrated-Gaussian proof of (4). In the transition region \(1\le r\le1+\delta\), choose \(\delta\) below half the saddle margin. The bound \(X^\epsilon\) there is absorbed by the Gaussian tail \(e^{-\text{const}/l}\), choosing \(\epsilon\) small relative to the margin and the upper bound on \(a\). The part \(r\le1\) was treated by the gap above. The same estimates apply to the other branch in its own envelope when \(d\to0\), since switching envelopes costs \(e^{o(B)}\) in the inner-strip bound. When \(d\) stays bounded below, that branch's entire \(r\ge1\) portion is \(O_\epsilon(X^{\epsilon-2d})\) relative to the larger saddle, by (3), the bound \(X^\epsilon\) and Gaussian integration. Its \(r\le1\) portion is already negligible. These arguments include bounded \(t\) and are uniform by the subsequence criterion.

It follows that a zero requires \(dB=O(1)\). More precisely a fixed sufficiently large \(K\) rules out \(d\ge K/b\) at large conductor, by the saddle modulus ratio as in (4); if \(d\to0\), both bounded Euler multipliers approach the same central multiplier. On the curved strip \(d\le K/b\), the same two-saddle cosine approximation holds with \(o(1)\) relative to its envelope, phase \(\arg(C L(z_*))\), and phase derivative \(b+O_c(1)>0\). The phase-cell winding from \(t=0\) gives all real simple zeros. This proves the coefficient after letting \(c\downarrow64/153\). The heat time remains positive for each prime.
