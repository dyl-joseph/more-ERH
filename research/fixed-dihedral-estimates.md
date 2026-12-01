# Fixed dihedral estimates for Gaussian conductor 9 and cubic discriminant −23

1 December 2026. The Gaussian character throughout §§1–4 is one fixed primitive order-three ring class character \(\chi\) of \(E=\mathbf Q(i)\), with conductor \(9\mathcal O_E\) of norm 81. Its two conjugates have identical Hecke L-functions. Its induced degree-two factor \(L\) is \(\zeta_K/\zeta\) for the signature-(1,1) cubic \(K=\mathbf Q[x]/(x^3-3x-4)\). The analytic conductor at height zero includes \(|D_E|=4\), giving rational level 324. No average over fields or characters occurs. This note proves auxiliary estimates and sufficient criteria. The fixed-field half-plane \(\Re s>13/15\) remains unproved. [Field record](https://www.lmfdb.org/NumberField/3.1.324.1).

## 1. A prime variance with a freely chosen center

Let \(H\) be the splitting field of the cubic above. For \(p\nmid6\), put \(a_p=2\) for complete splitting in H, \(a_p=-1\) for a rotation of order three, and \(a_p=0\) for a reflection. These are the traces of the standard representation of \(S_3\). Put \(A(x)=\sum_{p\le x,\ p\nmid6}a_p\log p\). Its qualitative mean is \(A(x)=o(x)\) by Chebotarev. The coefficients are quite explicit. If \(p=u^2+v^2\) is split in E, the complete-splitting condition is that one of \(u,v,u-v,u+v\) vanishes modulo 9. Indeed scalar, unit and scalar-times-\((1+i)\) residues give the four projective lines in the kernel of the odd quotient. Equivalently, for \(B_p=(u+iv)^4+(u-iv)^4\), it is
\[
             B_p^2\equiv4p^4\pmod {27}.
\]
Exactly one of the four factors is divisible by 3, and \(4p^4-B_p^2=64u^2v^2(u-v)^2(u+v)^2\). At inert primes the trace is zero.

**Sufficient variance estimate.** For every sufficiently large real N put \(h=N^{1/3}\). If for each \(\epsilon>0\)
\[
 \inf_{c\in\mathbf R}\ \frac1N\int_N^{3N}
     |A(x+h)-A(x)-ch|^2\,dx \ll_\epsilon N^{2/5+\epsilon},                 \tag{1}
\]
then \(L(s)\ne0\) at every height for \(\Re s>13/15\). The center is chosen independently at each scale. The same criterion can instead be imposed just on the nonnegative log-weight of completely split primes, provided one supplies the Dirichlet prime number theorem with square-root error for \(p\equiv1\bmod4\). The ordinary Dirichlet RH statements used for that alternative have a public verification record. [Sutherland](https://math.mit.edu/~drew/shortgrh/).

Here is why the free center suffices. More generally suppose \(A(x)=dx+o(x)\) and its point masses at integers are bounded by \(O(\log x)\). Write \(c_N\) for a minimizing center. On any interval \([u,v]\subset[N,3N]\) of length comparable to N, integrate (1), divide by h and use Cauchy–Schwarz. Averaging the endpoints of A over intervals of width h costs \(O(h\log N)\) in their difference. Thus
\[
 (A(v)-A(u))/(v-u)=c_N+O_\epsilon(N^{-2/15+\epsilon}).
\]
The shared interval \([2N,3N]\) gives the same formula with \(c_{2N}\), despite the change in h. Hence \(|c_N-c_{2N}|\ll N^{-2/15+\epsilon}\). Qualitative convergence gives \(c_{2^jN}\to d\). Summing the geometric errors shows \(c_N=d+O(N^{-2/15+\epsilon})\). Summing the dyadic increments gives \(A(x)=dx+O_\epsilon(x^{13/15+\epsilon})\). For signed traces \(d=0\). Contributions to the log derivative from higher prime powers are \(O(\sqrt x\log^2 x)\), and from the 2,3 factors \(O(\log x)\), by the local eigenvalue bound. Partial summation of \(-L'/L\) gives the assertion. For complete-splitting counts \(d=1/6\), use \(a_p=3\,1_{\rm completely\ split}-1_{p\equiv1(4)}\) at good p.

The diagonal prime contribution to the *uncentered second moment* in (1) is \(O(h\log N)\), from \(\sum_{p\le 4N}(\log p)^2\ll N\log N\). It is smaller than \(N^{2/5}\). The hard part is the signed correlation of different fixed-field primes in the same short interval. The general expected variance on the scale of the diagonal would be stronger than (1).

## 2. A one-sided fixed mollifier correlation

Write \(1/L(s)=\sum b(n)n^{-s}\) for \(\Re s>1\). For good primes \(b(p)=-a_p,\ b(p^2)=\chi_{-4}(p),\ b(p^j)=0\) for \(j\ge3\). All coefficients are real and \(|b(n)|\le d(n)\), including the two exceptional primes by their inertia-invariant Euler factors. Put \(T=N^{2/3}\) and
\[
  \Phi(v)=(1-|v|/2)_+(1+\cos(\pi v/2)).
\]
A different sufficient, one-sided estimate for the same all-height conclusion is
\[
 C(N)=\sum_{\substack{N<m,n\le2N\\m\ne n}}b(m)b(n)\Phi(T\log(m/n))
             \ \le C_\epsilon N^{16/15+\epsilon}.                           \tag{2}
\]
This is a scale-by-scale real quadratic form in the reciprocal coefficients of the specified Artin representation. Its support has \(|m-n|\ll N^{1/3}\). Formula (2) is open.

For a proof let \(D_N(t)=\sum_{N<n\le2N} b(n)n^{-it}\). With \(\operatorname{sinc}(u)=\sin(u)/u\), put
\[
 k(u)=\operatorname{sinc}^2u+
    \tfrac12\operatorname{sinc}^2(u-\pi/2)+
    \tfrac12\operatorname{sinc}^2(u+\pi/2).
\]
Then \(\widehat k(v)=\pi\Phi(v)\) under the unnormalized radian Fourier transform, and \(k(u)\gg1/(1+u^2)\) by \(\sin^2u+\cos^2u=1\) and positivity on compact sets. Plancherel for the finite sum gives the exact identity
\[
 \int_{\mathbf R} k(t/T)|D_N(t)|^2\,dt=
 \pi T\bigl(2\sum_{N<n\le2N} b(n)^2+C(N)\bigr).
\]
Since the diagonal is \(O_\epsilon(N^{1+\epsilon})\), (2) gives a bound \(O_\epsilon(N^{26/15+\epsilon})\) for this integral. Mellin inversion and weighted Cauchy–Schwarz give \(\sum b(n)W(n/N)\ll_{W,\epsilon}N^{13/15+\epsilon}\) for every \(W\in C_c^\infty(1,2)\). Indeed \(\int |\widehat W(it)|^2/k(t/T)\,dt=O_W(1)\) uniformly. Mellin integration over the real scale N now continues \(\widehat W(s)/L(s)\) to \(\Re s>13/15\). At any putative zero choose a smooth W whose Mellin transform there is nonzero, proving the implication.


The diagonal actually has an asymptotic with power saving, independently of any zero-free preprint. Write \(\rho\) for the standard \(S_3\)-representation and \(\delta=\chi_{-4}\). Then
\[
 F_2(s)=\sum_{n\ge1}b(n)^2 n^{-s}
       =\zeta(s)L(s,\delta)L(s,\rho)J(s),\qquad \Re s>1 .
\]
Indeed the first coefficient of each good local factor \(1+a_p^2p^{-s}+p^{-2s}\) is the trace of \(\rho\otimes\rho=\mathbf1\oplus\delta\oplus\rho\). The Euler correction J is a product of polynomials, each \(1+O(p^{-2\Re s})\) at good primes; the bad primes give two more finite polynomials. It is bounded on each \(\Re s\ge1/2+\epsilon\), and \(J(1)>0\). Thus \(C_\rho=\operatorname{Res}_{s=1}F_2(s)>0\). Positivity of \(L(1,\rho)\) also follows directly from the positive residues of \(\zeta_K/\zeta\). Mellin inversion gives, for every smooth compactly supported V,
\[
 \sum_{n\ge1} b(n)^2 V(n/Y)=C_\rho Y\widehat V(1)+O_{V,\epsilon}(Y^{1/2+\epsilon}).
\]
For a sharp cutoff one still has \(\sum_{n\le Y}b(n)^2=C_\rho Y+O_\epsilon(Y^{3/4+\epsilon})\). To check the latter, smooth the sharp cutoff by averaging three independent logarithmic displacements in \([0,\Delta]\), with \(\Delta=Y^{-1/4}\). Its Mellin multiplier is \(s^{-1}[(e^{\Delta s}-1)/(\Delta s)]^3\). The displacement costs \(O_\epsilon(Y^{1+\epsilon}\Delta+Y^\epsilon)\) by the divisor bound. On \(\Re s=1/2+\epsilon\), fixed-level convexity applied to the total degree-four product gives \(|F_2(s)|\ll_\epsilon(2+|t|)^{1+\epsilon}\). The shifted integral is \(O_\epsilon(Y^{1/2+\epsilon}\Delta^{-1-\epsilon})\); the residue differs from \(C_\rho Y\) by \(O(\Delta Y)\). In particular the exact diagonal in the Fourier identity has main term \(2C_\rho N\) inside its parentheses.

**What can be removed unconditionally.** The terms in (2) satisfying any of the following conditions have combined absolute value \(O_\epsilon(N^{16/15+\epsilon})\).

* \(|m-n|\le N^{1/15}\). There are \(O(N^{16/15})\) pairs.
* The largest integer square divisor of m or n has square root exceeding \(N^{1/3}\). There are \(O(N^{2/3})\) affected integers, since \(\sum_{a>N^{1/3}}2N/a^2=O(N^{2/3})\). Each has \(O(N^{1/3})\) neighbors in the support.
* \(\gcd(m,n)>N^{3/10}\). For each common divisor \(g>N^{3/10}\) count multiples m and nonzero differences divisible by g. The sum is \(O(N^{4/3}\sum_{g>N^{3/10}}g^{-2})=O(N^{31/30})\).

The remaining off-diagonal contribution cannot be bounded term by term. There are \(\gg N/\log N\) completely split primes in \([N,2N]\). Partition this interval into \(O(N^{2/3})\) bins of length at most \(N^{1/3}/10\). Cauchy–Schwarz puts \(\gg N^{4/3}/\log^2 N\) distinct prime pairs in common bins. On these pairs \(b(m)b(n)=4\) and \(\Phi\) is uniformly positive. Removing \(|m-n|\le N^{1/15}\) costs only \(O(N^{16/15})\) pairs. These pairs have gcd one and square divisor one. Their positive contribution alone exceeds the proposed allowance. Any proof of (2) must exhibit cancellation in the actual coefficients.


### Why an all-height pointwise bound is too strong

For any fixed nonzero, nonnegative \(V\in C_c^\infty(1/2,1)\) and all sufficiently large x, there is a height \(e^{Cx}\le t\le2e^{Cx}\) at which
\[
 \left|\sum_n b(n)V(n/x)n^{-it}\right|\gg_{\chi,V} x/\log x .
\]
Use the nonnegative resonator \(\prod_{x/2<p<x,\ b(p)\ne0}(1+\Re[\operatorname{sgn}(b(p))p^{-it}])\). Its constant Fourier coefficient is one. Multiplication by the displayed sum has constant coefficient \(\frac12\sum_{x/2<p<x}|b(p)|V(p/x)\gg x/\log x\), using the qualitative Chebotarev theorem on a subinterval where V is positive. Only \(n=p\) can contribute, as a product of two selected primes exceeds x. Every nonzero frequency is the logarithm of a rational with numerator and denominator at most \(\exp(O(x))\); its magnitude is at least \(\exp(-O(x))\). The sum of absolute Fourier coefficients is at most \(2^{\pi(x)}x^{O(1)}\). Averaging on that height interval and taking C sufficiently large makes the nonconstant contribution negligible in both integrals. In particular a uniform pointwise bound \(x^a(\log(2+|t|))^b(\log x)^D\) with \(a+b<1\) is impossible. The short-correlation test in (2) imposes a weighted integral at polynomial scale, so it avoids this obstruction.

## 3. An independent balanced-square reduction

There is additional unconditional localization for a fixed smooth prime detector. Write \(L(s)=\sum a(n)n^{-s}\), \(a_{\log}(n)=a(n)\log n\), \(h=a*a_{\log}\), and \(b_y(n)=b(n)1_{n\le y}\). For \(n\le y^2\), the coefficients of \(-L'/L\) equal
\[
                    2b_y*a_{\log}-b_y*b_y*h .                                \tag{3}
\]
Indeed \(1-(1-L B_y)^2=2L B_y-L^2B_y^2\), and \(1-LB_y\) has coefficients supported above y. This is the two-factor version of the generalized Vaughan identity. [Heath-Brown](https://doi.org/10.4153/cjm-1982-095-9).

One can choose a single nonnegative \(W\in C_c^\infty(1,2)\) whose Mellin transform has no zeros on \(\Re s>0\) and satisfies \(|\widehat W(-j+it)|+|\widehat W'(-j+it)|\ll e^{-c\sqrt{|t|}}\), uniformly for integer \(j\ge1\). Take \(W(e^u)\) to be the density of \(u_0+\sum_{k\ge1}U_k\), with independent uniform variables on \([-a/k^2,a/k^2]\), \(u_0=(\log2)/2\) and \(a\sum k^{-2}<u_0\). The transform is \(e^{u_0s}\prod_k\sinh(as/k^2)/(as/k^2)\). The factors have only purely imaginary zeros and the product converges locally. For \(\Re s\le0\), each factor is bounded by \(e^{a|\Re s|/k^2}\min(1,k^2/(a|\Im s|))\). Taking \(k\le\sqrt{a|\Im s|}/2\) proves the decay and smoothness. A fixed-radius Cauchy estimate gives the derivative bound.

For this W the smooth ordinary sums have the unconditional bounds
\[
 \sum_n a_{\log}(n)W(n/Y)\ll (1+\log Y)e^{-cY^{1/4}},\qquad
 H(Y)=\sum_n h(n)W(n/Y)\ll (1+\log Y)e^{-cY^{1/8}}\quad (Y\ge2).
\]
For the second, \(h(n)=(a*a)(n)\log n/2\). Use the Mellin transform both of W and of \(W(v)\log v\) with \(L(s)^2\). On \(\Re s=-j,\ j\ge1\), the self-dual functional equation with factor \((9/\pi)^s\Gamma(s)\) gives \(|L(-j+it)|\ll C^{j+1}(|t|+j+1)^{2j+1}\), by the gamma recurrence and absolute convergence on \(\Re s=1+j\). Moving the line there and integrating against \(e^{-c\sqrt{|t|}}\) costs at most \(C^{j+1}(j+1)^{8j+O(1)}Y^{-j}\) for the square. Take \(j=\lfloor c'Y^{1/8}\rfloor\) with small \(c'\). Using L itself gives exponent \(1/4\). These estimates exploit ordinary Hecke coefficients; no inverse-coefficient cancellation was assumed.

Let \(y=\sqrt{2X}\), \(R=(D\log(2X))^8\), \(u=X/(yR)\). For any prescribed fixed A choose D sufficiently large. Upon smoothing (3) at X its first term is \(O_A(X^{-A})\). In the second term all pairs with \(m\le u\) or \(n\le u\) together contribute \(O_A(X^{-A})\), by \(X/(mn)\ge R\), \(|b|\le d\), and the bound on H. Therefore
\[
 \sum_n\Lambda_L(n)W(n/X)=
   -\sum_{u<m,n\le y} b(m)b(n)H\bigl(X/(mn)\bigr)+O_A(X^{-A}).
\]
Here \(\Lambda_L\) denotes the coefficients of \(-L'/L\). Expanding H leaves a third integer at most \(4R^2\). This gives a second exact location of the missing cancellation: both inverse coefficients have sizes within logarithmic factors of \(\sqrt X\). It only estimates the unbalanced parts.

## 4. Two optimal consequences of the order-three condition

For a fixed smooth compactly supported test W on the positive reals, the sum of \(\chi(I)W(NI/X)\) over ideals prime to (3) that are free of k-th prime-ideal powers has Dirichlet series
\[
                 D_k(s)=L(s,\chi)/L^{(3)}(ks,\chi^k).
\]
The superscript deletes the prime above 3, which is already deleted for a primitive nontrivial local character.

* For \(k=3\), the denominator is the Gaussian Dedekind zeta function with its factor at 3 removed. The reported Dirichlet RH theorem for \(\zeta\) and \(\chi_{-4}\) gives a smoothed sum \(O_{\chi,W,\epsilon}(X^{1/6+\epsilon})\) by Mellin inversion. Reciprocal polynomial growth in buffered zero-free strips follows from the usual logarithm estimate, or [Liu §4](https://hexagonmath.org/pdf/2611.00741v1#page=5). This exponent is sharp if the estimate is required for all W. Put \(M(T)=2T\log T/\pi\). The denominator has \((3+o(1))M(T)\) zeros on \(\Re s=1/6,\ |\Im s|\le T\); the numerator has \((1+o(1))M(T)\) zeros in the whole critical strip. Reflection limits the numerator zeros on \(1/6\) to at most \((1/2+o(1))M(T)\). At least \((5/2+o(1))M(T)\) poles survive there by multiplicity. Choose W nonzero in Mellin space at any surviving pole to disprove a smaller universal exponent.
* For \(k=7\), the denominator is the very same fixed L at \(7s\). This time **every** nontrivial zero \(\rho\) produces a pole of the same multiplicity at \(\rho/7\), taking Liu's reported all-height bound as input. Indeed if \(\theta_G<7/8\) is his boundary, \(\Re(\rho/7)\le\theta_G/7<1-\theta_G\), where the numerator is nonzero by reflection. Consequently the supremum of real parts of positive-real-part poles is exactly one seventh of the rightmost-zero supremum. A seventh-power-free bound \(O_{W,\epsilon}(X^{13/105+\epsilon})\) for every W would give the target half-plane. The deduced current bound is \(O(X^{\theta_G/7+\epsilon})\). With the reported 7/8 theorem alone the same argument works for k=8, because the conjugate cubic character has the same L-function and (7/8)/8<1/8. This exact divisor calculation offers no independent saving. Knowing the sharp cube-free estimate cannot achieve the same conclusion because its denominator has changed.

This also clarifies why specializing Liu's theorem to small conductor does not automatically sharpen it. Even for a fixed finite-order target, the auxiliary characters in his §2 include arbitrary finite-order twists. The conductors that grow in the mixed-moment comparison belong to those auxiliary characters, while the final contact is determined by coupled ordinary and inverse moments. Reducing the fixed target's conductor or cubing its character leaves that comparison intact. [Hu, Theorem 1.2](https://hexagonmath.org/pdf/2610.00216v2#page=2) · [Liu, §§2, 7.18 and Theorem 7.33](https://hexagonmath.org/pdf/2611.00741v1#page=66).


## 5. Strict second Turán inequalities for the discriminant −23 cubic

Let \(F=\mathbf Q[x]/(x^3-x-1)\), let \(\Lambda\) be its completed relative zeta function, and fix
\[
 \phi(u)=e^{u/2}\eta(ie^u/\sqrt{23})\eta(i\sqrt{23}\,e^u),\qquad
 g(x)=\phi(\sqrt x).
\]
The weight-one form is \(\eta(z)\eta(23z)\) for this Artin representation. Mellin transformation and eta inversion identify \(\Lambda(1/2+z)\), up to a positive constant, with \(\int_{\mathbb R}\phi(u)e^{zu}\,du\). For every real \(\lambda\) define
\[
 c_n(\lambda)=\frac{n!}{(2n)!}\int_{\mathbb R}
       u^{2n}e^{\lambda u^2}\phi(u)\,du,\qquad
 T_n=c_n^2-c_{n-1}c_{n+1}.
\]
Then, for every \(\lambda\in\mathbb R\), \(T_n>0\) for \(n\ge1\) and \(T_n^2>T_{n-1}T_{n+1}\) for \(n\ge2\). The actual completed fixed L-function corresponds to \(\lambda=0\). All integrals converge owing to double-exponential decay. The second inequality controls consecutive rank-three determinants. It is different from the discriminant inequality for a cubic Jensen polynomial. No location of a new L-function zero follows from those finite-rank determinants. [Level-23 modular form and Artin field](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/1/b/a/) · [Wagner's eventual fixed-degree results](https://arxiv.org/abs/1905.11269).

Here are details for verification. Put \(f=\log g,\ W=-f''\). First \(W>0\). A useful general argument writes \(V_0(v)=-\log(e^{v/4}\eta(ie^v))\). It is even by eta inversion. At \(v\ge0\), with \(y=2\pi e^v\), its series is \(-v/4+y/24+\sum_{m,k\ge1}e^{-mky}/k\). The fourth derivative of each exponential is \(we^{-w}(w^3-6w^2+7w-1)>0\), \(w=mky\ge2\pi\). Thus \(V_0''''(v)\ge(\pi/12)e^{|v|}\) everywhere. Since \(-\log\phi(u)\) is the sum of \(V_0\) at the two translates \(u\pm(\log23)/2\), its fourth derivative is positive. Writing \(P(u)=\log\phi(u)\) gives \(P'''(0)=0\), \(P'''(u)<0\) for \(u>0\). Hence \(uP''-P'=\int_0^u vP'''(v)dv<0\), which is precisely \(f''(u^2)<0\), with strictness at zero by continuity and \(P''''(0)<0\). This argument also proves first Turán for the relative factor of \(\mathbf Q(\sqrt[3]2)\), where the eta product is \(\eta(6z)\eta(18z)\) and the two translate parameters involve 3 in place of 23. [Level-108 record](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/108/1/c/a/).

The additional estimate for the level-23 factor is \(W''<2W^2\). The following certificate spells out the derivative bounds. Set \(C=\pi\sqrt{23}/6,\ a=2\pi\sqrt{23}\). Eta inversion on the smaller argument writes
\[
 P(u)=\mathrm{const}-C\cosh u-
 \sum_{\pm,k\ge1}\sigma_{-1}(k)\exp(-ka e^{\pm u}).
\]
On \(0\le u\le0.4\) all exponential arguments exceed 20. Their fourth derivative is positive. Their eighth derivative, after an \(e^{-z}\) factor, is \(z^8-28z^7+266z^6-1050z^5+1701z^4-966z^3+127z^2-z\le z^8\) for \(z\ge20\). The decreasing bound \(z^8e^{-z}\), \(\sigma_{-1}(k)\le k\), and \(k^9\le512^{k-1}\) give \(-P^{(4)}\ge C\), \(-P^{(8)}\le C\cosh(.4)+2\cdot20^8e^{-20}/(1-512e^{-20})<110\). For even P one has
\[
 f^{(j)}(u^2)=\frac1{2^{2j-1}(j-1)!}\int_0^1 (1-t^2)^{j-1}P^{(2j)}(tu)\,dt .
\]
It follows that \(W\ge C/12,\ W''\le110/1680<2(C/12)^2\).

For \(0.4\le u\le2\) let R be the exponential remainder after \(-C\cosh u\). On each cell \([l,r]=[i/100,(i+1)/100]\), \(i=40,\dots,199\), put \(E(w)=\sum_{j=0}^{160}w^j/j!\), \(z=30/(E(r)+2r^{160}/160!)\). Then \(4\le z\le ae^{-u}\), \(ae^u\ge30\). Put
\[
 b_j(w)=\frac{w^j}{E(w)}
     \left(1+\frac{2^{j+1}}{E(w)-(3/2)^{j+1}}\right),\qquad
 D_j=b_j(z)+b_j(30),\quad 1\le j\le4 .
\]
The \(j\)-th u-derivative of R is bounded by \(D_j\) in absolute value: the derivative polynomial of \(e^{-w}\) has absolute value at most \(w^j\) for \(w\ge4,\ j\le4\); the first \(k=1\) term is explicit and the geometric bound on successive terms at \(k\ge2\) has ratio \((3/2)^{j+1}e^{-w}\). In radial variable \(x=u^2\) the bounds for the second and fourth derivatives of R are
\[
 H_2=\tfrac14(D_2/l^2+D_1/l^3),\qquad
 H_4=\tfrac1{16}(D_4/l^4+6D_3/l^5+15D_2/l^6+15D_1/l^7).
\]
Independently repeated outward integer arithmetic at scale \(10^{40}\) gives maxima less than \(0.022960,0.058765\). The recurrence uses \(t_0=1,\ t_j=t_{j-1}w/j,\ E(w)=\sum t_j\), rounding bounds outward. For the denominators \(l^2,\ldots,l^7\), these powers are exact at that precision. Thus \(W\ge C/12-0.022960>0.185,\ W''\le C\cosh(2)/1680+0.058765<0.065<2(0.185)^2\).

For \(u\ge2\) use the original eta expression \(P(u)=u/2-y+S(u)\), \(y=2\pi e^u/\sqrt{23}>9\). The same exponential derivative estimates give \(|S^{(j)}|\le3y^je^{-y}\) for \(1\le j\le4\), summing the exponential terms of arguments \(ky,23ky\). Directly from \(f''=(uP''-P')/(4u^3)\), one gets \(W\ge0.49y/(4u^2)\). For the fourth radial derivative use
\[
 f^{(4)}=\frac{u^3P''''-6u^2P'''+15uP''-15P'}{16u^7}.
\]
Here \(|1-6/u+15/u^2-15/u^3|\le1\) on \(u\ge2\). Relative to \(y/(16u^4)\) the exponential remainder is bounded by \(3e^{-y}(y^3+6y^2/u+15y/u^2+15/u^3)<0.40\); the linear term is at most \(15/(2yu^3)<0.11\). This gives \(|W''|\le2y/(16u^4)<2W^2\). All three estimates concern a kernel on its whole domain.

For the moment implication, write \(g_\lambda(x)=e^{\lambda x} g(x)\), \(v=-(\log g_\lambda)'\). Then \(v'=W>0\) and \(W''<2W^2\) persist at every \(\lambda\). Write \(M(p)=\int_0^\infty x^{p-1}g_\lambda(x)\,dx,\ A(p)=M(p)/\Gamma(p)\). Multiplying row i of \((A(p+i+j))_{0\le i,j\le2}\) by \(\Gamma(p+i+2)\) and integrating by parts converts the row into the integrals of \(x^{p+i+1}(g_\lambda'',-g_\lambda',g_\lambda)\). Boundary terms vanish for \(p>0\). Andréief's identity on ordered points gives a positive Vandermonde times the determinant with rows \([v_j^2-W_j,v_j,1]\) after taking out positive factors. As a function of v, \(B(v)=v^2-W(x(v))\) has
\[
 B''(v)=2-\frac{WW''-(W')^2}{W^3}>0.
\]
The second divided difference is positive and the determinant has negative sign. The analogous two-column determinant is negative since v increases. The duplication formula identifies \(c_n=\sqrt\pi\,4^{-n}A(n+1/2)\). Desnanot–Jacobi now gives \(c_{n+2}\det(c_{n+i+j})=T_{n+1}T_{n+3}-T_{n+2}^2<0\). This independently proves the asserted signs. The argument extends to all increasing row shifts with consecutive columns by generalized Vandermonde positivity. No higher-degree Jensen hypothesis was used.

For perspective, degree-two hyperbolicity alone is insufficient even with strictly positive fourth derivative of the potential and double-exponential tails. The even kernel \(\exp(-u^2-\delta u^6-\delta^2\cosh u)\) has those properties for every \(\delta>0\). After dropping constant and geometric positive factors, its first four normalized moments are \(1-\delta(n+1/2)(n+3/2)(n+5/2)+O(\delta^2)\). At shift zero the rescaled cubic Jensen polynomial equals \((1+X)^3\) at \(\delta=0\) and equals \(6\delta+O(\delta^2)\) at \(X=-1\). Its discriminant is \(-972\delta^2+O(\delta^3)\); it acquires a nonreal pair. This counterexample only uses the first curvature condition. It makes no assertion about the cubic Jensen polynomials of the level-23 factor itself.
