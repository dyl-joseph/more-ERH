# High zeros of positive heat deformations of five eta factors

For \(N=23,63,80,128,144\), use \((b,c)=(1,23),(3,21),(4,20),(8,16),(12,12)\), respectively. Put \(\lambda_N=\sqrt N/(2\pi)\), \(L_N(s)=L(s,\eta(bz)\eta(cz))\), and \(\Lambda_N(s)=\lambda_N^s\Gamma(s)L_N(s)\). These are real primitive cusp forms of weight one. Their root number is \(+1\), as follows from eta inversion. In particular \(\Lambda_N(s)=\Lambda_N(1-s)\). The first is the primitive factor of the mixed cubic of discriminant \(-23\); the other four are primitive factors of mixed quartics of signature \((2,1)\). [Sugiyama, introduction and §4](https://doi.org/10.14992/00015567)

Define \(K_N(v)=e^{v/2}\eta(ibe^v/\sqrt N)\eta(ice^v/\sqrt N)\) and
\[
 F_{N,\tau}(s)=\int_{\mathbb R} e^{(s-1/2)v+\tau v^2} K_N(v)\,dv .
\]
Thus \(F_{N,0}=\Lambda_N\). In this convention the critical-line height is \(\Im s\), with no factor of two. Heat time in the convention using \(s=(1+iz)/2\) is four times the time used here. A statement that a zero is on the line means precisely \(\Re s=1/2\).

**Theorem 1.** Fix \(A_0>3/8\). For each of the five factors there is \(Y_0=Y_0(A_0,N)\) such that if
\[
  0<\tau\le 1/8,\qquad Y=|\Im s|\ge Y_0,\qquad
  \tau\log(\lambda_NY)\ge A_0,
\]
every zero \(s\) of \(F_{N,\tau}\) at that height is simple and on the critical line.

**Theorem 2.** Fix two distinct quartic levels \(N<M\) and a real \(u\). Compare \(F_{N,\tau}(s)\) with \(F_{M,\tau}(s+iu)\) for the same \(\tau\). Uniformly for \(1\le H\le T\), \(0<\tau\le1/8\), and \(\tau\log T\ge3/8+\epsilon\) with fixed \(\epsilon>0\), each function has
\[
 \frac{H}{\pi}\log T+O_{\epsilon,N,M,u}(H+1)
\]
zeros in \(T<\Im s\le T+H\), all simple on the line once \(T\) is large. The number common to the two functions is \(o_{\epsilon,N,M,u}(H\log T)\). Under the stronger condition \(\tau\log T\ge9\), the common count is \(O_{N,M,u}(H+1)\). These assertions include each fixed positive \(\tau\le1/8\). They also include sequences of heat times decreasing with height. No lower bound for \(\epsilon\) beyond positivity is required. Neither theorem takes \(\tau=0\).

## Gaussian representation

Write \(G(s)=\lambda^s\Gamma(s)\), suppressing the level. The two eta factors give double-exponential decay at both ends, so the Gaussian moment generating formula and absolute integration give
\[
 F_\tau(s)=I_\tau(s)+I_\tau(1-s),\qquad
 I_\tau(s)=\frac1{\sqrt{4\pi\tau}}\int_0^\infty
     e^{-v^2/(4\tau)}G(s+v)L(s+v)\,dv.
\]
The reflection of the negative half of the Gaussian uses the functional equation. On the critical line the two terms are conjugates. At \(\tau=0\) the Euler product and functional equation put all zeros in \(0\le\Re s\le1\); de Bruijn's strip contraction keeps every positive-time zero in that strip (indeed in a narrower one). [Dobner, Theorems 2–3 and application of de Bruijn's theorem](https://arxiv.org/pdf/2005.05142)

Let \(Y\) be large, \(\ell=\log(\lambda Y)\), \(a=\tau\ell\), and
\[
 A_\tau(s)=G(s)\exp\{\tau\log^2(\lambda s)\},\qquad
 B_\tau(s;Y)=A_\tau(s)L(s+2a).
\]
Use the principal log in each half-plane at large positive or negative height. In the proof \(Y\) may be held fixed while \(s\) varies by \(O(1/\ell)\) around the point under examination. In phase formulas on the line we use \(Y=\Im s\). These two choices change the displayed leading terms by \(1+o(1)\) near the line.

For \(s=q\pm iY\), \(0\le q\le1\), and \(0\le v\le D\ell\) with fixed \(D\), Stirling gives the uniform expansion
\[
 \frac{G(s+v)}{G(s)}
  =\exp\{v\log(\lambda s)\}\bigl(1+O_D((1+\ell)^2/Y)\bigr).
\]
The same holds on bounded \(1/\ell\)-neighborhoods lying in a slightly enlarged strip. Integrating the logarithmic derivative form of Stirling up to \(v=2\sqrt Y\) gives the bound \(O(\exp(v\ell+C(v+1)^2/Y))\) for the absolute ratio. The full Gaussian with its linear term has real center \(2\tau\log|\lambda s|=2a+O(\tau/Y^2)\), variance \(2\tau\), and total complex integral \(\exp(\tau\log^2(\lambda s))\). Its integrated absolute size is at most a fixed multiple of the modulus of that value because \(\tau\le1/8\) and \(|\arg s|\le\pi\).

For example take \(D=4\). The center is at most \(\ell/4+o(1)\). The integral from \(D\ell\) to \(2\sqrt Y\) divided by \(|A_\tau(s)|\) is \(O(e^{-c\ell^2})\) by the Gaussian bound and absolute convergence of \(L\). For \(v>2\sqrt Y\), use \(|\Gamma(q+v+iY)|\le\Gamma(q+v)\), giving the exponent \(-v^2/(4\tau)+O(v\log(v+2))+\pi Y/2\) relative to \(|G(s)|\); this tail is exponentially small in \(Y\). In the ranges under discussion \(\tau^{-1/2}\ll\sqrt\ell\). These estimates also hold for the reflected argument, including when its real part approaches zero.

## Estimate for integration points inside the critical strip

Theorem 1.1 of Booker–Milinovich–Ng gives \(|L(1/2+iY)|\ll Y^{1/3}\log Y\). Put \(\kappa=1/3\). Interpolation with the Euler product on \(1+\delta\), taking \(\delta\) small in terms of \(\varepsilon\), followed by the functional equation, gives \(|L(r+iY)|\ll_\varepsilon Y^{\psi(r)+\varepsilon}\) uniformly on \(0\le r\le1\), with
\[
 \psi(r)=
 \begin{cases}
  1-2r+2\kappa r,&0\le r\le1/2,\\
  2\kappa(1-r),&1/2\le r\le1 .
 \end{cases}
\]
For \(1\le r\le2\) the exponent \(\varepsilon\) suffices, and \(L\) is uniformly bounded for \(r\ge1+\delta\). The same bounds hold at \(-Y\). [Booker–Milinovich–Ng, Theorem 1.1](https://arxiv.org/pdf/1707.01576#page=2)

By symmetry take \(s=1/2+d+iY\), \(0\le d\le1/2\), normalizing both branches by \(|G(s)|\). The reflected branch begins with \(|G(1-s)|/|G(s)|\asymp e^{-2d\ell}\). In the part \(r=1/2+d+v\le1\) of the first branch, the exponent in powers of \(e^\ell\), before including the Gaussian, is
\[
 v+\psi(1/2+d+v)=\kappa-2\kappa d+(1-2\kappa)v .
\]
In the reflected branch, for \(r=1/2-d+v\le1\) the exponent in the same normalization is
\[
 v-2d+\psi(1/2-d+v)
 =
 \begin{cases}
 \kappa-2\kappa d-(1-2\kappa)v,&0\le v\le d,\\
 \kappa-(2-2\kappa)d+(1-2\kappa)v,&v\ge d .
 \end{cases}
\]
Thus all three exponents are at most \(\kappa+(1-2\kappa)v\). The Gaussian subtracts \(v^2/(4a)\), so the maximum possible exponent is at most \(\kappa+a(1-2\kappa)^2\). The principal saddle has exponent \(a\). Their difference
\[
  a-\kappa-a(1-2\kappa)^2=\frac89(a-3/8)
\]
is positive uniformly for \(a\ge A_0\). For a bounded range of \(a\), choose the interpolation loss and the loss absorbing \(\sqrt\ell\) smaller than this gap. Both portions inside the critical strip are then \(o(|A_\tau(s)|)\). This estimate also covers a reflected saddle that itself lies inside the critical strip when \(d\) is large.

## Reality and simplicity

Consider arbitrary sequences \(Y\to\infty\), \(0<\tau\le1/8\), \(a\ge A_0\). Pass to a subsequence along which \(a\) tends to a finite \(a_*\) or to infinity, and \(d\) has a limit.

If \(a\to a_*<\infty\), then \(\tau\to0\). The first saddle is at real part \(1/2+d+2a>1\) by a fixed margin. In any fixed small neighborhood of its center the Dirichlet series and its first derivative are uniformly bounded and the Euler product is bounded away from zero. Replacing \(L(s+v)\) there by \(L(s+2a)\) costs \(O(\sqrt\tau)+o(1)\) relative to \(|A_\tau(s)|\). On \(r\ge1\) outside this neighborhood the centered Gaussian loses a fixed power of \(Y\), absorbing \(Y^\varepsilon\); on \(r<1\) use the preceding estimate. Completing the complex Gaussian gives \(I_\tau(s)=B_\tau(s;Y)+o(|A_\tau(s)|)\).

If \(d\to0\), the reflected saddle also lies to the right of 1 by a fixed margin. The same approximation applies in its own normalization; the preceding subcritical bound still holds since \(e^{-2d\ell}=Y^{-o(1)}\) here. If \(d\) stays bounded below, the whole reflected \(r\ge1\) portion is \(O(|A_\tau(s)|Y^{-2d+\varepsilon})\) in the normalization of the first branch. Its subcritical portion was already shown negligible. Thus a zero cannot occur with \(d\) bounded below.

If \(a\to\infty\), both saddles lie arbitrarily far inside absolute convergence, and \(L(s+v)=1+o(1)\) uniformly for \(v\ge a\), as well as at the reflected points. Below \(v=a\) the centered Gaussian tail loses \(O(\exp(-a\ell/4))\); a bound \(Y^{1+\varepsilon}\) for either \(L\)-factor suffices there. The models for both branches are now \(A_\tau\) up to relative \(o(1)\), or equivalently \(B_\tau\) since their Euler factors tend to 1.

In the remaining near-line case both branches have nonvanishing bounded Euler multipliers, and their absolute gamma-heat ratio is \(\asymp e^{2d\ell}\). A zero therefore requires \(d\ell=O(1)\). To resolve the latter scale, write \(s_0=1/2+iY\), \(s=s_0+w/\ell\). After division by \(|B_\tau(s_0;Y)|\), the local models and Stirling give, on a further subsequence,
\[
 F_\tau(s_0+w/\ell)/|B_\tau(s_0;Y)|
 \ \longrightarrow\ e^{i\theta+w}+e^{-i\theta-w}
\]
locally uniformly for \(w\in\mathbf C\). Indeed \(B_\tau(s_0+w/\ell;Y)/B_\tau(s_0;Y)\to e^w\); the Euler log derivative is bounded, and the extra derivative \(2\tau\log(\lambda s)/s\) in the heat factor is \(o(1)\). The reflected term gives \(e^{-w}\) times the conjugate coefficient. Gaussian estimates above are uniform on each compact set of \(w\).

The limit has only simple zeros, all on the imaginary \(w\)-axis with successive spacing \(\pi\). A pair of zeros off that axis would have two reflected members approaching the same simple limit zero, which contradicts Rouché's theorem on a small disk. A multiple zero is excluded by the same argument. This proves Theorem 1 and gives separation \(\gg1/\log Y\) between distinct high zeros uniformly in the stated region: otherwise two rescaled roots would coalesce along a subsequence.

## Phase and count in each high window

On the line put \(\Theta_N(y)=\arg B_\tau(1/2+iy;y)\), with continuous gamma argument and Euler-product branch of \(\log L\). The \(\tau\) is held fixed in each window. Uniformity of the preceding approximation by the subsequence criterion gives
\[
 F_{N,\tau}(1/2+iy)/(2|B_\tau(1/2+iy;y)|)
   = \cos\Theta_N(y)+o(1)
\]
as \(y\to\infty\) with \(\tau\log(\lambda_N y)\ge A_0\). Stirling and absolute convergence of the Euler and differentiated Dirichlet series at \(1/2+2a>1\) give \(\Theta_N'(y)=\log(\lambda_N y)+O_{A_0,N}(1)\). Indeed the additional derivative of \(2a(y)\) is \(2\tau/y\). Consequently each high zero lies within \(o(1)\) **in phase** of \(\pi(\mathbb Z+1/2)\). Conversely between consecutive phases \(j\pi,(j+1)\pi\) there is a sign change. The separation bound gives one zero per complete cell, since all zeros of that cell lie in a physical interval of length \(o(1/\log y)\). Integrating the phase derivative proves the asserted window counts, with \(O(1)\) for partial end cells. Replacing \(y\) by \(y+u\) causes no difficulty. The fixed \(\epsilon\) allows the harmless differences between \(\tau\log T\) and each \(\tau\log(\lambda_Ny)\): when \(\tau\to0\) they are \(o(1)\) at \(y=T+O(1)\), and when \(\tau\) stays positive both tend to infinity. On \(T\le y\le2T+O(1)\) the lower threshold holds for all sufficiently large \(T\).

## Distinct levels at shrinking positive heat

A common zero at ordinate \(y\) forces
\(\Theta_M(y+u)-\Theta_N(y)\in\pi\mathbb Z+o(1)\). We use the unshifted physical coordinate \(y\) throughout. Write \(h=\log(\lambda_M/\lambda_N)>0\). Consider any sequence of unit windows \(y=Y+x,\ 0\le x\le1\), with \(Y\to\infty\). In the difference of the gamma and heat phases, subtracting its value at \(x=0\) leaves \(hx+o(1)\), uniformly on bounded \(x\)-intervals. This follows by differentiating the explicit gamma and heat factors; the common gamma derivatives at \(Y+x+u\) and \(Y+x\) differ by \(O_u(1/Y)\).

If \(a=\tau\log(\lambda_N Y)\to\infty\), the Euler log terms vanish locally uniformly; extract the remaining constant phase modulo \(\pi\). If \(a\to a_*<\infty\), then the shifted level has the same limit and \(\alpha=1/2+2a_*>1\). For all \(n\), extract a common subsequence on which \(n^{-iY}\) converges to a unimodular completely multiplicative function \(\omega(n)\). The absolutely convergent Euler-log series, with terms multiplied by \(\omega(n)\), defines \(\log L_{N,\omega}(s)\) for \(\Re s>1\), uniformly bounded on \(\Re s\ge1+\delta\) for every \(\delta>0\). Dominated convergence, also on compact complex neighborhoods of each real interval in \(x\), gives a limiting phase difference modulo an additive multiple of \(\pi\) of the form
\[
  hx+b+\Im\{\log L_{M,\omega}(\alpha+i(x+u))
                 -\log L_{N,\omega}(\alpha+ix)\}.
\]
For real \(x\) this function is real analytic on the whole real line. It is nonconstant since the Euler-log part is bounded and \(hx\) is unbounded. Its inverse image of \(\pi\mathbb Z\) in \([0,1]\) is finite. The same conclusion holds for the limiting linear phase in the \(a\to\infty\) case.

Cover this finite set by intervals of arbitrarily small total length \(\delta\). For sufficiently large members of the subsequence all common zeros lie in those intervals, by locally uniform phase convergence. Separation \(\gg1/\log Y\) bounds their number by \(O(\delta\log Y)+O_\delta(1)\). Since \(\delta\) is arbitrary, there are \(o(\log Y)\) common zeros per unit interval. The subsequence argument makes this uniform in allowable \(\tau\). Covering the full window by at most \(H+2\) unit intervals proves the qualitative bound in Theorem 2.

## The quantitative estimate when \(\tau\log T\ge9\)

Uniformly at either level on the relevant high windows, \(a\ge8\). In the full Gaussian let \(d_0=2\tau\log|\lambda s|=2a+O(\tau/Y^2)\), \(r=v-d_0\). Outside \(|r|\le d_0/2\) the Gaussian after square completion loses \(O(e^{-a\ell/4+o(1)})\). The crude \(Y^{1+\varepsilon}\) bound for the \(L\)-factor is absorbed, and Stirling's approximation for the ratio costs \(O(\ell^2/Y)\) on \(0\le v\le4\ell\). The more distant positive tail was already estimated. In the central neighborhood \(\Re(s+v)\ge a+O(1)\). Both derivatives \(L',L''\) there are \(O(2^{-a/2})\) by absolutely summing the differentiated series with \(|a_n|\le d(n)\).

Taylor expand \(L(s+v)\) about \(s+d_0\) through its linear term. The first moment of the full complex Gaussian in \(r\), divided by its mass, is \(2i\tau\arg s\). The integral of \(|r|^2\) against its absolute density, divided by the modulus of its complex mass, is \(O(\tau)\). Restoring the discarded Gaussian tails in these moments is harmless. Hence the additive error in replacing \(I_\tau(s)/A_\tau(s)\) by \(L(s+2a)\) is
\[
  O\bigl(\tau\,2^{-a/2}+\ell^2/Y+Y^{-1/2}\bigr)=O(1/\ell),
\]
because \(\tau=a/\ell\). Division by the Euler factor preserves the bound. Thus the distance of the phase difference from \(\pi\mathbb Z\) at common zeros is \(O(1/\log Y)\).

At \(\Re s\ge16\), the absolute logarithmic derivative is at most \(2\sum_{n\ge2}n^{-15}<0.0001\), by the unitary Euler parameters and \(\log n\le n\). On the line, \(1/2+2a\ge16\). Consequently the derivative of \(\Theta_M(y+u)-\Theta_N(y)\) equals \(h\) with error at most \(0.0003+o(1)\). The smallest conductor gap is \(h=\tfrac12\log(144/128)>0.05\). The phase difference is therefore increasing at a rate bounded above and bounded away from zero. There are \(O(H+1)\) relevant multiples of \(\pi\), each permitting a physical interval of length \(O(1/\log T)\). Each such interval contains \(O(1)\) zeros by separation. This proves the quantitative part of Theorem 2.

Ki–Kim–Lee proved eventual simplicity and reality at fixed positive heat for the Riemann xi-function. Polymath obtained a high-zero estimate with height exponential in inverse heat time for that same function. Dobner's general theorem supplies the nonnegative lower bound on the de Bruijn–Newman constant. The estimates here concern the specified weight-one heat families; the original time remains outside the hypotheses. [Ki–Kim–Lee](https://doi.org/10.1016/j.aim.2009.04.003) · [Polymath, Theorem 1.5](https://doi.org/10.1007/s40687-019-0193-1) · [Dobner](https://doi.org/10.4064/aa200603-23-7)
