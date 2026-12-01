# An exterior-line bound for the heat evolution of seven weight-one eta factors

Private scratch, 2026-12-01. This note uses physical height in \(s=1/2+iz\) and the Fourier multiplier \(e^{\lambda u^2}\). In Dobner's doubled-height convention the time is \(4\lambda\).

## Result

Let \(f(z)=\eta(az)\eta(bz)\), with \((a,b)=(1,23),(2,22),(3,21),(4,20),(6,18),(8,16),(12,12)\).
Write \(c=2\pi/\sqrt{ab}\) (so \(1/2<c<4/3\)), \(L=L(f,s)\), and \(F(s)=c^{-s}\Gamma(s)L(s)\). Each fixed normalized dihedral cusp eigenform has \(|a(n)|\le d(n)\), \(F(s)=F(1-s)\), and real Euler coefficients. Let \(\Lambda_f^{\rm heat}\) be the first time at which all zeros of \(z\mapsto F_\lambda(1/2+iz)\) are real. Here
\[
 F_\lambda(s)=\mathbb E F(s+r),\qquad r\sim{\cal N}(0,2\lambda).
\]
The zero-time function is \(F\). If all source zeros satisfy \(|\Re s-1/2|\le\Delta\), \(0<\Delta\le1/2\), then
\[
 \boxed{\quad \Lambda_f^{\rm heat}\le
    \frac{\log(1+0.43\,\Delta^2/2)}{0.43}<\frac{\Delta^2}{2} .\quad} \tag{1}
\]
With only the classical critical strip this gives \(0.121756350\) as an upper bound. The \(7/8\) strip in [Hu, Theorem 1.2](https://hexagonmath.org/pdf/2610.00216v2#page=2), as a separate input, gives \(0.069270524\). The more recent preprint's reported upper endpoint \(0.8733326374459051924\) gives \(0.068664883\). Direct contraction of that last strip gives approximately \(0.0696886291\). These numerical roundings are upward when stated as bounds. The two modern strip results have not been proved or refereed in this note. [Liu's stated theorem](https://hexagonmath.org/pdf/2611.00741v1#page=1)

The proof uses the Euler coefficients and functional equation on a line well to the right of the critical strip. The earlier height-500 zero list is unnecessary. Each conclusion controls positive heat times. The zero-time critical line remains an open endpoint.

## A uniform estimate on the exterior line

Put \(s=x+iT\), \(21\le x\le27\), \(S=|s|\), \(w=\log(s/c)\), \(\ell=\Re w\), \(H(s)=c^{-s}\Gamma(s)\). We prove, for all real \(T\) and \(0\le\lambda\le1/8\),
\[
 F_\lambda(s)=H(s)e^{\lambda w^2}(1+R_\lambda(s)),\qquad |R_\lambda(s)|<0.30. \tag{2}
\]
The Gaussian identity follows by integration against the rapidly decaying even eta Fourier kernel, which also gives reality, entire order at most one and the functional equation for \(F_\lambda\). The last order claim follows directly from the double-exponential decay of \(e^{\lambda u^2}K(u)\), common to all bounded \(\lambda\).

The logarithmic derivative of the gamma function in the open right half-plane satisfies
\[
 |\psi(z)-\log z|\le (1/2+\pi/4)/|z|<1.3/|z|.
\]
Indeed, one Euler summation of the defining digamma series bounds the error by \(1/(2|z|)+\tfrac12\int_0^\infty |z+t|^{-2}dt\). The integral equals \(\arg z/\Im z\) and is at most \(\pi/(2|z|)\), with the continuous interpretation on the real axis. Integrating along real segments now shows that if \(r\ge-x/2\),
\[
 H(s+r)/H(s)=e^{rw+E},\qquad
 |E|\le(2.6|r|+r^2)/S\le(2r^2+1.7)/S.
\]
Every intermediate point has modulus at least \(S/2\). Also \(|L(s+r)-1|\le\zeta(10.5)^2-1<0.003\), by absolute convergence and \(\sum_{n\ge2}n^{-10.5}\le 2^{-10.5}(1+2/9.5)\).

After dividing the Gaussian integral by \(e^{\lambda w^2}\), the ratio of its absolute model mass to the modulus of its complex model integral is \(e^{\lambda(\Im w)^2}\le e^{\pi^2/32}<1.362\). The absolutely tilted Gaussian is \(V\sim{\cal N}(m,2\lambda)\), \(m=2\lambda\ell\). Uniformly on our region,
\[
 \mathbb E\exp((2V^2+1.7)/S)
 \le \frac{e^{1.7/21}}{\sqrt{1-1/21}}
       \exp\left(\frac{(\log42)^2}{8(21-1)}\right)<1.213 .
\]
This is the exact Gaussian quadratic moment, using \(\ell\le\log(2S)\) and monotonic decrease of \(\log^2(2S)/(S-1)\) for \(S\ge21\). Thus the contribution on \(r\ge-x/2\) to the error from substituting \(F(s+r)/H(s)\) for \(e^{rw}\) is less than
\(e^{\pi^2/32}(1.003\cdot1.213-1)<0.296\).
The omitted model tail \(r<-x/2\) has normalized modulus at most \(1.362e^{-220}\).

For completeness, the *actual* tail \(v=-r>x/2\) is negligible uniformly in \(T\). Reflect by the functional equation if necessary. Put \(b=1/2+|x-v-1/2|\ge1/2\) and \(d=b-x\), so \(|d|\le v\). In modulus the reflected completion at \(b+iT\) equals the original integrand at \(x-v+iT\). If \(b\ge2\) then \(|L(b+iT)|<3\); otherwise use
\[
 |L(b+iT)|\le24|b+4+iT|^3\quad (-1\le b\le 2). \tag{3}
\]
In fact the functional equation on \(b=-1\) gives the finite gamma ratio \(|T|(1+T^2)\) times \(c^{-3}|L(2-iT)|\), bounded by \(24|-1+4+iT|^3\). On \(b=2\) use absolute convergence. Phragmén–Lindelöf applied to \(L(s)/(s+4)^3\) gives (3).

* If \(|T|\ge x\), the entire horizontal segment from \(x+iT\) to \(b+iT\) has modulus at least \(S/\sqrt2\). The gamma logarithm error in shifting by \(d\) is at most \((2v+v^2)/S\). For \(d\le0\) we have \(|L|e^{d\ell}\le 3\), since when \(b<2\), \(d\le-19\) absorbs the bound \(24(S+6)^3\) in (3). Integrating \(3e^{(2v+v^2)/S}\) against the original Gaussian on \(v>x/2\ge10.5\), divided by \(|e^{\lambda w^2}|\), costs less than \(10^{-75}\): use \((2v+v^2)/S<v^2/16\) and \(\lambda\le1/8\) in the Gaussian tail. For \(d>0\), one has \(v>2x-1\) and \(d=v-(2x-1)\). Use the full tilted moment above and keep the additional factor \(e^{-(2x-1)\ell}\); the cost is at most \(3(1.362)(1.213)(21/(4/3))^{-41}<10^{-45}\).
* If \(|T|<x\), the gamma product and \(\sum_{n\ge0}(n+x)^{-2}\le x^{-2}+x^{-1}\) give \(|\Gamma(x+iT)|\ge e^{-(1+x)/2}\Gamma(x)\ge e^{-14}\Gamma(x)\). Also \(|\Gamma(b+iT)|\le\Gamma(b)\). For \(b\le x\), log convexity gives \(\Gamma(b)c^{-b}\le\Gamma(x)c^{-x}\) on \([1/2,x]\); the inequality at \(1/2\) follows already from \(x\ge21,1/2<c<4/3\) and \(\Gamma(x)\ge20!\). Thus the integrand relative to \(|H(s)|\) is at most \(24\cdot33^3e^{14}\), and the Gaussian tail gives a cost below \(10^{-78}\) after normalization. For \(b>x\), integrate \(\psi(t)\le\log t\) on the positive axis to get \(\Gamma(x+d)/\Gamma(x)\le x^d e^{d^2/(2x)}\). The resulting cost is at most \(3(1.362)e^{14}e^{-41\ell}\mathbb E e^{V^2/(2x)}\). Here \(S\le27\sqrt2\), \(x\ge21\), \(m\le\log(54\sqrt2)/4\), so the Gaussian moment is \(<1.1\), and the cost \(<10^{-40}\).

These bounds give (2). At \(\lambda=0\) the same conclusion follows from the Euler series directly. Cauchy's inequality on the disk of radius three centered at \(24+iT\) gives \(|R'_\lambda|<0.1\). Since \(\Re(w/s)\ge0\) (the real part of its numerator after multiplying by \(\overline s\) is \(x\ell+T\arg s>0\)), logarithmic differentiation at its center proves
\[
 \Re(F_\lambda'/F_\lambda)(24+iT)\ \ge\
 \log18-1.3/24-\frac{0.30}{3(1-0.30)}>2.68. \tag{4}
\]

## Turning the exterior estimate into extra contraction

Write \(H_\lambda^*(z)=F_\lambda(1/2+iz)\); this is even, real entire, of order at most one and strictly positive at \(z=0\). Its zeros lie in \(|\Im z|\le\Delta\) by de Bruijn's heat-strip theorem, and if they lie in a smaller strip at a later time the theorem can be restarted from that time. The paired, even Hadamard product gives, for \(Y=23.5\) and real \(u\),
\[
 P_\lambda(u,Y):=-\Im[(H_\lambda^*)'/H_\lambda^*](u+iY)
   =\sum_{\rho}\frac{Y-\Im\rho}{(u-\Re\rho)^2+(Y-\Im\rho)^2}
   =\Re(F_\lambda'/F_\lambda)(24+iu)>2.68 . \tag{5}
\]
The last equality uses both reflection symmetries. All summands are nonnegative; imaginary parts are absolutely summable. [De Bruijn, Theorem 13](https://doi.org/10.1215/S0012-7094-50-01720-0), [Dobner's normalization and Theorem 3](https://arxiv.org/pdf/2005.05142).

At a positive heat time \(\lambda\) where a simple highest zero \(\rho=u+iy\) has \(y>0\), the backward heat equation in \(z\) gives
\[
 y'=-2\sum_{\rho_j\ne\rho}
 \frac{y-\Im\rho_j}{(u-\Re\rho_j)^2+(y-\Im\rho_j)^2}.
\]
The top zero's conjugate contributes \(-1/y\). Remove both from (5), costing at most \(2/(Y-\Delta)\). For any other conjugate pair \(v\pm ib\), the corresponding summands in the positive force sum before multiplying by \(-2\) total at least \(2y/((u-v)^2+4\Delta^2)\). Their contribution to \(P_\lambda\) is at most \(2(Y+\Delta)/((u-v)^2+(Y-\Delta)^2)\). Here \(Y-\Delta>2\Delta\), and the same comparison with half these numerators works for each remaining real zero. Therefore
\[
 (y^2)' \ \le\ -2-\frac4{Y+\Delta}
 \left(2.68-\frac2{Y-\Delta}\right)y^2
 \ \le\ -2-0.43y^2. \tag{6}
\]
The logarithmic-derivative identity at a root follows by logarithmically differentiating the paired product with the root divided out. [Polymath, §3, zero motion and multiple-zero expansion](https://arxiv.org/pdf/1904.12438#page=16).

To justify using (6) at the upper edge, let \(D(\lambda)=\sup_{\rho}|\Im\rho|\). For each positive time the fixed-completion positive-heat tail is real and simple beyond a finite height, so a positive maximum is attained. Only this qualitative consequence is required. It follows by the two half-Gaussian estimates: for \(\Re s\) bounded, at fixed \(\lambda>0\) their real saddles move by \(2\lambda\log(|\Im s|/c)\) into the region of absolute convergence; the normalized right-half integral has relative error \(o(1)\) on a fixed neighborhood of the strip. Cauchy differentiation of its modulus at offsets \(\pm a\) gives \(2\log(|\Im s|/c)+o(\log|\Im s|)>0\) for the derivative of the log modulus ratio. The two halves cannot cancel off-axis; at an axis zero this derivative gives simplicity. Details are in [the positive-time tail note](erh-global-review/frontiers/positive-heat-tail.md) and the [explicit level-23 calculation](level23-positive-heat.md).

The nonincreasing \(D^2(\lambda)\) is differentiable almost everywhere, by strip inheritance. At a differentiability time with \(D>0\), a maximizing zero cannot be multiple. Indeed, at a zero of multiplicity \(m\ge2\), a backward time increment \(-h\) rescales the local equation on \(z-\rho=\sqrt h\,w\) to \(e^{+\partial_w^2}w^m+O(\sqrt h)\). This polynomial has at least one simple zero strictly above the real axis: it is a rotated Hermite polynomial. A pre-existing zero then lies at imaginary part \(D+c_m\sqrt h+o(\sqrt h)\). This contradicts finite differentiability of \(D^2\) there. A simple maximizing branch is analytic locally; since \(D^2-y^2\ge0\) with equality at that time, their derivatives agree. Thus (6) holds for \(D^2\) almost everywhere as long as \(D>0\). The singular part of the derivative of the monotone \(D^2\) is nonpositive. Applying this to \(\kappa^{-1}\log(1+\kappa D^2/2)\), \(\kappa=0.43\), shows that the remaining time to extinction is at most that quantity. Start at any \(\delta>0\), use \(D(\delta)^2\le\max(\Delta^2-2\delta,0)\), and let \(\delta\downarrow0\) to obtain (1). This avoids any assumption that the edge is attained at time zero. At the threshold the all-real property follows by local uniform continuity and Hurwitz.

## Relation to the finite certificate

The width gain in (6) comes from the full zero divisor on every horizontal slice via a single Euler-series estimate on \(\Re s=24\). A separate direct gluing of the original height-500 certificate to an effective small-heat tail has not been established. At \(T=500,\lambda=9/128\) the centered Gaussian peak \(2\lambda\log(T/c)\) is approximately \(0.84\); at the left edge of the proposed original strip the corresponding uncentered real part is approximately \(0.96\). The elementary absolute-convergence tail estimates used for the large-height theorem do not apply at this edge. The proof of (1) does not require such a gluing, nor any assertion that zeros outside a horizontal band at time zero cannot later enter it.
