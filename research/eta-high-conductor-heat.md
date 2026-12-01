# A conductor-dependent all-height heat bound for weight-one cusp forms

Private scratch note, 2026-12-01. Use the physical-height convention of [the exterior-line bound](eta-exterior-heat-bound.md). Suppose \(F(s)=c^{-s}\Gamma(s)L(s)\), \(c=2\pi/\sqrt N\), is the completion of a primitive, real self-dual cuspidal weight-one eigenform with \(|a(n)|\le d(n)\), root number \(+1\) or \(-1\). The functional equation is \(F(s)=\varepsilon F(1-s)\). These hypotheses hold for the irreducible anticyclotomic dihedral forms below. For \(\log(1/c)\ge192\), set
\[
 \lambda=\frac{12}{\log(1/c)}\le\frac1{16}.
\]
Then **all** zeros of \(F_\lambda\) are simple and on the critical line at this time. Consequently
\[
 0\le \Lambda_f^{\rm heat}\le\frac{12}{\log(\sqrt N/(2\pi))}.
\]
The lower bound is Dobner's theorem. All constants in the displayed upper bound are independent of the conductor and the form. The bound for these large-conductor forms concerns positive heat and does not give the zero-time RH for any member. [Dobner's Theorems 1–3](https://arxiv.org/pdf/2005.05142)

## Gaussian centered at its own gamma argument

Fix any real ordinate \(T\). The equation
\[
 H=2\lambda\log(|z_H|/c),\qquad z_H=1/2+H+iT
\]
has exactly one solution \(H\ge24\). At \(24\) the right side is strictly larger, and the derivative on \([24,\infty)\) is at most \(2\lambda/(24+1/2)<1\). The right side grows logarithmically for large \(H\). Set \(B=\log(z_H/c)\), \(\ell=\Re B=H/(2\lambda)\), and \(G_H=c^{-z_H}\Gamma(z_H)\). In centered horizontal coordinates define
\[
 I(a)=\int_0^\infty e^{-(x-a)^2/(4\lambda)}F(1/2+x+iT)\,dx .
\]
The negative half of the full Gaussian at real \(a\) is \(\varepsilon\overline{I(-a)}\). For complex \(a\) in \(|\Re a|\le1,\ |\Im a|\le\sqrt\lambda/2\), compare \(I(a)\) with the entire-Gaussian model
\[
 J(a)=G_H e^{-HB}\sqrt{4\pi\lambda}\,e^{aB+\lambda B^2}.
\]
The modulus of the absolute Gaussian envelope divided by \(|J(a)|\) integrates to at most
\(\exp(1/16+\pi^2/64+\pi/16)<1.52\).
With mass one, the envelope has \(w=x-H\sim{\cal N}(\Re a,2\lambda)\).

For any \(x\ge0\), let \(E\) denote the error in
\[
 c^{-(1/2+x+iT)}\Gamma(1/2+x+iT)=G_H\exp(wB+E).
\]
Integrating \(|\psi(z)-\log z|\le1.3/|z|\) along the horizontal segment gives
\[
 |E|\le\frac{1.3|w|+w^2/2}{1/2+\min(x,H)} . \tag{1}
\]
All the following numerical estimates are before the envelope factor \(1.52\).

* If \(|w|\le3\), then \(1/2+x\ge21.5\), \(|L-1|<0.001\), and \(|E|\le8.4/21.5<0.391\). Using \(\mathbb E|w|\le\sqrt{1+1/8}\), \(\mathbb E w^2\le1+1/8\), the relative substitution error on this region is at most
\[
 e^{0.391}\frac{1.3\sqrt{1+1/8}+(1+1/8)/2}{21.5}+0.001e^{0.391}<0.136.
\]
* If \(|w|>3\), \(x\ge2\), then \(|L|<3\) and (1) gives \(|E|\le0.52|w|+0.2w^2\le(w-\Re a)^2\), using \(|\Re a|\le1\). With \(w-\Re a\) normal of variance \(2\lambda\), this region has \(|w-\Re a|>2\). Its weighted error from the original integrand and model together is at most \(4(1-4\lambda)^{-1/2}\,2\exp[-4(1-4\lambda)/(4\lambda)]<0.00007\).
* If \(0\le x<2\), put \(u=H-x\ge H-2\ge22\). Use the elementary strip estimate \(|L(1/2+x+iT)|\le 24e^{3\ell}\). On \(1/2+x\le2\) this follows by Phragmén–Lindelöf from \(|L(s)|\le3c^{-3}|s+4|^3\) on \(-1\le\Re s\le2\); use \(|T|+6\le2|z_H|\), since \(|z_H|\ge24.5\). On \(\Re s\ge2\) use \(|L|\le3\). Formula (1) gives \(|E|\le1.12u^2\). The Gaussian decay satisfies \((u+\Re a)^2\ge0.91u^2\), so after including the gamma error the integrand's modulus divided by the envelope's total mass is at most
\[
  \frac{24}{\sqrt{4\pi\lambda}}\exp\!\left(\frac{1.5H-0.63(H-2)^2/4}{\lambda}\right).
\]
Indeed \(0.91-4\lambda\cdot1.12\ge0.63\). The numerator in the exponent is less than \(-40\) for \(H\ge24\). The integration range has length two, giving less than \(10^{-50}\) for \(0<\lambda\le1/16\). The model mass on \(x<2\), including \(x<0\), is \(<2e^{-21^2/(4\lambda)}\).

It follows that \(|I/J-1|<0.22\) on the full indicated rectangle, uniformly in every real \(T\) and in \(c\). Cauchy's inequality in \(a\), on disks of radius \(\sqrt\lambda/2\) about \(|a|\le1/2\), gives
\[
 \Re\,\partial_a\log I(a)
 \ge\frac{H}{2\lambda}-\frac{0.44}{0.78\sqrt\lambda}>0 .
\]
The modulus ratio \(|I(a)|/|I(-a)|\) is strictly increasing for real \(|a|\le1/2\) and equals one at \(a=0\). The two halves cannot cancel off the axis. At an axis cancellation the derivative of their modulus difference is nonzero, proving simplicity. The initial critical strip and de Bruijn's strip theorem encompass all deformed zeros. This proves the all-height assertion. The argument holds equally for any \(0<\lambda\le1/16\) with \(\lambda\log(1/c)\ge12\).

## An infinite family of mixed quartic fields

Let \(p\equiv7\bmod8\) be prime. The Gaussian order \(\mathbb Z+p\mathbb Z[i]\) has cyclic ring class group
\(\mathbb F_{p^2}^{\times}/(\mathbb F_p^\times\langle i\rangle)\) of order \((p+1)/2\), a multiple of four. Choose its order-four quotient and let \(H_p/\mathbb Q\) be the associated \(D_4\)-extension of order eight. The fixed field \(K_p\) of complex conjugation has signature \((2,1)\), since two of the four rotation cosets are fixed by inversion. If \(E_p\subset K_p\) is its real quadratic subfield, the decomposition of the reflection permutation character gives \(\zeta_{K_p}/\zeta_{E_p}=L(f_p,s)\). The inducing character is primitive at the inert \(p\), because the base Gaussian class group is trivial. Its conductor norm is \(p^2\), so \(N=4p^2\). Each \(f_p\) is real self-dual, with the stated gamma factor and divisor-bound coefficients, by Hecke induction. Thus as soon as \(\log(p/\pi)\ge192\),
\[
 \Lambda_{f_p}^{\rm heat}\le 12/\log(p/\pi)\ \longrightarrow\ 0
 \qquad(p\to\infty,\ p\equiv7\bmod8).
\]
The same small time works at all ordinates of the fixed factor. This family consists of actual primitive relative factors of varying conductor. The heat deformation is taken on each relative completion and need not be multiplicative in a factorization of a Dedekind zeta function. For the ring class construction see [Bröker–Hubbard–Washington, §2](https://arxiv.org/abs/1806.10473) and [the earlier arithmetic source note](mixed-tower-zero-free.md).

## Asymptotic refinement

For every fixed \(C>1/2\), all zeros at time \(\lambda=C/\log(1/c)\) are simple and lie on the axis when \(c\) is sufficiently small in terms of \(C\). Thus along these primitive forms
\[
 \limsup_{N\to\infty}\Lambda_f^{\rm heat}\log N\le1 .
\]
The previous bound with 12 gives an explicit conductor threshold. This limiting statement does not specify the threshold as \(C\downarrow1/2\).

Keep \(H,z_H,B,\ell,I,J\) as above, now choosing the unique \(H\ge2C\) solving the saddle equation. For all sufficiently small \(c\) that solution exists by the same derivative bound, and \(\lambda\le1/16\). The proof above already treats every ordinate having \(H\ge24\): after the saddle has been chosen, its estimates use \(H\ge24\), \(0<\lambda\le1/16\), \(c<1\) and no further lower bound on \(\lambda\log(1/c)\). If \(2C>24\) this suffices on its own. We may therefore assume \(2C\le H\le24\), in which case \(\ell\to\infty\) uniformly, \(\lambda\ell=H/2\), and \(\lambda\to0\).

Choose \(0<\epsilon<\min((C-1/2)/4,1/8)\). A conductor-uniform bound on the central part of the integrand is
\[
 |F(s)|\ll_\epsilon c^{-1-\epsilon}
       (2+|\Im s|)^{1/2+\epsilon}e^{-\pi|\Im s|/2},
       \qquad -\epsilon\le\Re s\le1+\epsilon .
\]
On each boundary use the functional equation, \(|L(1+\epsilon+it)|\le\zeta(1+\epsilon)^2\), and Stirling. Apply Phragmén–Lindelöf in that strip to \(F(s)e^{\pm i\pi s/2}(s+2)^{-1/2-\epsilon}\), using both signs. Finite order for each completion suffices for this application; the boundary constants are uniform. Since \(H\) ranges over a compact subset of \((1,\infty)\), Stirling and continuity on bounded ordinates give
\[
 \sup_{0\le x\le1/2+\epsilon}
  |F(1/2+x+iT)/G_H|\ll_C \exp[(1/2+\epsilon-H)\ell].
\]
Consequently the integrals over \(0\le x\le1/2+\epsilon\) from the two half Gaussians at real \(a,-a\) are each
\[
 \ll_C |J(|a|)|\exp[(1/2+\epsilon-|a|-H/2)\ell]=o(|J(|a|)|)
 \qquad(|a|\le1/2).
\]
Indeed the Gaussian mass on that region is at most its full mass. The same estimate divided by \(|J(a)|\) is \(o(1)\) when \(a\) is complex of size \(O_C(1/\ell)\), since the extra modulus factors are bounded and \(1/2+\epsilon<C\).

On \(x\ge1/2+\epsilon\) the Euler series and its derivative are bounded in terms of \(\epsilon\); the Euler product bounds \(|L|\) away from zero there as well. After division by \(J(a)\), the tilted Gaussian has real center \(H+a\) for real \(a\), and variance \(2\lambda\). For every \(|a|\le1/2\) the center exceeds \(1/2+\epsilon\) by a fixed positive amount, since \(H\ge2C\). In an interval of radius \(\lambda^{1/4}\) about that center, the remaining factor
\[
 A(x)=\frac{\Gamma(1/2+x+iT)}{\Gamma(z_H)\,z_H^{\,x-H}}\,L(1/2+x+iT)
\]
and its derivative are bounded independently of \(T,c,f\), by (1) and the absolutely convergent Euler series, while \(|A(H+a)|\gg_C1\). For the rest of \(x\ge1/2+\epsilon\), (1) bounds the gamma remainder by \(\exp(O_\epsilon(|x-H|+(x-H)^2))\). Gaussian decay beyond \(\lambda^{1/4}\) makes this contribution \(o(1)\) after normalization, as well as the missing tail of the pure tangent Gaussian. These estimates show that the part of \(I(a)\) on \(x\ge1/2+\epsilon\) is \(J(a)(A(H+a)+o(1))\), uniformly in all real \(|a|\le1/2\). For complex \(a\) of size \(O_C(1/\ell)\) the same estimates give \(J(a)(L(z_H)+o(1))\); its absolute envelope has bounded mass relative to \(|J(a)|\) and the center differs from \(H\) by \(o(1)\).

For any fixed sufficiently large \(K_C\) and real \(K_C/\ell\le|a|\le1/2\), \(|J(|a|)/J(-|a|)|=e^{2|a|\ell}\) dominates the bounded upper and lower factors \(A(H\pm a)\), and both central remainders are \(o(|J(|a|)|)\). The two half integrals cannot cancel. On the complex neighborhood \(|a|\le(K_C+2)/\ell\), the estimates for both portions give \(I(a)/J(a)=L(z_H)+o(1)\), with \(|L(z_H)|\gg_C1\). Cauchy's estimate on circles of radius \(1/\ell\) implies \(\Re(\partial_a\log I(a))=\ell+o(\ell)>0\) throughout the real \(|a|\le K_C/\ell\). This also proves noncancellation away from the axis and simplicity on the axis on the remaining interval. The argument is uniform in \(T\), completes the proof, and applies to either root number.
