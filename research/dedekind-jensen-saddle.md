# Arbitrary constants in the large-shift Jensen bound for completed Dedekind zeta functions

Private working proof. The variable being differentiated is the square of the centered complex argument. No zero-free assertion for the undifferentiated function at infinite height is required.

## Theorem

For a fixed number field \(K\) of any signature and degree \(D\), let \(\xi_K(s)=s(s-1)\Lambda_K(s)\) be its pole-removed completion. Write
\[
 G(z)=\xi_K(1/2+\sqrt z)=\sum_{j\ge0}\gamma_jz^j/j!,
 \qquad J^{d,n}(X)=\sum_{j=0}^d\binom dj\gamma_{n+j}X^j .
\]
There is a constant \(c_K>0\) for which the conclusions below hold simultaneously through \(d\le c_K n^2/\log n\) for all sufficiently large \(n\). In particular, for every fixed \(A>0\) there exists \(n_0(K,A)\) such that all roots of \(J^{d,n}\) are simple and negative for every \(n\ge n_0\) and \(1\le d\le A n^2/\log^2 n\). The same holds for the completed level-23 relative factor and for any fixed self-dual finite-image Hecke factor of degree two with even centered completion of the type below. No starting shift uniform in \(K\) or \(A\) is asserted.

The analytic assertion that yields the theorem is
\[
 \max_{G^{(n)}(z)=0}\frac{|\Im z|}{-\Re z}
       =o_K\!\left(\frac{\log n}{n}\right)
\]
with the supremum interpretation. In addition, for every compact interval strictly inside \( (2/D,\infty)\), all zeros with \(|\Im\sqrt z|\,\log n/n\) in that interval are simple and lie on the negative real \(z\)-axis once \(n\) is sufficiently large. They have a local spacing law stated below. These are results about high derivatives.

## Inputs and normalization

Write \(w=s-1/2\). The even, real completion has order one, and all its zeros satisfy \(|\Re w|\le\Delta=1/2\). Its count of positive ordinates is \(N_+(T)=D T\log T/(2\pi)+O_K(T+1)\). Roots of \(G\) are \((e+i\gamma)^2\); the positive ordinates count these with multiplicity, with finitely many additional roots from the real \(s\)-axis. At \(\gamma>0\), pair \(e\) with \(-e\) by symmetry and count \(e=0\) once per multiplicity. The order of \(G\) is at most \(1/2\), so its genus-zero product and its derivatives are limits of finite products and their derivatives. [Hasanalizade–Shen–Wong](https://arxiv.org/abs/2102.04663)

After duplication of the complex-place gamma factors, write the completion as
\[
 F(p)=G(p^2)=C P(p)Q^p\prod_{j=1}^{D}\Gamma((p+b_j)/2)\, L(1/2+p),
\]
where \(Q>0,\ b_j\) are fixed real shifts, and \(P\) is a real polynomial, possibly constant. For Dedekind, \(P=p^2-1/4\), \(b_j\in\{1/2,3/2\}\), and \(L=\zeta_K\). For the level-23 factor, duplicate the single \(\Gamma(1/2+p)\), take \(P=1\), and use \(L=\zeta_{\mathbf Q(\alpha)}/\zeta\) with \(\alpha^3-\alpha-1=0\). The zero count in that case is obtained by subtracting the two Dedekind counts. Fixed-degree finite-order Hecke factors satisfy the same count by the argument principle and Stirling's formula. In the right half-plane used below the Dirichlet series begins with 1 and gives \(L(1/2+p)=1+O_K(2^{-\Re p/2})\), uniformly in \(\Im p\). Exponential gamma decay and polynomial vertical growth in every fixed strip justify the rectangular contour below. [Level-23 arithmetic record](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/1/b/a/)

## Turn of the zero distribution

Use \(R=n/\log n\) throughout this section, and put \(\tau=t/R\) when \(\sqrt z=a+it,\ t\ge0\). The convex parabola \(\Re z\le\Delta^2-(\Im z)^2/(4\Delta^2)\) contains all source zeros. Gauss–Lucas and Hurwitz give it for the zeros of every derivative, so \(|a|\le\Delta\).

For \(h=k/R\), project by \(L_h(z)=h\Re z+\Im z\). If \(B>\sup L_h(\rho)\) over all roots \(\rho\) of \(G\), the projection inequality and real-rooted derivative barrier give, for every root of \(G^{(n)}\),
\[
 L_h(z)\le B-n/\Phi_h(B),\qquad \Phi_h(B)=\sum_{G(\rho)=0}(B-L_h(\rho))^{-1}.
\]
Indeed rotate and dilate the finite truncation by \(h-i\) and project the roots to the real axis. The projected roots of its \(n\)th derivative are majorized by the roots of the \(n\)th derivative of the polynomial of projections. Apply the real-rooted barrier, bound the finite sum by the full sum, and pass to the limit. Apply the conjugate projection as well. [Ravichandran, Theorem 1.4 and Theorem 5.3](https://arxiv.org/pdf/1609.04187)

Put \(b=4k/D^2,\ B=bR\), taking \(k\) large and fixed, so \(bk>\Delta^2\). For the pair \(\pm e\), the two denominators are \(v\mp2e\gamma\), \(v=B+h\gamma^2-he^2\). The even-pair average is \(v/(v^2-4e^2\gamma^2)\). Because \(2\Delta\gamma/(B+h\gamma^2)\le\Delta/\sqrt{bk}=O(1/k)\) and \(h\Delta^2/B=O(R^{-2})\), the average is at most \((1+O_{D,\Delta}(k^{-2})+o_k(1))/(B+h\gamma^2)\). Partial summation gives
\[
 \sum_{\gamma>0}\frac1{bR+k\gamma^2/R}
    =\left(\frac{D}{4\sqrt{bk}}+o_k(1)\right)\log R .
\]
Here the integral is \(\int_0^\infty(b+ky^2)^{-1}\,dy=\pi/(2\sqrt{bk})\), and the finite real-axis roots contribute \(O_K(R^{-1})\). Consequently, uniformly on compact \(\tau\)-ranges, derivative zeros obey
\[
 2|a|\tau \le k(\tau^2-4/D^2)+O_{D,\Delta}(1/k)+o_{K,k}(1).                 \tag{1}
\]
In particular any cluster point of their scaled heights has \(\tau\ge 2/D\). At a cluster point with \(\tau=2/D\), first take the large-\(n\) limit at fixed \(k\), then send \(k\) to infinity. The resulting horizontal displacement \(a\) vanishes. This argument uses no density input.

## Two separated saddle points

Let \(N=n+1\), choose the unique large \(H>0\) and \(\ell=N/H\) solving
\[
 \ell=\log Q+(D/2)\log(H/2).
\]
Thus \(H/R\to 2/D,\ \ell\sim(D/2)\log n\). In this section write \(t=H\upsilon\) with \(\upsilon\) in any fixed compact subinterval of \((1,\infty)\). We prove no derivative zero \(z=(a+it)^2\) can have \(\epsilon\le |a|\le\Delta\), for every fixed \(\epsilon>0\).

The exact integral is
\[
 \frac{G^{(n)}(w^2)}{n!}
 =\frac1{2\pi i}\int_{x-i\infty}^{x+i\infty}
             \frac{2pF(p)}{(p^2-w^2)^{n+1}}\,dp,\qquad x>|\Re w|.
\]
Close with the symmetric line \(\Re p=-x\). The integrand is odd, the two vertical boundaries contribute equally, and each of the residues at \(\pm w\) equals \(G^{(n)}(w^2)/n!\). This also holds at \(w=0\) by continuity.

Set \(p=Hv\). Ignoring constant multipliers, the phase at \(a=0\) is
\[
 S(v)=Hv\log Q+\sum_j\log\Gamma((Hv+b_j)/2)-N\log(v^2+\upsilon^2).
\]
Use analytic logarithms in the right half-plane. Uniformly with derivatives on compact subsets there,
\[
 S'(v)/N=1-\frac{2v}{v^2+\upsilon^2}
                +\frac{(D/2)\log v+O_K(1/H)}{\ell}.
\]
Thus two exact stationary points are \(v_\pm=1\pm i\kappa+O(1/\ell)\), \(\kappa=(\upsilon^2-1)^{1/2}\), conjugate with the same real part. Their existence, simplicity and smooth dependence on \(\upsilon\) follow from the implicit function theorem or Rouché on two small disks. At the upper one \(S''/N\longrightarrow 1-1/(1+i\kappa)\), with positive real part \(1-\upsilon^{-2}\). Use the vertical line \(\Re v=\Re v_+\).

The two saddles exhaust the integral, uniformly in the stipulated interval. On a bounded part of the contour, after subtracting a \(v\)-independent constant, \(N^{-1}\Re S(v)\) tends uniformly to \(\Re v-\log|v^2+\upsilon^2|\). The identity
\[
 |(1+iy)^2+\upsilon^2|^2=(y^2-\kappa^2)^2+4\upsilon^2
\]
gives a strict exponential gap outside fixed neighborhoods of the two peaks. In each neighborhood the real part is strictly concave in the vertical direction. For large \(|y|\), bound each numerator gamma by its value at the real part via the Euler integral. This differs in magnitude from its saddle value by at most \(\exp(O_K(H))\) per factor, by Stirling in a compact angular sector. The denominator there is \(\gg |y|^{2N}\), which gives an integrable, exponentially small tail after taking a sufficiently large fixed cut. Polynomial factors in \(v\) cause no difficulty.

For \(w=a+it\), the new amplitude is
\[
 U_a(v)=\left(1-\frac{2ia\upsilon/H+a^2/H^2}{v^2+\upsilon^2}\right)^{-N}.
\]
It and its reciprocal are at most \(e^{O(\ell)}\) on the whole contour, since \(|v^2+\upsilon^2|\ge(\Re v)^2\). Its log derivative on either peak neighborhood is \(O(\ell)\). Localize further to the two neighborhoods of radius \((\log N)/\sqrt N\); omitted Gaussian tails are \(O(\exp(-c\log^2N))\) relative to the absolute saddle scale before the new amplitude. The cubic Taylor remainder there is \(O((\log N)^3/\sqrt N)=o(1)\). Both \(U_a\) and the polynomial amplitude \(vP(Hv)\) vary relatively by \(o(1)\). The Euler factor \(L=1+O_K(2^{-H/3})\) there, and its absolute error is negligible on the whole contour. Hence the two integrals equal, with a common nonzero constant suppressed,
\[
 e^{S(v_\pm)}\,v_\pm P(Hv_\pm) U_a(v_\pm)
            \sqrt{2\pi/S''(v_\pm)}\,(1+o(1)).
\]
The Gaussian square roots take their continuous positive-real-part branch. The magnitudes of all displayed factors except \(U_a\) coincide at the conjugate saddles, whereas
\[
 \log|U_a(v_\pm)|=\pm a\ell\,\kappa/\upsilon+O_K(|a|+N a^2/H^2)
\]
uniformly. For \(|a|\ge\epsilon\) the larger saddle strictly dominates. No zero in the stated range can survive, independently of how many source zeros lay off the critical line.

## Completion of the Jensen proof

If a sequence of zeros violated the claimed \(o(1/R)\) sector slope, choose \(t\ge0\). At \(t/R\to\infty\), the inherited bound \(|a|\le\Delta\) gives \(R\,|\Im z|/(-\Re z)\le 2R\Delta t/(t^2-\Delta^2)\to0\). For bounded \(t/R\) pass to a convergent subsequence. Equation (1) excludes limits below \(2/D\) and forces \(a\to0\) at \(2/D\). Every larger finite limit is covered by the two-saddle estimate, again forcing \(a\to0\). Since \(t/R\) stays away from zero, the same scaled sector slope tends to zero in all cases.

The genus-zero products for \(G^{(n)}(z)/G^{(n)}(0)\) then have positive linear and conjugate quadratic factors, hence positive Taylor coefficients. The sector lemma gives Jensen hyperbolicity through \(d\le \sin^{-2}\theta_n\) when all roots lie within angle \(\theta_n\) of the negative axis. Since \(\tan\theta_n=o(1/R)\), every prescribed \(A R^2\) lies strictly inside this range for large \(n\). For simple roots, enlarge the sector slightly while retaining the strict degree bound. Perturb all coefficients of a finite conjugation-stable subproduct of degree at least \(d\) while retaining its roots in that sector. The remaining factor has nonzero constant, so multiplication induces an invertible triangular map on the first \(d+1\) Taylor coefficients. The Jensen polynomial lies in the interior of the real-rooted set. Positivity makes all roots negative. [Griffin et al., §5, Lemmas 5.1–5.2](https://arxiv.org/pdf/1910.01227#page=12)

## Real and simple zeros between the turning height and any fixed multiple above it

The same saddle computation gives more than the sector slope in compact intervals \(1<\upsilon_1\le t/H\le\upsilon_2<\infty\). Let \(\Theta_n(t)\) be the phase of the upper saddle term at real \(t\), including its nonzero polynomial and Gaussian prefactors, with a continuous branch. Differentiating the stationary phase value in \(t\) gives
\[
 \Theta'_n(t)=\ell\,\kappa/\upsilon+O_K(1).
\]
The derivative of the stationary location drops out of \(S\) since \(S'=0\). Derivatives in \(t\) of the prefactor's phase are \(O_K(1/H)\), by implicit differentiation on a slightly larger compact \(\upsilon\) interval. Around a real center \(t_0\), substitute \(t=t_0+u/\ell\), \(u\) complex and bounded. The perturbation on the saddles has exponent \(-2\upsilon u/(v_\pm^2+\upsilon^2)+o(1)=-(1\mp i\kappa)u/\upsilon+o(1)\). Dividing the full function by its common real saddle magnitude at \(t_0\) therefore gives
\[
 e^{-u/\upsilon}\big[2\cos(\Theta_n(t_0)+\kappa u/\upsilon)+o(1)\big].
\]
The error is uniform on every fixed compact \(u\)-disk. At centers with \(\Theta_n(t_0)\in\pi/2+\pi\mathbb Z\), Rouché gives precisely one zero in a disk of small fixed radius divided by \(\ell\), necessarily real and simple by reflection. These disks are disjoint by the phase derivative estimate. They exhaust the zeros: for \(|\Im t|\ge M/\ell\) up to \(\Delta\), the saddle ratio bound excludes cancellation for a sufficiently large fixed \(M\). In the complementary strip, center at \(\Re t\) and use the uniform cosine formula, or center at the nearest real phase crossing. The identity \(|\cos(x+iy)|^2=\cos^2x+\sinh^2y\) leaves a uniform gap off the disks. A slightly larger initial interval avoids endpoint effects. In the interior the spacing is consequently \((\pi+o(1))\upsilon/(\ell\sqrt{\upsilon^2-1})\). The transition itself was handled by the projection estimate only; this simple-zero argument is for separated saddles.

These results concern \(G^{(n)}\). They do not imply an all-height half-plane for the undifferentiated arithmetic factor. In particular \(A\) is fixed first and only then is \(n\) made sufficiently large. No priority claim is made.


## A quantitative uniform range

The same method yields the stronger bound \(d\le c_K n^2/\log n\). Here are uniform estimates for the shrinking transition and growing upper endpoint. Use \(H,\ell,N\) exactly as in the saddle section; put \(M=c\sqrt\ell\) for a sufficiently small positive constant \(c=c_K\). In this argument \(t=H\upsilon\).

1. **Turning region.** Choose \(h=M/H,\ B=MH\). The on-axis barrier sum multiplied by \(B\) is \(\sum_\gamma H^2/(H^2+\gamma^2)=DH\log H/4+O_K(H)=N/2+O_K(H)\), since \(N=H\ell\). The pair displacement increases its upper bound by a factor \(1+O_K(M^{-2}+H^{-2})\). Hence at every derivative zero
\[
  2|a|\upsilon\le M(\upsilon^2-1)+O_K(M^{-1}+M/\ell).
\]
In particular \(\upsilon>1/2\) for large \(n\), and \(|a|\ll_K M^{-1}\) whenever \(\upsilon\le1+M^{-2}\).

2. **Positions of the saddles.** For \(1+M^{-2}\le\upsilon\le M\), set \(\kappa=\sqrt{\upsilon^2-1}\). The gamma derivative expansion above holds with the explicit error \(O_K(1/(H\ell))\) in \((S'/N)-(1-2v/(v^2+\upsilon^2))-(D/2)\log(v)/\ell\) throughout \(\Re v\ge1/2\) near the two unperturbed saddles. For \(\kappa\le1\), take a circle of radius \(C/\ell\) about \(1+i\kappa\). The leading rational function has modulus \(\gg \kappa C/\ell\) there, while \(|\log v|=O(\kappa)\) and \(H^{-1}=o(\kappa)\). For \(\kappa\ge1\) take a circle of radius \(C\log(2\upsilon)/\ell\); now the leading zero has derivative bounded below by an absolute constant. Rouché gives a simple saddle \(x+iY\) in each prescribed circle and its conjugate below. Uniformly, \(x\asymp1,\ Y\asymp\kappa,\ |(x+iY)^2+\upsilon^2|\asymp\upsilon\).

3. **Entire vertical contour.** On \(\Re v=x\) and \(q=y^2\), the exact derivative of the normalized real phase \(N^{-1}\Re S(x+iy)\) with respect to \(q\) equals
\[
 f(q)-g(q),\quad
 f(q)=\frac{q_0-q}{(q-q_0)^2+4x^2\upsilon^2},\quad q_0=\upsilon^2-x^2,\qquad
 g(q)=\frac1{2N}\sum_{j=1}^D\sum_{m\ge0}
 \frac1{(x+(b_j+2m)/H)^2+q}.
\]
This is the absolute-value Weierstrass product for \(\Gamma\), with absolutely convergent differentiated sums. In particular \(0<g(q)\le C_K/\ell,\ |g'(q)|\le C_K/\ell\) throughout \(q\ge0\). On \(|q-q_0|\le x\upsilon\), \(f'(q)\le-c_1/\upsilon^2\) for uniform \(c_1>0\). With \(c\) sufficiently small the full derivative has slope \(\le-c_1/(2\upsilon^2)\). To the left of that interval, where it meets \(q\ge0\), \(q_0-q\in[x\upsilon,\upsilon^2]\) and \(f(q)\gg1/\upsilon^2>C_K/\ell\). On its right \(f<0\). Thus the stationary point \(Y^2\) is the unique positive-\(q\) maximum, with the enclosed derivative strictly decreasing around it. In fact it is a distance \(\gg\upsilon\) from the two edges of the central interval, since \(|Y^2-q_0|=O((1+\kappa)\log(2\upsilon)/\ell)=o(\upsilon)\). These statements also cover the endpoint at \(q=0\) when the central interval reaches it.

For \(|y\mp Y|\le n^{-2/5}\), Taylor-expand \(S\) through order two. Here \(S'''/N=O_K(1)\), by the differentiated Stirling formula and the logs of \(v\pm i\upsilon\) whose real parts stay above \(1/2\). At each peak \(\Re S''/N\gg Y^2/\upsilon^2\gg M^{-2}\) by the preceding \(q\)-curvature bound, and \(|S''|/N=O_K(1)\). Off these neighborhoods on \(|y|\le 4(M+1)\), real-phase loss is \(\gg N n^{-4/5}/M^2\): integrate the \(q\)-curvature from the closest peak up to the edge of the small neighborhood using \(|y^2-Y^2|\ge Y\,||y|-Y|\), then use monotonicity. The interval length here is \(O(M)\). Beyond \(4(M+1)\), comparing gamma moduli to the real-axis values costs at most \(\exp(O_K(HM))=\exp(o(N))\) by Stirling. Against the increasing denominator of order \(|y|^{2N}\) these tails are negligible and integrable. Polynomial amplitudes contribute only fixed powers of \(|v|\) after factoring out \(H^{\deg P}\).

4. **Noncancellation and degree.** On the contour \(\upsilon/|v^2+\upsilon^2|=O_K(1)\), since the minimum denominator is \(2x\upsilon\) when \(\upsilon\ge x\), and is \(x^2+\upsilon^2\) otherwise. Consequently \(|U_a|+|U_a^{-1}|\le \exp(O_K(\ell))\), with log derivative \(O_K(\ell)\) on the saddle neighborhoods. The local relative Gaussian errors tend to zero uniformly: cubic phase error is \(O(Nn^{-6/5})\), relative variation of the amplitudes is \(O_K(\ell n^{-2/5})\), and the ratio of the absolute Gaussian integral to the modulus of its complex integral is at most \(O_K(M)\). Their products with this polylogarithmic loss still tend to zero. On the two conjugate peaks, the absolute log-amplitude difference is
\[
 \left|\log |U_a(x+iY)/U_a(x-iY)|\right|
 =\frac{8|a|\ell\upsilon xY}{|(x+iY)^2+\upsilon^2|^2}
        +O_K(N a^2/H^2)
 \gg_K |a|\ell\,\kappa/\upsilon
\]
for \(1/M\le|a|\le\Delta\). It is bounded away from zero, since \(\kappa/\upsilon\gg1/M\) and \(\ell/M^2=c^{-2}\). The two conjugate contributions therefore cannot cancel after the uniform relative errors. Within this entire middle region \(|a|<1/M\) at any derivative zero. Beyond \(\upsilon=M\), the inherited parabola gives \(|a|/\upsilon\le\Delta/M\). Together with the turning bound and \(\upsilon>1/2\), this yields
\[
  \sup_{G^{(n)}(z)=0}\frac{|\Im z|}{-\Re z}
      \ll_K \frac1{HM}\asymp_K\frac{\sqrt{\log n}}n .
\]
The sector lemma and the same strictness argument complete the quantitative statement. This last proof uses no arithmetic density estimate.
