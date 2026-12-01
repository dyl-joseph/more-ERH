# A range of Jensen degrees at large Taylor shifts for fixed Dedekind zeta functions

## Statement

Let \(K\) be any fixed number field of degree \(D\). Use its entire, pole-removed completion \(\xi_K(s)=s(s-1)\Lambda_K(s)\), up to a nonzero constant, and put
\[
 G(z)=\xi_K(1/2+\sqrt z)=\sum_{j\ge0}\gamma_j z^j/j!,\qquad
 J^{d,n}(X)=\sum_{j=0}^d \binom dj\gamma_{n+j}X^j.
\]
For every \(0<c<16/D^2\), there exists \(n_0(K,c)\) such that, for every integer \(n\ge n_0\), all the roots of every \(J^{d,n}\) with \(1\le d\le c n^2/(\log n)^2\) are distinct and negative.

The identical assertion applies to a fixed real, even-about-center, entire completion of order one having the critical strip \(|\Re(s-1/2)|\le\Delta\) and positive-ordinate zero count \(N_+(T)=\frac{D}{2\pi}T\log T+O(T+1)\), with \(16/D^2\) replaced by \(4/(D^2\Delta^2)\). For the level-23 Artin factor, \(D=2,\Delta=1/2\), so any \(c<4\) works. Its zero count follows also by subtracting the rational zeta count from the cubic one, using the entire relative factor. The large-shift threshold here is field dependent. The result imposes no signature restriction. For Dedekind zeta use the usual functional equation, classical zero-free Euler product for \(\Re s>1\), and zero count for its pole-removed completion. [Hasanalizade–Shen–Wong, Counting zeros of Dedekind zeta functions](https://arxiv.org/abs/2102.04663)

## A projected derivative estimate

Order at most \(1/2\) gives a genus-zero product for \(G\), including any zeros at the origin. For each upper-half-plane zero at \(s=1/2+a+i\gamma\), the associated zero is \(z=(a+i\gamma)^2,\ |a|\le\Delta,\ \gamma>0\). These give every zero of \(G\) with multiplicity except the finitely many from the real \(s\)-axis. The possible central multiplicity in \(G\) is half that in \(\xi_K\). Conjugation and the functional equation pair \(a\) with \(-a\) at each \(\gamma>0\). When \(a=0\), keep the actual multiplicity once.

For \(0<h<1\) put
\[
 L_h(z)=h\Re z+\Im z,\quad B=h\Delta^2+2\Delta^2/h,\qquad
 \Phi_h(B)=\sum_{G(z)=0}\frac1{B-L_h(z)} .
\]
Every denominator is positive, since \(L_h(z)=h(a^2-\gamma^2)+2a\gamma\le h\Delta^2+\Delta^2/h\). Dividing out finitely many initial factors only decreases \(\Phi_h\). For \(y=h\gamma/\Delta\) define
\[
 A(y)=\tfrac12\left(\frac1{(y-1)^2+1}+\frac1{(y+1)^2+1}\right).
\]
The average of \(B/(B-L_h)\) over a conjugate pair is at most \((2+h^2)A(y)\). Indeed the mean reciprocal of \(v\mp u\) is \(v/(v^2-u^2)\), decreasing in \(v\) and increasing in \(|u|\). Here \(v=B+h\gamma^2-ha^2,\ u=2a\gamma\), so the maximum is at \(|a|=\Delta\). Substitution there gives the formula, also bounding a single member when \(a=0\).

Since \(\int_0^\infty A(y)\,dy=\pi/2\), partial summation of \(N_+\) yields
\[
 B\Phi_h(B)\ \le\ \frac{D\Delta}{2h}\log(1/h)+O_K(1/h).
\]
In detail, \(A,A'\) are bounded near 0, \(A=O(y^{-2})\), \(A'=O(y^{-3})\) at infinity. With \(r=h/\Delta\), integration by parts on \(\int A(rT)dN_+(T)\) gives the leading term \(\frac{D}{2\pi r}\log(1/r)\int A\). The \(T\log(rT)\) contribution and integrated error are \(O_K(r^{-1})\) by \(\int_0^\infty (1+y+y|\log y|)|A'(y)|\,dy<\infty\). The finitely many roots on the real \(s\)-axis add \(O_K(1)\) to \(B\Phi_h(B)\).

Choose \(h=(D\Delta/2+\epsilon)(\log n)/n\) for fixed \(\epsilon>0\). For large \(n\), \(B\Phi_h(B)<n\). Let \(P\) be any sufficiently long finite genus-zero product for \(G\), including all roots at 0 and at least \(n+1\) roots in total. Rotate and dilate its roots by \(h-i\); their real parts are \(L_h(z)\), and the same rotation and dilation act on the roots of every derivative. Ravichandran's projection inequality bounds the largest real part of the roots of this rotated \(n\)th derivative by the largest root of the \(n\)th derivative of the real polynomial whose roots are the projected roots. The real-rooted derivative barrier bounds the latter by
\[
 B-\frac{n}{\sum_{P(\rho)=0}(B-L_h(\rho))^{-1}}
 \ \le\ B-\frac{n}{\Phi_h(B)}<0 .
\]
An affine change of variable in Theorem 1.4 permits every barrier point strictly to the right of all roots. Thus the negative upper bound is independent of the length of \(P\). Use the conjugate projection as well, then take locally uniform limits of the derivatives. Hurwitz shows that all zeros of \(G^{(n)}\) are in \(|\Im z|<-h\Re z\), and in particular \(G^{(n)}(0)\ne0\). [Ravichandran, Theorem 1.4 and Theorem 5.3/Corollary 5.4](https://arxiv.org/pdf/1609.04187)

## From sectors to coefficients

The genus-zero product for \(G^{(n)}(z)/G^{(n)}(0)\) has positive linear and conjugate quadratic factors in the sense of their coefficients. It has infinitely many factors, and all its Taylor coefficients are positive. Its zeros lie in a closed sector of half-angle \(\arctan h\) centered on the negative real axis. The Chassé sector criterion therefore gives Jensen hyperbolicity up to \(d\le\sin^{-2}(\arctan h)=1+h^{-2}\). Choosing \(\epsilon\) suitably small proves the stated range with strict room in the degree bound. For simplicity of the Jensen roots, enlarge the sector slightly while keeping \(d<\sin^{-2}\delta\). Vary all coefficients of a finite conjugation-stable subproduct with at least \(d\) roots of \(G^{(n)}\). Small real perturbations preserve the wider sector and positivity of its coefficients. Multiplication by the remaining genus-zero factor, whose constant is nonzero, induces an invertible triangular map on the first \(d+1\) coefficients. Hence the given Jensen polynomial is in the interior of the hyperbolic set. A polynomial with a multiple real root is on its boundary, by perturbing two copies into a conjugate pair. All roots are therefore simple. [Griffin et al., Lemmas 5.1–5.2](https://arxiv.org/pdf/1910.01227#page=12)

This argument uses the critical strip and zero counting and explicitly allows off-line pairs throughout. It leaves the growing-degree problem at shift zero unresolved. No priority assertion is made for this combination of estimates. For context, earlier effective quantitative work for the Riemann \(\xi\) is described in [Griffin et al., Theorem 1.1](https://arxiv.org/pdf/1910.01227#page=1).

For an explicit logical obstruction, let \(G_{23}\) be the level-23 function in the companion note, \(z_0=(1/4+10i)^2\), and set \(\widetilde G(z)=(1-z/z_0)(1-z/\bar z_0)G_{23}(z)\). The added pair lies within the sector used for degree 23. The polynomial multiplier preserves the order, functional-equation symmetry after \(z=(s-1/2)^2\), critical strip and leading zero count. Thus the full all-shift degree-23 assertion and the eventual growing-degree theorem both hold for \(\widetilde G\). Nonetheless \(\widetilde G((s-1/2)^2)\) vanishes at \(s=3/4+10i\), with the three symmetry partners. This example is an entire-function test of the proposed inference; it has no asserted Euler product.
