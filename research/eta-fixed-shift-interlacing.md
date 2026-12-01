# The Bessel reference and the zero gaps of the seven weight-one eta factors

Private scratch note, 2026-12-01. All statements concern the original Mellin transform at Taylor shift zero. Zeros of an arithmetic factor are counted in the whole critical strip with their multiplicities.

The positive-proportion theorem (4) below shows that a positive fraction of Bessel intervals contain no arithmetic zero ordinate and a positive fraction contain at least two, in every sufficiently high dyadic interval. A final half-Mellin calculation gives repeated sign changes on every fixed line strictly between the critical line and the right edge of the strip.

## Statement

For \(a=1,2,3,4,6,8,12\), put \(b=24-a\), \(N=ab\), \(c=2\pi/\sqrt N\), \(f(z)=\eta(az)\eta(bz)\). These are primitive, self-dual, weight-one dihedral eigenforms (for the arithmetic identifications see [Sugiyama](https://doi.org/10.14992/00015567), and the identification references in the companion quartic note). Write
\[
 \Lambda(s)=c^{-s}\Gamma(s)L_f(s),\quad
 \Xi(t)=\Lambda(1/2+it),\quad
 \Phi(t)=(\Im\log\Gamma(1/2+it)-t\log c)/\pi.
\]
The log is continuous from zero. The comparison kernel and its transform are
\[
 b_c(u)=2\cosh(u/2)e^{-2c\cosh u},\qquad
 B_c(t)=\int_{\mathbb R} b_c(u)e^{itu}du .
\]
Write \(N_f(t)\) for the number of positive zero ordinates up to \(t\), and \(N_B(t)\) for the number of positive zeros of \(B_c\) up to \(t\). Put \(D=N_f-N_B\) and \(v_\pm=\max(\pm v,0)\). For every fixed \(h>0\),
\[
 \lim_{T\to\infty}\frac1T\int_T^{2T}D(t)_\pm\,dt
 =\lim_{T\to\infty}\frac1T\int_T^{2T}[D(t+h)-D(t)]_\pm\,dt=+\infty. \tag{1}
\]
Among the intervals between successive Bessel zeros wholly contained in \([T,2T]\), let \(E_T\) count the empty intervals and let \(U_T\) be the sum of the numbers of excess arithmetic zero ordinates beyond one per occupied interval. Assign an endpoint ordinate to the interval ending at that ordinate. Then
\[
 E_T/T\longrightarrow\infty,\qquad U_T/T\longrightarrow\infty. \tag{2}
\]
Both quantities are at most \(O(T\log T)\). These conclusions preclude eventual interlacing, even with a bounded discrepancy of the counting functions. They apply regardless of where the arithmetic zeros lie horizontally. The argument for (1) works for any real-zero reference whose counting function is \(\Phi(t)+O(1)\).

## The real-zero reference

The two-sided arithmetic Fourier kernel is \(K(u)=e^{u/2} f(ie^u/\sqrt N)\). Eta inversion gives \(K(-u)=K(u)\), and the eta Euler product gives \(K(u)\sim e^{u/2}e^{-c e^u}\) as \(u\to+\infty\). Thus \(K(u)/b_c(u)\to1\) at both ends. The Bessel integral gives \(B_c(t)=2[H(t+i/2)+H(t-i/2)]\), \(H(t)=K_{it}(2c)\).

For a zero \(z\) of \(H\), the function \(y(x)=K_{iz}(2ce^x)\) satisfies \(-y''+4c^2e^{2x}y=z^2y\) on \(x>0\), \(y(0)=0\), with rapid decay at infinity. Integration by parts gives \(z^2>0\). Thus \(H\) has real zeros. Its integral gives entire order at most one, and evenness gives \(H(z)=H(0)\prod_{\mu>0}(1-z^2/\mu^2)\) over zeros with multiplicity. There are infinitely many eigenvalues of this confining half-line Dirichlet problem. For \(\Im z>0\), the linear-factor distances give \(|H(z+i/2)|>|H(z-i/2)|\). Each factor ratio is greater than one wherever the denominator is nonzero. Symmetry now puts all the zeros of \(B_c\) on the real axis. There they are simple since the derivative of \(\arg H(t+i/2)\) is the strictly negative sum of \((1/2)/((t-\mu)^2+1/4)\) with minus sign over all signed real zeros. See [Lagarias, §2 and §5](https://arxiv.org/abs/0712.3238).

For \(\nu=1/2+it\), the power series for \(I_{\pm\nu}\) and the connection formula for \(K_\nu\) yield
\[
 2K_\nu(2c)=\Gamma(\nu)c^{-\nu}(1+O_c(1/t))
              +\Gamma(-\nu)c^\nu(1+O_c(1/t)).
\]
The series tails follow from \(|(1\pm\nu)_j|\ge |t|^j\); also \(|\Gamma(-\nu)/\Gamma(\nu)|=1/|\nu|\). Consequently its continuous argument agrees with \(\pi\Phi(t)\) to within a constant multiple of \(2\pi\) and \(O_c(1/t)\). Strict monotonicity (conjugate of the preceding translate) places one simple root within \(O_c(1/(t\log t))\) of every sufficiently high solution of \(\Phi(t)\in\mathbb Z+1/2\). In particular \(N_B(t)=\Phi(t)+O(1)\). [DLMF, series](https://dlmf.nist.gov/10.25.E2), [connection formula](https://dlmf.nist.gov/10.27.E4).

## Prime frequencies of the discrepancy

Write \(S=N_f-\Phi\), and use a right-continuous convention. The argument principle and the usual bound for the argument give \(S(t)=O_f(\log(t+2))\). Up to a fixed additive convention, this is the standard argument of \(L_f\) divided by \(\pi\). Its mean over \([T,2T]\) is bounded, by the integrated argument estimate. One can subtract the constant so that the mean tends to zero. All increments are independent of this choice. [Booker, §4, in particular (4.10) and Theorem 4.5](https://arxiv.org/pdf/math/0507502#page=15).

For each fixed rational \(x>1\), the positive-ordinate Landau formula gives
\[
 \frac1T\sum_{T<\gamma\le2T}x^{\rho-1/2}\longrightarrow
 -\frac{\Lambda_f(x)}{2\pi\sqrt x}.
\]
Here \(\Lambda_f(x)\) is the coefficient of \(-L_f'/L_f\) if \(x\) is a prime power and zero otherwise. The formula concerns complex zeros. To use ordinates alone, pair \(\beta+i\gamma\) with \(1-\beta+i\gamma\) at the same positive ordinate and use \(\cosh(v\log x)-1\ll_x v^2\) for \(|v|\le1/2\). The degree-two density theorem \(N_f(1/2+v,2T)\ll_f T^{1-c_1 v}\log T\) gives \(\sum_{T<\gamma\le2T}|\beta-1/2|^2\ll_f T/\log T\) by integrating \(vN_f(1/2+v,2T)\). Hence replacing \(x^{\rho-1/2}\) by \(x^{i\gamma}\) gives the same limit. This step does not assume RH. [Ford–Soundararajan–Zaharescu, Lemma 2](https://arxiv.org/pdf/0805.2745#page=14), [Beckwith–Liu–Thorner–Zaharescu, Theorem 1.1](https://arxiv.org/pdf/2103.01956#page=1).

Stieltjes integration by parts now gives
\[
 \lim_{T\to\infty}\frac1T\int_T^{2T} S(t)e^{it\log x}dt
 =\frac{\Lambda_f(x)}{2\pi i\sqrt x\log x}.\tag{3}
\]
The endpoint terms are \(O_x(\log T/T)\). The smoothed count contributes \(O_x(\log T/T)\), since \(\Phi'(t)=\pi^{-1}\log(t/c)+O(t^{-2})\). For \(0<x<1\), take conjugates in (3). For the increment \(S_h(t)=S(t+h)-S(t)\) the right side gains the factor \(e^{-ih\log x}-1\).

## A finite-dimensional test with arbitrarily large mean absolute discrepancy

Fix a finite set \(P\) of unramified primes split completely in the finite Galois field cut out by the representation. Then \(\Lambda_f(p^k)=2\log p\). For logarithmic phases \(v_p=t\log p\bmod 2\pi\), (3) says that the limiting averages of \(S\) times every trigonometric polynomial in those phases agree with integration on the torus against
\[
 F_P(v)=\sum_{p\in P} f_p(v_p),\qquad
 f_p(v)=-\frac2\pi\sum_{k=1}^\infty\frac{\sin(kv)}{k p^{k/2}}.
\]
Use the centered convention for \(S\). Mixed monomials involving at least two primes have zero mean against \(S\), by unique factorization and (3). For increments use \(F_{P,h}=\sum_p [f_p(v_p+h\log p)-f_p(v_p)]\). The torus variables are independent under Haar measure. Each summand is centered and \(O(p^{-1/2})\) with an absolute constant. Orthogonality, restricted to the first harmonic, bounds the variances below by constant multiples of \(\sum_{p\in P}1/p\) and \(\sum_{p\in P}(1-\cos(h\log p))/p\), respectively. Both diverge as \(P\) exhausts the split primes. Indeed Chebotarev's prime number theorem and partial summation give \(\sum_{p\le Y,\,{\rm split}}\cos(h\log p)/p=o(\log\log Y)\) for fixed \(h>0\), since the main integral is the real part of a bounded multiple of \(\int_{\log 2}^{\log Y} e^{ihu}du/u\).

If \(V\) denotes the variance, independence bounds the fourth moment by \(3V^2+O(\sum_p p^{-2})\). Thus the first absolute moment is \(\gg\sqrt V\) by Hölder. For any such finite torus function \(F\), approximate \(F/\sqrt{F^2+\epsilon}\) uniformly by bounded trigonometric polynomials (its Fejér convolutions), then let \(\epsilon\downarrow0\). Each polynomial is bounded in absolute value by one. It follows that the lower limit of \(T^{-1}\int|S|\) or \(T^{-1}\int|S_h|\) is at least the corresponding \(\int |F|\). Exhaust the primes *after* this lower limit to prove divergence. The bounded signed means give divergence for each sign. Replacing \(\Phi\) by \(N_B\) changes the integrands by bounded quantities. This proves (1). In particular, no assertion about the relative position of any isolated off-axis zero has been used.

## Counting the empty Bessel intervals

In each occupied cell \((\mu_j,\mu_{j+1}]\), match one arithmetic ordinate to the right endpoint. Unmatched points comprise one reference point per empty cell and all surplus arithmetic ordinates. Within \((t,t+h]\), a matched pair contributes zero discrepancy unless the window cuts its cell at one of the two window endpoints. Thus
\[
 |\Delta_h D(t)|\le 2+\#\{\text{unmatched points in }(t,t+h]\}.
\]
Integration over \(T<t<2T\) bounds \(T^{-1}\int|\Delta_h D|\) by \(2+(h/T)\#\{\text{unmatched in }[T,2T+h]\}\). Either endpoint intersects \(O_h(\log T)\) total arithmetic/reference points in the cells omitted or appended, by the unit-interval zero count and the asymptotic Bessel spacing. Finally \(U_T-E_T=O(\log T)\) by the counting formulas at the endpoints. Together with (1) this proves (2).

## Check on the separate large-shift turning calculation

The [turning note](dedekind-exact-turning.md) uses \(U=\log n\), \(M=c_0 U\log U\) in the far-ordinate patch. The local Gaussian relative error \(O(n^{-1/5}M^2)\), divided by the two moduli's relative gap \(\gg U/M^2\), tends to zero. At the ends of the local boxes the suppression is \(\exp(-c n^{1/5}/M^2)\). For \(r\asymp_K n/U\), \(m=n+O(1)\), the far-ordinate gamma gain \(\exp(C_KrM)\) is below \((cM)^{m/4}\) by choosing \(c_0\) small in terms of the fixed field. This consumes only part of the denominator gain \((c|v|^2/M)^m\) for \(|v|\ge4M\). These checks refer to large derivative order. Neither supplies a sign or a zero-free half-plane for the original factor.

## Positive proportions of empty and crowded cells

A quantitative arithmetic input strengthens (2). Write \(n_j=N_f(\mu_{j+1})-N_f(\mu_j)\) in each complete Bessel interval \(I_j=(\mu_j,\mu_{j+1}]\subset[T,2T]\). There are constants \(e_f,q_f>0\) such that, for all sufficiently large \(T\),
\[
 \#\{j:n_j=0\}\ge e_f T\log T,\qquad
 \#\{j:n_j\ge2\}\ge q_f T\log T. \tag{4}
\]
Multiplicity is included in \(n_j\). The constants have not been evaluated. Since the number of complete cells is asymptotic to \(T\log T/\pi\), these are positive proportions.

**Arithmetic approximation.** Fix \(0<\epsilon<1/10\), \(X=T^\epsilon\). Use the horizontal branch of the logarithm from the right. Selberg's estimate, recorded in Hejhal (2003), equation (2), with \(J=k=\omega=1,\ \sigma=1/2,\ H=T,\ \Theta=\epsilon\), gives
\[
 \frac1T\int_T^{2T}\left|\log L_f(1/2+it)-\sum_{p\le X}\frac{a(p)}{\sqrt p}p^{-it}\right|^2dt=O_{f,\epsilon}(1). \tag{5}
\]
Here \(a(p)\) is the Frobenius trace at good primes. Finite-image local parameters give the bounded coefficients in Hejhal's hypotheses. For the diagonal prime orthogonality with a power saving in \(1/\log x\), apply effective Chebotarev in the *fixed* finite Galois extension and character orthogonality \(\langle\chi,\chi\rangle=1\). It gives \(\sum_{p\le x}|a(p)|^2/p=\log\log x+c_f+O_f(1/\log x)\), or the corresponding weighted prime number theorem. The degree-two density estimate above implies Hejhal's dyadic hypothesis (Vb) with \(\omega=1\). [Hejhal, p. 224, equation (2)](https://www.numdam.org/item/10.1016/S1631-073X(03)00344-3.pdf#page=2), [Beckwith–Liu–Thorner–Zaharescu, Theorem 1.1](https://arxiv.org/pdf/2103.01956#page=1). An independent proof of the exact mean approximation including prime powers is available in [Inoue–Li, Proposition 3.3](https://arxiv.org/pdf/2102.12724#page=13); the prime powers of exponent at least two contribute bounded normalized mean square here.

**A microscopic increment.** Let \(K>0\) be fixed and \(h=K/\log T\). Write \(Z(t)=\sum_{p\le X} z_p p^{-it}\), \(z_p=a(p)(p^{-ih}-1)/\sqrt p\), and use normalized integrals on the interval \(T\le t\le2T-1\), denoted by \(\mathbb E_T\). For all sufficiently large \(T\), this interval and its \(h\)-translate lie in the integration range of (5). The latter and the argument principle give
\[
 \left(\mathbb E_T|\Delta_h S(t)-\pi^{-1}\Im Z(t)|^2\right)^{1/2}\le C_{f,\epsilon}, \tag{6}
\]
where \(C_{f,\epsilon}\) is independent of \(K\). Set \(V_T=\sum_{p\le X}|z_p|^2\). For each fixed \(K\), weighted Chebotarev and partial summation imply
\[
 V_T\longrightarrow 2\int_0^\epsilon (1-\cos(Kv))\frac{dv}{v}=V(K).
\]
One can first restrict to \(v\ge\eta\) and then bound the omitted sum by \(O((K\eta)^2)\) using \(\sum_{p\le y}(\log p)^2/p\ll(\log y)^2\). In particular \(V(K)=2\log K+O_\epsilon(1)\) as \(K\to\infty\).

The Dirichlet-polynomial mean value theorem gives \(\mathbb E_T |Z|^2=(1+o(1))V_T\). Also \(|\mathbb E_T Z^2|\ll X/T\) by elementary integration, since \(\sum|z_p|\ll\sqrt X\). Therefore \(\mathbb E_T(\Im Z)^2=V_T/2+o(1)\). Applied to the polynomial \(Z^2\), of length \(X^2\), the same mean value theorem gives \(\mathbb E_T |Z|^4\le(2+o(1))V_T^2\). Indeed the squared coefficients sum to at most \(2V_T^2\) by unique factorization. Hölder now gives
\[
 \liminf_{T\to\infty}\mathbb E_T|\Delta_h D(t)|\ \ge\
 \frac{\sqrt{V(K)}}{4\pi}-C'_{f,\epsilon}. \tag{7}
\]
Here the additive cost of \(\Delta_h(N_B-\Phi)\) is bounded independently of \(K\). Choose \(K=K_f\) fixed so that the right side exceeds three. The matching inequality already proved gives \(E_T+U_T\gg_f T/h\gg_f T\log T\), after removing the endpoint cells' \(O(\log T)\) entries. The count balance \(U_T-E_T=O(\log T)\) proves the first bound in (4) and the same lower bound for \(U_T\).

**Distinct crowded cells.** Fix \(h_0=10\pi/\log T\). The second moment in (6) and bounded \(V(10\pi)\) give
\[
 \int_{T}^{2T-1}(N_f(t+h_0)-N_f(t))^2dt\ll_f T.
\]
The deterministic phase increment is \(O(1)\) here. Bessel cells near height \(T\) have lengths \((\pi+o(1))/\log T\) uniformly on the dyad. For every complete cell away from the first and last two units, each \(t\) in its immediately preceding cell satisfies \(I_j\subset(t,t+h_0]\). The preceding cells are disjoint and have lengths \(\gg1/\log T\). Thus \(\sum_j n_j^2\ll_f T\log T\), including the endpoint cells because their combined occupancies are \(O(\log T)\) there. Cauchy–Schwarz bounds \(U_T^2\) by \(\#\{n_j\ge2\}\sum n_j^2\). This proves the second bound in (4).

**Fixed positive \(h\).** Hejhal's Theorem 2.1 also gives explicit leading constants in (1). Apply it to the pair \(L_f(s),L_f(s+ih)\). Each has its own gamma parameters as allowed in hypothesis (III). Effective fixed-field Chebotarev followed by partial summation gives \(\sum_{p\le x}|a(p)|^2p^{ih}/p=c_{f,h}+O_{f,h}(1/\log x)\); the main density integral has tail \(O_h(1/\log x)\). Thus hypothesis (IV) holds for the pair, with equal diagonal prime norm one. The translated zero count satisfies the same dyadic (Vb) bound by the fixed-factor density theorem. The two centered imaginary parts of the logarithms, scaled by \(\sqrt{\frac12\log\log T}\), converge jointly to independent standard Gaussians. Their normalized second moments are bounded by (5) and the prime mean square. This gives uniform integrability for their absolute first moments. Since the reference contributes only bounded error after subtracting the smooth counts,
\[
 \frac1T\int_T^{2T}D(t)_\pm dt\sim\frac{\sqrt{\log\log T}}{2\pi\sqrt\pi},\qquad
 \frac1T\int_T^{2T}(\Delta_h D(t))_\pm dt\sim\frac{\sqrt{\log\log T}}{\pi\sqrt{2\pi}}.
\]
These last limits take \(h\) fixed. Formula (4) requires the separate microscopic argument in (5)–(7). [Hejhal, Theorem 2.1](https://www.numdam.org/item/10.1016/S1631-073X(03)00344-3.pdf#page=3).


### Matching after displacements of several spacings

For every fixed \(R>0\) there is \(c_{f,R}>0\) such that every partial one-to-one matching of the reference zeros to arithmetic zero ordinates in \([T,2T]\), with pair distances at most \(R/\log T\), leaves at least \(c_{f,R}T\log T\) entries unmatched in **each** multiset. Indeed, average over \(T\le t\le2T-1\) as in (7). A matched pair at displacement \(\ell\) contributes at most \(2\ell\) to the integral of the absolute window-count discrepancy, since the starting-point intervals for which the two ends belong to \((t,t+h]\) have symmetric difference of length at most \(2\ell\). All matched pairs together cost \(O_f(RT)\) by their total count. Choose the fixed \(K\) in (7) so large that the lower bound exceeds this cost per unit \(T\) plus two, and then let \(T\) grow. Each unmatched point contributes at most \(h=K/\log T\). This forces \(\gg_{f,R} T\log T\) unmatched points in total. Their numbers on the two sides differ by \(O_f(\log T)\) by the count at the dyad endpoints. The statement concerns optimal matching and permits arbitrary reordering. It makes no assertion of an individual gap of size \(R/\log T\) devoid of every arithmetic zero.


## Consecutive arithmetic gaps on both sides of the mean

The reference can be eliminated from one conclusion. For each of the seven fixed factors there are \(\eta_f>0\) and \(b_f>0\) so that, in every sufficiently high \([T,2T]\), at least \(b_f T\log T\) pairs of consecutive arithmetic zero ordinates (with multiplicity) have gaps larger than \((1+\eta_f)\pi/\log T\). At least \(b_f T\log T\) have gaps smaller than \((1-\eta_f)\pi/\log T\). Each large gap gives a zero-free horizontal band across the entire open critical strip for this fixed factor. Multiple zeros and distinct zeros of the same ordinate give gaps of length zero for the second assertion. This is a fixed-field spacing statement, with no claim of horizontal zero exclusion at every height.

For the proof unfold height by \(v=\Phi(t)\), which has \(\Phi'(t)=(\log T+O_f(1))/\pi\) uniformly on the dyad. Let \(A=\Phi(T), B=\Phi(2T)\), so \(V=B-A\asymp T\log T\). For every phase \(0\le w<1\) take the reference points \(v=j+w\). Their counting function in the original coordinate differs by a bounded constant from \(\Phi\), uniformly in \(w\), after fixing an origin. The microscopic proof of the first inequality in (4) applies unchanged, with the *same* \(K,c_f,T_f\) for all \(w\). In detail the counting-error cost in (7) increases by at most two, the window-pair matching still loses at most two, and the endpoint counts remain \(O(\log T)\), uniformly in the phase. Consequently the number of empty complete grid cells in \([A,B]\) exceeds \(c_f V\) for all phases. Average over \(w\) to get
\[
 \operatorname{meas}\{v\in[A,B-1]:(v,v+1]\text{ contains no arithmetic ordinate}\}\ge c_f V . \tag{8}
\]
Here “ordinate” denotes its unfolded coordinate. Increasing the length from 1 to \(1+\delta\) loses at most \(\delta\) units per zero and a boundary interval of length \(\delta\). The number of unfolded zeros on the range is \(V+O_f(\log T)\). For \(\delta>0\) sufficiently small, (8) therefore remains at least \(c_f V/2\).

Large gaps cannot account for that entire measure in a sparse set. For each fixed \(J\ge 4\), the mean square estimates in (6) give
\[
 \limsup_{T\to\infty}\frac1V \operatorname{meas}\{v\in[A,B-J]:(v,v+J]\text{ is empty}\}
 \ll_f \frac{1+\log J}{J^2}. \tag{9}
\]
Indeed take \(h=\pi J/(2\log T)\), so that \(\Phi(t+h)-\Phi(t)\in[J/3,2J/3]\) uniformly as \(T\) grows with \(J\) fixed. An empty unfolded interval implies \(N_f(t+h)-N_f(t)=0\). Its discrepancy from \(\Phi(t+h)-\Phi(t)\) is then at least \(J/3\). By (6), its mean square is \(O_f(1+V(\pi J/2))=O_f(1+\log J)\), with a limsup constant independent of \(J\). The change of variables has uniformly comparable density and the boundary strips can be dropped at a loss \(o(V)\).

In a complete gap of length \(g\ge2J\), the measure of starts of empty length-\(J\) windows is \(g-J\ge g/2\). The two boundary gaps cut by \(A,B\) have unfolded lengths \(O_f(\log T)\) within the dyad. Indeed the Riemann–von Mangoldt remainder is \(O_f(\log t)\), so every physical interval of a sufficiently large fixed length contains a zero at large height. Thus (9) bounds the total measure of the unfolded gaps \(g\ge2J\) by \(O_f(V(1+\log J)/J^2)+o(V)\), with an absolute implied factor independent of \(J\) after fixing \(f\). Take \(J\) sufficiently large and then \(T\) large to see that a measure \(\gg_f V\) of the empty length-\((1+\delta)\) windows belongs to gaps of length at most \(2J\). Each such gap contributes at most \(2J\), giving \(\gg_f V\) distinct gaps longer than \(1+\delta\).

The measure in (8) is \(\sum(g-1)_++o(V)\), omitting the two endpoint gaps. Since \(\sum g=V+O_f(\log T)\) and the number of complete gaps is \(V+O_f(\log T)\), one also has \(\sum(1-g)_+\gg_f V\). Summands from \(g\ge1-\delta'\) contribute at most \(\delta'(V+o(V))\). Choose \(\delta'>0\) small and use \((1-g)_+\le1\) to get \(\gg_f V\) gaps below \(1-\delta'\). Returning to height and choosing \(\eta_f<\min(\delta,\delta')/2\) proves the assertions. The method of detecting failures of unit occupancy from microscopic argument increments has a classical precedent for the ordinary zeta Gram intervals. [Trudgian, §§5.2–5.3](https://doi.org/10.4064/aa148-3-2)


## Full Dedekind zeta functions and mixed fields of unbounded prime degree

The consecutive-gap theorem also holds for each of the seven associated **full** Dedekind zeta functions and for the following prime-degree fields. Let \(\ell\) be any odd prime and choose a prime \(p\equiv-1\bmod 4\ell\). In the ring class field of the order \(\mathbb Z+p\mathbb Z[i]\), take the subextension with Galois group \(C_\ell\) over \(\mathbb Q(i)\), and let \(K\) be its complex-conjugation fixed field. It has prime degree \(d=\ell\), signature \((1,(\ell-1)/2)\), and no proper intermediate field. For each such fixed \(K\), there are \(b_K,\eta_K>0\) such that on every sufficiently high dyad at least \(b_K T\log T\) consecutive gaps of the full \(\zeta_K\) exceed
\[
 (1+\eta_K)\frac{2\pi}{d\log T},
\]
and at least \(b_K T\log T\) are smaller than \((1-\eta_K)2\pi/(d\log T)\). In particular the first count produces disjoint zero-free horizontal bands of the displayed minimum thickness across the whole open critical strip. The constants and starting height depend on the field. This result leaves open whether an off-critical-line zero exists at any other ordinate.

For the arithmetic construction, \(p\) is inert in \(\mathbb Q(i)\); the class group of the order is \(\mathbb F_{p^2}^\times/(\mathbb F_p^\times\langle i\rangle)\), cyclic of order \((p+1)/2\). The quotient of order \(\ell\) is unique. Conjugation inverts the rotation group; it fixes one coset of its own reflection subgroup and permutes the other cosets in pairs. Artin formalism decomposes the permutation representation into \(1\) and the \((\ell-1)/2\) degree-two representations induced from the nontrivial rotation characters up to inversion. The first factor supplies ordinary zeta and each other factor is a cuspidal dihedral degree-two Hecke \(L\)-function. See [the earlier explicit construction](mixed-tower-zero-free.md) and [Bröker–Hubbard–Washington, §2](https://arxiv.org/abs/1806.10473). For the seven eta fields the full zeta is \(\zeta L_f\) in the three cubic cases, and \(\zeta L(\cdot,\chi_E)L_f\) with a real quadratic \(E\) in the four quartic cases. [Sugiyama, §§3–4](https://doi.org/10.14992/00015567)

Here are the analytic changes to the proof. Write the fixed factorization as \(\zeta_K=\prod_i L_i^{m_i}\) with nonnegative integral multiplicities. On horizontal log branches the argument and its polynomial approximant add. Applying (5) to each of the degree-one and degree-two factors gives the same \(O_K(1)\) normalized mean-square error for \(\arg\zeta_K\). Ordinary zeta and the Dirichlet factors satisfy the classical Selberg input in [Hejhal, §1, in particular (2)](https://www.numdam.org/item/10.1016/S1631-073X(03)00344-3.pdf#page=2). The full gamma phase obeys \(\Phi'_K(t)=(d/(2\pi))\log T+O_K(1)\) on \([T,2T]\); any pole at \(1\) only affects the counting convention on positive high ordinates by a constant. At an unramified prime, \(a_K(p)\) is the permutation character of Frobenius, and the weighted prime density of \(|a_K(p)|^2\) is \(\kappa_K=\langle\chi_K,\chi_K\rangle=\sum_i m_i^2>0\). Accordingly the microscopic prime variance tends to \(2\kappa_K\int_0^\epsilon(1-\cos(K_0 v))\,dv/v\) for window \(h=K_0/\log T\). Its divergence as the fixed parameter \(K_0\) increases and its \(O_K(1+\log K_0)\) upper bound are exactly the two inputs to (8)–(9). Unfold with \(\Phi_K\); in the proof of (9) take \(h=\pi J/(d\log T)\). All subsequent estimates apply verbatim. This handles a single fixed full zero divisor in every dyad; there is no average over the fields or their characters.

## A direct half-Mellin phase test on every fixed off-axis line

There is also a consequence for the signs on the real \(t\)-axis. For each empty cell in (4), its right endpoint is a simple zero of \(B_c\) at which \(\Xi\ne0\). Hence \(\Xi B_c\) takes both signs on open neighborhoods on its two sides. Each connected component of either strict sign has at most two Bessel zero endpoints. Thus there are \(\gg_f T\log T\) distinct components of each sign on a high dyadic interval.

For a separate comparison directly *off* the critical line, put
\[
 H(p)=\int_0^\infty K(u)e^{pu}\,du,\qquad \Lambda(1/2+p)=H(p)+H(-p).
\]
For every fixed \(0<a<1/2\), the real continuous function \(W_a(t)=|H(a+it)|^2-|H(-a-it)|^2\) undergoes \(\gg_{f,a}T\log T\) strict sign alternations in \([T,2T]\). Here \(H(-a-it)\) and \(H(-a+it)\) have the same modulus. Two integrations by parts, justified by the superexponential tails, give \(H(a+it)=iK(0)/t+O_{f,a}(t^{-2})\), and
\[
 W_a(t)=2\Re(\Lambda(1/2+a+it)\overline{H(a+it)})-|\Lambda(1/2+a+it)|^2.
\]
Fix \(\sigma=1/2+a\). The degree-two Dirichlet polynomials on this line approximate \(L(\sigma+it)\) in normalized mean square, with limiting squared tail \(\sum_{n>Y}|a(n)|^2n^{-2\sigma}\) as the cutoff \(Y\) grows. The mean of \(L\) tends to 1, and it and its derivative have bounded mean squares on each high dyad. For the derivative one can apply Cauchy's integral formula on a fixed small circle contained in \(\Re s>1/2\) and the same locally uniform mean-square bound. These facts follow, for example, from the degree-two approximate functional equation and Dirichlet-polynomial mean values detailed in [the fixed-factor source note](jensen-projection-density.md). See also [Perelli, General \(L\)-functions](https://doi.org/10.1007/BF01761499).

Cauchy–Schwarz applied to the mean and the mean square gives a set of measure \(\gg T\) on which \(|L|\ge1/2\). Since \(\int_{T+1}^{2T-1}\int_{t-1}^{t+1}|L'(\sigma+iv)|^2dv\,dt\ll T\), one can retain a positive proportion of this set while bounding that local energy by a fixed constant \(C_{f,a}\). Choose \(\delta>0\) small in terms of that constant. For \(|v-t|\le\delta\), Cauchy–Schwarz then ensures \(|L(\sigma+iv)-L(\sigma+it)|<1/8\). Select \(\gg T\) disjoint such intervals. Within each, the modulus stays above \(3/8\) and the argument stays within \(\pi/6\) of the argument at its center. Meanwhile \(\arg(c^{-\sigma-it}\Gamma(\sigma+it))\) advances with derivative \(\log(t/c)+O(1/t)\), while \(\arg H(a+it)=\pi/2+O(1/t)\). At the points where the gamma phase plus the center \(L\)-argument minus \(\pi/2\) equals successive multiples of \(\pi\), the cross term has strictly alternating signs and size \(\gg |\Lambda||H|\). The term \(|\Lambda|^2\) is exponentially smaller there. Each interval supplies \(\gg\log T\) alternations. This proves the assertion for the original factors, without taking a Taylor-order limit.
