# The Hardy mean square and generalized Laguerre forms for seven dihedral Artin factors

Let \(f(z)=\eta(az)\eta(bz)=\sum_{n\ge1}a_n e^{2\pi inz}\), where
\[
(a,b)=(1,23),(2,22),(3,21),(4,20),(6,18),(8,16),(12,12).
\]
Write \(Q=ab,\ \lambda=\sqrt Q/(2\pi),\ H(s)=\lambda^s\Gamma(s)\), and \(\Lambda(s)=H(s)L(s,f)\). The coefficients are real and \(\Lambda(s)=\Lambda(1-s)\). One can see the positive root number directly from eta inversion, since \(a+b=24\) and \(Q=ab\). Put
\[
s_t=\tfrac12+it,\quad A(t)=|H(s_t)|,\quad e^{i\vartheta(t)}=H(s_t)/A(t),\quad
\Xi(t)=\Lambda(s_t),\quad Z(t)=\Xi(t)/A(t).
\]
The levels \(23,44,108\) give standard \(S_3\) factors \(\zeta_K/\zeta\) for mixed cubic fields. At levels \(63,80,128,144\) the ring class group is cyclic of order four. In its dihedral ring class field \(H_0/\mathbf Q\), let \(c\) denote complex conjugation and \(r\) a generator of its rotation subgroup. The quartic field \(K=H_0^{\langle c\rangle}\) has signature \((2,1)\). Its real quadratic subfield is \(E=H_0^{\langle c,r^2\rangle}\), and \(\zeta_K/\zeta_E=L(s,f)\) by the permutation character decomposition. [Sugiyama, *On a congruence of Fourier coefficients of an eta product*, §§3–4](https://doi.org/10.14992/00015567)

## Optimal approximation on the critical line

Set \(r_f=\operatorname{Res}_{s=1}\sum_{n\ge1}|a_n|^2n^{-s}>0\). For \(0\le\beta<1\), let \(M=\lfloor T^\beta\rfloor\), and allow arbitrary complex coefficients \(c_n\) depending on \(T\). Define
\[
{\cal H}_c(t)=2\operatorname{Re}\left(e^{i\vartheta(t)}
                         \sum_{n\le M}c_n n^{-it}\right).
\]
As \(T\to\infty\), for each of the seven fixed forms,
\[
\int_T^{2T} Z(t)^2\,dt\sim 2r_f T\log T,\qquad
\inf_c\int_T^{2T}|Z(t)-{\cal H}_c(t)|^2\,dt
       \sim 2r_f(1-\beta)T\log T.                                      \tag{1}
\]
This quantifies the part of the Hardy mean square lost by truncating the Dirichlet polynomial. It concerns vertical averages. It supplies no pointwise zero exclusion or sign comparison.

### The arithmetic second moment of the coefficients

At each unramified prime, the unitary Satake eigenvalues give the identity
\[
\sum_{k\ge0}|a_{p^k}|^2p^{-ks}
 =(1-p^{-2s})L_p(s,\rho\otimes\bar\rho).
\]
For example, the numerator follows by multiplying the two geometric series for the eigenvalues and their conjugates. The finitely many remaining Euler factors introduce rational corrections analytic on \(\operatorname{Re}s>0\) and strictly positive at \(s=1\). The tensor representation is \(1\oplus\mathrm{sgn}\oplus\rho\) for the cubic factors and the direct sum of all four one-dimensional characters for the quartic factors. The nontrivial Hecke and Dirichlet factors are holomorphic and nonzero at one. Thus the squared-coefficient series has a simple positive pole there and is otherwise holomorphic on \(\operatorname{Re}s\ge1\). Wiener–Ikehara and partial summation give
\[
\sum_{n\le U}|a_n|^2\sim r_f U,\qquad
\sum_{n\le U}|a_n|^2/n\sim r_f\log U,\qquad
\sum_{U<n\le2U}|a_n|^2/n\ll_f 1.                                      \tag{2}
\]
For every continuous \(g\) on a neighborhood of \([0,1]\) and every fixed \(\alpha>0\), (2) also gives
\[
\frac1{r_f\log T}\sum_{n\le\alpha T}\frac{|a_n|^2}{n}
   g\left(\frac{\log n}{\log T}\right)\ \longrightarrow\ \int_0^1g(v)\,dv.    \tag{3}
\]

### An approximate functional equation in mean square

Choose a fixed \(0<\alpha<\min(1,\lambda/2)\) and \(X=\lfloor\alpha T\rfloor\). For real \(t\in[T,2T]\) on the critical line, write
\[
 V_s(n)=\frac1{2\pi i}\int_{(2)}
        \frac{e^{w^2}}w \frac{H(s+w)}{H(s)}n^{-w}\,dw .
\]
Moving the contour for the integral of \(e^{w^2}\Lambda(s+w)/w\) to the left and using the functional equation gives
\[
\Lambda(s)=H(s)\sum_{n\ge1}a_n n^{-s}V_s(n)
           +H(1-s)\sum_{n\ge1}a_n n^{s-1}V_{1-s}(n).
\]
The same identity holds when \(s=s_t+\delta\) and \(|\delta|\le R/\log T\). The contour move uses the entire completed function. [Harcos, *Uniform approximate functional equation for principal L-functions*](https://doi.org/10.1155/S1073792802111184)

On each dyadic block \(N<n\le2N\) below \(X\), express \(V_s(n)-1\) on \(\operatorname{Re}w=-1/8\). Above \(X\), use \(V_s(n)\) on \(\operatorname{Re}w=2\). Split the block containing the cutoff into partial blocks. With \(\delta=0\), moving the integral outside the \(L^2[T,2T]\) norm and applying Stirling uniformly in \(t\) gives respective bounds
\[
 \ll_f\sqrt{T+N}\,(N/T)^{1/8},
 \qquad \ll_f\sqrt{T+N}\,(T/N)^2.
\]
Indeed the remaining Dirichlet polynomial has squared coefficient norm \(\ll_f1\) by (2) after the real power \(N^{-\operatorname{Re}w}\) is taken out. The imaginary part of \(w\) shifts the Dirichlet polynomial frequency by a constant. The gamma factors depending on \(t\) are bounded before the mean-value inequality is applied. Their growth in \(\operatorname{Im}w\) is absorbed by \(e^{w^2}\). These estimates sum to \(O_f(\sqrt T)\). The same proof is uniform in \(|\delta|\le R/\log T\), for fixed \(R\) and sufficiently large \(T\), after division by \(A(t)\): \(|H(s_t\pm\delta)|/A(t)\ll_R 1\), with the conjugate gamma factor obeying the same bound, and \(N^{|\operatorname{Re}\delta|}\) is bounded below \(X\). Above \(X\) it can be absorbed by weakening \((T/N)^2\) to \((T/N)^{3/2}\). This proves
\[
 Z(t)=2\operatorname{Re}\left(e^{i\vartheta(t)}
             \sum_{n\le X}a_n n^{-1/2-it}\right)+E(t),\qquad
       \|E\|_{L^2[T,2T]}\ll_f\sqrt T.                                  \tag{4}
\]
The Dirichlet-polynomial input is the Montgomery–Vaughan estimate with error \(O(\sum_n n|b_n|^2)\) for coefficients \(b_n\). Its bilinear form also follows by polarization and scaling. [Montgomery and Vaughan, *Hilbert’s inequality*](https://doi.org/10.1112/jlms/s2-8.1.73)

### Separation of the two Hardy phases

Stirling gives \(\vartheta'(t)=\log(\lambda t)+O(t^{-2})\) and \(\vartheta''(t)=t^{-1}+O(t^{-3})\). For \(m,n\le X\), the derivative of \(2\vartheta(t)-t\log(mn)\) is increasing and bounded away from zero. Its exponential integrates to \(O_f(1)\) over any subinterval of \([T,2T]\), by the first derivative test. The same conclusion with a smooth fixed weight \(w(t/T)\) follows from partial summation. Also \(\sum_{n\le X}|a_n|/\sqrt n\ll_f\sqrt X\) by dyadic Cauchy–Schwarz and (2). Thus the cross term between the two Hardy phases for the true coefficients contributes \(O_f(T)\). The ordinary Dirichlet-polynomial diagonal equals \(T\sum_{n\le X}|a_n|^2/n+O_f(T)\). Equation (4) proves the first part of (1).

For the optimal fit, subtract from (4) the terms \(n\le M\) with their true coefficients. The remaining hard-cutoff expression \(U(t)\) runs over \(M<n\le X\) and satisfies
\[
\|U\|_2^2=2T\sum_{M<n\le X}|a_n|^2/n+O_f(T)
        \sim 2r_f(1-\beta)T\log T .
\]
For an arbitrary low-frequency coefficient vector \(c\), Montgomery–Vaughan bounds the ordinary same-phase bilinear cross term by
\[
 \ll\Big(\sum_{m\le M}m|c_m|^2\Big)^{1/2}
        \Big(\sum_{M<n\le X}|a_n|^2\Big)^{1/2}
 \ll_f \sqrt{MT}\,\|c\|_{\ell^2}.
\]
The opposite-phase cross term satisfies the same bound by the first derivative test and \(\sum_{m\le M}|c_m|\le\sqrt M\|c\|_{\ell^2}\). On the low-frequency space itself these estimates give \(\|{\cal H}_c\|_2^2=2T\|c\|_{\ell^2}^2+O_f(M\|c\|_{\ell^2}^2)\). Orthogonal projection of \(U\) onto this real subspace therefore has norm \(O_f(\sqrt M)\). The distance to a subspace is Lipschitz with constant one, so adding the \(O_f(\sqrt T)\) remainder in (4) leaves the asserted main term.

### The level-23 residue

For \(K=\mathbf Q[x]/(x^3-x-1)\), let \(R_K\) be its usual regulator and \(\chi=\chi_{-23}\). At the only ramified prime, inertia is generated by a transposition. Its normalizer in \(S_3\) is the same two-element group, so decomposition equals inertia and the eigenvalue on inertia invariants is one. The squared-coefficient Euler factor at 23 is \((1-23^{-s})^{-1}\). Consequently
\[
 D_f(s)=\frac{\zeta(s)L(s,\chi)L(s,\rho)}
                  {\zeta(2s)(1+23^{-s})}.
\]
The imaginary quadratic class number is three, and the cubic field has class number one by the Minkowski bound \((4/\pi)(3!/3^3)\sqrt{23}<2\). The analytic class number formula gives \(L(1,\chi)=3\pi/\sqrt{23}\) and \(L(1,\rho)=\operatorname{Res}_{s=1}\zeta_K(s)=2\pi R_K/\sqrt{23}\). Hence \(r_f=3R_K/2\). The level-23 coefficient of \(T\log T\) in the first assertion of (1) is \(3R_K\). [LMFDB, level-23 form and Artin representation](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/1/b/a/)

## A microscopic complex-shift profile

For \(w\in C_c^\infty((1,2))\) nonnegative, put \(W=\int_1^2w(v)\,dv>0\). Locally uniformly for \(y\in\mathbf C\),
\[
 \frac{\displaystyle\int_T^{2T}w(t/T)
        \frac{\Xi(t+iy/\log T)\Xi(t-iy/\log T)}{A(t)^2}\,dt}
      {2r_f WT\log T}
 \ \longrightarrow\ \frac{\sinh(2y)}{2y},                              \tag{5}
\]
with value one at zero. For real \(y\), self-duality identifies the product with \(|\Lambda(s_t+y/\log T)|^2\). Use the shifted version of (4) with \(\delta=y/\log T\). Uniformly for fixed \(|y|\le R\), the two branches of \(\Lambda(s_t+\delta)/A(t)\) have the respective expressions
\[
 e^{i\pi\delta/2}e^{\pm i\vartheta(t)}
 \sum_{n\le X}\frac{a_n n^{\mp it}}{\sqrt n}
        \exp\left[\pm y\left(1-\frac{\log n}{\log T}\right)\right].
\]
Their sum has \(L^2\) error \(O_{f,R}(\sqrt T)\). In fact Stirling replaces each gamma ratio, after its original phase is removed, by \(e^{i\pi\delta/2}(\lambda t)^{\pm\delta}(1+O_R(1/T))\), and replacing \((\lambda t)^{\pm\delta}\) by \(e^{\pm y}\) has relative error \(O_{f,R}(1/\log T)\). The bounded Dirichlet coefficients added by these exponential weights preserve the previously established norm bounds. Opposite Hardy phases again contribute \(O_{f,R,w}(T)\). The same-phase diagonal, evaluated by (3), yields the integral of \(\cosh(2y(1-v))\) on \([0,1]\). This proves (5) for real \(y\). For complex \(y\) on each compact disk, the two shifted factors separately have \(L^2\) norm \(O_{f,R}(\sqrt{T\log T})\) after division by \(A(t)\). Cauchy–Schwarz bounds the entire left side of (5) locally uniformly. Vitali's theorem completes the proof.

For a real entire function \(h\), write
\[
 {\cal L}_m[h](t)=\sum_{j=0}^{2m}\frac{(-1)^{m+j}}{j!(2m-j)!}
                      h^{(j)}(t)h^{(2m-j)}(t).
\]
This is the coefficient of \(z^{2m}\) in \(h(t+iz)h(t-iz)\). Coefficient extraction from (5) gives, for every fixed integer \(m\ge0\),
\[
 \int_T^{2T}w(t/T)\frac{{\cal L}_m[\Xi](t)}{A(t)^2}\,dt
  \sim \frac{2^{\,2m+1}r_f W}{(2m+1)!}\,T(\log T)^{2m+1}.             \tag{6}
\]
For \(m=1\), the quantity averaged is \(((\Xi')^2-\Xi\Xi'')/A^2\). It has positive weighted mean in every sufficiently large dyadic interval. The proof yields a separate asymptotic for each fixed \(m\).

For a comparison with an elementary positive kernel, consider any fixed finite linear combination of the Fourier transforms of \(\cosh(bu)e^{-a\cosh u}\) with \(a>0\) and \(|b|\le1/2\). These transforms are sums of \(K_{it\pm b}(a)\). The power series for \(I_\nu\) and the connection formula for \(K_\nu\) give \(K_{it\pm b}(a)=O_{a,b}(e^{-\pi t/2} t^{|b|-1/2})\) at fixed \(a,b\). Since \(A(t)\asymp_f e^{-\pi t/2}\), the normalized reference function is bounded. Its normalized \(L^2[T,2T]\) distance from \(Z\), divided by \(\|Z\|_2\), tends to one by (1). [NIST, integral representation](https://dlmf.nist.gov/10.32.E9) · [connection formula](https://dlmf.nist.gov/10.27.E4) · [power series](https://dlmf.nist.gov/10.25.E2)
