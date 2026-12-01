# An unconditional two-sided square-root estimate at the fixed discriminant −23

Let \(K=\mathbf Q[x]/(x^3-x-1)\). Put \(r(p)=\#\{a\bmod p:a^3-a-1=0\}\) for \(p\ne23\) and \(r(23)=0\). With the *fixed* exponential weight, one has
\[
 \boxed{\quad X-2.75\sqrt X\ <\ \sum_p r(p)\log p\,e^{-p/X}\
                  <\ X-1.28\sqrt X,\qquad 10^{24}\le X\le10^{650}.\quad}
\]
The field and the smoothing function do not change across the interval. No ERH, no infinite-height zero-free strip beyond the classical one, and no assumption on prime splitting is used. This is a finite-scale prime theorem, not a proof of all-height RH. The sum is weighted by how many roots there are, not just an indicator of complete splitting.

**Verified inputs.** The project certificate for the whole cubic zeta gives 1,091 positive zeros up to \(8207/16\), all on the critical line, with the first ordinate above 5. For the latter, the first primitive isolating interval starts at 40/8 and its endpoint is nonzero, while the first Riemann zero is above 14. See erh-global-review/frontiers/height-513-cubic.md and level23-height100.json (bracket denominator 8). There are no real-strip zeros on the zero-ordinate slice, as shown in fixed-prime-first-riesz-sign.md. The rational arithmetic certificate fixed-prime-riesz-certificate.py already proves
\[
 S_*=\sum_{\rho} \frac{\sigma_*-\Re\rho}{|\sigma_*-\rho|^2}<0.78,\qquad
        \sigma_*=11/8,\quad (7/8)S_*<.681652.
\]
This is the full sum over zeros counted with multiplicity, with both signs, and the displayed bound does **not** presume that the high zeros lie on the line.

**The contour.** Let \(L=\log X,\ Y=\sqrt X,\ \sigma_0=1+1/L\). Let \(\Lambda_K(n)\) denote the coefficients of \(-\zeta_K'/\zeta_K\); \(0\le\Lambda_K(n)\le3\Lambda(n)\). Mellin inversion for \(\Psi(X)=\sum_n\Lambda_K(n)e^{-n/X}\) starts from the whole line \(\sigma_0\). Move the portion \(|t|\le T\) to \(\sigma_1=1/4\), where \(508\le T\le511\) is at distance at least .001 from all zero ordinates: delete the intervals of radius .001 about the 1,091 certified positive ordinates; their lengths sum to 2.182, less than 3, and the rest are more than one away from the selected interval. By symmetry also use \(-T\). Only the pole at 1 and the known zeros occur inside the rectangle; it does not cross 0. In particular no Euler–Kronecker or unknown small-abscissa constants are needed.

Here are fully explicit contour controls. Write \(\xi_K\) for the entire completion, including \(s(s-1)\). Subtracting its canonical logarithmic derivative at \(\sigma_*\) gives, for \(d=|s-\sigma_*|\), \(\delta=\operatorname{dist}(s,\{\rho\})>0\),
\[
 |(\xi_K'/\xi_K)(s)|\le S_*\left[1+\frac{d}{\sigma_*-1}
                         \left(1+\frac d\delta\right)\right].
\]
Indeed the difference is the absolutely convergent series of differences of simple fractions, and \(|\sigma_*-\rho|/|s-\rho|\le1+d/\delta\). On the vertical segment \(\delta\ge1/4,\ d\le2(1+|t|)\); on the two horizontal segments \(\delta\ge.001,\ d<513\). To pass to the uncompleted zeta, remove \(1/s,1/(s-1)\), the discriminant and \(\Gamma_{\mathbb R}(s)\Gamma_{\mathbb C}(s)\) derivatives. For \(\Re w>0\) the partial fraction expansion of the digamma gives \(|\psi(w)|<1+1/(\Re w)+2|w|\). Substitution yields
\[
 |(\zeta'_K/\zeta_K)(1/4+it)| <100(1+|t|)^2,\qquad
 |(\zeta'_K/\zeta_K)(\sigma\pm iT)| <10^9,\quad1/4\le\sigma\le\sigma_0.
\]
On the original infinite line, the Euler series gives \(|\zeta'_K/\zeta_K|\le 3\sum_{n\ge2}(\log n)n^{-1-1/L}<10(1+L)^2\). For example sum using \(\log n\le\log(2v)\), \(n^{-1-1/L}\le v^{-1-1/L}\) on \(v\in[n-1,n]\) and integrate exactly.

For \(\sigma>0\), Euler's rotated integral gives \(|\Gamma(\sigma+it)|\le\Gamma(\sigma)(\cos\theta)^{-\sigma}e^{-\theta|t|}\), \(0<\theta<\pi/2\). On the vertical line use \(\theta=1\) to get \(8e^{-|t|}\); on the horizontal sides and initial-line tails use \(\theta=1.56\) to get \(10^4e^{-1.56|t|}\) (throughout \(1/4\le \sigma\le1.02\): \(\Gamma(\sigma)<6,\ \cos1.56>0.01\)). The shifted vertical contributes less than \(2000X^{1/4}\). The combined horizontals and tails, divided by \(Y\), contribute less than \(10^{-5}\): a common overestimate is \(10^{14}Y e^{-1.56\cdot508}\), and \(Y\le10^{325}\). The factor \(X^{\sigma_0}=eX\) was included.

The contribution of *all* low zeros to \(|\Psi(X)-X|/Y\) is less than .024. For \(a=7/8\) and \(t\ge5\),
\[
 |\Gamma(1/2+it)|\,\frac{a^2+t^2}{a}
   \le \sqrt{2\pi}\,e^{-\pi t/2}\frac{a^2+t^2}{a}<.03.
\]
The upper envelope is decreasing there, and .03 is a direct bound at 5. The sum of \(a/(a^2+t^2)\) over the included zeros is at most \(S_*<.78\), by positivity and the certified line locations. Since \(X\ge10^{24}\), we have proved the unconditional uniform estimate
\[
                   |\Psi(X)-X|<.027Y .
\]

**The square correction.** The [Bennett–Martin–O’Bryant–Rechnitzer explicit prime progression bound](https://arxiv.org/abs/1802.00085) gives \(|\vartheta(v;23,b)-v/22|<v/(160\log v)\) for \(v\ge v_0=8\cdot10^9\) and every nonzero residue. If \(D(v)=\sum_{p\le v,\;(-23/p)=-1}\log p\), with the Kronecker symbol, quadratic reciprocity identifies exactly the eleven nonsquare residue classes modulo 23 (including the correct convention at 2). Summing gives \(D(v)>.496v\). Summing all 22 classes gives \(\vartheta(v)<1.01v\), including the possible extra \(\log23\). For all \(v\ge1\) also \(\vartheta(v)\le3v\): dyadically iterate \(\vartheta(m)-\vartheta(\lceil m/2\rceil)\le m\log2\), using the central binomial coefficient.

At inert-in-the-resolvent primes counted by \(D\), the cubic Frobenius is a transposition and \(\Lambda_K(p^2)=3\log p\). All prime-power contributions are nonnegative; every square coefficient is at most \(3\log p\). With \(u_0=v_0/Y\le.008\), partial summation gives the lower bound
\[
 \sum_p\Lambda_K(p^2)e^{-p^2/X}\ge3\int_0^\infty 2u e^{-u^2}D(Yu)\,du
 >3\cdot.496Y\left(\sqrt\pi/2-2u_0^3/3\right)>1.318Y .
\]
The corresponding upper bound is \(3Y[1.01\sqrt\pi/2+2u_0^3]<2.69Y\), using the elementary bound for \(u<u_0\).

Higher powers cost less than .004\(Y\). To see this, restrict to \(n\le X^2\) and bound \(3\sum_p\log p\,e^{-p^j/X}\le9X^{1/j}\Gamma(1+1/j)\le9X^{1/j}\) by partial summation and log-convexity. For \(j=3\) keep the \(X^{1/3}\) saving; for \(4\le j\le 2L/\log 2\) use \(X^{1/4}\), giving at most \(9X^{1/3}+27L X^{1/4}\). The deleted tail, majorized by \(3\sum_{n>X^2}n e^{-n/X}\), is at most \(100X^2e^{-X/2}\) by separating off \(e^{-X/2}\); its ratio to \(Y\) is negligible. The first prime coefficient at 23, omitted by the prescribed convention, is at most \(3\log23\). Combining these bounds for \(\Psi-P\) with .027\(Y\) proves both strict margins in the box.

## A second fixed weight: 110,000 decades of upper reach

Let
\[
  w(t)=\frac{\exp[-(\log t)^2/2]}{\sqrt{2\pi}\,t},\qquad W(s)=e^{(s-1)^2/2}.
\]
This shape and its log variance one are fixed, not selected as a function of \(X\). At the same field,
\[
  X-1.76\sqrt X < \sum_p r(p)\log p\, w(p/X)< X-.83\sqrt X
   \qquad(10^{24}\le X\le 10^{110000}).
\]
This is a localized smooth prime-counting measurement, not the sharp count or a bound at every height.

On the same rectangular contour, \(|W(\sigma+it)|<2e^{-t^2/2}\) and \(L<254000\). The original log derivative on the initial-line tails is \(<10^{12}\); the previous horizontal bound is unaltered. Normalized by \(Y\), the upper error from the tails and walls is \(<10^{14}Y e^{-508^2/2}<10^{-6}\). The vertical side costs less than \(350X^{1/4}\) by integration of \(200(1+|t|)^2e^{-t^2/2}\) with the \(1/(2\pi)\) factor. On all low zeros \(t\ge5\),
\[
 |W(1/2+it)|(a^2+t^2)/a\le e^{1/8-25/2}(a^2+25)/a<.00013.
\]
The same decreasing-envelope and positive Poisson argument therefore proves \(\left|\sum_n\Lambda_K(n)w(n/X)-X\right|<.001Y\).

For \(h(u)=w(u^2)\), \(\int_0^\infty h(u)\,du=e^{1/8}/2\). The maximum occurs at \(b=e^{-1/2}\), where \(b h(b)=1/\sqrt{2\pi}\). Hence \(\int u|h'(u)|\,du\le 2b h(b)+\int h<1.37\). For \(u_0=v_0/Y\le.008\), \(h\) is increasing below \(u_0\) and \(\int_0^{u_0}u|h'|\,du\le.008 h(.008)<10^{-12}\). The same explicit prime progression estimate gives \(|D(v)-v/2|<.004v\) and \(|\vartheta(v)-v|<.01v\) for \(v\ge v_0\); for smaller \(v\) use \(4v\). Partial summation now bounds the total square contribution below by
\[
 3Y\left[e^{1/8}/4-.004(1.37)-4\cdot10^{-12}\right]>.833Y
\]
and above by \(3Y[e^{1/8}/2+.01(1.37)+4\cdot10^{-12}]<1.742Y\). The lower bound uses only transposition primes, i.e. all eleven nonsquares modulo 23.

For powers \(j\ge3\), the same unimodality argument with \(w(u^j)\), \(\vartheta(v)\le3v\), and the peak \(b_j=e^{-1/j}\) shows
\[
  \sum_p\log p\, w(p^j/X)
 \le 3 X^{1/j}\left[b_j w(e^{-1}) + W(1/j)/j\right]<4 X^{1/j}.
\]
Use \(j\le2L/\log 2\) and split off \(j=3\) as before: the total at \(n\le X^2\) is \(<12X^{1/3}+36L X^{1/4}\). At \(n>X^2\), \(w(n/X)\le(n/X)^{-28}\) since \(L>54\). The remaining sum of \(3n(X/n)^{28}\) there is \(<6X^{-24}\) by elementary integration. The contribution from higher powers and the omitted first coefficient at 23 is \(<.004Y\). Combining proves the second displayed finite-scale bound.
