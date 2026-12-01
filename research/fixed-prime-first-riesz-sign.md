# A fixed-sign criterion at two mixed cubics and the pure-cubic splitting field

Let \(E_1=\mathbb Q(\sqrt[3]2)\), \(E_2=\mathbb Q[X]/(X^3-X-1)\), and \(M=\mathbb Q(\sqrt[3]2,\zeta_3,i)\). For \(K=E_1,E_2\), let \(r_K(p)\) be the number of roots of the respective defining polynomial modulo \(p\), and put \(r_K(p)=0\) at primes dividing the polynomial discriminant. For \(M\) put \(r_M(p)=12\) if \(p\equiv1\bmod12\) and 2 is a cube modulo \(p\), and zero otherwise. At all unramified primes these are precisely the degree-one prime ideal counts.

**For each field separately, RH for its Dedekind zeta function is equivalent to**
\[
   \sum_{p\le n} (n-p)r_K(p)\log p <n^2/2
   \qquad\text{for every sufficiently large positive integer }n.
\]
Thus for the original unweighted-indicator splitting count the right side is \(n^2/24\). The analogous eventually strict fixed exponential test \(\sum_p r_K(p)\log p\,e^{-p/X}<X\) is equivalent as well. No separate RH or linear-independence hypothesis enters the equivalences. These tests are not proofs that the inequalities eventually hold. Johnston's result for the ordinary rational prime-counting integral is a related precedent, not a claim made here about novelty ([paper](https://arxiv.org/abs/2201.06184)).

### 1. Bounds, with a finite certificate

Take \(w(t)=(1-t)_+\), \(P_w(X)=\sum_pr_K(p)\log p\,w(p/X)\), and \(W(s)=1/[s(s+1)]\). For the permutation character \(\chi\) on the field's embeddings put \(A_2=|G|^{-1}\sum_{g\in G}\chi(g^2)\). The cubic closures have group \(S_3\) and natural 3-letter character (\(A_2=2\)); \(M\) has group \(S_3\times C_2\) and regular character (\(A_2=8\)). The conductor-discriminant formula using the four linear and two two-dimensional factors gives \(|D_M|=3\cdot4\cdot12\cdot108^2\cdot432^2\) and signature (0,6), as in pure-cubic-toeplitz-kummer.md. For the cubics the discriminants are \(-108,-23\), both of signature (1,1). For the pure cubic both 2 and 3 are totally ramified (Eisenstein at 2, then shift by −1 for 3); for the other cubic the polynomial discriminant is squarefree.

Under RH the first integrated prime-ideal explicit formula gives
\[
 \frac{P_w(X)-X/2}{\sqrt X}=-\frac{A_2}{2}W(1/2)
    -\sum_\rho W(\rho) X^{i\gamma}+o(1).
\]
Here zeros are counted with multiplicity and both signs, and the finite sum over all prime powers has been reduced to primes as follows. The coefficient at each \(p^j\) is \(\chi(g^j)\log p\); \(j\ge3\) contributes \(O_K(X^{1/3}\log^2X)\), ramification \(O_K(\log X)\). For squares, ordinary fixed-field Chebotarev and partial summation yield \(A_2\sqrt X\int_0^1(1-u^2)\,du=(A_2/2)W(1/2)\sqrt X\). The integrated explicit formula follows either by Mellin inversion, or from [Grenié–Molteni](https://doi.org/10.1090/mcom3039); the trivial residues are \(O_K(\log^2 X)\) after dividing the first integral by \(X\). The zero series converges absolutely.

Put \(\sigma=11/8,\ a=7/8\). Since \(a^2\ge3/4\),
\[
 (1+4t^2)(1+4t^2/9)\ge(1+t^2/a^2)^2.
\]
It follows that \(|W(1/2+it)|/W(1/2)\le a^2/(a^2+t^2)\). At any real \(\sigma>1\), the Hadamard product and functional equation give
\[
 S_K(\sigma)=\sum_{\rho}\frac{\sigma-\beta}{(\sigma-\beta)^2+\gamma^2}
 =\frac1\sigma+\frac1{\sigma-1}+\tfrac12\log|D_K|
 +\tfrac{r_1}2[\psi(\sigma/2)-\log\pi]
 +r_2[\psi(\sigma)-\log(2\pi)]+\zeta_K'(\sigma)/\zeta_K(\sigma).
\]
Every term on the left is positive unconditionally. Under RH its numerator is always \(a\). The accompanying **fixed-prime-riesz-certificate.py** uses only a finite lower sum of Euler factors for \(-\zeta'_K/\zeta_K\); all logs, fractional powers, and digamma upper bounds in the Poisson check use rational enclosures. It returns
\[
 aS_M<3.949186<4,\quad aS_{E_1}<0.8843611<1,\quad aS_{E_2}<0.681652<1.
\]
Specialization of local splitting: at unramified \(p\), a cubic with 0,1,3 roots has respective residue degrees (3), (1,2), (1,1,1). For the pure cubic, count roots by the cubic power test; for the other, use the discriminant Legendre symbol and compute \(x^p\bmod(x^3-x-1)\). For \(M\) take the common residue degree from the lcm of the pure-cubic splitting-field degree and the order of \(p\bmod4\). No prime beyond 500 is needed. Thus under RH the absolute zero sum is at most \(W(1/2)aS_K<(A_2/2)W(1/2)\). This proves the strict eventual inequalities with positive square-root margins. A separate direct test using the same script with argument 200000 verifies the displayed integer inequality at every positive integer through that bound (using conservative upper enclosures of prime logarithms).

### 2. Converse and other smoothings

None of the three zetas has a real zero in \(1/2<s<1\). For \(E_1,E_2\), their factors besides the Riemann zeta are Mellin transforms of the strictly positive eta products \(\eta(6z)\eta(18z)\) and \(\eta(z)\eta(23z)\) on the positive imaginary axis, convergent after completion for every real \(s\) by cusp decay at both ends. For \(M\) use also the positive level-432 kernel and the elementary real-axis Dirichlet nonvanishing shown in pure-cubic-toeplitz-kummer.md. For the Riemann zeta the alternating eta function suffices.

If the asserted integral inequality holds at all large integers, it gives \(P_w(X)-X/2=O(1/X)\) **as a one-sided upper bound** on all sufficiently large real \(X\): on each consecutive-integer interval the unnormalized discrepancy has constant second derivative −1, hence is at most its endpoint chord plus \(1/8\). For \(\Re s>1\) the Mellin transform of \(P_w(X)-X/2\) on \([1,\infty)\) is \(W(s)\sum_p r_K(p)\log p\,p^{-s}-1/[2(s-1)]\). The prime series differs from \(-\zeta'_K/\zeta_K\) by an analytic function in \(\Re s>1/2\), since prime powers of order at least 2 there converge absolutely. The pole at 1 cancels. Any off-line zero to the right of \(1/2\) therefore produces a pole of nonzero residue but there are no real singularities to its right or at any real \(s>1/2\). Landau's nonnegativity theorem applied to the opposite discrepancy plus a constant (altering a bounded initial interval if necessary) rules this out. The same argument gives oscillations of both signs exceeding \(C X^\alpha\) for arbitrarily large \(X\), any \(C>0\), \(1/2<\alpha<\Re\rho\), in the normalized first-Riesz error. The same applies to weights with nonvanishing Mellin transform in this range.

For the exponential forward implication note \(e^{-y}=\int_0^\infty t e^{-t}(1-y/t)_+\,dt\). Thus its error is a positive integral of the first-Riesz errors at \(tX\). Under RH these are globally bounded after division by \(\sqrt{tX}\), and the negative upper margin survives with multiplier \(\int t^{3/2}e^{-t}\,dt=\Gamma(5/2)\). In the Mellin converse \(W\) becomes \(\Gamma(s)\), which has no zeros; integrals on \(0<X<1\) of the prime sum are entire contributions by exponential decay. The same reasoning works for all fixed Riesz orders \(\nu\ge1\) (positive scale mixtures, Mellin transform \(\Gamma(s)\Gamma(\nu+1)/\Gamma(s+\nu+1)\)).

### 3. Audit of the sharp two-sided oscillation

The previous Littlewood argument for the sharp \(\Theta\) in the degree-12 Galois field works without LI. Real-strip nonvanishing of \(\zeta_M\) is essential for the off-line branch, which then gives the power-size oscillation just explained, with \(W(s)=1/s\). Under RH the integrated explicit formula has an absolutely and uniformly convergent zero sum after log normalization. Its \(d/du+3/2\) distribution derivative recovers the normalized sharp prime-ideal error. To justify filtering on the full real line, extend the first integrated error by zero on \(u<0\) (or use its actual definition there and a bounded correction); the difference there from the absolutely convergent Fourier sum stays bounded and its convolution against \(K'_T\) or \(K_T\) at \(u\ge T\) tends to zero by Schwartz decay. On \(u>0\) the same conclusion for the decaying remainder follows by splitting at \(u/2\). The approximate simultaneous-frequency return has \(\log\log u\ll\log T\), since \(\log q\ll T\log T\log\log T\). At return positions shifted by \(\pm1/T\), opposite sine contributions from the \([T/4,T/2]\) ordinates have size \(\gg\log T\) and all other in-band sine terms have the same sign. Fixed cosine terms are absolutely bounded and phase errors contribute \(O(1)\). To recover raw ordinates from smoothing one uses \(H(v)=O_K(1+v^2)\) under RH for the normalized sharp error, so the part outside \([u/3,3u]\) contributes \(o(1)\) uniformly even when \(q\) is large. Removal of prime powers costs \(O_K(\sqrt x)\). Hence \(\Omega_\pm(\sqrt x\log\log\log x)\) for the sharp error is consistent with, and markedly different from, the strict one-sided smoothed criteria here.

### 4. One-sided complement valid for every number field, even possible real zeros

For any number field \(K/\mathbb Q\) of degree \(d\) and absolute discriminant \(\Delta\), put \(r(p)=\#\{\mathfrak p\mid p:f(\mathfrak p/p)=1\}\) (ramified primes may be included or omitted consistently). Set \(C_K=4+d+\log\Delta\). Then RH for \(\zeta_K\) is equivalent to
\[
  \sum_{p\le n}(n-p)\,r(p)\log p >
       n^2/2-C_K n^{3/2}\quad\hbox{for all sufficiently large integers }n.
\]
Unlike the upper sign tests above, the *lower* sign with its specified correction does not require verifying the absence of real exceptional zeros. This is an explicit reformulation of the obstruction, not a global ERH proof.

For the forward implication, \(A_2\le d\), while the Poisson formula at 11/8 gives \(S_K<\tfrac12\log\Delta+3.4\) after dropping the nonpositive Euler derivative and gamma bracket terms (use \(\psi(u)<\log u\)). Thus \(W(1/2)(A_2/2+a S_K)<C_K\) and the fixed-field integrated formula proves the strict lower estimate. For the reverse implication, on each unit interval \(X\) above a fixed cutoff, the corrected expression \(X[P_w(X)-X/2]+C_K X^{3/2}\) has second derivative \(-1+3C_K/(4\sqrt X)<0\) away from the integer endpoints. Eventual positivity at integers therefore gives eventual positivity everywhere. If there were a rightmost real zeta zero \(\beta_0>1/2\), the Mellin transform of this normalized positive discrepancy would have a pole at \(\beta_0\) of strictly *negative* residue \(-mW(\beta_0)\), and no singularities on the real ray to its right. The abscissa of convergence is then at most \(\beta_0\) by Landau, and cannot be smaller because of the pole. But the real transform on \((\beta_0,\infty)\), bounded below by its bounded-initial-interval contribution, cannot diverge to minus infinity as \(s\downarrow\beta_0\). This excludes all real zeros there; Landau then excludes every other pole to the right of the half line. The explicit term \(C_K/(s-1/2)\) does not interfere. This argument is field by field and the threshold in \(n\) is not claimed uniform.
