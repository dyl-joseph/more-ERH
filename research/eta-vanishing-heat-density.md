# A density-one result for seven Artin factors under vanishing positive heat

Let \(f(z)=\eta(az)\eta(bz)\) for \((a,b)=(1,23),(2,22),(3,21),(4,20),(6,18),(8,16),(12,12)\). Write \(L(s)=L(s,f)\), \(Q=ab\), \(\lambda=\sqrt Q/(2\pi)\), \(H(s)=\lambda^s\Gamma(s)\), and \(\Lambda(s)=H(s)L(s)\). Each \(L\) is an entire primitive self-dual cuspidal degree-two Hecke \(L\)-function with finite-image parameters and real coefficients. The completion satisfies \(\Lambda(s)=\Lambda(1-s)\). These are the relative zeta factors of three mixed cubic and four mixed quartic fields described in [the Hardy mean-square note](eta-fixed-shift-mean.md). [Sugiyama, §§3–4](https://doi.org/10.14992/00015567)

Use the physical ordinate \(s=1/2+ix\). For \(\tau>0\), put
\[
 \Lambda_\tau(s)=\frac1{\sqrt{4\pi\tau}}\int_{\mathbb R}
          e^{-v^2/(4\tau)}\Lambda(s+v)\,dv .
\]
In the \(x\) variable this is the usual backward heat deformation \(e^{-\tau\partial_x^2}\). The completion is entire of order one and the convolution converges locally uniformly. Fourier inversion, or the bilateral Laplace representation of the eta kernel followed by the Gaussian integral, identifies it with multiplication of that kernel by \(e^{\tau u^2}\). The deformed completion retains conjugation symmetry and reflection in \(s=1/2\). De Bruijn's strip theorem confines its zeros to \(0\le\operatorname{Re}s\le1\). [Dobner, Theorem 3 and §2](https://doi.org/10.4064/aa200603-23-7)

**Theorem.** Choose a single \(\tau=\tau(T)>0\) for the entire interval \([T,2T]\). Suppose
\[
 \tau\log T\longrightarrow0,\qquad
 \frac{\tau(\log T)^2}{\log\log T}\longrightarrow\infty .
 \tag{1}
\]
Counting multiplicity in the denominator, the proportion of zeros of \(\Lambda_\tau\) in \(T\le\operatorname{Im}s\le2T\) which are simple and have real part \(1/2\) tends to one. In particular (1) holds for \(\tau=(\log T)^{-1-\delta}\) for any fixed \(0<\delta<1\). It also holds for \(\tau=(\log\log T)^2/(\log T)^2\). The conclusion concerns the positively deformed functions. The estimates below use fixed \(f\).

## Arithmetic inputs

Put \(D=\log T\), \(d_0=\log\log T\). Three bounds used below hold on any of the enlarged intervals of heights \([T-2,2T+2]\).

1. For \(0<u\le1/2\), the number of original zeros with real part \(\ge1/2+u\) and height in this range is \(\ll_f T D\exp(-c_f uD)\), for some fixed \(c_f>0\). This is the strong density theorem for a fixed cuspidal \(\mathrm{GL}_2\) representation, also valid at ramified conductor. [Beckwith–Liu–Thorner–Zaharescu, Theorem 1.1](https://arxiv.org/pdf/2103.01956)
2. Uniformly for \(1/2\le q\le1\),
\[
 T^{-1}\int_{T-2}^{2T+2}|\log L(q+iy)|^2\,dy\ll_f d_0 .
 \tag{2}
\]
Take the branch from the right on horizontal lines outside zero ordinates. Hejhal's equation (2), with moment index \(k=1\), \(\omega=1\) and any fixed sufficiently small \(\Theta>0\), approximates this logarithm in squared mean by the primes up to \(T^\Theta\) with \(O_f(1)\) error after division by the interval length. The tuple here has one element. Its unitary local parameters, entire continuation and gamma factor give assumptions (I)–(III). Effective Chebotarev for the fixed dihedral splitting field and irreducible-character orthogonality give (IV) with diagonal coefficient one and a remainder \(O_f(1/\log x)\) after partial summation. The density theorem in item 1 gives (Vb) for \(\omega=1\). The prime polynomial contributes \(O_f(\sum_{p\le T^\Theta}1/p)=O_f(d_0)\) by the Dirichlet-polynomial mean-value theorem. Finitely many overlapping dyadic intervals handle the enlarged endpoints. [Hejhal, pp. 223–225, particularly equation (2)](https://www.numdam.org/item/10.1016/S1631-073X(03)00344-3.pdf)
3. For \(1/2\le q\le2\), \(\|L(q+iy)\|_{L^2(dy/T)}\ll_f\sqrt D\). At the center this follows from the standard two-term approximate functional equation and Montgomery–Vaughan, with a proof for all seven given in [the mean-square note](eta-fixed-shift-mean.md). The bound extends across the strip by subharmonic interpolation between \(1/2\) and 2. Explicitly, the harmonic-measure kernels of the strip have total mass at most one and exponential tails beyond vertical distance one, uniformly in \(q\). Integrate their boundary majorants for \(|L|^2\) over the height interval, using the center bound on \([T/2,3T]\) and polynomial growth farther away. The Euler series bounds the right edge. For \(1/2-\epsilon\le q<1/2\) with \(\epsilon<1/8\), reflection and Stirling therefore bound the norm by \(O_f(\sqrt D\,T^{2(1/2-q)})\).

## The Gaussian integral near its maximum

Define \(a_T=2\tau D\), \(b_T=a_T D\). Below write these as \(a,b\); the original eta parameters are no longer needed. Thus \(a\to0\) and \(b/d_0\to\infty\). Put
\[
 \ell(s)=H'(s)/H(s),\quad P(s)=H(s)e^{\tau\ell(s)^2},\quad
 U(s)=\frac{1}{P(s)\sqrt{4\pi\tau}}\int_0^\infty e^{-v^2/(4\tau)}
                  \Lambda(s+v)\,dv .
\]
The following exact decomposition holds at the heights in question:
\[
 \Lambda_\tau(s)=P(s)U(s)+P(1-s)U(1-s).                              \tag{3}
\]
In particular its value at \(1/2+iy\) is \(2\operatorname{Re}(P U)(1/2+iy)\).

For \(|q-1/2|\le a/64\), \(s=q+iy\), \(y\asymp T\), one has \(\ell(s)=D+O_f(1)\) as a complex estimate and \(\ell'(s)=O_f(1/T)\). Uniformly for \(0\le v\le2\),
\[
 \frac{H(s+v)}{H(s)}=e^{v\ell(s)}(1+O_f(T^{-1})).
\]
After extracting \(P(s)\), the complex Gaussian density is
\[
 W_s(v)=(4\pi\tau)^{-1/2}\exp[-(v-2\tau\ell(s))^2/(4\tau)] .
\]
It integrates to one on the whole real axis and satisfies
\(\lvert W_s(v)\rvert\ll \tau^{-1/2}e^{-(v-a)^2/(8\tau)}\).
Indeed its complex center differs from \(a\) by \(O_f(\tau)\).

Let \(V(s)\) denote the part of the exact integral defining \(U(s)\) on \(v\ge0,\ |v-a|\ge a/8\). There is a constant \(c>0\) such that
\[
 \sup_{|q-1/2|\le a/64}\ \|V(q+iy)\|_{L^2(dy/T)}
                  \ll_f D^2 e^{-cb}.                                  \tag{4}
\]
For \(0\le v\le2\) with \(q+v\ge1/2\), use the Gaussian upper bound, item 3, and Minkowski's inequality; absolute convergence gives the same bound for \(q+v\ge2\). Since \(a^2/\tau=2b\), the omitted Gaussian tail has integral \(O(e^{-cb})\). If \(q+v<1/2\), then \(v<a/64\). The extra factor \(T^{2(1/2-q-v)}\le e^{b/32}\) is absorbed by \(e^{-(a-v)^2/(8\tau)}\), whose exponent there is at most \(- (63/64)^2b/4\). One can retain half of this Gaussian in the integral. For \(v\ge2\), absolute convergence bounds \(L(s+v)\). Integrating \(\operatorname{Re}\Gamma'/\Gamma(s+v)\le \log(T+v)+O_f(1)\) bounds the gamma ratio, and \(\log(T+v)\le D+O(1)+v/T\). The Gaussian dominates by \(e^{-v^2/(8\tau)}\) for sufficiently large \(T\) because \(\tau D\to0\). This proves (4). The integration region for \(V\) is independent of \(s\); hence \(V\) is holomorphic on each rectangle used below.

## Good height intervals and relative error

Partition \([T,2T]\) into intervals of length \(r=a/1000\), omitting any incomplete last interval. Each interval \(I\) has concentric vertical enlargements by at most \(20r\). Discard those enlargements containing the ordinate of a zero of \(L\) with real part at least \(1/2+a/2\). The sum of the lengths discarded is \(O_f(aTD e^{-c_f b/2})=o(T)\) by item 1 and bounded overlap. Throughout each surviving enlarged interval, the horizontal branch of \(\log L\) is analytic throughout the half-strip to the right of \(1/2+a/2\).

For clarity, the disk submean estimate used in selecting intervals has no loss of an inverse power of \(a\) after weighting by interval length. For a holomorphic \(g\), an inner rectangle of real width \(O(a)\) and height \(O(r)\) is surrounded by a rectangle enlarged by \(r\) on each side. Then
\[
 \sup_{\rm inner}|g|^2\le (\pi r^2)^{-1}\int_{\rm outer}|g|^2\,dA.
\]
Multiplication by \(r\), followed by summation over cells, costs \(O(1/r)\) in front of the area integral by bounded vertical overlap. Integrating the uniform vertical mean over the horizontal range contributes \(O(a)\), and \(a/r=1000\).

Choose \(B=(b\,d_0)^{1/4}\), so \(d_0/B^2\to0\) and \(B/\sqrt b\to0\). Apply the preceding estimate and (2) on the real-part range \([1/2+0.65a,\,1/2+1.35a]\). Enlargements by \(r\) stay strictly inside the zero-free half-strip. Outside cells of total length \(O_f(Td_0/B^2)=o(T)\), one has \(|\log L|\le B\) throughout the real-part range \([1/2+0.67a,1/2+1.33a]\) and for heights within \(10r\) of the cell. Cauchy's derivative estimate on disks of radius \(r\) now gives
\[
 |L'/L|\ll B/a
\]
on the range \([1/2+0.70a,1/2+1.30a]\) and heights within \(8r\) of the cell. The constant here can include \(1000\). Similarly (4) and disk submean on the center strip allow us to discard \(o(T)\) more total length so that \(|V(s)|\le e^{-cb/2}\) whenever \(|\operatorname{Re}s-1/2|\le 4r\) and the height lies within \(4r\) of the cell. This use of Markov's inequality is valid since \(D^4e^{-cb}\to0\).

Fix any remaining cell. On the last center rectangle and for \(|v-a|\le a/8\), horizontal integration of \(L'/L\) gives
\[
 \left|\frac{L(s+v)}{L(s+a)}-1\right|
 \le \exp(CB|v-a|/a)-1.
\]
The integral of this bound against \(|W_s|\) is \(o(1)\), uniformly: substitute \(z=(v-a)/\sqrt\tau\), then \(B\sqrt\tau/a=B/\sqrt{2b}\to0\), and use Gaussian domination. The relative Stirling error is \(O_f(T^{-1})\) times a bounded integral. The mass of \(W_s\) outside the local range has absolute size \(O(e^{-cb})\); the actual tail \(V(s)\), divided by \(L(s+a)\), is \(O(e^{B-cb/2})\). Thus on this full rectangle
\[
                 U(s)/L(s+a)=1+o(1).                                 \tag{5}
\]
On the inner center line over \(I\), Cauchy's estimate for the derivative of the analytic ratio in (5) gives \(|U'/U|\ll (B+1)/a\). All bounds are uniform over the surviving cells.

## Counting the zeros

Along each surviving cell the phase of \(P(1/2+iy)U(1/2+iy)\) has derivative
\[
 \operatorname{Re}[\ell+2\tau\ell\ell'+U'/U]
    =D+O_f(1)+O((B+1)/a)=(1+o(1))D ,
\]
since \((B+1)/(aD)=(B+1)/b\to0\). Its modulus is nonzero. Each crossing of an odd multiple of \(\pi/2\) is therefore a simple critical-line zero of (3). The number of such crossings in the open cell is \(rD(1+o(1))/\pi+O(1)\). The good cells have total length \(T-o(T)\), and the \(O(1)\) terms sum to \(O(T/a)=o(TD)\). This gives at least \((1-o(1))TD/\pi\) simple critical-line zeros.

Here are details that bound the total number of zeros uniformly for the same moving \(\tau\). Fix \(C>3\) so large that \(|L(C+iy)-1|<1/4\) for all \(y\). On the right edge of the rectangle \([1-C,C]+i[T,2T]\), the full Gaussian gives
\[
 G(s):=\Lambda_\tau(s)/P(s)=L(C+iy)+o(1),\qquad s=C+iy .
\]
Indeed for \(|v|\le1\) the gamma expansion used above holds for either sign, and \(L(C+v+iy)\) has uniformly bounded derivative. With Gaussian center \(a+O(\tau)=o(1)\) and width \(\sqrt\tau=o(1)\), the difference from \(L(C+iy)\) is \(O_f(a+\sqrt\tau+T^{-1})\). For \(1\le |v|\le 2C+4\), a factor \(T^{O_C(1)}\) is absorbed by \(e^{-1/(4\tau)}\) because \(\tau D\to0\). For larger positive \(v\) use the large-\(v\) estimate in (4); for larger negative \(v\) first apply the reflection \(\Lambda(s+v)=\Lambda(1-s-v)\) to reach absolute convergence. The additional gamma normalization costs at most a fixed power of \(T\). These arguments also bound \(|G(s)|\le T^{O_{C,f}(1)}\) throughout any fixed-radius disk centered at \(C+iy\), for \(y\asymp T\): use polynomial vertical-strip bounds on the bounded-\(v\) part and reflection on the far negative tail. No gamma poles occur in these disks.

The right-edge argument increment of \(\Lambda_\tau\) is \(T\log T+O_f(T)\), by Stirling for \(H(s)\), the bounded argument of \(G\), and \(\tau\ell(s)^2\) whose imaginary part is \(O_f(\tau D)\) there. Reflection and conjugation supply the same increment on the oppositely oriented left edge. On either horizontal edge at height \(y\) avoiding zero ordinates, Jensen applied to the analytic function \([G(z+iy)+\overline{G(\bar z+iy)}]/2\), real on the real axis and bounded below at \(z=C\), gives \(O_f(\log T)\) crossings of \(\operatorname{Re}G=0\) along \(1-C\le z\le C\); choose two fixed concentric disks enclosing that segment with a positive radial margin. Hence the horizontal change of argument is \(O_f(\log T)\); the contribution of \(P\) is \(O_f(1)\) by Stirling. Jensen applied to \(G\) itself on the same type of disks bounds by \(O_f(\log T)\) the number of deformed zeros whose ordinates lie within one of an endpoint. The de Bruijn strip ensures the disks cover the relevant horizontal width. We may thus perturb the endpoints away from zero ordinates at this cost. The argument principle yields a total of \(TD/\pi+O_f(T)\) zeros, with multiplicity. This and the preceding lower bound prove the theorem.

The use of degree two enters through the center-line mean-square bound and the published strong zero-density estimate. The proof makes no claim at \(\tau=0\) and does not assume the generalized Riemann hypothesis.
