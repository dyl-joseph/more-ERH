# Simultaneous reality in long windows for shrinking positive heat

Use \(f=\eta(bz)\eta(cz)\) with \((b,c)=(1,23),(3,21),(4,20),(8,16),(12,12)\). Each is a real primitive cuspidal weight-one form with unitary finite-image Euler parameters, conductor \(N=bc\), root number \(+1\), completion \(\Lambda(s)=G(s)L(s)\), \(G(s)=\lambda^s\Gamma(s)\), \(\lambda=\sqrt N/(2\pi)\). Write \(F_\tau=e^{\tau\partial_s^2}\Lambda\) in the Gaussian integral sense. The physical ordinate is \(y=\Im s\). The same argument applies to the two additional primitive eta pairs \((2,22),(6,18)\) with the same properties. [Sugiyama, §§3–4](https://doi.org/10.14992/00015567)

**Theorem.** Let \(A,B>0\) be fixed, \(D=\log T\), \(d=\log D\), and let \(h(T)>0\) tend to infinity, arbitrarily slowly. Outside a set of anchors \(Y\in[T,2T]\) of measure \(O_{A,B,h}(T D^{-A})\), every zero in \(|y-Y|\le D^B\) is simple and on \(\Re s=1/2\), simultaneously for all the displayed factors and all
\[
                   h(T)d/D^2\le \tau\le 1/8.
\]
No quantitative assertion about heat zero follows. The exceptional set may change with \(T\). On each good window the conclusions also hold at negative ordinates by symmetry.

The classical tools are the degree-two functional equation, the mean-value inequality for Dirichlet polynomials, and the de Bruijn strip theorem. The quantitative probability estimates and the re-centering at the complex saddle are proved below. One can reuse the all-height front with \(\tau\log T\ge1\) from [the previous estimate](eta-positive-heat-front.md); its proof only uses the stated properties for each of the additional two forms.

## Mean square with uniform errors near the critical line

Let \(X=\lfloor T^{1/5}\rfloor\), \(P_X(s)=\sum_{n\le X}a_n n^{-s}\), and \(M_X(s)=\sum_{n\le X}\mu_L(n)n^{-s}\), where the coefficients of \(1/L\) are taken from \(\Re s>1\). Unitarity gives \(|a_n|,|\mu_L(n)|\le d_2(n)\), including ramified primes. Use the normalized \(L^2\) norm on \([T/2,3T]\), with measure \(dt/T\). Absolute constants in exponents denoted by \(C\) can change. For \(s=\sigma+it,\ 0\le u=\sigma-1/2\le 1/2+1/D\), one has
\[
 \|L-P_X\|_2\ll D^C X^{-u},\qquad
 \|L\|_2+\|P_X\|_2+\|M_X\|_2\ll D^C.                       \tag{1}
\]

Here are details for the approximation. Set \(V(x)=(2\pi i)^{-1}\int_{(2)}e^{w^2}x^{-w}\,dw/w\). On \(x<1\), \(V(x)=1+O_K(x^K)\) for any fixed \(K\), and on \(x\ge1\) it and its logarithmic derivative are \(O_K(x^{-K})\). In the smoothed series \(\sum a_n n^{-s}V(n/T)\), shift the Mellin contour left past zero, insert \(L(s-w)=\Delta(s-w)L(1-s+w)\), \(\Delta(z)=G(1-z)/G(z)\), and expand the dual series on a sufficiently far right \(w\)-line. This gives the usual dual terms with coefficients \(a_n n^{s-1}\) weighted by the Mellin integral of \(e^{w^2}(nT)^{-w}\Delta(s-w)/w\); the sign of this term is immaterial in (1). The weight and its \(n\partial_n\) derivative are
\[
          \ll_K D^C T^{-2u}(1+n/T)^{-K}.                         \tag{2}
\]
For \(n\le T\) move the line to \(2/D\). On this line the numerator gamma has real part \(1-\sigma+2/D\ge1/D\); there are no crossed poles. For \(n>T\) take the line \(K+2\). Stirling on \(|\Im w|\le T/4\) gives the factor \(T^{-2u+2\Re w}\) times a polynomial or exponential in \(|\Im w|\) integrable against \(e^{-(\Im w)^2}\). The remaining tail is \(O_K(e^{-cT^2})\) times the corresponding power of \(nT\), using the usual elementary gamma bounds and the margin \(1/D\) at a possible small numerator argument. These bounds cover \(t\in[T/2,3T]\).

On a dyadic interval \(n\asymp M\), the normalized mean-value inequality for arbitrary partial sums costs \(O((1+M/T)^{1/2})\) times the Euclidean norm of their coefficients. Weights depending on \(t\) with bounds for their first logarithmic derivative can be included by partial summation and Minkowski, taking the pointwise weight bound outside each partial-sum norm. The bound \(\sum_{n\le x}d_2(n)^2\ll x\log^3(2x)\) follows from \(d_2(n)^2\le d_4(n)\). The primal tail from \(X<n\ll T\) has dyadic norms \(\ll D^C M^{-u}\), and the dual dyadic norms for \(M\le T\) are \(\ll D^C T^{-2u}M^u\). For \(M>T\) arbitrary power decay absorbs \((1+M/T)^{1/2}\) and the divisor logarithms. The slight primal weight change at \(n\le X\) is \(O(T^{-10})\) by choosing \(K\) large. Summing the blocks proves (1), also at \(u=0\). [Montgomery–Vaughan, Hilbert's inequality](https://doi.org/10.1112/jlms/s2-8.1.73)

The polynomial \(P_XM_X-1\) has length \(X^2<T\). Its coefficients vanish up to \(X\) and have modulus at most \(d_4(n)\) thereafter. For \(0<u\le 1/2+1/D\) the polynomial mean value gives
\[
 \|P_XM_X-1\|_2^2\ll \sum_{n>X}d_4(n)^2 n^{-1-2u}
 \le X^{-u}\zeta(1+u)^{16}.
                                                               \tag{3}
\]
Here \(d_4(n)^2\le d_{16}(n)\), for instance by mapping pairs of compositions of prime exponents into \(4\)-by-\(4\) nonnegative matrices with those row and column sums, choosing one matrix per pair.

Put \(b_0=\min(h(T)d/(10D),1/100)\). Once \(T\) is large, \(b_0D/d\to\infty\), and \(b_0\ge 1/D\). Equations (1) and (3) give an \(O_J(D^{-J})\) norm for both errors throughout \(1/2+b_0/2\le\sigma\le1+1/D\), for all fixed \(J\). The constants can depend on \(h\). These estimates transfer to suprema on windows by subharmonicity: a supremum on the target rectangle has its square bounded by \(C D^2\) times the integral of the square over a rectangle enlarged by \(1/(4D)\), using the submean inequality in disks of that radius. Averaging over \(Y\) costs \(O(D^{B}+1)\) for its height range \(|\Im s-Y|\le D^B+4\). On \(\sigma\ge1+1/(2D)\) the Euler product already gives \(D^{-C}\ll |L|\ll D^C\). On the small padding to the left of \(1/2\) the functional equation and \(|\Delta(s)|\ll1\) for \(|\Re s-1/2|\le 1/D\) give the same coarse mean-square bound. These observations cover all rectangle boundaries.

By Markov, choosing sufficiently large power thresholds in terms of \(A,B\), outside \(O_{A,B,h}(TD^{-A})\) anchors there is a fixed \(C=C(A,B)\) such that simultaneously for \(|y-Y|\le D^B+3\)
\[
\begin{split}
 |L(r\pm iy)|&\le D^C \exp((1-2r)_+\log(\lambda y)),&&0\le r\le 4,\\
 D^{-C}\le |L(r\pm iy)|&\le D^C,&&1/2+b_0\le r\le4.                \tag{4}
\end{split}
\]
For the lower bound, on the region needing the polynomials one has \(\sup |M_X|\le D^C\), \(\sup |P_XM_X-1|<1/4\), \(\sup|L-P_X|<D^{-C}/4\). Combine these pointwise, only on the good anchors. The estimates at negative heights use reality. At \(0\le r<1/2\) the first bound is the functional equation. The union over a fixed finite set of forms keeps the exceptional measure valid. The anchor set in (4) is independent of the heat time. In using fixed powers and little-oh terms below all estimates are uniform on this set.

## Complex saddle at a good height

Put \(\ell=\log(\lambda y)\sim D\) and \(a=\tau\ell\). Only \(a\le1\) needs further analysis by the all-height estimate. In the stated time range \(a\ell/d\to\infty\) uniformly and \(a\ge 5b_0\) for large \(T\) whenever this case occurs. Write \(s=q\pm iy\). The positive and reflected Gaussian halves are
\[
 I(s)=(4\pi\tau)^{-1/2}\int_0^\infty
          e^{-v^2/(4\tau)}G(s+v)L(s+v)\,dv,\qquad
 F_\tau(s)=I(s)+I(1-s).
\]
De Bruijn places all zeros in \(0\le q\le1\). We first treat \(q\ge1/2\) and also \(1/2-a/4\le q<1/2\). Write \(k(s)=\log(\lambda s)\), principal branch. Near the real Gaussian center \(m=2a\), \(g(z)=\log L(z)\) has an analytic determination on disks centered at \(s+m\) of radius \(a/2\), with padding to radius \(a\). Its real part is bounded in absolute value by \(Cd\) there. Bounds for larger real parts than 4 follow directly from the Euler product if needed. Harmonic gradient estimates or Borel–Carathéodory on the padded disk give
\[
       |g'|\ll d/a,\qquad |g''|\ll d/a^2
\]
within radius \(a/2\); bounded imaginary perturbations are covered by (4).

Solve
\[
       v_*(s)=2\tau\{k(s)+g'(s+v_*(s))\}.
\]
The map sends the closed disk \(|v-m|\le a/8\) to itself: \(|2\tau k-m|=O(\tau)\) and \(2\tau|g'|\ll d/\ell=o(a)\). Its Lipschitz constant is \(O(\tau d/a^2)=O(d/(a\ell))=o(1)\). The unique fixed point depends analytically on \(s\) locally and respects conjugation. Uniqueness on overlapping disks gives the same branch as \(s\) varies horizontally, with \(a\) frozen. Set
\[
 {\cal B}(s)=G(s)\exp\big(-v_*^2/(4\tau)+k(s)v_*(s)\big)L(s+v_*(s)).
\]
Completion of the square at \(2\tau k\), together with \(|v_*-2\tau k|\ll d/\ell\), gives
\[
 \log |{\cal B}(s)/(G(s)e^{\tau k(s)^2})|=O(d+d^2/(a\ell))=O(d).
                                                               \tag{5}
\]

We claim \(I(s)={\cal B}(s)(1+o(1))\) in this range. Stirling gives \(G(s+v)/G(s)=e^{k(s)v}(1+O((1+v)^2/y))\) for bounded real \(v\); it holds with error \(O(D^2/y)\) for \(v\le4D\). In the part with \(q+v\ge1/2\), the integrand magnitude after normalizing by \(|G(s)e^{\tau k^2}|\) is bounded by \(D^C\) times a normalized real Gaussian of variance \(2\tau\) centered at \(m+O(\tau/y)\). On \(|v-m|>a/4\) it is \(O(D^C e^{-c a\ell})\) after integration. For \(q<1/2,\ q+v<1/2\), set \(\delta=1/2-q\le a/4\). By (4), relative to \(|G(s)|\), the power of \(e^\ell\) contributed by \(G(s+v)L(s+v)\) is at most \(v+2\delta-2v\le2\delta\), apart from \(D^C\). Relative to the saddle it therefore contributes \(O(D^C e^{-(a-2\delta)\ell})\). The absolute normalization of the Gaussian absorbs its full prefactor. The tail \(v>4D\) is negligible by the gamma/Gaussian bounds in the earlier note: for \(4D\le v\le2\sqrt y\) integrate Stirling's logarithmic derivative; for \(v>2\sqrt y\) use \(|\Gamma(q+v+iy)|\le\Gamma(q+v)\) and Gaussian decay. Equations (4) and (5) absorb these errors, as well as the \(O(D^2/y)\) Stirling error in the central real interval.

For the remaining integral of \(e^{-v^2/(4\tau)+kv}L(s+v)\), move the segment \([m-a/4,m+a/4]\) to \([v_*-a/4,v_*+a/4]\). Join corresponding ends with straight segments. Along the connectors \(|\Re(v-m)|\ge a/5\), \(|\Im v|=o(a)\); square completion at \(2\tau k=m+O(\tau)\) and the bound \(D^C\) for \(L\) give \(O(D^C e^{-c a\ell})\) relative error. The segment length and Gaussian prefactor cost at most a power of \(D\). On the shifted segment put \(v=v_*+x\) with \(x\) real. The fixed point equation cancels the entire linear term in the exponent. The remaining factor multiplying \(e^{-x^2/(4\tau)}\) relative to the saddle is \(e^{R(x)}\) with \(|R(x)|\ll(d/a^2)x^2\). Since \(\tau d/a^2=o(1)\), integrating \(|e^{R(x)}-1|\) against the normalized Gaussian gives \(O(\tau d/a^2)=o(1)\), by \(|e^z-1|\le |z|e^{|z|}\). Completing the now-real Gaussian tails costs \(O(e^{-c a\ell})\). This proves the approximation. It also holds under bounded perturbations of \(s\) of size \(1/\ell\), keeping \(y\) and \(a\) frozen at their original values: the center changes by \(o(1/\ell)\) and every bound has the indicated padding.

By differentiating the saddle value and using its stationarity, uniformly here
\[
 (\log{\cal B})'(s)=G'(s)/G(s)+k'(s)v_*+g'(s+v_*)
                 =\ell+O(1+d/a)=\ell(1+o(1)).                 \tag{6}
\]
This uses the full complex derivative; the imaginary part of the archimedean logarithm is bounded. The constants do not depend on \(\tau\) or \(y\) within the chosen ranges.

## Exclusion and reality

Take \(q=1/2+\delta,\ 0\le\delta\le1/2\), using symmetry. If \(\delta\ge a/4\), the reflected integral where \(1-q+v\ge1/2\), divided by \(|G(s)e^{\tau k^2}|\), is \(O(D^C e^{-2\delta\ell})\). This follows from Stirling and the first bound of (4) on that range; \(|G(1-s)|/|G(s)|\asymp e^{-2\delta\ell}\). On the remainder \(1-q+v<1/2\), the reflected exponent in the first normalization \(|G(s)|\) is at most \(-2\delta+v+2\delta-2v=-v\), up to powers of \(D\). Its ratio to the first saddle is \(O(D^C e^{-a\ell})\). Both relative errors tend to zero even after (5), so no zero is possible.

For \(0\le\delta<a/4\) both saddle models hold in their own normalization. They are conjugates on the line. Integrating the real part of (6) horizontally shows their modulus ratio at \(1/2+\delta+iy\) is \(\exp(2\delta\ell(1+o(1)))\). Cancellation at a zero thus forces \(\delta\ell=o(1)\). At \(s_0=1/2+iy\), normalize \(F_\tau(s_0+w/\ell)\) by \(|{\cal B}(s_0)|\). Along a subsequence of any proposed bad points, its phase tends to some \(\theta\bmod 2\pi\). Equation (6), conjugation, and the locally uniform saddle estimates give the locally uniform limit \(e^{i\theta+w}+e^{-i\theta-w}\). Its zeros are simple and lie on the imaginary \(w\)-axis. A multiple zero or a reflected pair of off-axis zeros would violate Rouché's theorem on a small disk about the common limit root. The bounds were uniform even under adversarial choices of heat time and location, proving the simultaneous assertion.

## A strict upper bound by zero motion

For any one of these factors, put \(H_t(z)=F_t(1/2+iz)\), \(H_t'=\partial_z H_t\). De Bruijn gives \(|\Im z|\le b(t)=\sqrt{1/4-2t}\) for \(0<t<1/8\). In fact no root reaches either boundary at any such \(t\). Suppose \(z_0\) reaches the upper one. At a multiple root of multiplicity \(m\ge2\), the backwards parabolic scaling \(H_{t-h}(z_0+\sqrt h\,w)/(c h^{m/2})\) tends locally uniformly to \(e^{\partial_w^2}w^m\), where \(c=H_t^{(m)}(z_0)/m!\). This follows by the convergent two-variable Taylor series and \(\partial_t H=-\partial_z^2 H\). The scaled polynomial has a root of strictly positive imaginary part by the real simple roots and parity of the Hermite polynomial. Rouché at that root contradicts \(b(t-h)=b(t)+O(h)\).

At a simple root, \(z'(t)=H_t''(z)/H_t'(z)\). The function is even of order one: the double-exponential kernel gives \(\log\max_{|z|\le R}|H_t(z)|=O(R\log(R+2))\). Pairing roots under negation cancels the exponential part in the genus-one Hadamard product. Hence
\[
 \Im z'(t)=-2\sum_{\rho\ne z}
       \frac{b(t)-\Im\rho}{|z-\rho|^2}.
\]
Terms are counted with multiplicity and this imaginary series is absolutely convergent, since all imaginary parts are bounded and \(\sum_{\rho\ne0}|\rho|^{-2}<\infty\). The conjugate contributes \(-1/b(t)\). A high real root, which exists by the high positive-time cosine asymptotic, gives a strictly negative extra term. But the analytic simple root is below \(b\) on both sides of a contact, forcing equality of slopes with \(b'(t)=-1/b(t)\). This contradiction proves strictness. For a fixed \(0<t<1/8\) all sufficiently high roots are real by the all-height front. The remaining finitely many roots therefore have a maximum width \(M(t)<b(t)\), taking \(M=0\) if all roots are real. Restarting de Bruijn gives the physical-time Newman constant
\[
                  0\le\Lambda_f\le t+M(t)^2/2<1/8.
\]
The lower bound is Dobner's theorem. The strict upper bound supplies no explicit decimal improvement; the same strict-upper-bound mechanism for the Riemann xi-function was established by Ki–Kim–Lee. [Ki–Kim–Lee](https://doi.org/10.1016/j.aim.2009.04.003) · [Dobner](https://doi.org/10.4064/aa200603-23-7)

## Fixed-constant endpoint

For each fixed \(A,B>0\) there is a finite \(H=H(A,B,\{f\})\) such that the theorem holds with \(h(T)=H\) for all sufficiently large \(T\). This removes the slowly increasing multiplier when \(A,B\) are specified. The statement is qualitative in \(H\).

To track the choices, first fix the polynomial thresholds \(D^C\) for the upper bounds on \(L,M_X\) using only their coarse mean squares and \(A,B\). Fix a larger exponent \(J\) that makes both residual bounds in (4) valid with exceptional measure \(O(TD^{-A})\). In (1) and (3), take \(b_0=\min(Hd/(10D),1/100)\), and then take \(H\) sufficiently large that \(D^C X^{-b_0/2}\) and \(X^{-b_0/4}(1+2/b_0)^8\) are \(O(D^{-J})\). Thus the constant \(C\) in (4) is independent of subsequent increases in \(H\).

Now \(a\ell\ge (H/2)d\) for large \(T\). The fixed-point displacement is \(O(Cd/\ell)+O(\tau)\), at most a fixed small fraction of \(a\) by increasing \(H\). The contraction and Gaussian remainder are \(O(C/H)\), the logarithm in (5) has modulus \(O_C(d)\), and \(D^{O_C(1)}e^{-ca\ell}=o(1)\) on choosing \(H\) larger again. On a unit disk in \(w=\ell(s-s_0)\), (6) gives \((\log{\cal B})'/\ell=1+O(C/H)+o(1)\). Consequently the relative branch error and the additive error of the normalized \(F\) against \(P_\theta(w)=e^{i\theta+w}+e^{-i\theta-w}\) on \(|w|\le1\) can be made arbitrarily small, uniformly for all large \(T\). Here \(\theta=\arg{\cal B}(s_0)\) can vary with the point.

Take the branch error small enough that the modulus ratio at a zero forces \(|\delta\ell|<1/100\) by (6), and the additive error less than \(1/100\). Since \(P_\theta(0)=2\cos\theta\) and \(|P_\theta'(w)|\le 2e^{1/100}\) for \(|w|\le1/100\), a zero at \(w=\delta\ell\) forces \(|2\cos\theta|<1/25\). There is therefore a zero \(w_0\) of \(P_\theta\) on the imaginary axis within \(1/20\) of the origin. On \(|w-w_0|=1/4\), \(|P_\theta(w)|=2|\sinh(w-w_0)|\ge 2(1/4-\sum_{j\ge3}(1/4)^j/j!)>0.48\). Rouché gives precisely one actual root in that disk counted with multiplicity. The hypothetical root belongs to the disk, and reflection in the imaginary axis preserves the disk, forcing simplicity and reality. Large-\(\delta\) exclusion was already uniform from the power-saving tails. This proves the fixed-constant endpoint.

## A band valid through heat zero

On the same good windows (increasing implicit constants), there is \(K=K(A,B,\{f\})<\infty\) such that every zero for every \(0\le\tau\le1/8\) satisfies
\[
          |\Re s-1/2|< K\,\frac{\log\log T}{\log T}.
\]
This includes the original functions. It gives exact reality once \(\tau\ge H d/D^2\), as above.

It suffices to consider \(0<\tau\le H d/D^2\) and \(s=1/2+\delta+iy\) with \(\delta\ge Kd/D\), by symmetry and (4) at \(\tau=0\). Use the full real Gaussian convolution. At these times the center \(m=2\tau\ell\) need not be well separated from \(v=0\), so both signs of \(v\) are required in the local saddle analysis. Choose \(K\) larger than \(20H\), increasing it below when needed. Then \(m<\delta/4\) for large \(T\).

On the disk \(|v-m|\le \delta/2\) the real part of \(s+v\) exceeds \(1/2+b_0\), with room for a small padding of fixed relative radius, so (4) gives \(|g'|\ll Cd/\delta\), \(|g''|\ll Cd/\delta^2\) on its inner portion. The saddle \(v_*=2\tau(k+g'(s+v_*))\) exists in \(|v_*-m|<\delta/32\) by contraction, since \(\tau d/\delta^2\ll H/K^2\) and \(\tau/\delta=O(1/D)\). Relative to \(|G(s)e^{\tau k^2}|\), its magnitude lies between \(D^{-C'}\) and \(D^{C'}\), with \(C'\) bounded independently of further increases in \(K\): the square-completion cost is \(O(C^2\tau d^2/\delta^2)=O(C^2 H d/K^2)\).

Move the segment \([m-\delta/4,m+\delta/4]\) through \(v_*\) as above. Its relative error from curvature is \(O(C H/K^2)\). Its connector cost is \(O(D^{C'}(1+\delta/\sqrt\tau)e^{-c\delta^2/\tau})=o(1)\) for \(K\) sufficiently large, since \(\delta^2/\tau\ge K^2d/H\); the prefactor is absorbed by half the exponential, even for arbitrarily small \(\tau\). Stirling costs \(O(D^{C'}/y)\) on the bounded central segment. For the rest with \(q+v\ge1/2\), the full Gaussian tail after Stirling is \(O(D^{C'} e^{-c\delta^2/\tau})\) relative to the saddle, since \(|v-m|\ge\delta/4\). On \(v<-\delta\), set \(u=-v\); reflection replaces \(\Lambda(s+v)\) by \(\Lambda(1-s+u)\), whose \(L\)-argument has real part \(\ge1/2\). Stirling and (4) bound the integrated reflected part by \(O(D^{C'}e^{-2\delta\ell})\) relative to the saddle, using the total mass of the shifted positive Gaussian. This tends to zero on increasing \(K\). The two far tails where \(|v|>4D\) are estimated after reflection on the negative side; the Gaussian estimate from the earlier note only improves as \(\tau\) decreases (for small \(\tau\), absorb the factor \(\tau^{-1/2}\) with a fixed fraction of the far-tail exponential). Therefore the full convolution equals its nonzero saddle model with relative error less than \(1/2\) after choosing \(K\) large. This proves the band for all heat times.

## Polynomial windows at larger heat

There are constants \(C_0,c_0>0\), depending only on the fixed finite list, for which the following quantified variant holds. Given
\[
            \log\log T\le V\le c_0\log T,
\]
the exceptional anchor measure is \(O(Te^{-V})\), the good window half-length is \(e^V\), and all zeros there are real in the physical ordinate and simple, simultaneously for every \(C_0V/D^2\le\tau\le1/8\). At every \(0\le\tau\le1/8\) the corresponding band is \(|\Re s-1/2|< K_0 V/D\) with a fixed \(K_0\). For any fixed \(0<a\le1\), this gives a fixed \(\epsilon(a)>0\), windows \(T^{\epsilon(a)}\) and exceptional measure \(O(T^{1-\epsilon(a)})\) throughout \(a/\log T\le\tau\le1/8\).

Indeed take \(b_0=C_0V/(10D)\). Choose \(c_0\) small enough after fixing \(C_0\) that \(b_0\le1/100\) and \(e^V=o(T)\). When \(V\ge\log D\), the disk factor \(D^2\), the \(D^C\) from (1), and the factor \(b_0^{-16}\) in (3) are bounded by \(e^{C_1 V}\) for a fixed \(C_1\) independent of \(C_0\ge10\). Enlarging the integration windows costs \(O(e^V)\). Use \(e^{C_2V}\) as threshold for \(L,M_X\), with \(C_2\) sufficiently large independently of \(C_0\), to get exceptional measure \(O(Te^{-V})\). The residual mean squares are \(\ll\exp(C_3 V-c C_0 V)\) by (1), (3), so \(C_0\) sufficiently large makes their sup errors smaller than \(e^{-(C_2+1)V}\) outside the same size exceptional set. This gives (4) with \(D^{\pm C}\) replaced by \(e^{\pm C_4 V}\). The complex saddle proof, fixed-constant endpoint and small-time band proof then apply with each occurrence of \(d\) in the arithmetic estimates replaced by \(V\): the curvature bound is now \(O(C_4 V/(a(\tau)\ell))=O(C_4/C_0)\), where \(a(\tau)=\tau\ell\). The Gaussian tail savings dominate \(e^{C_5V}\) on increasing \(C_0\); the central Stirling errors \(e^{C_5V}D^2/y\) tend to zero on taking \(c_0\) smaller if necessary. For the all-time band choose \(K_0\) at the end as in the preceding section, and decrease \(c_0\) again if needed. The proof is uniform for all permitted \(V\). In the polynomial example take \(\epsilon(a)=\min(c_0/2,a/(2C_0))\) and \(V=\epsilon(a)\log T\).
