# The pure cubic count and its Eisenstein bilinear sum

Write \(\Theta(X)=\sum_{p\le X,\ p\equiv1\bmod12,\ 2\text{ a cube mod }p}\log p\), \(K=\mathbf Q(\sqrt{-3})\), and \(M=\mathbf Q(\sqrt[3]{2},\zeta_3,i)\). All computations and sums involving ideals of \(K\) below omit primes above \(6\). Norm is denoted by \(N\).

## One zero and its harmonics

The group of \(M/\mathbf Q\) is \(S_3\times C_2\). Its zeta function is the product of \(\zeta,L_{-3},L_{-4},L_{12},L(f)^2,L(h)^2\). The forms are \(f=\eta(6z)\eta(18z)\), \(h=f\otimes\chi_{-4}\), of levels 108 and 432. Both have positive values on the positive imaginary axis. If \(P(q)=\prod_{n\ge1}(1-q^n)\), their products are \(qP(q^6)P(q^{18})\) and \(qP(-q^6)P(-q^{18})\). Fricke reflection follows directly from eta inversion, using the symmetric eta quotient \(\eta(12z)^3\eta(36z)^3/(\eta(6z)\eta(18z)\eta(24z)\eta(72z))\) for \(h\). The completed transforms have no real zeros. The Dirichlet factors have no real zeros in \((0,1)\) either. For \(\chi_{12}\) group terms of signs \(+,-,-,+\) at \(12j+1,5,7,11\) (with offset \(12j\) on every term) and use convexity. The remaining nonprincipal characters have positive consecutive differences. For \(\zeta\), use the alternating eta series.

Let \(F_N(u)=e^{u/2}h_N(ie^u/\sqrt N)\), with \(h_{108}=f,h_{432}=h\), and \(g_N(t)=\int_0^\infty F_N(u)\cos(tu)\,du\). Fricke reflection makes \(2g_N(t)\) the real completed transform on the critical line, up to a positive constant. At level 432 the first positive-height zero in the critical strip is simple, on that line, with ordinate
\[
1.796861307378<\gamma<1.796861307379.
\]
At the two endpoints the enclosures of \(g_{432}\), multiplied by \(10^{18}\), are \([128293,168081]\) and \([-317803,-278014]\). For \(|\delta|\le1/2,\ 0\le t\le1.8\), the integrand of the normalized imaginary part at \(1/2+\delta+it\), after the positive factor \(F_{432}\), is \(u^2\operatorname{sinhc}(\delta u)\operatorname{sinc}(tu)\). A uniform lower envelope is \(u\sin(1.8u)/1.8\) for \(u\le1.7\), and \(-u^2(2+\cosh(u/2))/12\) thereafter. The latter uses \(\operatorname{sinc} v\ge-1/4\) and \(\operatorname{sinhc} v\le(2+\cosh v)/3\) (compare power series). Its integral against \(F_{432}\) is in \([0.07015,0.08657]\). Thus the imaginary part has sign \(\delta t\) and \(-g'_{432}(t)/t>0\) up to 1.8.

Both cuspidal factors and all four abelian factors are nonzero at \(1/2+ik\gamma\) for \(2\le k\le8\), over the entire enclosure for \(\gamma\). For example at the third harmonic \(g_{108}\in[0.0007882488,0.0007883213]\) and \(g_{432}\in[-0.0000425186,-0.0000424461]\).

The two JavaScript programs use integer intervals with denominator \(10^{18}\). For the first zero use Boole quadrature of mesh \(1/4000\) on \([0,5]\), truncate at 22 product factors, and allow relative product error \(10^{-17}\). Here \(a=2\pi/\sqrt{432}\), \(0.3022998940390362<a<0.3022998940390364\); this follows by squaring and any \(10^{-16}\)-accurate rational enclosure of \(\pi\) (for example Machin's alternating arctangent series). The omitted integral is \(<10^{-17}\) by direct integration of \(1.01e^{u/2-ae^u}\). On a complex disk of radius \(1/4\) about \([0,5]\), put \(v=a e^{\Re z}\cos(\Im z)\); then \(v>.227\). The product away from its leading \(q\) has modulus at most \(\exp(r/(1-r)+r^3/(1-r^3))\), \(r=e^{-6v}\). Together with \(e^{\Re z/2}\) and \(\cosh(t/4)\), this bounds the analytic integrand by 25 for the first zero. Positivity and degree-five exactness of the four-panel rule bound the total remainder by \(66{,}000{,}000h^6\) at \(h=1/4000\), via the Taylor remainder on each block with midpoint distance at most \(2h\). For \(k\le3\) use \(140{,}000{,}000h^6\); through \(k=8\) use \(1{,}300{,}000{,}000h^6\) with the meshes specified in the program. For the spread in the zero interval, \(|g_N'(t)|<4\) follows from \(|F_N|\le1.25e^{u/2-ae^u}\), \(u\le e^{u/2}\), and substitution \(y=e^u\). For the sine envelope use mesh \(1/200\) and a \(10^{-5}\) integral tail at 4. The error allowances include all rounding of elementary functions. For the abelian factors, sum \(n^{-1/2-it}\) with coefficients \((-1)^{n+1},\chi_{-3},\chi_{-4},\chi_{12}\). Each coefficient sequence has partial sums of modulus at most 1 beyond a multiple of 12. Abel summation bounds the complex tail by \(2|1/2+it|/\sqrt{N_0}\). The program compares this bound to an enclosed nonzero component for each harmonic.

## The signed Toeplitz audit

Let \(E(x)=\Theta(x)-x/12\). Eventual nonnegativity of \(E(x)+c\sqrt{x}\), Landau's theorem and real-axis nonvanishing imply that its Mellin transform converges on \(\Re s>1/2\); a bounded initial interval has no effect. The normalized limiting moment matrix at \(0,\gamma,\ldots,(n-1)\gamma\) is positive semidefinite. Its diagonal is \(c-2/3\): the pole of the prime-square Dirichlet series at \(1/2\) contributes the density \(8/12\) of \(g^2=1\), including the factor \(1/s\) from partial summation. For \(j>0\), \(b_j=-m_j/(12(\beta+ij\gamma))\), where \(\beta=1/2\) and \(m_j\) is the multiplicity of the zeta zero there (zero if absent). Prime squares are regular there by nonvanishing on \(\Re s=1\) at nonzero heights. These Mellin assertions follow by expanding \(-\zeta'_M/(12\zeta_M)\); powers of order at least three converge in \(\Re s>1/3\), and the squares can be continued by decomposing \(1_{g^2=1}\) into characters.

For \(\rho=\beta+i\gamma\), aligning the first off-diagonal positive multiplies \(b_j\) by \((-\rho/|\rho|)^j\). Hence the aligned **third** entry has real part
\[
 \frac{m_3}{12|\rho|^3}\frac{\beta^4+6\beta^2\gamma^2-3\gamma^4}{\beta^2+9\gamma^2}\le0.
\]
An alternating vector makes this contribution *positive* if \(m_3>0\). The proposed sign-only argument fails there. The explicit harmonic checks instead give \(m_j=0\) for \(2\le j\le8\). The resulting tridiagonal path matrix yields
\[
 \liminf E(x)/\sqrt{x}\le -2/3-\frac{2\cos(\pi/(n+1))}{6|\rho|},\qquad n=4,9,
\]
since \(m_1\ge2\). The respective bounds are below \(-0.8112529\) and \(-0.8366380\). For first Riesz weight \((1-p/x)_+\) the main term is \(x/24\); replace \(2/3\) by \(4/9\) and \(|\rho|\) by \(|\rho(\rho+1)|\). The nine-frequency value is below \(-0.5170611\).

For the sharp count there is a stronger independent conclusion, \(\Theta(x)-x/12=\Omega_{\pm}(\sqrt{x}\log\log\log x)\). This is the standard Littlewood oscillation mechanism applied to \(\psi_M(x)/12\); the difference from \(\Theta(x)\) is \(O(\sqrt{x})\) by Chebyshev and bounded degree. If a zero is right of \(1/2\), Landau and real-axis regularity exclude an eventual bound in either direction of size \(x^\alpha\) for \(1/2<\alpha<\Re\rho\). Otherwise RH holds for \(\zeta_M\). In log time \(u\), its centered, \(e^{-3u/2}\)-normalized first integral has absolutely convergent zero sum \(-\sum_\rho e^{i\gamma u}/(\rho(\rho+1))\) and an \(O((1+u)e^{-u/2})\) remainder for \(u\ge1\), from the trivial residues. Recover the sharp normalized error by applying \(\partial_u+3/2\) in distributions. Convolving with \(K_T(u)=T K(Tu)\), with \(K\) nonnegative Schwartz, mass 1, \(\widehat K\ge0\) supported on \([-1,1]\) and bounded below on \([1/4,1/2]\), leaves the finite zero sum \(-\sum\widehat K(\gamma/T)e^{i\gamma u}/\rho\) with \(o(1)\) error at \(u\ge T\). Such \(K\) is obtained by squaring the inverse transform of a real even smooth nonnegative bump. Simultaneous approximation gives \(q\le (C\log^2 T)^{O(T\log T)}\) with all \(e^{iTq\gamma}=1+O(1/\log^2 T)\) for \(0<\gamma\le T\). At \(Tq\pm1/T\) the phase errors give \(O(1)\), since \(\sum_{0<\gamma\le T}1/\gamma\ll\log^2 T\). The sine terms have one sign and \([T/4,T/2]\) contributes \(\gg\log T\) by zero counting; the cosine terms sum to \(O(1)\). The positive convolution and Schwartz tails yield raw values in \([Tq/3,3Tq]\) of both signs and normalized magnitude \(\gg\log T\) (use the fixed-field RH bound \(O(1+u^2)\) on the sharp normalized error). In that interval \(\log\log u\ll\log T\). This excludes either one-sided \(O(\sqrt x)\) bound. The \(x^\varepsilon\) allowance is still open.

## The fixed cofactor and a family of actual cubic fields

Let \(\theta\) be the cubic Kummer character attached to 2 or its twist by \(\chi_{-4}\circ N\). For fixed sufficiently large \(C,C'\), put \(U=\sqrt{X/(C\log X)}\), \(H=C'X\log X\), \(J=H/U^2\). For any positive rational \(a\) prime to 6 write \(\xi_a(I)=(a/I)_3\), extended by zero at common primes. Study the actual balanced Vaughan block
\[
 B_{\theta\xi_a}(X)=\sum_{\substack{Nm,Nd>U\\N(mdk)\le H}}
      \Lambda_K(m)\mu_K(d)(\theta\xi_a)(mdk)e^{-N(mdk)/X}.
\]
Here \(Nk\le J\) and \(Nm,Nd\le H/U\). In particular \(J<U\) for large \(X\). When \(a=1\) this is the original fixed sum.

For \(m=\mathfrak p\) prime and \(\bar{\mathfrak p}\mid d\), put \(d=\bar{\mathfrak p} e\). The lower cutoff on \(d\) is automatic. For fixed \(n=ek\),
\[
 \sum_{e\mid n,\,(e,\bar{\mathfrak p})=1}\mu_K(e)
 =1_{n=\bar{\mathfrak p}^{\,j},\,j\ge0}.
\]
The squarefree condition supplied the coprimality and the additional minus sign. The cutoff \(U^3>H\) leaves only \(j=0\). For the fixed \(\theta\), this piece is **exactly**
\[
 -\sum_{U<N\mathfrak p\le\sqrt H}(\log N\mathfrak p)e^{-(N\mathfrak p)^2/X}
 =-(\sqrt\pi/2+o(1))\sqrt X.
\]
The sum is over prime ideals off 6. Its asymptotic uses only the ordinary prime ideal theorem. For twist \(\xi_a\), insert \(1_{(\mathfrak p,a)=1}\). This identity takes place inside the fixed sum before any family averaging.

Here is an unconditional estimate over distinct squarefree radicands. Average uniformly over squarefree \(a\in(A,2A]\) prime to 6, writing \(\mathbb E_A\). Each \(2a\) defines the relevant Kummer character. With \(p=N\mathfrak p\) in the next display restricted to degree-one primes, one has
\[
 \mathbb E_A B_{\theta\xi_a}
 =-\!\!\sum_{U<p\le\sqrt H,\ f(\mathfrak p)=1}
       \frac{p}{p+1}(\log p)e^{-p^2/X}
   +O_\varepsilon\!\left(X^{3/8+\varepsilon}
                         +X^{5/4+\varepsilon}/\sqrt A\right).
\]
This gives \(-(\sqrt\pi/2+o(1))\sqrt X\) for \(A\ge X^{3/2+\delta}\), \(\delta>0\) fixed. There is no assumption on Hecke zeros. Under the stipulated Dirichlet RH one may instead average prime radicands \(\ell\in(A,2A]\) with weights \(\log\ell\) normalized by their sum. For \(A=X^{1+\delta}\), the formula holds with \(p/(p+1)\) replaced by 1 and the second error replaced by \(O_{\varepsilon,\delta}(X^{1+\varepsilon}/\sqrt A)\).

**Proof of the family estimate.** For each tuple, the function of the rational numerator \(a\) is a Dirichlet character modulo \(q=\operatorname{rad}(Nmdk)\le H\). Away from its zero values it is principal exactly when, at every split rational prime, the two conjugate ideal exponents in \(mdk\) agree modulo 3. Inert primes give trivial characters on rational units. This follows from the cubic residue symbol in the two residue fields and conjugation. For a nonprincipal character, expand \(\mu_{\mathbf Q}^2(a)=\sum_{r^2\mid a}\mu_{\mathbf Q}(r)\); the resulting sums are bounded by \(\min(A/r^2,O_\varepsilon(q^{1/2+\varepsilon}))\) using Pólya–Vinogradov (the coprimality with 6 is included in the modulus). Summation gives \(O_\varepsilon(\sqrt A\,q^{1/4+\varepsilon})\). The total absolute tuple mass is \(O_\varepsilon(X^{1+\varepsilon})\), by the ideal divisor bound. For a principal character, elementary squarefree counting gives conditional mean \(w(q)=\prod_{p\mid q}p/(p+1)\) with error \(O_\varepsilon(q^\varepsilon/\sqrt A)\). This follows from the same square-divisor expansion and inclusion–exclusion for integers coprime to \(6q\). For prime radicands \(A>H\), there are no coprimality factors. A nonprincipal Dirichlet prime sum on this interval, divided by the total prime weight, is \(O(\log^2(AH)/\sqrt A)\) under Dirichlet RH.

For \(m=\mathfrak p\) of degree one and \(p>U\), \(p\nmid Nk\) since \(Nk\le J<U\). The squarefree exponents of \(d\) at \(\mathfrak p,\bar{\mathfrak p}\) belong to \(\{0,1\}\). The only choice that makes \(mdk\) principal as a character of the rational numerator is \((0,1)\). Thus the entire principal contribution for these \(m\) is the matched-divisor sum above. More precisely, one can first collapse the matched sub-sum for each \(a\); the remaining degree-one-prime terms all have nonprincipal characters. The principal weight in the main term is \(w(p)\).

It remains to treat \(m\) not a degree-one prime; \(\Lambda_K(m)\ne0\) restricts these to prime powers of rational norm \(p^r,\ r\ge2\). Their total \(\Lambda_K\) mass up to \(H/U\) is \(O_\varepsilon(X^{1/4+\varepsilon})\). For each such \(m\) and each \(k\), all squarefree \(d\) yielding principal characters have a unique shape \(D(n)\), meaning \(D\cdot(n)\) for a fixed squarefree ideal \(D=D(mk)\). At each split \(p\), a nonzero exponent difference of \(mk\bmod3\) prescribes one of the two ideals in \(D\), and a zero difference permits either both primes in \(d\) or neither. At an inert prime either choice belongs to the rational squarefree \(n\). Consequently \((n,6ND)=1\), \(ND\le N(mk)\), and \(n\le T=\sqrt{H/U}\). The fixed character on \((n)\) is 1 and \(\mu_K(D(n))=\mu_K(D)\mu_{\mathbf Q}^2(n)\chi_{-3}(n)\).

Uniformly up to \(T\), this last signed rational sequence sums to \(O_\varepsilon(X^\varepsilon\sqrt T)\) even with the principal weight \(w(\operatorname{rad}(NmkD\cdot n))\). Without the weight, expand the squarefree indicator and use bounded sums of \(\chi_{-3}\) after inclusion–exclusion at \(6ND\). With the weight, factor out \(w(q_0)\), \(q_0=\operatorname{rad}(NmkD)\). Expand the remaining product as \(\sum_{b\mid n,\,(b,q_0)=1}h(b)\) with squarefree \(|h(b)|\le1/b\); for \(n=bv\) apply the same estimate with the additional coprimality with \(b\). The sum of \(\tau(b)b^{-3/2}\) converges. The Gaussian factor and cutoffs cost a constant by partial summation. There are \(O(J)\) choices of \(k\), giving \(O_\varepsilon(X^{3/8+\varepsilon})\) for all exceptional tuples. This proves the formula. In the prime family, the same proof uses weight 1.


### Removing all common rational prime divisors in the fixed block

For \(a=1\) in the radicand notation let \(B_\theta^{\rm cop}\) be the same sum restricted by \(\gcd(Nm,Nd)=1\). In fact
\[
 B_\theta-B_\theta^{\rm cop}=-(\sqrt\pi/2)\sqrt X+o(\sqrt X).
\]
For \(m=\mathfrak p\) prime the conjugate-divisor main term was evaluated above. The companion \(\mathfrak p\mid d\) for split \(\mathfrak p\) has the same sum with an extra \(\theta(\mathfrak p)^2\). This is \(o(\sqrt X)\) by the ordinary Hecke prime ideal theorem for the nonprincipal character \(\theta^2\); including or excluding degree-two primes costs \(O(X^{1/4}\log^{O(1)}X)\) here. The two divisibilities at split \(\mathfrak p\) cannot overlap since \(U^3>H\). There is only one divisor condition at inert primes.

Here are details for higher powers, which justify using this asymptotic at the fixed radicand. Write \(m=\mathfrak p^r,\ r\ge2,\ z=N\mathfrak p\), take \(\mathfrak q=\mathfrak p\) or \(\bar{\mathfrak p}\), and write \(d=\mathfrak q e\). Discarding the upper cutoff changes absolute totals by \(O(X^{-2})\) for sufficiently large \(C'\), by the Gaussian tail and the divisor bound. For the unrestricted \(e,k\) sum, divisor cancellation again leaves \(ek=\mathfrak q^j,\ j\ge0\), with weight of modulus \(\exp(-z^{r+1+j}/X)\). The total of all unrestricted contributions for \(r\ge2\), with log weights, is \(O(X^{1/3}\log^{O(1)}X)\) by summing prime powers of exponent at least 3. If \(z>U\), no lower cutoff on \(e\) remains.

If \(z\le U\), put \(Y=U/z\), \(w=z^r U/X\), so \(Ne>Y\). The free inner sum is \(F(t)=\sum_k\theta(k)e^{-tNk}\) at \(t=wNe/Y\). Poisson summation on the finite ray classes of the Eisenstein lattice gives \(F(t)\ll_B t^B\) for \(t\le1\), because the mean of this nonprincipal ray character vanishes. For \(t\ge1\), \(F(t)\ll e^{-t/2}\). If \(w\le1\), use the unrestricted sum and subtract the terms \(Ne\le Y\), whose total is \(O(Yw)\). If \(w>1\), sum directly over \(Ne>Y\) at cost \(O(Ye^{-cw})\) by dyadic intervals. Write \(h(w)=w\) when \(w\le1\) and \(h(w)=e^{-cw}\) otherwise. It remains to bound
\[
 U\sum_{z,r\ge2}\frac{\log z}{z}h(z^rU/X),
\]
where \(z\) runs over prime-ideal norms (with multiplicity), and dropping terms \(z^r>X^2\) costs \(O(X^{-2})\). For \(z\le(\log X)^4\) the sum over \(r\) is uniformly bounded by the geometric progression in \(w\), giving \(O(U\log\log X)\). In the other range \(r=O(\log X)\). For each dyadic \(w\) interval the \(z\) interval is \([Z,2^{1/r}Z]\) with length comparable to \(Z/r\). If it intersects \(z>(\log X)^4\), its length is \(\gg\sqrt Z\). Brun–Titchmarsh on this interval gives \(\sum(\log z)/z\ll 1/r\). The same estimate holds for inert norms \(p^2\), by applying the interval bound in \(p\), of length comparable to \(\sqrt Z/r\gg Z^{1/4}\). Summing the dyadic suprema of \(h\), then \(\sum 1/r\), again gives \(O(U\log\log X)\). For the intersection where both conjugate primes divide \(d\), the same argument uses \(Y=U/z^2\). Unrestricted divisor cancellation leaves \(ek=\mathfrak p^i\bar{\mathfrak p}^j\), whose contribution has exponents at least 4; and \(\sum_z(\log z)/z^2\) converges. Thus all norm-sharing terms with \(r\ge2\) are \(o(\sqrt X)\). [Montgomery–Vaughan, interval sieve](https://doi.org/10.1112/S0025579300004708)

For the ordinary fixed exponential weight let \(P_{\exp}(X)=\sum_{\rm target}\log p\,e^{-p/X}\), \(A_{\exp}(X)=\sum_{p\equiv1(12)}\log p\,e^{-p/X}\). The previously established Vaughan reduction subtracts \(\sqrt{\pi X}/6\) in passing from the two von Mangoldt sums to prime sums (inert prime squares). Together the two identities give
\[
P_{\exp}(X)=A_{\exp}(X)/3+
 (B_\psi^{\rm cop}+B_{\psi(\chi_{-4}\circ N)}^{\rm cop})/6
 -\sqrt{\pi X}/3+o(\sqrt X).
\]
Indeed in Vaughan's identity the two short terms are \(O(U)\): the logarithmically weighted free Gaussian is bounded by Frullani's formula and the small- and large-\(t\) bounds for \(F\) and its derivative. The short-short convolution has free scale at least \(X/U^2=C\log X\), and Poisson gives an exponentially small bound in that scale. Each fixed Hecke von Mangoldt sum therefore equals \(B_\theta+O(U)\). At norm \(p^2\) the combined coefficient after division by six is \(2\log p/3\) for inert \(p\); among split \(p\) the cubic trace has mean zero. This yields the stated inert correction by ordinary Chebotarev. Cancellation for the fixed coprime correlation is the remaining uniform estimate.

## Why extracting the radicand 2 costs too much in a direct correlation bound

Consider the uniform CRT unit group of rational residues at all primes \(5\le p\le H\), and form the block with character \(\xi_a\). Omitting 2 and 3 in all ideals keeps the original bad Euler factors fixed. Expand \(B(a)=\sum_\kappa c_\kappa\kappa(a)\). For distinct \(p,q\equiv1\bmod12\) in \([\sqrt X,1.1\sqrt X]\), choose \(P\mid p,Q\mid q\). At \(\kappa=\xi_\bullet(PQ)\) one has exactly
\[
 c_\kappa=-(\log p+\log q)e^{-pq/X}.
\]
Indeed the ideal is necessarily \(PQJ'\) with \(NJ'=O(\log X)\); an extra factor above \(p\) or \(q\) exceeds the norm bound. The von Mangoldt ideal must be \(P\) or \(Q\); with \(m=P\), \(d=Qe\) for \(e\mid J'\), and divisor cancellation leaves only \(J'=1\). The mod-four twist has the identical coefficient. There are \(\gg X/\log^2 X\) distinct characters of this kind, so \(\sum |c_\kappa|\gg X/\log X\). If \(B(a)=\mathbb E_b F(ab)\overline{G(b)}\) with exact matching Fourier coefficients on this CRT group, then \(\|F\|_2\|G\|_2\ge\sum|c_\kappa|\). The cancellation between distinct phases \(\kappa(2)\) is the first missing estimate in this scheme. Family means alone control only the principal frequency. No fixed-field uniform \(O_\varepsilon(X^{1/2+\varepsilon})\) bound follows here.

## Reproduction and primary sources

Run `node pure-cubic-432-zero.js`, `node pure-cubic-harmonics.js`, and `python3 -B pure-cubic-kummer-block.py` from their directory. The Python code also compares a finite squarefree-family mean against the exact principal-frequency prediction for fixed cutoffs; those numerical values illustrate the family limit. It checks the exact degree-one projected coefficients grouped by norm and logarithmic weight, and checks the exceptional squarefree-ideal shape by enumeration. The analytic proof supplies the infinite-scale estimates.

- [LMFDB, level 108](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/108/1/c/a/) and [LMFDB, level 432](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/432/1/e/a/)
- [Ingham, A note on the distribution of primes](https://doi.org/10.4064/aa-1-2-201-211) and [Grenié–Molteni, smoothed prime ideal explicit formulas](https://doi.org/10.1090/mcom3039)
- [Vaughan, prime sum identity](https://doi.org/10.4064/aa-37-1-111-115) and [Baier–Young, Mean values with cubic characters](https://arxiv.org/abs/0804.2233)
- [Bordignon, Pólya–Vinogradov for primitive characters](https://arxiv.org/abs/2001.05114) (the imprimitive estimate follows by inclusion–exclusion) and [Lee, prime counts for Dirichlet characters under GRH](https://doi.org/10.1093/qmath/haad031)
