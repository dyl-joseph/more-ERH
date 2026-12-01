# Sparse-scale prime-sign criteria for a fixed Dedekind zeta

Let \(K=\mathbb Q(\sqrt[3]2)\), \(\mathbb Q[x]/(x^3-x-1)\), or \(\mathbb Q(\sqrt[3]2,\zeta_3,i)\). Let \(r_K(p)\) count prime ideals of degree one over an unramified rational prime \(p\), and be zero for a ramified prime. Write \(P_w(X)=\sum_p r_K(p)\log(p)w(p/X)\), with \(W(s)=\int_0^\infty w(y)y^{s-1}\,dy\). The preceding sign criteria establish strict eventual upper sign under RH for the exponential weight \(e^{-y}\) and every fixed Riesz weight \((1-y)_+^\nu\), \(\nu\ge1\). No real zeros occur in \(1/2<s<1\) for these three fixed fields. See the complete proofs and rational certificates in fixed-prime-first-riesz-sign.md.

**Sparse-scale strengthening.** Fix \(w(y)=e^{-y}\) or \(w(y)=(1-y)_+^\nu\) for any integer \(\nu\ge5\). Let \(X_j\) be any increasing unbounded positive sequence with
\[
 X_{j+1}-X_j=O(X_j^{1-\eta})
 \qquad\text{for some fixed }\eta>0.
\]
Then RH for \(\zeta_K\) is equivalent to
\[
   P_w(X_j)<W(1)X_j\qquad\text{for every sufficiently large }j.
\]
In particular, for any positive integer \(k\), testing \(X_j=j^k\) suffices. A wholly finite arithmetic test at each sampled scale is
\[
 \sum_{p\le j^k}(j^k-p)^5\,r_K(p)\log p <\frac{j^{6k}}6.
\]
No uniformity in \(K,k\) or finite terminal test is claimed. The restriction here is on the sampling sequence and the full infinite sign test remains unproved.

**Proof.** The forward implication is the existing all-real-\(X\) sign theorem. For \(\nu>1\) one can also directly use the positive mixture
\[
 (1-y)_+^\nu=\int_0^1 \nu(\nu-1)t(1-t)^{\nu-2}(1-y/t)_+\,dt,
\]
integrating the strict square-root margin for the first Riesz error and bounding the remaining initial scales. The exponential mixture is stated in the preceding note.

Suppose RH fails. Define \(\Theta=\sup_\rho\Re\rho\) over the critical-strip zeros, so \(1/2<\Theta\le1\). Let \(F(X)=P_w(X)-W(1)X\). For every fixed \(\sigma>\Theta\) one has
\[
 F''(X)=O_{\sigma,K,w}(X^{\sigma-2}).
\]
If \(\sigma>1\), termwise twice differentiated Mellin inversion on \(\Re s=\sigma\) proves the bound (the second derivative kills the linear term). For \(\Theta<\sigma<1\), shift that contour to \(\Re s=\sigma\). The prime Dirichlet series is \(-\zeta'_K/\zeta_K+A(s)\), with \(A\) absolutely convergent and bounded on each closed half-plane \(\Re s\ge\sigma>1/2\). The pole at 1 was cancelled by \(s(s-1)\) from differentiation. There are no other singularities there. At any fixed real \(\sigma_*>1\) the sum \(\sum_\rho(\sigma_*-\Re\rho)/|\sigma_*-\rho|^2\) is finite by the Hadamard product. The difference between logarithmic derivatives at \(s\) and \(\sigma_*\) is bounded using this sum and \(|s-\rho|\ge\sigma-\Theta\), producing \(O((1+|\Im s|)^2)\) on the contour strip. Gamma-factor derivatives contribute \(O(\log(2+|\Im s|))\) there, and the removable pole at 1 is handled locally. The factor \(W(s)s(s-1)\) decays exponentially for the exponential weight and is \(O((1+|\Im s|)^{1-\nu})\) for Riesz. Thus at \(\nu\ge5\) the vertical integrals converge absolutely and the horizontals tend to zero. This proves the bound including the case \(\Theta=1\), using only \(\sigma>1\) in that case.

On \([X_j,X_{j+1}]\) any real \(C^2\) function differs from its chord in absolute value by at most \((X_{j+1}-X_j)^2\sup|F''|/8\). Negative sampled endpoints then force the one-sided upper estimate \(F(X)\le C_\sigma X^{\sigma-2\eta}\) for all large real \(X\). Choose a fixed \(\sigma>\Theta\), \(\sigma\ne1\), so close to \(\Theta\) that \(\sigma-2\eta<\Theta\). Now choose \(a\) with \(\max(1/2,\sigma-2\eta)<a<\Theta\). The eventually nonnegative function \(C X^a-F(X)\) has a Mellin transform with no real singularity for \(s>a\), but with a pole at any Dedekind zero whose real part exceeds \(a\). Indeed \(W(s)\) has no zeros in that region, the main pole at 1 cancels, and these fields have no real off-line zero. Landau's theorem gives a contradiction: a nonreal pole forces the abscissa of convergence at least its real part, and for an eventually nonnegative integrand a finite abscissa is a real singularity. This proves the equivalence even if \(\Theta\) is not attained.

**All-field lower-sign version.** Suppose for a fixed field \(K\) there is a constant \(C_K\) such that RH implies \(F(X)\ge-C_K\sqrt X\) eventually. This condition is automatic for the two weights from the standard absolutely convergent critical-line explicit formula and the \(O_K(\sqrt X)\) prime-square term; an explicit constant can use the finite Poisson sum in §4 of fixed-prime-first-riesz-sign.md and the same positive weight mixtures. The same sparse sampling proof shows equivalence with eventual \(F(X_j)\ge-C_K\sqrt{X_j}\), now for any number field, not only the fixed cubics. Apply interpolation to \(F(X)+C_K\sqrt X\) (its added second derivative is \(O(X^{-3/2})\)). For contradiction take the transform of \(F(X)+C X^a\), not its negative. If the real abscissa \(b>a\) is an exceptional real zero, the meromorphic transform has strictly negative residue there: \(W(b)>0\) and the residue of \(-\zeta'_K/\zeta_K\) is minus the multiplicity. The transform would tend to \(-\infty\) as \(s\downarrow b\), contrary to nonnegativity of the tail integral. Otherwise Landau gives the previous contradiction. An \(O(X^a)\) lower bound for every \(a>1/2\) is not assumed; a single \(a<\Theta\) is enough. This version is a criterion, not a zero-free theorem.

Primary references for arithmetic explicit formulas: [Grenié–Molteni](https://arxiv.org/abs/1312.4465). For a related ordinary-prime integrated sign criterion, see [Johnston](https://arxiv.org/abs/2201.06184). No novelty is claimed without a further literature check.
