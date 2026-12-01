# Level 23 exterior derivative at abscissa \(5/2\)

Fix the physical-height convention \(F(s)=c^{-s}\Gamma(s)L(s)\), \(c=2\pi/\sqrt{23}\), \(L=L(s,\eta(z)\eta(23z))\). With \(d\mu_\lambda(h)=e^{-h^2/(4\lambda)}dh/\sqrt{4\pi\lambda}\), put \(F_\lambda(s)=\int_{\mathbb R}F(s+h)d\mu_\lambda(h)\), with \(F_0=F\). Then at \(s=5/2+iT,\ |T|\ge490,\ 0\le\lambda\le1/8\),
\[
 \left|\frac{F'_\lambda(s)}{F_\lambda(s)}-\log(s/c)\right|<0.374 .
\]
The logarithm is principal. In particular the real part of the logarithmic derivative differs from \(\log(|s|/c)\) by less than \(0.374\). The integer/rational verifier [level23-exterior-small.py](level23-exterior-small.py) gives \(0.373648\) as an upper bound. All heights and heat times in the stated range are covered by the analytic estimates below.

**Comparison integral.** By symmetry use \(t=T\ge490\) and \(\lambda>0\). Write \(V=\log(s/c)=b+i\omega\), \(G(s)=c^{-s}\Gamma(s)\), \(C=G(s)e^{\lambda V^2}\). The comparison for \(F_\lambda\) is \(C=\int G(s)e^{hV}d\mu_\lambda(h)\). Up to its absolute prefactor \(e^{\lambda\omega^2}<1.362\), the normalized absolute integration measure of this tangent model is \(Z\sim N(m,v)\), \(v=2\lambda,\ m=vb\). We use \(b>5.9,\ b<\log t+.01,\ |\omega|<\pi/2\).

On \(h\ge-1\), integrate the digamma estimate \(|\psi(x+it)-\log(x+it)|\le\pi/(2t)\) and \(|\log(s+h)-\log s|\le |h|/t\). The first estimate follows by bounding the sum-integral error defining \(\psi\) by \(\int_0^\infty |x+u+it|^{-2}du\). If \(R(h)=G(s+h)/(G(s)e^{hV})\), then
\[
 |\log R(h)|\le(\pi|h|/2+h^2/2)/t\le(h^2+1.24)/t,\qquad
 |G'(s+h)/G(s+h)-V|\le(\pi/2+|h|)/t.
\]
For every Gaussian \(Z\sim N(\mu,v)\) with \(|\mu|\le vb\), \(0<v\le1/4\), set \(J=1.009,\ K=.0076\). We have
\[
 \mathbb E e^{(Z^2+1.24)/t}<J,\qquad
 \mathbb E\big[e^{(Z^2+1.24)/t}(\pi/2+|Z|)/t\big]<K .
\]
Indeed the first equals \(e^{1.24/t}(1-2v/t)^{-1/2}e^{\mu^2/(t-2v)}\). For the second, the further tilted normal has mean \(\mu/(1-2v/t)\) and variance \(v/(1-2v/t)\). The functions \((\log t+.01)^2/(t-.5)\) and \((\log t+.01)/t\) decrease beyond 490. At this endpoint one may use \(\log490+.01<6.21\). Thus \(J-1\) bounds the integrated gamma substitution error.

**Euler coefficients and the tilt.** Let \(M=65536,\ u=\log n\). Multiplying by \(n^{-h}\) moves the Gaussian mean to \(v(b-u)\). For \(2\le n\le M\) its absolute value is at most \(vb\), and its prefactor *including* the unshifted envelope is
\[
 e^{\lambda(\omega^2-u(2b-u))}\le 1.
\]
Indeed \(.69<u<11.1,\ 2b>11.8\); the minimum of \(u(11.8-u)\) on those endpoints exceeds \(\pi^2/4\). For \(n=1\) keep \(P=1.362\). Euler's pentagonal theorem gives the integer coefficients \(a(n)\) from \(q\prod_{k\ge1}(1-q^k)(1-q^{23k})\). The verifier sums exactly rounded upper bounds for \(S_j=\sum_{2\le n\le M}|a(n)|(\log n)^j n^{-5/2}\), proving
\[
 S_0<.263581480241,\qquad S_1<.243148618395 .
\]
Its logarithm uses the power series of \(2\operatorname{arctanh}\) after binary range reduction and its square root uses integer square root.

Use the Hecke bound \(|a(n)|\le d(n)\) for \(n>M\). Denote
\[
 A_{r,j}=r\int_M^\infty x^{-r}(1+\log x)(\log x)^j\,dx,\quad j=0,1 .
\]
Partial summation with \(\sum_{n\le x}d(n)\le x(1+\log x)\) bounds each tail with exponent \(r\) by \(A_{r,j}\). For \(h\ge-.5\) take \(r=2\); on \(-1\le h<-.5\) take \(r=1.5\). The tilted normal measure of the latter interval is at most \(p_-=.00137\), by \(\Pr(Z<-.5)\le\frac12e^{-(.5+2\lambda b)^2/(4\lambda)}\le\frac12e^{-b}\). On that interval \(|R(h)|<J_-=1.005\). Thus the \(j\)-th arithmetic tail has relative norm \(\le P(JA_{2,j}+p_-J_-A_{1.5,j})=:D_j\). Its additional contribution weighted by \(|G'/G-V|\) when \(j=0\) is bounded by \(D_*:=P(K A_{2,0}+p_-J_-(2.6/490)A_{1.5,0})\).

**Lower integration range.** Its omission from the tangent model costs at most \(P e^{-2b}/2<.000006\) since the cutoff is \(h=-1\). On \(-3\le h\le-1\), equivalently \(-.5\le\Re(s+h)\le1.5\), the completed function satisfies
\[
 |F(s+h)|/|G(s)|\le18/t .
\]
To see this apply Phragmén–Lindelöf to \(F(w)e^{-i\pi w/2}/(w+3)\) on this strip. On the right Euler's bound gives \(|L|\le\zeta(3/2)^2<9\); on the left use reflection \(F(w)=F(1-w)\). The half-integer gamma formula bounds both edges by \(9\sqrt{2\pi}c^{-3/2}\). Since \(|w+3|\le1.001t\) and \(|\Gamma(5/2+it)|\ge t^2\sqrt\pi e^{-\pi t/2}\), the assertion follows. The required strip growth follows from the completed cusp-form Mellin integral.

For the numerator \(F'_\lambda-VF_\lambda\), integrate by parts over the whole Gaussian, then reverse that integration on \(h\ge-1\). The original integrand on \(h<-1\) is consequently weighted by \(h/(2\lambda)-V\) and there is an endpoint \(F(s-1)e^{-1/(4\lambda)}/\sqrt{4\pi\lambda}\). Put \(B=(b^2-\omega^2)^{1/2}>.96b\). The central range in units \(|C|\) costs less than .0001 for the value, since \((18/t)e^{-B}/2<.0001\). For the weighted integral plus endpoint use \(\int_{-\infty}^{-1}|h|/(2\lambda)d\mu_\lambda=e^{-1/(4\lambda)}/\sqrt{4\pi\lambda}\). The bound is
\[
 \frac{18}{t}\left(1.54e^{-\sqrt{.9}\,B}+\frac{1.27b}{2}e^{-B}\right)<.0008 .
\]
Here \(|V|<1.27b\) and \((4\pi\lambda)^{-1/2}e^{-.1/(4\lambda)}<.77\), retaining the remaining Gaussian exponent to combine with \(e^{-\lambda B^2}\).

For \(h<-3\) put \(k=-4-h\ge-1\); reflection gives \(|F(s+h)|=|F(s+k)|\). After dividing by \(|C|\) use \(|L(s+k)|<9\) and the bound for \(R(k)\). The remaining density satisfies
\[
 e^{bk-\lambda b^2}d\mu_\lambda(k+4)
 =e^{-2b}e^{-(4k+12)/(4\lambda)}
       d\mu_\lambda(k-m+2)\le e^{-2b-2/\lambda}d\mu_\lambda(k-m+2).
\]
For this Gaussian of mean \(m-2\), completing the square as above gives \(\mathbb E e^{(k^2+1.24)/t}<2\), \(\mathbb E[|k|e^{(k^2+1.24)/t}]<10(b+1)\), using \(|m-2|\le b/4+2\). Even weighted by \((4+|k|)/(2\lambda)+1.27b\) the relative bound is \(<10^{-8}\), since it is at most \(9P(b+1)e^{-2b-2/\lambda}(6/\lambda+2.6)\). This also bounds the unweighted reflected contribution.

**Assembly.** The verifier substitutes rational upper bounds for every constant in
\[
 \frac{|F_\lambda-C|}{|C|}
 \le P(J-1)+JS_0+D_0+.0001+.000006+10^{-8}<.279177,
\]
\[
 \frac{|F'_\lambda-VF_\lambda|}{|C|}
 \le K(P+S_0)+JS_1+D_1+D_*+.0008+10^{-8}.
\]
Dividing the latter by one minus the first upper bound gives a number \(<.373648\). Absolute convergence of the Gaussian convolution and its derivative give the endpoint \(\lambda=0\) by passage to the limit. For an upper zero at height \(y\le1/2\) in the spectral plane with \(|\Re z|\ge490\), plugging this exterior derivative into the earlier Poisson comparison yields the coefficient \((4/(5/2))(\log(490/c)-.374-2/(3/2))>6.7\) in the differential inequality for \(y^2\). The ordinate restriction matters for that application.


## Other exterior abscissae

A finer arithmetic tail decomposition gives the following bounds for the same complex error. Both signs of \(T\), all \(|T|\ge490\), and \(0\le\lambda\le1/8\) are covered. For \(\sigma\ge5/2\) the bound on each row also holds on \([\sigma,4]\); the displayed constants improve with the abscissa. The verifier computes the powers \(n^{-\sigma}\) with two integer square roots.

| \(\sigma\) | Upper bound on \(\left|F'_\lambda/F_\lambda-\log(s/c)\right|\) |
|---:|---:|
| 2 | 1.152978 |
| 2.25 | .547932 |
| 2.5 | .358693 |
| 2.75 | .256713 |
| 3 | .192534 |
| 3.25 | .149041 |
| 3.5 | .118112 |
| 3.75 | .095354 |
| 4 | .078184 |

Write \(u=\min(1,\sigma-1.5)\). Use \(h\ge-u\) as the direct Euler range. The gamma estimates \(J,K\), including their numeric constants, remain valid for \(2\le\sigma\le4\) since \(\log(|s|/c)<\log t+.01\). The sums \(S_j\) now have exponent \(\sigma\). The tail \(h\ge0\) costs \(PJ A_{\sigma,j}\); on the bin \(-i/8\le h\le-(i-1)/8\), \(1\le i\le8u\), it costs at most \(P J_- A_{\sigma-i/8,j}\exp(-2b(i-1)/8)/2\). For the digamma-weighted tail replace \(J\) by \(K\) on \(h\ge0\) and include \((2.6/490)\) on the negative bins. The negative tangent omission costs \(P e^{-2ub}/2\).

Put \(D=2\sigma-1\). The central original range is \(-D+u\le h\le-u\), symmetric under \(h\mapsto -D-h\). If \(5/2\le\sigma\le4\) then \(u=1\), and the previous bound \(18/t\) on the ratio to \(|G(s)|\) remains valid. On \(-.5\le\Re(s+h)\le1.5\) this follows by the previous strip bound and monotonicity of \(|G(\sigma+it)|\) (the real gamma logarithmic derivative minus \(\log c\) is positive). On \(1.5\le\Re(s+h)\le\sigma-1\), use \(|L|<9,\ |h|\le2.5\) and \(|G(s+h)/G(s)|\le e^{-b}e^{(2.5^2+1.24)/490}\). Reflection treats the remaining central points. The reflected tail proof uses the shift 2 again: its leftover negative exponent numerator \((2D-4)k+D^2-4\) is at least \(D(D-2)\ge8\) for \(k\ge-1\). The factor \(4\) in the derivative weight is now \(D\le7\); the resulting reflected contribution is bounded by \(9P(b+1)e^{-2b-2/\lambda}(7/\lambda+2.6)<10^{-8}\).

For \(\sigma=2,9/4\), we have \(u=\sigma-1.5\). On the central range the PL bound can use \(|L(1.5+it)|<2.05\) since \(1+S_0(1.5)+A_{1.5,0}<2.05\) by the verifier. The exact modulus of \(\Gamma(.5+it)\) is at least \(.999\sqrt{2\pi}e^{-\pi t/2}\) here. Also \(|\Gamma(\sigma+it)/\Gamma(.5+it)|\ge t^{\sigma-.5}e^{-(\sigma-.5)\pi/(2t)}\), by the digamma estimate. Repeating the central PL estimate therefore gives \(|F(s+h)/G(s)|\le C_u=2.2(4/(3t))^u\). Taking \(.229^4>4/1470\) bounds this constant using rational operations. As before the central value and derivative integrals including the junction are at most
\[
 C_u e^{-.96ub}/2,\qquad C_u\left((1.54/u)e^{-.91ub}+.635b e^{-.96ub}\right)
\]
respectively. For \(k=-D-h\ge-u\) use a Gaussian shift \(3/2\) in the reflected tail. Its leftover exponent numerator is at least \((D-1.5)(D+1.5-2u)=(D-1.5)(3.5)\ge5.25\). The reflected Euler bound is \(2.05\) since \(\sigma+k\ge1.5\). The same shifted Gaussian moments as before give even for the weighted reflected contribution
\[
 2.05P(b+1)e^{-1.5b-5.25/(4\lambda)}(6/\lambda+2.6)<5\cdot10^{-6}.
\]
The bounds involving \(b\) and \(\lambda\) in these end estimates are largest at the substituted endpoints \(b=5.9,\ \lambda=1/8\). The original assembly with these tail, central and reflected costs gives the table.


## Comparison with the Euler product at the complex saddle

Write \(w=s+2\lambda V\). The following table gives the sharper disk radius \(D\) and the one-sided loss \(D_-\). Thus
\[
 |F'_\lambda/F_\lambda-V|<D,\qquad
 \Re(F'_\lambda/F_\lambda)>\log(|s|/c)-D_- .
\]

| \(\sigma\) | \(D\) | \(D_-\) |
|---:|---:|---:|
| 2 | .786547 | .672576 |
| 2.125 | .505717 | .412143 |
| 2.25 | .391296 | .314315 |
| 2.375 | .326211 | .262765 |
| 2.5 | .281299 | .228921 |
| 2.75 | .216333 | .180476 |
| 3 | .170804 | .146128 |
| 3.25 | .137212 | .120156 |
| 3.5 | .111713 | .099878 |
| 3.75 | .091988 | .083749 |
| 4 | .076522 | .070772 |

To include eighth-integral \(\sigma\) use three integer square roots in the sparse sums. For the two additional inner lines use \(.479^8>4/1470\) to bound \(C_u\) by \(2.2(.479)^{8u}\). The preceding proof is unchanged.

For \(n\le M\) the whole Gaussian tangent integral with the \(n\)-th Dirichlet term, divided by \(C\), is
\[
 n^{-w}\exp(\lambda(\log n)^2).
\]
In replacing it by \(n^{-w}\), its absolute error relative to \(n^{-\sigma}\) is bounded by
\[
 T_n=\min\!\left(1,\frac{\log n}{2.71(2b_0-\log n)}\right),\qquad b_0=5.9.
\]
Indeed \(e^x-1\le x e^x\) for \(x\ge0\), and \(\lambda e^{-\lambda A}\le1/(eA)\) for \(A>0\). The alternate bound 1 follows directly because \(\log n<2b\). For \(n\le256\) the tangent integral omitted at \(h<-u\) has absolute size at most \(n^{-\sigma}\min(1,e^{-2ub_0}n^{2u}/2)\). Its shifted Gaussian mean is \(2\lambda(b-\log n)\ge0\) and the full absolute prefactor is at most one for \(n\ge2\). For \(256<n\le M\) use \(n^{-\sigma}\) itself. Denote these respective normalized cut bounds by \(B_n\).

In the preceding value and derivative numerators replace the finite arithmetic terms \(JS_j\) by
\[
 (J-1)S_j+\sum_{2\le n\le M}|a(n)|n^{-\sigma}(\log n)^j(T_n+B_n)+A_{\sigma,j}.
\]
The first summand is the integrated gamma substitution error, the finite sum accounts for the exact arithmetic Gaussian shift and negative cutoff, and the last summand bounds the omitted tail of \(L(w)\) or \(L'(w)\). The terms for \(n=1\), original large-\(n\) tails, gamma derivative and reflected pieces were already counted. The resulting errors \(e_0,e_1\) bound \(|F_\lambda/C-L(w)|\) and \(|(F'_\lambda-VF_\lambda)/C-L'(w)|\), respectively.

For each prime \(p\) let \(t_{p,k}=\alpha_p^k+\beta_p^k\). The determinant is \(\chi_{-23}(p)=(p/23)\), including zero at \(p=23\). The integer recurrence \(t_{p,0}=2,\ t_{p,1}=a(p),\ t_{p,k+1}=a(p)t_{p,k}-\chi_{-23}(p)t_{p,k-1}\) includes the ramified Euler factor. Set
\[
 U_0=\sum_{p,k}\frac{|t_{p,k}|}{kp^{k\sigma}},\qquad
 U_1=\sum_{p,k}\frac{|t_{p,k}|\log p}{p^{k\sigma}}.
\]
The verifier sums \(p^k\le M\) and bounds the residual contributions by \(2\int_M^\infty x^{-\sigma}(\log x)^jdx\) for \(j=0,1\). Denote the resulting upper bounds by the same \(U_j\). At \(w\) the Euler product gives \(|L(w)|\ge e^{-U_0}\), \(|L'(w)/L(w)|\le U_1\). The normalized error relative to \(V+L'(w)/L(w)\) is at most
\[
 R=\frac{e_1+U_1e_0}{e^{-U_0}-e_0}.
\]
The certificate checks positivity of the denominator and uses the seventh Taylor polynomial as a rational lower bound for \(e^{-U_0}\). Adding \(U_1\) gives the complex disk column.

At each \(p\le256\) with \(a(p)=-1\), \(\chi_{-23}(p)=1\), the first two traces are both \(-1\). For \(x=p^{-\Re w}\le1/4\) one has
\[
 \max_{-1\le v\le1}\{-xv-x^2(2v^2-1)\}=x-x^2.
\]
Taking \(v=\cos(\Im(w)\log p)\), this bounds their contribution to \(\Re(-L'/L)(w)\). Since \(x-x^2\) increases on this range, its bound at \(p^{-\sigma}\) saves \(2p^{-2\sigma}\log p\) over the absolute sum at \(\sigma\). The verifier uses downward-rounded logarithms and reciprocal powers to subtract the sum of these improvements from \(U_1+R\). For example \(\sigma=9/4\) gives the basic high-ordinate contraction coefficient
\[
 \frac4{9/4}\left(\log(490/c)-.314315-\frac2{9/4-1}\right)>7.128 .
\]
