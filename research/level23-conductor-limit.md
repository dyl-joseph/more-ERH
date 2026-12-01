# A local zero-count law for conductor-raised heat approximants

## Statement

Let \(K_j\) be number fields of fixed signature \((r_1,r_2)\) and absolute discriminants \(Q_j\to\infty\). Put \(b_j=\tfrac12\log Q_j\), \(s=\sigma+it\), and
\[
 X_j(s)=e^{b_js}B_j(s),\qquad
 B_j(s)=s(s-1)\Gamma_{\mathbb R}(s)^{r_1}
                \Gamma_{\mathbb C}(s)^{r_2}\zeta_{K_j}(s),
\]
where \(\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2)\) and \(\Gamma_{\mathbb C}(s)=2(2\pi)^{-s}\Gamma(s)\). The product is interpreted by analytic continuation at removable singularities. The same result holds for fixed-infinity-type, self-dual, primitive quadratic twists of the level-23 weight-one cuspidal eigenform. In that case use \(Q_j=23D_j^2\) for fundamental quadratic discriminants \(D_j\) coprime to 23 and \(B_j(s)=(2\pi)^{-s}\Gamma(s)L(s,f\otimes\chi_{D_j})\). The proof applies to the other fixed-level weight-one factors having the same hypotheses, with their own primitive twist conductors.

For \(\tau>0\) set
\[
 G_\tau(v)=(4\pi\tau)^{-1/2}e^{-v^2/(4\tau)},\qquad
 X_{j,\tau}(s)=\int_{\mathbb R}G_\tau(v) X_j(s+v)\,dv.
\]
Set \(X_{j,0}=X_j\). This is the horizontal heat operator \(e^{\tau\partial_s^2}\). Suppose \(0\leq a_j=2\tau_j b_j=\tau_j\log Q_j\leq A\) for one fixed \(A\).

**Theorem.** Suppose every zero of each \(X_{j,\tau_j}\) has real part \(1/2\). For each fixed bounded interval \(I\) of positive length,
\[
 \#\{\gamma\in I:X_{j,\tau_j}(1/2+i\gamma)=0\}
 =\frac{|I|}{2\pi}\log Q_j+o_I(\log Q_j).
\]
Zeros are counted with multiplicity, and all endpoint conventions give the same asymptotic. On any open disk meeting the critical line, a sequence obtained from these approximants by multiplication by arbitrary zero-free holomorphic functions cannot converge locally uniformly to a nonzero holomorphic function. Division by a fixed nonzero holomorphic denominator, whenever the quotient is holomorphic there, has the same obstruction.

The reality hypothesis is the premise of the proposed Hurwitz descent. This result gives a necessary consequence of that premise. It does not establish reality for a fixed field or twist.

## Uniform Gaussian approximation in the Euler half-plane

The functional equation is \(X_j(s)=\epsilon_jX_j(1-s)\), with \(\epsilon_j=1\) for a field and \(\epsilon_j\in\{1,-1\}\) for these self-dual twists. Thus
\[
 B_j(z)=\epsilon_j Q_j^{1/2-z}B_j(1-z).
\]
All applications below use the entire product \(B_j\). This avoids taking gamma factors and trivial zeros separately at their common singularities.

For every compact \(K\subset\{\Re s>1\}\), uniformly on \(K\),
\[
 U_j(s):=e^{-\tau_jb_j^2-b_js}X_{j,\tau_j}(s)
       =B_j(s+a_j)+o_K(1).                                      \tag{1}
\]
The same approximation holds after any fixed number of derivatives. The term \(\tau_j b_j^2\) in the scalar normalization is required by the Gaussian identity.

To prove (1), choose \(\delta>0\) so that \(\sigma\geq1+3\delta\) on \(K\). On \(\Re z\geq1+\delta\), the Euler factors have parameters of modulus at most one and degree at most the fixed degree \(d\). Hence \(|L_j(z)|\) and \(|1/L_j(z)|\) are each bounded by \(\zeta(1+\delta)^d\), writing \(L_j=\zeta_{K_j}\) in the field case. Multiplication by the fixed archimedean factors and polynomial gives a uniform bound for \(B_j\) on the entire line \(\Re z=1+\delta\), since gamma factors decay along that vertical line. Reflection gives a bound \(\ll_\delta Q_j^{1/2+\delta}\) on \(\Re z=-\delta\). Three lines therefore gives
\[
 |B_j(q+iy)|\ll_\delta Q_j^{(1+\delta-q)/2}
       \qquad(-\delta\leq q\leq1+\delta).                         \tag{2}
\]
For the strip maximum principle, the classical fixed-\(j\) finite-order-one bound supplies the growth condition; alternatively multiply by \(e^{h z^2}\), apply the maximum principle on long rectangles, and let \(h\downarrow0\). The constants at both vertical boundaries are uniform in \(j\) and \(y\). The classical Dedekind convexity estimate is also available in [Rademacher, Theorem 4](https://doi.org/10.1007/BF01162949). The completion and functional equation are given in [Voight, equations 26.8.2–26.8.5](https://doi.org/10.1007/978-3-030-56694-4_26).

When \(\tau=\tau_j>0\) and \(a=a_j\), completing the square gives the exact identity
\[
 U_j(s)=\int_{\mathbb R}G_\tau(v-a)B_j(s+v)\,dv.                 \tag{3}
\]
Divide the integral according to \(q=\sigma+v\).

1. For \(q\geq1+\delta\), the point \(v=a\) is at distance at least \(2\delta\) from the cutoff. On \(|v-a|\leq\delta\), \(B_j(s+v)=B_j(s+a)+O_{K,A,\delta}(|v-a|)\), by the Euler bound and Cauchy's estimate on a compact neighborhood. Its integrated error is \(O(\sqrt{\tau})\). For the tail in this region use the uniform bound
   \[
    |B_j(s+v)|\leq \exp\{C_{K,\delta}(1+|v|)\log(2+|v|)\}.
   \]
   It follows from Euler convergence and Stirling's bound with bounded imaginary part. On \(|v-a|>\delta\), extract \(e^{-\delta^2/(8\tau)}\) and integrate against a Gaussian of twice the variance. Its expectation of the displayed majorant stays bounded for \(a\in[0,A]\) and \(0<\tau\leq1\). This also controls the missing Gaussian mass in the constant term \(B_j(s+a)\). The contribution is \(B_j(s+a)+O(\sqrt\tau+e^{-\delta^2/(8\tau)})\).
2. For \(-\delta\leq q\leq1+\delta\), equation (2) bounds the integrand in absolute value by a constant times
   \[
    Q_j^{(1+\delta-\sigma)/2}e^{-a^2/(4\tau)}G_\tau(v).
   \]
   Indeed \(Q_j^{-v/2}=e^{-b_jv}\) cancels the linear exponent in \(G_\tau(v-a)\). Its integral is \(O(Q_j^{-\delta})\), including arbitrarily small positive \(\tau\).
3. For \(q\leq-\delta\), apply the functional equation **before** estimating. In absolute value the reflected integrand is exactly
   \[
    Q_j^{1/2-\sigma}G_\tau(v+a)\,|B_j(1-s-v)|.
   \]
   This uses \(Q_j^{-v}G_\tau(v-a)=G_\tau(v+a)\). The reflected argument has real part at least \(1+\delta\). The same Euler and gamma majorant as in part 1, integrated against the Gaussian centered at \(-a\), bounds this entire contribution by \(O_{K,A,\delta}(Q_j^{1/2-\sigma})\).

As \(Q_j\to\infty\), the boundedness of \(a_j\) gives \(\tau_j\to0\). For the terms with \(\tau_j=0\) equation (1) is exact. Cauchy's formula on a slightly larger compact gives the derivative assertions. The Euler lower bound, together with the nonvanishing of the fixed gamma factors and the absence of zeros of \(s(s-1)\) to the right of 1, yields \(\inf_{s\in K,j}|B_j(s+a_j)|>0\). In particular \(U_j\) has no zeros on \(K\) for all large \(j\), and \(U'_j/U_j=O_{K,A}(1)\). Consequently
\[
 \frac{X'_{j,\tau_j}}{X_{j,\tau_j}}(s)=b_j+O_{K,A}(1)
     \quad(s\in K).                                               \tag{4}
\]
No Euler-factor matching between different \(j\) is needed.

## The Poisson integral of the zero measure

For fixed \(j\), the classical completion has growth at most \(\exp(C_j(1+|s|)\log(3+|s|))\), by the Euler bounds on the right, reflection on the left, and the strip maximum principle. Gaussian integration preserves this growth estimate with a changed fixed-\(j,\tau\) constant. Indeed \((r+y)\log(r+y)\leq r\log r+y\log y+(r+y)\log2\) for \(r,y>0\), and the \(y\log y\) factor is integrable after exponentiation against the Gaussian. Thus \(X_{j,\tau_j}\) is entire of order at most one. The even Gaussian also preserves the functional equation. For sufficiently large \(j\), equation (1) shows it is nonzero as an entire function.

Write \(w=s-1/2\). Under the all-central-zero hypothesis, pairing \(i\gamma\) with \(-i\gamma\) in the genus-one Hadamard product gives
\[
 X_{j,\tau_j}(1/2+w)=C_j w^{m_j}\prod_{\gamma>0}(1+w^2/\gamma^2).
\]
The product converges normally since \(\sum_{\gamma>0}\gamma^{-2}<\infty\). A possible residual exponential \(e^{cw}\) is constant by the even or odd parity from the functional equation. For \(x>0\), logarithmic differentiation hence gives
\[
 \Re\frac{X'_{j,\tau_j}}{X_{j,\tau_j}}(1/2+x+it)
   =\sum_\gamma P_x(t-\gamma),\qquad
 P_x(u)=\frac{x}{x^2+u^2}.                                        \tag{5}
\]
The central zero at \(\gamma=0\) is included according to multiplicity. The series on the right converges absolutely at each \(x>0\).

Set \(\mu_j=b_j^{-1}\sum_\gamma\delta_\gamma\). From (4) and (5),
\[
  \int P_x(t-u)\,d\mu_j(u)\longrightarrow 1
        \qquad(x>1/2,\ t\in\mathbb R).                            \tag{6}
\]
We justify recovering the distribution on the boundary \(\Re w=0\). The choice \(x=1,t=0\) bounds the total masses of the positive measures \(\nu_j=(1+u^2)^{-1}\mu_j\). On the one-point compactification of \(\mathbb R\), take a weakly convergent subsequence with limit \(\nu\). Write \(m_\infty=\nu(\{\infty\})\) and \(d\mu=(1+u^2)d\nu|_{\mathbb R}\). The continuous test function \((1+u^2)P_x(t-u)\) has value \(x\) at infinity. Consequently
\[
 1=\int P_x(t-u)\,d\mu(u)+xm_\infty\qquad(x>1/2).
\]
Positivity for arbitrarily large fixed \(x\) forces \(m_\infty=0\). On the open half-plane \(x>0\) the integral is harmonic, since on each compact subset the kernel and its first two derivatives are bounded by \(C/(1+u^2)\). Uniqueness for harmonic functions makes it identically 1 there. For a continuous compactly supported \(\phi\), integrate this identity against \(\phi(t)\,dt\) and let \(x\downarrow0\). The inner integral \(\int\phi(t)P_x(t-u)\,dt\) tends to \(\pi\phi(u)\) and is bounded by \(C_\phi/(1+u^2)\) for \(0<x\leq1\). Fubini and dominated convergence give \(d\mu=du/\pi\).

Every extracted subsequence gives this limit. Thus \(\mu_j\) converges vaguely to \(du/\pi\). Fixed bounded intervals have endpoints of zero limit mass, giving the theorem since \(b_j=\tfrac12\log Q_j\).

For the normalization consequence, take a closed subdisk centered on the critical line inside the proposed disk of convergence. Choose its radius so that a putative nonzero holomorphic limit has no zeros on the boundary. Uniform convergence and the argument principle then bound the number of approximating zeros inside. The interval law gives a divergent count on a shorter segment inside the subdisk. A fixed holomorphic denominator removes at most its fixed total zero multiplicity on this compact set.

## Example with matching quadratic Euler factors

For the level-23 form one can choose positive prime discriminants \(D_j\equiv1\bmod 8\cdot23\prod_{p\leq j}p\) tending to infinity, by Dirichlet's theorem on arithmetic progressions. Then \(\chi_{D_j}(p)=1\) for every fixed prime \(p\) eventually, including \(2\). Uniform absolute convergence of the Euler products gives \(L(s,f\otimes\chi_{D_j})\to L(s,f)\) locally uniformly on \(\Re s>1\). If \(a_j\to a\), equation (1) shows that the normalized deformations \(U_j\) converge there to \((2\pi)^{-(s+a)}\Gamma(s+a)L(s+a,f)\). The Dirichlet coefficients of the last \(L\)-factor acquire the weights \(n^{-a}\). For \(a=0\) the original Euler-half-plane target is recovered. Under the theorem's reality hypothesis the interval zero counts still rule out a nonzero holomorphic limit on every disk meeting the critical line.
