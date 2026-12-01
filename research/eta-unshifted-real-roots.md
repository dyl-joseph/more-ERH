# Real roots at zero shift for seven weight-one eta products

Let \(f=\eta(az)\eta(bz)\) with
\[
 (a,b)=(1,23),(2,22),(3,21),(4,20),(6,18),(8,16),(12,12).
\]
Use the normalized cuspidal Hecke eigenform at level \(ab\), \(q=2\pi/\sqrt{ab}\), and \(\Lambda(s)=q^{-s}\Gamma(s)L(s,f)\). Each has real coefficients, root number \(+1\), \(|a_n|\le d(n)\), and an even completion \(\Xi(t)=\Lambda(1/2+it)\). The argument only uses these hypotheses for a fixed holomorphic weight-one eigenform. For the levels \(63,80,128,144\) its conclusion applies to the relative factor in the mixed quartic factorization.

Write \(G(z)=\Lambda(1/2+\sqrt z)=\sum_{j\ge0}\gamma_j z^j/j!\), \(J_d(X)=\sum_{j=0}^d\binom dj\gamma_j X^j\). All constants below may depend on \(f\).

**Fixed-shift result.** For every sufficiently large integer \(d\), put \(T=\sqrt d/(\log d)^{12}\). The unshifted polynomial \(J_d\) has at least
\[
 c_f\,\frac{\sqrt d\,(\log\log d)^2}{(\log d)^{13}}
\]
**distinct negative real roots of odd multiplicity**, all in \((-(T+1)^2/d,0)\). In particular, for each \(0<\alpha<1/2\), taking \(T=d^\alpha\) gives at least \(c_{f,\alpha}d^\alpha\log d\) such roots in the corresponding interval. A simpler pointwise proof below already gives \(c_f d^{1/4}\log d\). These statements concern a subset of the \(d\) roots. They use no tabulated ordinates.

## Exact polynomial projection

Set \(P_d(t)=J_d(-t^2/d)\). Multiplying the Taylor series for \(G\) by the exponential series gives the exact identity
\[
 P_d(t)=d![v^d]\{e^vG(-t^2v/d)\}
 =\frac{d!}{2\pi d^d}\int_{-\pi}^{\pi}
 e^{d e^{i\theta}-id\theta}\Xi(t e^{i\theta/2})\,d\theta .
\]
The same integral with \(\Xi\) replaced by \(1\) equals \(1\). The absolute kernel is bounded by \(C\sqrt d\,e^{-c d\theta^2}\) using Stirling and \(1-\cos\theta\ge2\theta^2/\pi^2\).

For \(0\le t\le T+1\), \(r=1/\log T\), split the circle at \(\theta_0=r/(10(T+2))\). In its central arc the argument of \(\Xi\) is within \(r\) of \(t\). Put \(M(t)=e^{\pi t/2}\sup_{|v-t|\le r}|\Xi'(v)|\). The central contribution to \(e^{\pi t/2}|P_d(t)-\Xi(t)|\) is at most \(C(T+2)M(t)/\sqrt d\).

On the whole circle use
\[
 e^{\pi t/2}|\Xi(te^{i\theta/2})|
 \le (T+2)^C\exp(C(T+2)|\theta|\log(T+2)).
\]
Indeed the functional equation allows the real part of the argument of the completed function to be taken as \(\sigma=1/2+t|\sin(\theta/2)|\), and the absolute imaginary part is \(v=t\cos(\theta/2)\). The Euler series is bounded for \(\sigma\ge2\), and polynomial growth suffices on \(1/2\le\sigma\le2\). Stirling in the right half-plane and \(v\arctan(\sigma/v)\le\sigma\) give
\(\log|\Gamma(\sigma+iv)|\le(\sigma-1/2)\log(t+2)-\pi v/2+C\). On bounded arguments use continuity. Finally \(t-v\le C t|\theta|\). If \(d/(T^2\log^2 T)\gg\log d\), integrating this bound against the Gaussian on \(|\theta|\ge\theta_0\) gives \(O(d^{-10})\); more precisely the bound is \(O(T^C\exp(-c d/(T^2\log^2 T)))\) when \(d/(T^2\log^2 T)\) tends to infinity. All choices of \(T\) above satisfy the stronger condition.

## Critical-strip norm of the derivative

Uniformly for \(|\sigma-1/2|\le 5/\log T\),
\[
 \int_{-2}^{T+3}|L(\sigma+iy,f)|^2\,dy\ll T(\log T)^6.
\]
Here are details of the elementary logarithmic bound. On each dyadic interval \(U\le y\le2U\), \(U\ge2\), use the two-piece smoothed approximate functional equation with even test \(e^{w^2}\). It follows directly by shifting the integral of \(\Lambda(s+w)e^{w^2}/w\) across zero and applying the functional equation. Each Mellin weight has gamma ratio \(q^{-w}\Gamma(s+w)/\Gamma(s)\), or its dual at \(1-s\). At \(\Re w=c>0\), for \(c\le2\) and \(\sigma\) in the stated strip, its product with \(e^{w^2}\) is \(O_f(U^c e^{-(\Im w)^2/2})\), by Stirling; the Gaussian absorbs the tail \(|\Im w|>U/2\). The dual prefactor has modulus \(O_f(U^{1-2\sigma})=O_f(1)\).

Split each sum into \(n\le U\) and \(N<n\le2N\), \(N=2^kU\), \(k\ge0\). Each finite polynomial allows its weight contour to be shifted without crossing zero. For \(n\le U\) take \(c=1/\log(2U)\). Minkowski's inequality and the Dirichlet polynomial mean-value bound \(O((U+N)\sum|c_n|^2)\) bound its \(L^2\) norm by \(O_f(\sqrt U(\log(2U))^2(1+\log\log(3U)))\). The squared coefficient sum uses \(\sum_{n\le V}d(n)^2/n\le(1+\log V)^4\) from \(d(n)^2\le d_4(n)\). The final iterated logarithm bounds the integral of the absolute Gaussian divided by \(|w|\). For \(n\asymp N>U\) take \(c=2\), giving an \(L^2\) bound
\[
 O_f\left(U^2N^{-2}(U+N)^{1/2} N^{5/\log T} (1+\log(2N))^2\right).
\]
This sums over dyadic \(N\) to \(O_f(\sqrt U(1+\log(2U))^2)\) for large \(T\). Summing the squared estimates over dyadic \(U\) proves the claim. [Harcos, uniform approximate functional equations](https://doi.org/10.1155/S1073792802111184) · [Montgomery–Vaughan, Dirichlet polynomial mean values](https://doi.org/10.1112/jlms/s2-8.1.73)

Cauchy's inequality and local area subaveraging give \(\sup_{|v-t|\le r}|\Xi'(v)|\ll r^{-3}\int_{|v-t|\le3r}|\Xi(v)|\,dA(v)\). On that disk Stirling bounds \(e^{\pi t/2}|\Xi(v)|\ll_f |L(1/2+iv,f)|\), since \(T^{3r}=e^3\). Integration in \(t\), followed by Fubini and Cauchy–Schwarz with the preceding mean square, gives
\[
 \frac1T\int_0^{T+1} M(t)\,dt\ll_f r^{-1}(\log T)^3=(\log T)^4 .
\]
Consequently,
\[
 \frac1T\int_0^{T+1} e^{\pi t/2}|P_d(t)-\Xi(t)|\,dt
 \ll_f \frac{T(\log T)^4}{\sqrt d}+d^{-10}. \tag{1}
\]

## Stability of the sign-change argument

Rezvyakova's Theorem 2 applies to arbitrary integral weight \(k\ge1\), with nebentypus. In equations (5)–(7) her real function in our normalization, where the root number is \(+1\), is
\[
 B(t)=(2\pi)^{-1/2}e^{(\pi/2-\delta)t}
       |\varphi(1/2+it)|^2\Xi(t).
\]
The finite mollifier \(\varphi(s)=\sum_{n\le X}\beta(n)n^{-s}\) has \(|\beta(n)|\le1\): the coefficients before logarithmic tapering come from \(\prod_{p>256}(1-a_p/(2p^s))\). Thus \(|\varphi(1/2+it)|^2\le4X\). [Rezvyakova, equations (5)–(7) and Theorem 2](https://arxiv.org/pdf/1212.2948#page=3)

Put \(\delta=1/T\), \(h=A/\log X\) with \(A\) a sufficiently large fixed constant. Both \(X=(\log T)^2\) and \(X=T^\eta\) with \(0<\eta<1/100\) meet the hypotheses \(h<1\), \(X\ge3\), and \(\delta X^{86}e^{1/h}\le1\) for sufficiently large \(T\). Let \(I_1(t)=\int_{t-h}^{t+h}|B(v)|\,dv\), \(I_2(t)=|\int_{t-h}^{t+h}B(v)\,dv|\). The theorem gives
\[
 \int_1^T I_1\gg Th,\quad
 \int_{\mathbb R} I_1^2\ll Th^2\frac{\log T}{\log X},\quad
 \int_{\mathbb R} I_2^2\ll Th/\log X .
\]
Cauchy–Schwarz gives \(\int_1^T I_2\ll Th/\sqrt A\). Choose \(A\) large enough, then a sufficiently small constant \(c>0\). The set \(E=\{1<t<T:I_1(t)-I_2(t)>ch\}\) satisfies \(\operatorname{meas} E\gg T\log X/\log T\): the integral of the positive part of \(I_1-I_2-ch\) is \(\gg Th\), and its second moment is bounded by that of \(I_1\).

Replace \(\Xi\) by the real polynomial \(P_d\) inside \(B\), writing \(\widetilde B\) for the result. Each local integral changes by at most \(\int_{t-h}^{t+h}|\widetilde B-B|\). By Fubini and Markov, the measure lost by imposing \(\widetilde I_1-\widetilde I_2>0\) on \(E\) is \(O(\int_0^{T+1}|\widetilde B-B|)\). By (1), divided by \(T\) this loss is
\[
 O_f\big(X[T(\log T)^4/\sqrt d+d^{-10}]\big).
\]
With \(T=\sqrt d/(\log d)^{12}\), \(X=(\log T)^2\), this is \(o(\log X/\log T)\). With \(T=d^\alpha\), \(0<\alpha<1/2\), choose \(0<\eta<1/100\) so that \(\alpha(1+\eta)<1/2\); the loss is \(o(1)\), and \(\log X/\log T=\eta\).

For every retained center, \(\widetilde B\) takes both signs in its interval, so \(P_d\) does also. Each odd-multiplicity real zero of \(P_d\) can account for centers in an interval of length at most \(2h\). Hence the number of distinct sign-changing positive roots up to \(T+1\) is \(\gg T(\log X)^2/\log T\). The map \(t\mapsto -t^2/d\) is one-to-one with nonvanishing derivative at these roots. This proves both claims.

**Shorter \(d^{1/4}\) version.** Take \(T=d^{1/4}\), \(X=T^{1/100}\). The convexity bound on a fixed strip about the critical line, Stirling and Cauchy's inequality give \(M(t)\ll_{f,\epsilon}(T+2)^{1/2+\epsilon}\): the gamma factor contributes \(t^{\sigma-1/2}\), the degree-two convexity bound \(L(\sigma+it)\ll_{f,\epsilon}t^{1-\sigma+\epsilon}\). The first circle estimate now gives a *uniform* mollified error \(O_{f,\epsilon}(XT^{3/2+\epsilon}/\sqrt d+d^{-9})=o(1)\), so all robust centers persist for sufficiently large \(d\). The same sign-change argument gives \(\gg_f d^{1/4}\log d\) roots.

The argument leaves the other unshifted Jensen roots uncontrolled in each degree. It neither locates every zero of a completed factor nor transfers simplicity of a zero of \(P_d\) to that completion.

## A barrier to indexed comparison with a Bessel transform

Let \(N(t)\) count the positive zero ordinates with multiplicity; no restriction on their real parts is imposed. Write \(\Phi(t)=[-t\log q+\Im\log\Gamma(1/2+it)]/\pi\), with the branch real at zero, and \(S(t)=N(t)-\Phi(t)\). For each of the seven factors, and for both choices of sign, all sufficiently large \(T\) satisfy
\[
 \sup_{T\le t\le2T} \big(\pm S(t)\big)
 \gg_f \sqrt{\frac{\log\log T}{\log\log\log T}}. \tag{2}
\]
Thus the positive ordinates cannot be matched in index, within a bounded multiple of local mean spacing, to the real zeros in \(t\) of \(K_{it}(2q)\). Its zero count is \(t(\log(t/q)-1)/\pi+O(1)=\Phi(t)+O(1)\). A discrepancy \(M\) of either sign gives an indexed displacement of that sign, in absolute value \(\gg M/\log T\), since the model has at most \(O(1+h\log T)\) zeros in \((t,t+h]\), \(0<h\le1\). [Lagarias, Morse potential and Bessel spectral count](https://arxiv.org/abs/0712.3238)

For a proof of (2), use \(Y=c_0\log\log T\log\log\log T\) with \(c_0>0\) sufficiently small. Let \(x>1\) be a quotient of products of distinct primes up to \(Y\), with numerator and denominator \(\le e^{2Y}\), and put \(\lambda=\log x\). Thus \(e^{-O(Y)}\ll\lambda\le2Y\). The positive-ordinate Landau formula, applied at \(T\) and \(2T\), gives
\[
 \frac1T\sum_{T<\gamma\le2T}x^{\rho-1/2}
 =-\frac{\Lambda_f(x)}{2\pi\sqrt{x}}+
 O_f(e^{O(Y)}\log T/T),
\]
where the arithmetic function vanishes off integral prime powers. For nonintegral \(x\), the nearest integer contributes at most \(e^{O(Y)}\) since its separation from \(x\) is at least \(e^{-2Y}\). [Ford–Soundararajan–Zaharescu, Lemma 2](https://arxiv.org/pdf/0805.2745#page=14)

Pair the source zeros \(\beta+i\gamma\) and \(1-\beta+i\gamma\), and put \(v=|\beta-1/2|\). Replacing \(x^{\rho-1/2}\) by \(e^{i\lambda\gamma}\) costs at most \(C\lambda^2\sum_\rho v^2e^{\lambda v}\) prior to division by \(T\). The proved density estimate gives \(\#\{\rho:0<\gamma\le2T,\ v\ge u\}\ll_f T\log T\,e^{-c_f u\log T}\) for \(u>0\). Integration of \((2u+\lambda u^2)e^{\lambda u}\) against this tail bounds the sum by \(O_f(T/\log T)\). These forms have unitary central character, as required. [Beckwith–Liu–Thorner–Zaharescu, Theorem 1.1](https://arxiv.org/abs/2103.01956)

Integrating by parts in the Stieltjes integral against \(d(N-\Phi)\) now yields
\[
 \frac1T\int_T^{2T} S(t)e^{i\lambda t}\,dt
 =\frac{\Lambda_f(x)}{2\pi i\sqrt{x}\lambda}
 +O_f\left(\frac{Y}{\log T}+\frac{e^{O(Y)}(\log T)^2}{T}\right).
\]
Here \(S(t)=O_f(\log T)\), \(\Phi'(t)=O_f(\log T)\), and \(\Phi''(t)=O_f(1/T)\) on the dyadic interval. The ordinary mean of \(S\) is \(O_f(\log T/T)\) by the two-sided Turing estimate. [Booker, §4, especially Theorem 4.5](https://arxiv.org/pdf/math/0507502#page=14)

Take for \(\mathcal P\) the primes up to \(Y\) splitting completely in the finite Galois extension cut out by the weight-one representation; then \(a_p=2\). The nonnegative trigonometric polynomials \(D_\pm(t)=\prod_{p\in\mathcal P}(1\pm\sin(t\log p))\) have dyadic mean \(1+o(1)\). Their frequency coefficient absolute sum is at most \(2^{\pi(Y)}\le(\log T)^{1/2}\) for sufficiently small \(c_0\), and every nonzero frequency has absolute value \(\gg e^{-O(Y)}\). Only the single-prime terms survive in the main term when testing \(S\) against \(D_\pm\), by unique factorization. The total transported error is \(o(1)\). Therefore
\[
 T^{-1}\int_T^{2T} S(t)D_\pm(t)\,dt
 =\mp\sum_{p\in\mathcal P}\frac{2}{2\pi\sqrt p}+o(1).
\]
The prime number theorem in Chebotarev classes makes the sum \(\gg_f\sqrt Y/\log Y\). Positivity of the test and its mean prove (2). These are consequences of established zero-density and explicit-formula theorems. The conclusion concerns an indexed model comparison, not the real parts of the zeros.
