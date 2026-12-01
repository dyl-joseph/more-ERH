# A counterexample to the Dimitrov–Lucas kernel criterion and a replacement for the level-23 eta product

Private working note. Write \(J^{d,n}(X)=\sum_{j=0}^d\binom dj\gamma_{n+j}X^j\) when \(G(z)=\sum\gamma_jz^j/j!\). For the positive eta kernels below, all \(\gamma_j\) are positive. The sign of a discriminant is invariant under multiplication of \(\gamma_j\) by a positive geometric sequence.

## The diagonal in the published proof

Theorem 1 asserts a third-order Turán inequality for every admissible even kernel \(K\) satisfying \((\log K(\sqrt x))''<0\). Write \(h(t)=K'(t)/(tK(t))\). In the paper's equation (11),
\[
 A(y,z)=(z^2-y^2)K(y)K(z)(h(y)-h(z)).
\]
For fixed \(y>0\), \(h'(y)<0\). If \(v=z-y\), Taylor expansion gives \(A(y,y+v)=C_yv^2+O(v^3)\), where \(C_y=-2yK(y)^2h'(y)>0\). With the partial derivative taken at fixed \(z\),
\[
 R_y(z)=\frac{\partial_y A(y,z)}{A(y,z)}=-\frac{2}{z-y}+O(1).
\]
Page 1020, immediately before (14), applies the mean value theorem to \(R_y\) between arbitrary positive \(z_1,z_2\). When \(z_{1,2}=y\mp v\), the difference is \(-4/v+O(1)\). The determinant \(A(y,z_1)A_y(y,z_2)-A(y,z_2)A_y(y,z_1)\) is \(-4C_y^2v^3+O(v^4)\). A set of pairs crossing the diagonal has the opposite sign from that used in the proof. This rules out the pointwise argument. The next calculation independently refutes the general conclusion. [Dimitrov–Lucas, Definition 1, Theorem 1, pp. 1016–17 and 1020–21](https://www.researchgate.net/publication/257765645_Higher_order_Turan_inequalities_for_the_Riemann_xi-function)

Take \(K(u)=\exp(-u^2-\epsilon u^6)\), \(\epsilon=10^{-6}\). This function is entire, positive, even and strictly decreasing on the positive axis. Every derivative has the required decay and \((\log K(\sqrt x))''=-6\epsilon x<0\). Here \(A=6\epsilon K(y)K(z)(z^2-y^2)^2(z^2+y^2)\). At \(y=1\), subtracting \(K'(1)/K(1)\) from \(R_1(z)\) gives \(104/15\) at \(z=1/2\) and \(-14/15\) at \(z=2\).

Normalize \(\gamma_n=\frac{n!}{(2n)!}\int_{\mathbb R}u^{2n}K(u)\,du=\sqrt{\pi}\,4^{-n}g_n\). Then \(g_n=\mathbf E[\exp(-\epsilon Y^3)]\) for \(Y\) gamma distributed with shape \(n+1/2\) and unit rate. The two sums \(\sum_{j=0}^m(-\epsilon)^j(n+1/2)_{3j}/j!\), \(m=13,12\), enclose \(g_n\) from below and above by Taylor's remainder. Using \(T_1=g_1^2-g_0g_2,\ T_2=g_2^2-g_1g_3,\ U=g_1g_2-g_0g_3\), exact interval arithmetic gives
\[
 -970113645193806250873
 <10^{30}\operatorname{disc}(J_g^{3,0})
 =10^{30}\,27(4T_1T_2-U^2)
 <-970113645193806250872.
\]
At small positive \(\epsilon\), the discriminant starts at \(-972\epsilon^2+O(\epsilon^3)\), since \(T_1,T_2,U\) start at \(15\epsilon,21\epsilon,36\epsilon\). The half-line convention changes only the positive scale.

I located no published author or publisher correction to this argument in searches of the title, DOI, the authors' names, and corrigendum/erratum/counterexample terms. The Riemann-\(\xi\) cubic corollary has independent proofs. Its truth does not supply the missing universal kernel implication. [Griffin–Ono–Rolen–Zagier, Theorem 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561287/) · [Griffin et al., Corollary 1.3 and §5](https://arxiv.org/pdf/1910.01227)

## A direct analytic proof for all cubic shifts at level 23

Let \(K_0=\mathbf Q(\alpha)\), \(\alpha^3-\alpha-1=0\). Its signature is \((1,1)\). The form \(f=\eta(z)\eta(23z)\) has \(L(f,s)=\zeta_{K_0}(s)/\zeta(s)\). The standard completion is \(\Lambda(s)=(\sqrt{23}/(2\pi))^s\Gamma(s)L(f,s)\). Its Mellin integral at \(1/2+w\) equals \(\int_{\mathbb R}e^{wu}\phi(u)\,du\), with
\[
 \phi(u)= e^{u/2}\eta(ie^u/\sqrt{23})\eta(i\sqrt{23}e^u).
\]
The completion is entire of order one, real on the real axis, even about its center, and its zeros satisfy \(|\Re w|\le1/2\) by the Euler product and functional equation. Thus \(G(z)=\Lambda(1/2+\sqrt z)\) is entire of order at most \(1/2\), has a genus-zero product, and has strictly positive Taylor coefficients. [Sugiyama, introduction and §4](https://www.academia.edu/110004400/On_a_Congruence_of_Fourier_Coefficients_of_an_Eta_Product) · [Level-23 newform and Artin field](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/1/b/a/)

Set \(a=(\log23)/2,\ W(v)=-\log(e^{v/4}\eta(ie^v))\), \(V=-\log\phi\). Eta inversion makes \(W\) even and \(V(u)=W(u-a)+W(u+a)\). The Euler product gives \(W''(v)\ge(\pi/12)e^v\) for \(v\ge0\). Indeed the contribution of \(e^{-y}/k,\ y=2\pi km e^v\), to \(W''\) is \(y(y-1)e^{-y}/k>0\). Evenness and \(e^{|u\pm a|}\ge e^{\pm u+a}\) for the corresponding two terms give
\[
 V''(u)\ge C\cosh u,\qquad C=\pi\sqrt{23}/6>5/2 .
\]
For the probability law with density proportional to \(e^{hu}\phi(u)\), integration by parts gives \(\operatorname{Cov}(U,V'(U)-h)=1\). The independent-copy covariance identity, using \(V''\ge C\), yields \(\operatorname{Var}U\le1/C\). Therefore \(\Re\mathbf E\exp(it(U-\mathbf EU))\ge1-t^2/(2C)>0\) for \(|t|\le2\), all real \(h\). The completed integral cannot vanish there.

The squared zeros now lie within angle \(\delta=2\arctan(1/4)\) of the negative real axis. This closed sector is convex. Gauss–Lucas for partial genus-zero products and compact convergence of their derivatives give the same sector for every \(G^{(n)}\). Each derivative still has positive coefficients and a genus-zero product with infinitely many zeros (otherwise it would be a polynomial).

Here is a short elementary proof of strict cubic hyperbolicity from this sector. A real-rooted monic cubic, after translation, can be written \(x^3-3s^2x+2s^3v\), \(s\ge0, |v|\le1\). Write \(\partial=d/dx\). After applying \(1+A\partial+B\partial^2\) and translating to depress the resulting cubic, it becomes
\[
 y^3-3(s^2+A^2-2B)y+2(s^3v+A^3-3AB).
\]
If \(B>0,\ 3A^2>8B\), then \((A^2-2B)^3-(A^3-3AB)^2=B^2(3A^2-8B)>0\). The triangle inequality and \(\alpha^{3/2}+\beta^{3/2}\le(\alpha+\beta)^{3/2}\) show that the new cubic has three distinct real roots. A conjugate factor pair has \(A=2r\cos\theta,\ B=r^2\) with \(|\theta|\le\delta\). It satisfies this inequality because \(\sin\delta=8/17<1/\sqrt3\). The product of two real factors also satisfies it; a single linear differential operator \(1+r\partial,\ r>0\), preserves real-rootedness by Rolle or interlacing. Apply finite factor products to \(x^3\), pass to the coefficientwise limit, and reserve one quadratic pair to apply last. This yields three distinct real roots of \(G^{(n)}(\partial)x^3\). Reversing coefficients gives \(J^{3,n}\). Positivity of the coefficients makes all three roots negative, for every integer \(n\ge0\).

## A stronger all-shift conclusion through degree 23

For \(u\ge0\), \(V'(u)\ge C\sinh u\). Put \(P(u)=97u^2/80+13u^4/125+17u^6/5000\) and \(H_h(u)=\phi(u)\operatorname{sinhc}(hu)e^{P(u)}\), where \(\operatorname{sinhc}(x)=\sinh(x)/x\), continuously extended at zero. For \(|h|\le1/2\), \(H_h\) is strictly decreasing on \(u>0\). Indeed \(d\log\operatorname{sinhc}(hu)/du\le h^2u/3\), by comparing the power series in \(3(x\cosh x-\sinh x)\le x^2\sinh x\). The linear, cubic and quintic coefficients in \(P'(u)+u/12\) are bounded above by those in \(C\sinh u\).

Write \(q=45/34,\ \tau=2\pi/q=68\pi/45\). For \(0<t\le\tau\), the primitive starting at zero of \(u e^{-P(u)}\sin(tu)\) is nonnegative everywhere and positive after the origin. To see this, a full cycle has length \(Q=2\pi/t\ge q\). In the first cycle, substitute \(u=Qz\). The ratio \(e^{-P(Qz)+P(qz)}\) is decreasing in \(z\), while \(\sin(2\pi z)\) changes sign once on \((0,1)\). Hence positivity of the full first cycle follows from positivity at \(Q=q\). On later cycles \(u e^{-P(u)}\) decreases, and pairing two half cycles gives a positive total. The primitive has its minima over each cycle at an endpoint.

At \(Q=q\), the required integral is \(\int_0^1 z e^{-P(qz)}\sin(2\pi z)\,dz\). The verifier uses the order-20 exponential polynomial in \(P(qz)\) and the odd sine polynomial through degree 35 at \(710z/113\). Its exact rational integral lies between \(735454\times10^{-9}\) and \(735455\times10^{-9}\). The exponential and sine remainders are bounded respectively by \(P(q)^{21}/21!\) and \((710/113)^{37}/37!\), both below \(10^{-11}\) (for the sine use the equal degree-36 Taylor polynomial). The change from \(2\pi\) is below \(6\times10^{-7}\). Their total effect is below \(10^{-6}\). Integration by parts with \(H_h\) gives
\[
 \frac{\Im\Lambda(1/2+h+it)}{2h}
   =\int_0^\infty H_h(u)\,u e^{-P(u)}\sin(tu)\,du>0
 \qquad(0<|h|\le1/2,\ 0<t\le\tau).
\]
On the real axis the integral is positive. Consequently all off-line zeros have \(|\Im s|>\tau\). Squaring gives angle \(\delta_*=2\arctan(1/(2\tau))\) and \(\sin^{-2}\delta_*=(\tau+1/(4\tau))^2>23\). The sector lemma gives hyperbolicity in every shift through degree 23. Strictness follows by taking a slightly wider open sector still satisfying \(d<\sin^{-2}\delta\). In a finite conjugation-stable subproduct with at least \(d\) roots of \(G^{(n)}\), all coefficients can be perturbed in a real open ball while keeping all roots in the wider sector. Multiplying by the remaining factor with nonzero constant term maps the first \(d+1\) coefficients invertibly and triangularly onto the first \(d+1\) product coefficients. Thus the Jensen polynomial is interior to the set of real-rooted degree-\(d\) polynomials, which forces simple roots. [Griffin et al., Lemmas 5.1–5.2, after Chassé](https://arxiv.org/pdf/1910.01227#page=12)

## A quantitative discriminant bound from the eta moments

There is a second proof for seven arithmetic factors that quantifies the cubic inequality. For \((a,b)=(1,23),(2,22),(3,21),(4,20),(6,18),(8,16),(12,12)\), use the analogously completed form \(\eta(az)\eta(bz)\). Write \((A,B,C,D)=(\gamma_n,\gamma_{n+1},\gamma_{n+2},\gamma_{n+3})\) and
\[
 H=4(B^2-AC)(C^2-BD)-(BC-AD)^2.
\]
At every one of the seven levels,
\[
 \frac{H}{B^2C^2}>
 \begin{cases}
  3.90\cdot10^{-8},&0\le n<300,\\
  0.31/(n+3/2)^3,&n\ge300.
 \end{cases}
\]
The cubic discriminant is \(27H\). The first, second and fifth pairs give relative factors of mixed \(S_3\) cubics over \(\mathbf Q\). Each of the other four gives a relative factor of a quartic of signature \((2,1)\) over a real quadratic field. In the latter cases the ring class field group is dihedral of order eight. The fixed field of a complex-conjugation reflection \(c\) has two real embeddings by the centralizer count. Its permutation character is \(1+\chi_E+\rho\), with \(E\) the real quadratic field fixed by \(\langle c,r^2\rangle\), \(r\) a generator of the order-four rotations, and \(\rho\) the two-dimensional representation of the eta form. [Sugiyama, introduction and Theorems 4.1–4.2](https://www.academia.edu/110004400/On_a_Congruence_of_Fourier_Coefficients_of_an_Eta_Product)

**Analytic bound for the tail of shifts.** For \(1\le R\le23\) let \(\phi_R(u)=e^{u/2}\eta(ie^u/\sqrt R)\eta(i\sqrt R e^u)\), \(g(x)=\phi_R(\sqrt x)\), and \(p=n+1/2\). Let \(X\) have density proportional to \(x^{p-1}g(x)\). Put \(\mu=\mathbf EX,\ c=p\operatorname{Var}(X)/\mu^2,\ t=\mathbf E[(X-\mu)^3]/\mu^3\). The moment ratios give \(r=AC/B^2=(p+c)/(p+1)\) and \(s=A^2D/B^3=p^2(1+3c/p+t)/((p+1)(p+2))\). Writing \(a_0=1-r\) and \(b_0=s-3r+2\),
\[
 \frac{H}{B^2C^2}=\frac{4a_0^3-b_0^2}{r^2},\qquad
 b_0=\frac{4-6c+p^2t}{(p+1)(p+2)}.
\]
In particular, for \(c<1\) the exact discriminant test is
\[
 |4-6c+p^2t|<2(p+2)(1-c)^{3/2}/\sqrt{p+1}.
\]

To bound those two centered moments put \(L=\log\phi_R,\ v=-(\log g)'\), \(W=v'\). The eta product on \(u\ge0\) gives \(L'\ge 1/2-y,\ L''\le-y\), where \(y=\lambda e^u\), \(\lambda=(\pi/12)(\sqrt R+1/\sqrt R)\le 2\pi/\sqrt{23}<1.315\). Each term from \(\log(1-e^{-w})\) has positive first derivative and negative second derivative when \(w\ge1\), as follows by the series for the logarithm. Here \(w\ge2\pi/\sqrt{23}>1\). Evenness and concavity give \(v\ge0\). For \(x=u^2\),
\[
 (2xv-x^2W)/3=(u^2 L''-5uL')/12\le40 .
\]
Indeed it is bounded above by \(\lambda e^u(5u-u^2)/12\); on \([0,4],[4,4.5],[4.5,5]\) use maximum quadratic factors \(6.25,4,2.25\) and exponential bounds \(55,91,149\), respectively. Beyond 5 the upper bound is nonpositive.

It follows that \(W\ge-120/x^2\), so the density of \(X\) is log-concave when \(p\ge121\). For \(Y=X^3\) the negative log-density has second derivative at least \(((p-43)/3)/Y^2\). This follows by differentiating \(Y^{p/3-1}g(Y^{1/3})\). The one-dimensional Brascamp–Lieb variance bound applied to \(Y^{1/3}\) gives \(\operatorname{Var}X\le\mathbf E X^2/(3p-129)\), hence \(c\le p/(3p-130)\le0.4\) at \(p\ge300\). The one-dimensional log-concave skewness bound, applied to \(X\) and \(-X\), yields \(|p^2t|\le2c^{3/2}\sqrt p\). Thus \(|b_0|/(2a_0^{3/2})\le (2/\sqrt p+0.4^{3/2})/0.6^{3/2}<0.8\). Substitution and \(0<r<1\) give \(H/(B^2C^2)>4(1-0.8^2)0.6^3/(p+1)^3>0.31/(p+1)^3\). [Brascamp–Lieb variance inequality](https://doi.org/10.1016/0022-1236(76)90004-5) · [Bubeck–Eldan, Lemma 2](https://arxiv.org/pdf/1412.1587)

**Finite moment integration and its errors.** At the seven levels \(R=b/a\), write \(m_j=\int_0^\infty u^{2j}\phi_R(u)\,du,\ \lambda=2\pi/\sqrt{ab},\ q(u)=\exp(-\lambda e^u)\). The summand uses \(\phi_R(u)=e^{u/2}q(u)\prod_{k\ge1}(1-q^{ak})(1-q^{bk})\) because \(a+b=24\). The verifier forms \(m_j,\ j\le302\), on the mesh \(1/128\) from 0 through 9, with half weight at 0. Common factors cancel. For \(x_j=(2j+1)m_jm_{j+2}/((2j+3)m_{j+1}^2)\), the lower bound uses the identity
\[
 H/(B^2C^2)=4(1-x_n)(1-x_{n+1})-(1-x_nx_{n+1})^2.
\]

Here are error bounds sufficiently loose to be independent of floating-point last digits. On \(|\Im u|\le1/8\) the kernels are analytic and even, and decay at both ends. For \(s\ge0,\ |\phi_R(s+i/8)|\le 4\exp(s/2-\lambda e^s\cos(1/8))\) by the product bound \(\prod(1+q_j)\le e^{\sum q_j}\). On the real half-line the product multiplying \(e^{s/2}q(s)\) exceeds \(1/2\), since \(q^a<0.28,\ q^b<0.002\) and \(\prod(1-v_j)\ge1-\sum v_j\). For \(s\ge1+1/64\) set \(v=s-1/64\). Then \(e^s\cos(1/8)\ge e^v\) and \(|s+i/8|/v\le1+3/128\). For \(0\le s\le1+1/64\), \(|s+i/8|<1.04\), whereas integrating over \(1.1\le u\le1.2\) gives \(m_j>0.0002(1.1)^{2j}\). Combining both parts shows that the integral of the absolute value along either shifted line is \(<10^9\) times the real whole-line integral, uniformly for \(2j\le604\). Moving the Fourier contour in Poisson summation gives relative error at most \(2\cdot10^9/(\exp(2\pi\cdot16)-1)<10^{-33}\). For \(s\ge9\), \(604\log s+s/2\le e^s/4\) by differentiation. Since \(\lambda>\tfrac12\), the omitted real mesh tail is bounded by a first-rectangle estimate for the decreasing function \(\exp(-e^s/4)\) and its integral. Its relative size is \(<10^{-400}\).

Eighty factors in each product give relative error below \(10^{-43}\) from the two geometric tails. The verifier uses 60 decimal digits, correctly rounded elementary exponentials and square roots, and a rational Machin-series enclosure of the input \(\pi\) to \(10^{-59}\). On this mesh \(\lambda e^u<11000\), so its absolute arithmetic error is \(<10^{-53}\), which is also a conservative relative-error bound for \(q\) up to a factor two. The input to each integer power has exponent at most \(24\), and the repeated powers use at most 80 products. Very small underflowed powers alter factors \(1-q^j\) by less than \(10^{-990000}\). Each factor is \(>0.72\), there are 160 factors, at most 302 multiplications by \(u^2\), and at most 1153 positive summands. Standard relative-error accumulation in these positive sums and products gives less than \(10^{-44}\) arithmetic error per final sum, in addition to the integration and product errors. In particular the reconstructed \(x_j\) has relative error below \(10^{-12}\). For computed \(x_j<1\), rounding to denominator \(M=2^{50}\) gives an absolute error \(<112591/M\). The verifier uses that entire interval in both terms of the discriminant.

| Level | Floor of certified lower bound times \(10^{12}\), minimum over \(0\le n<300\) |
|---:|---:|
| 23 | 39006 |
| 44 | 42040 |
| 63 | 43675 |
| 80 | 44745 |
| 108 | 46069 |
| 128 | 46808 |
| 144 | 47316 |

All seven minima occur at \(n=299\). The low-shift integration checks moments rather than tabulated zeros. The first analytic sector proof of the level-23 cubic assertion also stands independently of this quadrature. The work establishes restricted Jensen inequalities. The location of the level-23 zeros at arbitrary heights remains open in this analysis.
